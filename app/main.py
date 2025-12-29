from fastapi import FastAPI
from app.api import applications, jobs, auth

app = FastAPI()

app.include_router(applications.router, prefix="/applications")
app.include_router(jobs.router, prefix="/jobs")
app.include_router(auth.router, prefix="/auth")
