from pydantic import BaseModel
from  llm_service import model_interaction
from fastapi import FastAPI

app = FastAPI(title="AI-Devops-commads assistant")

class input(BaseModel):
    prompt : str

latest_response = {"response": None}

@app.post("/ask")
def asking_question(ask : input):
    prompt = ask.prompt
    llm_response = model_interaction(prompt)
    latest_response["response"] = llm_response

    return {"response": llm_response}


@app.get("/get")
def sending_to_frontend():

    return latest_response
