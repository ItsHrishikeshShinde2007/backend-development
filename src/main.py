from fastapi import FastAPI
from src.routers import notes, hello, cars, tasks

app = FastAPI()

app.include_router(hello.router)
app.include_router(cars.router)
app.include_router(notes.router)
app.include_router(tasks.router)

@app.get("/")
def root():
    return {"message": "Backend Development API is running."}
