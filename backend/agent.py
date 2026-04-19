import os
import requests
from bs4 import BeautifulSoup
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

load_dotenv()

# We need an LLM. We will use Google Gemini, which reads GOOGLE_API_KEY from environment.
# If no key is set yet, we instantiate it anyway and it might fail later, so the user should set it.
api_key = os.getenv("GOOGLE_API_KEY", "")
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=api_key) if api_key else None

@tool
def web_search_tool(query: str) -> str:
    """
    Search the web for the given query using DuckDuckGo.
    Returns a list of titles and URLs.
    """
    try:
        from duckduckgo_search import DDGS
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=5))
        
        if not results:
            return "No results found."
        
        formatted_results = "\\n".join(
            [f"Title: {r['title']}\\nURL: {r['href']}\\nSnippet: {r['body']}\\n" for r in results]
        )
        return formatted_results
    except Exception as e:
        return f"Error performing web search: {str(e)}"

@tool
def scrape_tool(url: str) -> str:
    """
    Scrape text content from a given URL via a simple HTTP GET request.
    Use this to read the full text of an important article found via web_search_tool.
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Remove scripts and styles
        for script in soup(["script", "style"]):
            script.extract()
            
        text = soup.get_text(separator='\\n')
        # break into lines and remove leading and trailing space on each
        lines = (line.strip() for line in text.splitlines())
        # break multi-headlines into a line each
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        # drop blank lines
        text = '\\n'.join(chunk for chunk in chunks if chunk)
        
        # Limit to first 3000 chars to avoid overwhelming context
        return text[:3000] + "...\\n[CONTENT TRUNCATED]"
    except Exception as e:
        return f"Error scraping {url}: {str(e)}"

tools = [web_search_tool, scrape_tool]

# Initialize the ReAct agent graph if LLM is loaded
# The agent will use tools to answer a given input, and output structured reasoning.
system_prompt = (
    "You are an expert AI Research Agent. Your job is to answer queries by researching the web. "
    "First, use web_search_tool to find recent and relevant information. "
    "Then, if necessary, use scrape_tool to read specific URLs for more details. "
    "Finally, synthesize the information into a structured, highly informative markdown report."
)

agent_executor = create_react_agent(llm, tools, state_modifier=system_prompt) if llm else None

def run_agent(query: str) -> dict:
    if not agent_executor:
         return {"output": "LLM initialization failed. Please set GOOGLE_API_KEY environment variable in backend/.env"}
    
    inputs = {"messages": [("user", query)]}
    result = agent_executor.invoke(inputs)
    final_message = result["messages"][-1]
    
    # Basic structured output as markdown
    return {
        "output": final_message.content,
        "query": query
    }
