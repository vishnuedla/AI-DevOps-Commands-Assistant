from pydantic import BaseModel
from  llm_service import model_interaction
from fastapi import FastAPI

app = FastAPI(title="AI-Devops-commads assistant")

class prompt(BaseModel):
    ask : str

@app.post("/ask")
def asking_question(ask : prompt ):
    prompt = ask.prompt
    result = model_interaction(prompt)
    print(result.explain)
    print(result.command)
    print(result.example)



