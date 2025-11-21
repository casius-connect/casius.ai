"""
Video Processing Utilities
Handles TikTok video fetching and Gemini processing
"""
import os
import sys
import subprocess
from typing import List, Dict
from pathlib import Path
from .llm import get_genai_client

# Get yt-dlp path from venv
YTDLP_PATH = str(Path(sys.executable).parent / 'yt-dlp')

def get_tiktok_videos(username: str, limit: int = 10) -> List[Dict]:
    """
    Fetch TikTok videos using yt-dlp
    
    Args:
        username: TikTok username
        limit: Number of videos to fetch (default: 10)
    
    Returns:
        list: List of video metadata dictionaries
    """
    print(f"Fetching videos for {username} using yt-dlp...")
    
    url = f"https://www.tiktok.com/@{username}"
    cmd = [
        YTDLP_PATH,
        "--flat-playlist",
        "--print", "%(id)s|||%(url)s",
        "--playlist-end", str(limit),
        url
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        videos = []
        
        for line in result.stdout.strip().split('\n'):
            if '|||' in line:
                video_id, video_url = line.split('|||', 1)
                videos.append({
                    'id': video_id,
                    'url': video_url
                })
        
        print(f"Found {len(videos)} videos.")
        return videos
    
    except subprocess.CalledProcessError as e:
        print(f"Error fetching videos: {e}")
        return []

def download_video(video_id: str, video_url: str, output_dir: str = "temp_videos") -> str:
    """
    Download a single TikTok video
    
    Args:
        video_id: Video ID
        video_url: Video URL
        output_dir: Directory to save videos (default: temp_videos)
    
    Returns:
        str: Path to downloaded video file
    """
    # Create output directory
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    output_file = output_path / f"{video_id}.mp4"
    
    # Skip if already downloaded
    if output_file.exists():
        return str(output_file)
    
    print(f"Downloading video {video_id}...")
    
    cmd = [
        YTDLP_PATH,
        "-o", str(output_file),
        video_url
    ]
    
    try:
        subprocess.run(cmd, capture_output=True, check=True)
        return str(output_file)
    except subprocess.CalledProcessError as e:
        print(f"Error downloading video {video_id}: {e}")
        return ""

def process_video_with_gemini(video_path: str) -> str:
    """
    Process video with Gemini to extract transcript and analysis
    
    Args:
        video_path: Path to video file
    
    Returns:
        str: Gemini's analysis of the video
    """
    print(f"Processing {video_path} with Gemini...")
    
    try:
        genai = get_genai_client()
        
        # Upload video to Gemini
        video_file = genai.upload_file(path=video_path)
        
        # Wait for processing
        print(".", end="", flush=True)
        while video_file.state.name == "PROCESSING":
            import time
            time.sleep(2)
            video_file = genai.get_file(video_file.name)
            print(".", end="", flush=True)
        
        if video_file.state.name == "FAILED":
            print(f"\nVideo processing failed for {video_path}")
            return ""
        
        # Prompt Gemini to extract content
        model = genai.GenerativeModel(model_name="gemini-flash-latest")
        response = model.generate_content([
            "Please transcribe the audio of this video and describe the visual style, tone, and speaker's demeanor.", 
            video_file
        ])
        
        print()  # New line after dots
        return response.text
    
    except Exception as e:
        print(f"\nError processing video with Gemini: {e}")
        return ""
