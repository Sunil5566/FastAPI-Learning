from fastapi import FastAPI

app = FastAPI()

app.get("/")
def home():
    return {"message": "Welcome to my API"}

app.post("/about")
def about(name, course, semester, college):
    return {"name": name,
            "course": course,
            "semester": semester,
            "college": college}


