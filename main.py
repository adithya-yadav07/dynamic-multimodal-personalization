
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI, OpenAIError
from dotenv import load_dotenv

# Load API key from .env
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise RuntimeError("OPENAI_API_KEY is missing")

client = OpenAI(api_key=api_key)

# Enable frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Input structure
class UserInput(BaseModel):
    name: str
    interests: list[str] = []
    message: str

# Home endpoint
@app.get("/")
def home():
    return {"message": "AI API is running successfully"}

# AI personalization endpoint
@app.post("/personalize")
def personalize(data: UserInput):
    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            instructions=(
                "You are a friendly AI personalization assistant. "
                "Generate a helpful, natural and personalized response "
                "based on the user's interests or message."
            ),
            input=f"""
User name: {data.name}
Interests: {', '.join(data.interests)}
User message: {data.message}
"""
        )

        return {
            "name": data.name,
            "personalized_message": response.output_text
        }

   except OpenAIError as exc:
    print(
        f"OpenAI API Error: {type(exc).__name__}: {exc}",
        flush=True
    )
    raise HTTPException(
        status_code=502,
        detail="OpenAI service error. Check Render logs."
    ) from exc