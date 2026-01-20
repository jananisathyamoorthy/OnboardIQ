from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from agents.simple_agent import agent
from utils.file_reader import read_project_files

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "OnboardIQ backend is running"}


@app.get("/explain")
async def explain(question: str = "Where should I start?"):
    files = read_project_files(".")

    prompt = f"""
You are a senior software engineer onboarding a new team member.

Project file structure:
{files}

User question:
{question}

Answer clearly and simply.
"""
    result = await agent.run(prompt)
    return {"explanation": result.output}
