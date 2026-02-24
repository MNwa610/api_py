from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator

app = FastAPI()


class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator("message")
    @classmethod
    def check_forbidden_words(cls, v: str) -> str:
        text = v.lower()
        forbidden = ["кринж", "рофл", "вайб"]
        if any(word in text for word in forbidden):
            raise ValueError("Использование недопустимых слов")
        return v


feedbacks: list[Feedback] = []


@app.post("/feedback")
def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}

