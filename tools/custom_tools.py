"""
Tavily Search Tool for CrewAI
Provides better search results with actual URLs and LLM-ready content
"""
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type, List, Dict
import os


class TavilySearchInput(BaseModel):
    """Input schema for the Tavily Search tool."""
    query: str = Field(..., description="The search query to be used.")


class TavilySearchTool(BaseTool):
    name: str = "Tavily Search"
    description: str = (
        "Search the web using Tavily AI Search. "
        "Returns comprehensive, AI-ready results with actual URLs and content. "
        "Best for finding recent articles, news, and information."
    )
    args_schema: Type[BaseModel] = TavilySearchInput

    def _run(self, query: str) -> str:
        """Use Tavily to search the web."""
        try:
            from tavily import TavilyClient
            
            # Get API key from environment
            api_key = os.getenv("TAVILY_API_KEY")
            if not api_key:
                return "Error: TAVILY_API_KEY not found in environment variables. Please add it to your .env file."
            
            # Initialize Tavily client
            client = TavilyClient(api_key=api_key)
            
            # Perform search
            response = client.search(
                query=query,
                search_depth="advanced",  # Use advanced search for better results
                max_results=5,
                include_answer=True,  # Get AI-generated answer
                include_raw_content=False  # Don't need full page content
            )
            
            # Format results for the agent
            formatted_results = []
            
            # Add the AI-generated answer if available
            if response.get("answer"):
                formatted_results.append(f"Summary: {response['answer']}\n")
            
            # Add individual search results
            formatted_results.append("Sources:")
            for i, result in enumerate(response.get("results", []), 1):
                formatted_results.append(
                    f"\n{i}. {result['title']}\n"
                    f"   URL: {result['url']}\n"
                    f"   Content: {result['content'][:300]}..."  # First 300 chars
                )
            
            return "\n".join(formatted_results) if formatted_results else "No results found."
            
        except ImportError:
            return "Error: tavily-python package not installed. Run: pip install tavily-python"
        except Exception as e:
            return f"An error occurred during the search: {e}"
