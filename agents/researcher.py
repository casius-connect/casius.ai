"""
Researcher Agent
Researches AI topics using Tavily web search
"""
from typing import Optional
from crewai import Agent, Task, Crew
from utils.llm import get_crewai_llm
from utils.file_io import load_prompt
from tools.custom_tools import GoogleSearchTool

def research_topic(topic: str, max_articles: int = 5, freshness: str = None) -> str:
    """
    Research a topic and return a summary
    
    Args:
        topic: Topic to research
        max_articles: Maximum number of articles to find (default: 5)
        freshness: Date restrict (e.g., 'd1', 'w1', 'm1')
    
    Returns:
        str: Research summary
    """
    print(f"Researching: {topic} (Freshness: {freshness})")
    
    llm = get_crewai_llm()
    prompt_config = load_prompt('researcher')
    
    # Initialize tool with freshness if needed
    search_tool = GoogleSearchTool(freshness=freshness)
    
    # Create researcher agent
    researcher = Agent(
        role=prompt_config['role'],
        goal=prompt_config['goal'],
        backstory=prompt_config['backstory'],
        verbose=prompt_config['verbose'],
        allow_delegation=prompt_config['allow_delegation'],
        tools=[search_tool],
        llm=llm
    )
    
    # Create research task
    research_task = Task(
        description=f'Research the topic: "{topic}". Find {max_articles} relevant articles for validation.',
        expected_output='A concise summary of the topic with key findings and insights.',
        agent=researcher
    )
    
    # Run crew
    crew = Crew(
        agents=[researcher],
        tasks=[research_task],
        verbose=False
    )
    
    result = crew.kickoff(inputs={"topic": topic})
    
    # Save report
    from utils.file_io import save_research_report
    save_research_report(topic, str(result))
    
    print("Research completed.")
    return str(result)
