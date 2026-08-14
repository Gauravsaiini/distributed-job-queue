from fastapi import FastAPI
from app.schemas.job import JobCreate

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Distributed Job Queue is running!"}


@app.post("/jobs")
def create_job(job: JobCreate):
    return {
        "message": "Job received!",
        "job": job
    }