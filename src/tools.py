from langchain_core.tools import tool
from langchain_community.tools.tavily_search import TavilySearchResults

@tool
def search_web(query: str) -> str:
    """Search the web for information."""
    search = TavilySearchResults(max_results=3)
    return str(search.invoke(query))

@tool
def write_summary(content: str) -> str:
    """Write a summary of provided content."""
    return f"Summary:\n{content[:500]}..."
