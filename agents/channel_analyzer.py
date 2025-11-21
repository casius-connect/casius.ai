"""
Channel Analyzer Agent
Analyzes TikTok channels and generates creator personas
"""
from typing import Dict, Any
from crewai import Agent, Task, Crew
from utils.llm import get_crewai_llm
from utils.video import get_tiktok_videos, download_video, process_video_with_gemini
from utils.file_io import load_prompt, save_persona, extract_json_from_text

def analyze_channel(username: str, limit: int = 10) -> Dict[str, Any]:
    """
    Analyze a TikTok channel and generate a creator persona
    
    Args:
        username: TikTok username
        limit: Number of videos to analyze (default: 10)
    
    Returns:
        dict: Persona JSON object
    
    Raises:
        ValueError: If no videos found or analysis fails
    """
    # 1. Fetch videos
    videos = get_tiktok_videos(username, limit=limit)
    
    if not videos:
        raise ValueError(f"No videos found for {username}")
    
    # 2. Download and process videos
    video_analyses = []
    
    for i, video in enumerate(videos, 1):
        video_path = download_video(video['id'], video['url'])
        
        if not video_path:
            continue
        
        analysis = process_video_with_gemini(video_path)
        
        if analysis:
            video_analyses.append(f"Video {i}:\n{analysis}")
    
    if not video_analyses:
        raise ValueError("Failed to process any videos")
    
    # 3. Generate persona using CrewAI
    print("Generating Persona...")
    
    llm = get_crewai_llm()
    prompt_config = load_prompt('channel_analyzer')
    
    # Create agent
    analyzer = Agent(
        role=prompt_config['role'],
        goal=prompt_config['goal'],
        backstory=prompt_config['backstory'],
        verbose=prompt_config['verbose'],
        allow_delegation=prompt_config['allow_delegation'],
        llm=llm
    )
    
    # Create task
    task_description = f"""
        Analyze the following content from {len(video_analyses)} TikTok videos by the creator '{username}'.
        
        Video Content:
        {chr(10).join(video_analyses)}
        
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
        """
    
    analysis_task = Task(
        description=task_description,
        expected_output="A valid JSON object representing the creator's persona",
        agent=analyzer
    )
    
    # Run crew
    crew = Crew(
        agents=[analyzer],
        tasks=[analysis_task],
        verbose=False
    )
    
    result = crew.kickoff()
    
    # 4. Extract and save persona
    try:
        persona = extract_json_from_text(str(result))
        save_path = save_persona(username, persona)
        print(f"Persona saved to {save_path}")
        return persona
    
    except Exception as e:
        # Save raw output as txt for debugging
        import os
        output_path = f"personas/{username}.txt"
        os.makedirs("personas", exist_ok=True)
        with open(output_path, 'w') as f:
            f.write(str(result))
        raise ValueError(f"Failed to parse persona JSON: {e}. Raw output saved to {output_path}")
