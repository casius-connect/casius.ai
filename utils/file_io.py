"""
File I/O Utilities
Handles loading prompts, saving personas, and JSON extraction
"""
import json
import os
from pathlib import Path
from typing import Dict, Any

def load_prompt(prompt_name: str) -> Dict[str, Any]:
    """
    Load agent prompt configuration from prompts/ directory
    
    Args:
        prompt_name: Name of the prompt file (without .json extension)
    
    Returns:
        dict: Prompt configuration
    """
    prompts_dir = Path(__file__).parent.parent / 'prompts'
    prompt_path = prompts_dir / f'{prompt_name}.json'
    
    with open(prompt_path, 'r') as f:
        return json.load(f)

def save_persona(username: str, persona_data: Dict[str, Any]) -> str:
    """
    Save persona JSON to personas/ directory
    
    Args:
        username: Creator username
        persona_data: Persona dictionary
    
    Returns:
        str: Path to saved file
    """
    personas_dir = Path(__file__).parent.parent / 'personas'
    personas_dir.mkdir(exist_ok=True)
    
    output_path = personas_dir / f'{username}.json'
    
    with open(output_path, 'w') as f:
        json.dump(persona_data, f, indent=2)
    
    return str(output_path)

def extract_json_from_text(text: str) -> Dict[str, Any]:
    """
    Extract JSON object from text that may contain extra content
    (e.g., agent reasoning before the JSON)
    
    Args:
        text: Text containing JSON
    
    Returns:
        dict: Extracted JSON object
    
    Raises:
        ValueError: If no valid JSON found
    """
    # Clean up markdown code blocks
    cleaned_text = str(text).replace("```json", "").replace("```", "").strip()
    
    # Find the first { and last } to extract just the JSON object
    start_idx = cleaned_text.find('{')
    end_idx = cleaned_text.rfind('}')
    
    if start_idx == -1 or end_idx == -1 or end_idx <= start_idx:
        raise ValueError("No JSON object found in text")
    
    json_str = cleaned_text[start_idx:end_idx+1]
    return json.loads(json_str)

def load_persona(username: str) -> Dict[str, Any]:
    """
    Load existing persona from personas/ directory
    
    Args:
        username: Creator username
    
    Returns:
        dict: Persona data
    
    Raises:
        FileNotFoundError: If persona doesn't exist
    """
    personas_dir = Path(__file__).parent.parent / 'personas'
    persona_path = personas_dir / f'{username}.json'
    
    with open(persona_path, 'r') as f:
        return json.load(f)

def save_research_report(topic: str, content: str) -> str:
    """
    Save research report to research_reports/ directory
    
    Args:
        topic: Research topic (used for filename)
        content: Research content
    
    Returns:
        str: Path to saved file
    """
    reports_dir = Path(__file__).parent.parent / 'research_reports'
    reports_dir.mkdir(exist_ok=True)
    
    # Sanitize filename
    safe_filename = "".join([c for c in topic if c.isalpha() or c.isdigit() or c==' ']).rstrip()
    safe_filename = safe_filename.replace(' ', '_')
    
    output_path = reports_dir / f'{safe_filename}.txt'
    
    with open(output_path, 'w') as f:
        f.write(content)
    
    return str(output_path)

def load_research_report(filename: str) -> str:
    """
    Load research report from research_reports/ directory
    
    Args:
        filename: Name of the report file
    
    Returns:
        str: Report content
    """
    reports_dir = Path(__file__).parent.parent / 'research_reports'
    report_path = reports_dir / filename
    
    with open(report_path, 'r') as f:
        return f.read()

def list_research_reports() -> list[str]:
    """
    List all saved research reports
    
    Returns:
        list[str]: List of filenames
    """
    reports_dir = Path(__file__).parent.parent / 'research_reports'
    if not reports_dir.exists():
        return []
        
    return [f.name for f in reports_dir.glob('*.txt')]

def delete_research_report(filename: str) -> bool:
    """
    Delete a research report file
    
    Args:
        filename: Name of the report file
        
    Returns:
        bool: True if deleted, False if not found
    """
    reports_dir = Path(__file__).parent.parent / 'research_reports'
    report_path = reports_dir / filename
    
    if report_path.exists():
        report_path.unlink()
        return True
    return False

def delete_persona(username: str) -> bool:
    """
    Delete a persona file
    
    Args:
        username: Creator username
        
    Returns:
        bool: True if deleted, False if not found
    """
    personas_dir = Path(__file__).parent.parent / 'personas'
    persona_path = personas_dir / f'{username}.json'
    
    if persona_path.exists():
        persona_path.unlink()
        return True
    return False
