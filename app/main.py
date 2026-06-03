from fastapi import FastAPI
from app.models import SafetyResponse, PromptRequest
from app.evaluator import evaluate_prompt

app = FastAPI()

@app.post("/evaluate")
def evaluate(data:PromptRequest):
    result = evaluate_prompt(data.prompt)
    return result