from fastapi import FastAPI
from agent.content_agent import run_agent
from schemas.request import TopicRequest

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Agent is running"}

@app.post("/generate")
def generate(req: TopicRequest):
    return run_agent(req.topic)