from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type
from duckduckgo_search import DDGS

class DuckDuckGoSearchInput(BaseModel):
    """Input schema for the DuckDuckGo Search tool."""
    query: str = Field(..., description="The search query to be used.")

class DuckDuckGoSearchTool(BaseTool):
    name: str = "DuckDuckGo Search"
    description: str = "A tool for performing searches on DuckDuckGo and returning the results."
    args_schema: Type[BaseModel] = DuckDuckGoSearchInput

    def _run(self, query: str) -> str:
        """Use the tool to search DuckDuckGo."""
        try:
            # Use the DDGS context manager to ensure cleanup
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=5))
                return str(results) if results else "No results found."
        except Exception as e:
            return f"An error occurred during the search: {e}"
