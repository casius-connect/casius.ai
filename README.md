# CloudBees Agentic Software Engineer Assessment: AI TikTok Script Crew

This project is a prototype built for the CloudBees Agentic Software Engineer take-home assessment. It demonstrates a simple "team of agents" workflow using **CrewAI** to automate the content creation pipeline for my AI-focused TikTok channel, `casius.ai`.

## What I Built and Why

The workflow is a multi-agent system built in CrewAI and powered by Google's Gemini model.
* **Agent 1 (AI Researcher):** This agent takes a topic, researches it on the internet using the DuckDuckGo search tool, validates the story by finding a few different sources, and then provides a concise summary.
* **Agent 2 (TikTok Scriptwriter):** This agent receives the researcher's summary and formats the news story into a short, informative, and engaging script, ready for me to record a video.

I chose this scenario because I am fascinated by the speed at which AI is advancing. To stay ahead of the curve and build my own knowledge, I thought it would be a valuable project to create a tool that helps me explain these complex topics to a less technical audience on my channel.

## 🚀 How to Run

1.  **Clone the Repository**
    ```bash
    git clone [https://https://github.com/casius-connect/casius.ai.git](https://https://github.com/casius-connect/casius.ai.git)
    cd casius.ai
    ```

2.  **Create a Virtual Environment**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install Dependencies**
    You will need to create a `requirements.txt` file with the following content:
    ```
    crewai
    python-dotenv
    litellm
    duckduckgo-search
    ```
    Then, install them:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set Up Environment Variables**
    Create a `.env` file in the root of the project and add your Google AI Studio API key:
    ```
    GEMINI_API_KEY=your_gemini_api_key_here
    ```

5.  **Run the Crew**
    Execute the main script. You can change the initial topic in the `inputs` dictionary at the bottom of `main.py`.
    ```bash
    python main.py
    ```

## ⚠️ Assumptions & Limitations

This demo was built within the ~1-hour timebox and is a lightweight prototype.

* **Prompt Quality:** The current prompts are not highly optimized. They tend to create videos that feel "clickbaity" and not fully authentic to my desired content style.
* **Future Improvements:** If I were to continue this project, I would first improve the prompts for each agent. Next, I would add a new tool that pulls my TikTok analytics via their API, allowing the agents to analyze my previous high-performing videos and replicate my style more effectively.
* **Tool Simplicity:** The current search tool is basic. A production system would benefit from a more robust, paid search API for higher-quality results.

## 🤖 Reflection on Using a Coding Assistant

Google Code Assist did meaningfully help design the two-agent flow, and I was honestly surprised at how quickly I could prototype a working application. **I had the baseline code created in about 20 minutes**, which was incredible.

However, I also ran into significant issues with incorrect suggestions. While working through import errors and researching the correct tools, **the AI got stuck in a loop** where it couldn't find the right documentation for a CrewAI search tool. I had to manually intervene, search the documentation myself, and discover that I needed to **create a custom tool** to properly implement the search API.

**Where it was most useful** was in quickly prototyping new ideas. It's also like having a personal teacher; it is very good at explaining step-by-step what it's doing, which allows you to understand new frameworks and techniques more effectively and avoid the "black box" problem.

**Where it was least useful** (and most frustrating) is that it sometimes just generates bad or broken code. I compared its output with what Claude created for the same problem, and Claude's code seemed to be much more effective. This taught me that different models work better for different tasks based on their training data.
