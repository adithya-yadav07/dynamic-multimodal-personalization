
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI, OpenAIError
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

# Connect to OpenAI
client = OpenAI()

app = FastAPI(title="Dynamic Multimodal Personalization API")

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
            input=f"User name: {data.name}\nInterests: {data.message}",
            max_output_tokens=200
        )

        return {
            "name": data.name,
            "personalized_message": response.output_text
        }

    except OpenAIError as exc:
        raise HTTPException(
            status_code=502,
            detail="AI service failed. Check your API key, billing and model access."
        ) from exc
