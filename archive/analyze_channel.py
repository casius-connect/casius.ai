import asyncio
import os
import json
import requests
import google.generativeai as genai
from typing import List, Dict
import yt_dlp
from crewai import Agent, Task, Crew, LLM
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=env_path)

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    print("ERROR: GEMINI_API_KEY not found in environment variables.")
    # Try to look for GOOGLE_API_KEY as a fallback
    api_key = os.environ.get("GOOGLE_API_KEY")
    if api_key:
        print("Found GOOGLE_API_KEY, using that instead.")
        os.environ["GEMINI_API_KEY"] = api_key
    else:
        print("Please ensure .env file exists and contains GEMINI_API_KEY.")

# Configure Gemini directly for file uploads
genai.configure(api_key=api_key)

# Initialize LLM for CrewAI
llm = LLM(
    model="gemini/gemini-flash-latest",
    api_key=api_key,
    temperature=0.5
)

def get_tiktok_videos(username: str, limit: int = 5) -> List[Dict]:
    """Fetches the latest videos from a TikTok user using yt-dlp."""
    print(f"Fetching videos for {username} using yt-dlp...")
    videos_data = []
    
    # yt-dlp options to get metadata only first (flat playlist)
    ydl_opts = {
        'extract_flat': True,
        'quiet': True,
        'ignoreerrors': True,
        'playlistend': limit,
    }
    
    url = f"https://www.tiktok.com/@{username}"
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            
            if 'entries' in info:
                for entry in info['entries']:
                    videos_data.append({
                        'id': entry.get('id'),
                        'desc': entry.get('title', ''), # TikTok descriptions are often mapped to title
                        'url': entry.get('url'),
                        'duration': entry.get('duration')
                    })
            else:
                print("No entries found in channel.")
                
    except Exception as e:
        print(f"Error fetching video list: {e}")
            
    print(f"Found {len(videos_data)} videos.")
    return videos_data

def download_video(video_data: Dict, output_dir: str = "temp_videos") -> str:
    """Downloads the video file using yt-dlp."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    filename = f"{output_dir}/{video_data['id']}.mp4"
    
    if os.path.exists(filename):
        return filename

    print(f"Downloading video {video_data['id']}...")
    
    ydl_opts = {
        'outtmpl': filename,
        'quiet': True,
        'format': 'best[ext=mp4]',
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_data['url']])
        return filename
    except Exception as e:
        print(f"Error downloading {video_data['id']}: {e}")
        return None

def process_video_with_gemini(file_path: str) -> str:
    """Uploads video to Gemini and gets a transcript/description."""
    print(f"Processing {file_path} with Gemini...")
    try:
        video_file = genai.upload_file(path=file_path)
        
        # Wait for processing
        import time
        while video_file.state.name == "PROCESSING":
            print('.', end='', flush=True)
            time.sleep(2)
            video_file = genai.get_file(video_file.name)
            
        if video_file.state.name == "FAILED":
            print("Video processing failed.")
            return ""

        # Prompt Gemini to extract content
        model = genai.GenerativeModel(model_name="gemini-flash-latest")
        response = model.generate_content([
            "Please transcribe the audio of this video and describe the visual style, tone, and speaker's demeanor.", 
            video_file
        ])
        
        return response.text
    except Exception as e:
        print(f"Error processing video with Gemini: {e}")
        return ""

def analyze_persona(username: str, video_contents: List[str]):
    """Uses CrewAI to analyze the aggregated video content and generate a persona."""
    
    print("Generating Persona...")
    
    # Combine all video analyses into one context
    context_text = "\n\n".join([f"Video {i+1}:\n{content}" for i, content in enumerate(video_contents)])
    
    profiler = Agent(
        role="TikTok Persona Profiler",
        goal="Create a detailed persona JSON for a TikTok creator based on their video content.",
        backstory="You are an expert in social media analysis. You can deconstruct a creator's style into a structured format.",
        llm=llm,
        verbose=True
    )
    
    task = Task(
        description=f"""
        Analyze the following content from 5 TikTok videos by the creator '{username}'.
        
        Video Content:
        {context_text}
        
        Your goal is to create a JSON object that represents this creator's persona.
        The JSON MUST follow this structure:
        {{
            "role": "A short title for the persona (e.g. 'Tech Explainer', 'Energetic Vlogger')",
            "goal": "The primary objective of their content",
            "backstory": "A description of who they are and their unique perspective",
            "style_guide": {{
                "tone": "Adjectives describing their tone (e.g. Sarcastic, Educational)",
                "vocabulary": ["List", "of", "common", "words", "or", "phrases"],
                "pacing": "Description of how fast they speak and cut videos",
                "structure": "Typical video structure (e.g. Hook -> Point 1 -> Joke -> Outro)"
            }}
        }}
        
        Return ONLY the JSON string. Do not include markdown formatting like ```json.
        """,
        expected_output="A valid JSON string representing the persona.",
        agent=profiler
    )
    
    crew = Crew(agents=[profiler], tasks=[task], verbose=True)
    result = crew.kickoff()
    
    # Save to file
    output_path = f"personas/{username}.json"
    
    # Clean up result if it has markdown code blocks
    cleaned_result = str(result).replace("```json", "").replace("```", "").strip()
    
    # Try to extract JSON from the response (agent might include reasoning text)
    # Look for the first { and last } to extract just the JSON object
    try:
        start_idx = cleaned_result.find('{')
        end_idx = cleaned_result.rfind('}')
        
        if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
            json_str = cleaned_result[start_idx:end_idx+1]
            json_obj = json.loads(json_str)
            
            with open(output_path, 'w') as f:
                json.dump(json_obj, f, indent=2)
            print(f"Persona saved to {output_path}")
        else:
            raise ValueError("No JSON object found in response")
            
    except (json.JSONDecodeError, ValueError) as e:
        print(f"Failed to parse JSON output: {e}. Saving raw text.")
        with open(output_path.replace(".json", ".txt"), 'w') as f:
            f.write(cleaned_result)

async def main(username):
    # 1. Get Videos
    # Note: get_tiktok_videos is now synchronous
    videos = get_tiktok_videos(username, limit=10) 
    
    if not videos:
        print("No videos found.")
        return

    # 2. Download & Process
    video_contents = []
    for video in videos:
        file_path = download_video(video)
        if file_path:
            content = process_video_with_gemini(file_path)
            video_contents.append(content)
            
    # 3. Generate Persona
    if video_contents:
        analyze_persona(username, video_contents)
    else:
        print("No video content could be processed.")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        username = sys.argv[1]
        asyncio.run(main(username))
    else:
        print("Usage: python analyze_channel.py <username>")
