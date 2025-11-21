"""
Test script to verify agents can be imported as library modules
This simulates how Streamlit will use the agents
"""

print("Testing library imports...")

# Test importing agents
from agents import analyze_channel, research_topic, write_script

print("✓ All agent functions imported successfully")

# Test importing utils
from utils import get_crewai_llm, get_genai_client, load_prompt, save_persona

print("✓ All utility functions imported successfully")

# Test loading prompts
channel_prompt = load_prompt('channel_analyzer')
research_prompt = load_prompt('researcher')
script_prompt = load_prompt('script_writer')

print(f"✓ Loaded {len([channel_prompt, research_prompt, script_prompt])} prompts")

# Test loading a persona
try:
    from utils.file_io import load_persona
    persona = load_persona('fireship_dev')
    print(f"✓ Loaded persona: {persona['role']}")
except FileNotFoundError:
    print("⚠ No existing persona found (expected if none created yet)")

print("\n✅ All imports working! Ready for Streamlit integration.")
