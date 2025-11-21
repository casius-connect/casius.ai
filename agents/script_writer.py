"""
Script Writer Agent
Writes TikTok scripts based on research or personas
"""
from typing import Optional
from crewai import Agent, Task, Crew
from utils.llm import get_crewai_llm
from utils.file_io import load_prompt, load_persona

def write_script(
    topic: str, 
    research_summary: Optional[str] = None,
    persona: Optional[str] = None
) -> str:
    """
    Write a TikTok script
    
    Args:
        topic: Script topic
        research_summary: Optional research summary to base script on
        persona: Optional persona name to match style
    
    Returns:
        str: TikTok script
    """
    print(f"Writing script for: {topic}")
    
    llm = get_crewai_llm()
    prompt_config = load_prompt('script_writer')
    
    # Load persona if specified
    persona_data = None
    if persona:
        try:
            persona_data = load_persona(persona)
            print(f"Using persona: {persona}")
        except FileNotFoundError:
            print(f"Warning: Persona '{persona}' not found. Writing without persona.")
    
    # Create script writer agent
    writer = Agent(
        role=prompt_config['role'],
        goal=prompt_config['goal'],
        backstory=prompt_config['backstory'],
        verbose=prompt_config['verbose'],
        allow_delegation=prompt_config['allow_delegation'],
        llm=llm
    )
    
    # Build task description
    task_parts = [
        f'Create a short and informative TikTok script (45-60 seconds) about: "{topic}".'
    ]
    
    if research_summary:
        task_parts.append(f'\nResearch Summary:\n{research_summary}')
    
    if persona_data:
        task_parts.append(f'\nPersona to match:\n{persona_data}')
        task_parts.append('\nThe script should match the tone, vocabulary, pacing, and structure of the persona.')
    
    task_parts.append('\nThe script should have an interesting hook, clear main content, and a call to action.')
    
    task_description = '\n'.join(task_parts)
    
    # Create task
    script_task = Task(
        description=task_description,
        expected_output='A complete TikTok script, including a hook, main content, and a call to action.',
        agent=writer
    )
    
    # Run crew
    crew = Crew(
        agents=[writer],
        tasks=[script_task],
        verbose=False
    )
    
    result = crew.kickoff(inputs={"topic": topic})
    
    print("Script completed.")
    return str(result)
