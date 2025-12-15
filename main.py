# Importing required libraries
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from src.agents.manager import ManagerAgent
import os
import json

# Initialize the FastAPI app
app = FastAPI()

# Store active agents (in-memory for this simple demo)
# For a real app, use a database or Redis
active_agents = {}

class RepoRequest(BaseModel):
    repo_url: str
    session_id: str = "default"

class ChatRequest(BaseModel):
    message: str
    session_id: str = "default"

@app.post("/repo/set")
def set_repository(request: RepoRequest):
    """
    Initializes the agents for the given repository URL.
    """
    try:
        # Create a new ManagerAgent for this session
        agent = ManagerAgent(request.repo_url)
        active_agents[request.session_id] = agent
        return {"status": "success", "message": f"Agents initialized for {request.repo_url}"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/agent/chat")
def chat_with_agent(request: ChatRequest):
    """
    Sends a message to the active Manager Agent and streams the response.
    """
    agent = active_agents.get(request.session_id)
    if not agent:
        raise HTTPException(status_code=404, detail="No active agent session found. Please set a repository first.")
    
    def event_stream():
        try:
            for chunk in agent.run(request.message):
                # Ensure we are serializing the chunk properly
                yield json.dumps(chunk) + "\n"
        except Exception as e:
            yield json.dumps({"type": "error", "content": str(e)}) + "\n"

    return StreamingResponse(event_stream(), media_type="application/x-ndjson")

# Health check
@app.get("/")
def health_check():
    return {"status": "ok", "message": "Colleague Agent API is running"}
