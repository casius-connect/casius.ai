import json
import os
from crewai import Agent, Task, Crew, LLM
from dotenv import load_dotenv
from tools.custom_tools import DuckDuckGoSearchTool

load_dotenv()

# This is the new, simplified way to initialize the LLM for CrewAI.
# The model string 'gemini/gemini-1.5-flash' is crucial as it tells LiteLLM
# to use the Gemini provider.
llm = LLM(
    model="gemini/gemini-flash-latest",
    api_key=os.environ.get("GEMINI_API_KEY"),
    temperature=0.5
)

# Load agent prompts from JSON files
def load_prompt(file_path):
    with open(file_path, 'r') as f:
        return json.load(f)

researcher_prompt = load_prompt('prompts/researcher.json')
script_writer_prompt = load_prompt('prompts/script_writer.json')

# Initialize the search tool
search_tool = DuckDuckGoSearchTool()

# The LLM MUST be passed to the agent during initialization.
researcher = Agent(
    role=researcher_prompt['role'],
    goal=researcher_prompt['goal'],
    backstory=researcher_prompt['backstory'],
    verbose=researcher_prompt['verbose'],
    allow_delegation=researcher_prompt['allow_delegation'],
    tools=[search_tool],
    llm=llm
)

script_writer = Agent(
    role=script_writer_prompt['role'],
    goal=script_writer_prompt['goal'],
    backstory=script_writer_prompt['backstory'],
    verbose=script_writer_prompt['verbose'],
    allow_delegation=script_writer_prompt['allow_delegation'],
    llm=llm
)

# Create the Research Task
research_task = Task(
    description='Research the latest trending AI stories or explain a given AI topic. Find 3-5 articles for validation.',
    expected_output='A concise summary of the news story or explanation of the topic.',
    agent=researcher
)

# Create the Scriptwriting Task
scriptwriting_task = Task(
    description='Create a short and informative TikTok script (45-60 seconds) based on the provided summary. The script should have an interesting hook.',
    expected_output='A complete TikTok script, including a hook, main content, and a call to action.',
    agent=script_writer
)

# Create the Crew
crew = Crew(
    agents=[researcher, script_writer],
    tasks=[research_task, scriptwriting_task],
    verbose=True
)

# Kick off the crew with an example input
inputs = {"topic": "create a script explaining rag"}
result = crew.kickoff(inputs=inputs)

print("######################")
print(result)
