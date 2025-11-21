"""
Researcher Agent
Researches AI topics using Tavily web search
"""
from typing import Optional
from crewai import Agent, Task, Crew
from utils.llm import get_crewai_llm
from utils.file_io import load_prompt
from tools.custom_tools import TavilySearchTool

def research_topic(topic: str, max_articles: int = 5) -> str:
    """
    Research a topic and return a summary
    
    Args:
        topic: Topic to research
        max_articles: Maximum number of articles to find (default: 5)
    
    Returns:
        str: Research summary
    """
    print(f"Researching: {topic}")
    
    llm = get_crewai_llm()
    prompt_config = load_prompt('researcher')
    search_tool = TavilySearchTool()
    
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
    
    print("Research completed.")
    return str(result)
