from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os
from agent import run_agent

app = FastAPI(title="Deep Research API")

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    query: str
    output: str

@app.post("/api/research", response_model=QueryResponse)
def research_endpoint(request: QueryRequest):
    if not request.query:
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    try:
        result = run_agent(request.query)
        if hasattr(result, "get") and "LLM initialization failed" in result.get('output', ''):
            raise HTTPException(status_code=500, detail=result['output'])
            
        return QueryResponse(query=request.query, output=result["output"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/health")
def health_check():
    return {"status": "ok"}

# Mount frontend static files
frontend_dir = os.path.join(os.path.dirname(__file__), "public")
if not os.path.exists(frontend_dir):
    os.makedirs(frontend_dir)
app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="public")

