"""
Tavily Search Tool for CrewAI
Provides better search results with actual URLs and LLM-ready content
"""
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type, List, Dict
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class GoogleSearchInput(BaseModel):
    """Input schema for the Google Search tool."""
    query: str = Field(..., description="The search query to be used.")


class GoogleSearchTool(BaseTool):
    name: str = "Google Search"
    description: str = (
        "Search the web using Google Custom Search API. "
        "Returns relevant search results with titles, snippets, and URLs. "
        "Useful for finding up-to-date information, news, and articles."
    )
    args_schema: Type[BaseModel] = GoogleSearchInput
    freshness: str = None

    def __init__(self, freshness: str = None, **kwargs):
        super().__init__(**kwargs)
        self.freshness = freshness

    def _run(self, query: str) -> str:
        """
        Use Google Custom Search to search the web.
        
        Args:
            query: The search query
        """
        try:
            from googleapiclient.discovery import build
            
            # Get API keys from environment
            api_key = os.getenv("GOOGLE_API_KEY")
            cse_id = os.getenv("GOOGLE_CSE_ID")
            
            if not api_key or not cse_id:
                return "Error: GOOGLE_API_KEY or GOOGLE_CSE_ID not found in environment variables."
            
            # Initialize Google Custom Search service
            service = build("customsearch", "v1", developerKey=api_key)
            
            # Prepare search arguments
            search_kwargs = {
                'q': query,
                'cx': cse_id,
                'num': 5
            }
            
            # Add date restrict if specified in instance
            if self.freshness:
                search_kwargs['dateRestrict'] = self.freshness
                search_kwargs['sort'] = 'date'
            
            # Perform search
            res = service.cse().list(**search_kwargs).execute()
            
            items = res.get('items', [])
            
            if not items:
                return "No results found."
            
            # Format results
            formatted_results = ["Search Results:"]
            for i, item in enumerate(items, 1):
                formatted_results.append(
                    f"\n{i}. {item['title']}\n"
                    f"   URL: {item['link']}\n"
                    f"   Snippet: {item['snippet']}\n"
                )
            
            return "\n".join(formatted_results)
            
        except ImportError:
            return "Error: google-api-python-client not installed."
        except Exception as e:
            return f"An error occurred during the search: {e}"
