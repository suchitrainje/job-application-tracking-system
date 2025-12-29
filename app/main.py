from fastapi import FastAPI
from app.api import applications

app = FastAPI(title="Job Application Tracking System")

app.include_router(applications.router, prefix="/applications")
