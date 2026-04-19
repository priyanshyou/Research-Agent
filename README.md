# Lumiq Deep Research Agent

This repository contains a working prototype of an autonomous Research Agent built for the Lumiq AI Engineering Intern assignment.

## Scenario Chosen
**Option A: Research Agent** - Takes a query, calls Web Search and Scrape tools autonomously using LangGraph, and returns a structured markdown output.

## Architecture & Tech Stack
The project features a full-stack design bridging Python logic with modern web UX:
- **Reasoning Backend**: Written in Python using `FastAPI` and `LangGraph`.
- **LLM**: Google Gemini 2.5 Flash via `langchain-google-genai`.
- **Tools**: DuckDuckGo Web Search (`duckduckgo-search`) and a native Web Scraper (`requests` + `BeautifulSoup`).
- **Frontend**: A rapid, high-performance UI using Vanilla JavaScript and pure CSS with premium aesthetics (glassmorphism, dynamic gradients), served statically through FastAPI.

## Capabilities
- Given a complex query, the agent autonomously graphs its path: it invokes the search tool to find recent articles, scrapes the contents of the URLs, and synthesizes the data.
- Built-in error handling for API disconnects and LLM failures.
- Non-blocking immersive UI that reveals structured insights.

## How to Run Locally
1. Clone this repository.
2. Ensure you have Python installed.
3. Open the `backend/` directory and create a `.env` file with your Gemini API key:
   ```env
   GOOGLE_API_KEY="your_api_key_here"
   ```
4. Double-click the `start.bat` file from the root directory. 
   *(This will automatically configure a virtual environment, install dependencies, start the FastAPI server on port 8000, and launch your browser).*

## Demo Video
*(Insert Link to your Loom / YouTube Unlisted Video here!)*

## Next Steps / Improvements
*(Add your thoughts on limitations and next steps here for the assignment requirements, e.g., adding memory between sessions, better handling of JS-heavy sites, or moving to a more structured frontend framework when not fighting proxy timeouts).*
