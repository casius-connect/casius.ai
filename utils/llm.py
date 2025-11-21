"""
LLM Configuration Module
Centralizes LLM initialization for CrewAI and Google GenAI
"""
import os
from crewai import LLM
import google.generativeai as genai
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
env_path = Path(__file__).parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

def get_api_key() -> str:
    """Get Gemini API key from environment"""
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY or GOOGLE_API_KEY not found in environment")
    return api_key

def get_crewai_llm(temperature: float = 0.5) -> LLM:
    """
    Get configured LLM instance for CrewAI agents
    
    Args:
        temperature: Model temperature (default: 0.5)
    
    Returns:
        LLM: Configured CrewAI LLM instance
    """
    api_key = get_api_key()
    return LLM(
        model="gemini/gemini-flash-latest",
        api_key=api_key,
        temperature=temperature
    )

def get_genai_client():
    """
    Get configured Google GenAI client
    
    Returns:
        Configured genai module (call genai.GenerativeModel after this)
    """
    api_key = get_api_key()
    genai.configure(api_key=api_key)
    return genai
