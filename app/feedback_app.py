from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Feedback(BaseModel):
    name: str
    message: str


feedbacks: list[Feedback] = []


@app.post("/feedback")
def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    return {"message": f"Feedback received. Thank you, {feedback.name}."}

