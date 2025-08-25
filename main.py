# Importing required libraries
from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI

# Initialize the FastAPI app
app = FastAPI()

# Initialize the OpenAI client
# ⚠️ Make sure you set your OpenAI API key as an environment variable before running:
#    export OPENAI_API_KEY="your_api_key_here"   (Linux / macOS)
#    setx OPENAI_API_KEY "your_api_key_here"     (Windows PowerShell)
client = OpenAI()

# Define the request body model using Pydantic
class PromptRequest(BaseModel):
    prompt: str  # The user prompt that will be sent to OpenAI

# Define an endpoint that accepts POST requests at /ask
@app.post("/ask")
def ask_to_openai(request: PromptRequest):
    """
    This endpoint receives a prompt from the user, 
    sends it to OpenAI's API, and returns the response.
    """
    response = client.responses.create(
        model="gpt-4o-mini",  # Model used for generating the answer
        input=request.prompt  # User's prompt passed as input
    )
    # Return the generated response as JSON
    return {"answer": response.output_text}
