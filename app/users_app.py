from fastapi import FastAPI
from app.models import User

app = FastAPI()

user = User(name="Ваше Имя и Фамилия", id=1)


@app.get("/users")
def get_user():
    return user

