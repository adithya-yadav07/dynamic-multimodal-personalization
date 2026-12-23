
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Dynamic Multimodal Personalization API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserInput(BaseModel):
    name: str
    message: str

@app.get("/")
def home():
    return {"message": "API is running successfully"}

@app.post("/personalize")
def personalize(data: UserInput):
    return {
        "name": data.name,
        "personalized_message": f"Hello {data.name}, {data.message}"
    }
