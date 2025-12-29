# Job Application Tracking System (ATS)

## Features
- JWT-ready authentication structure
- Role-Based Access Control (Candidate / Recruiter)
- Application workflow state machine
- Audit logging with ApplicationHistory
- Asynchronous email notifications (Celery + Redis)
- Non-blocking FastAPI endpoints

## Tech Stack
- FastAPI
- SQLAlchemy
- SQLite (local demo)
- Celery + Redis

## Run Locally
1. Start Redis
2. Start Celery worker:
   celery -A app.core.celery_app.celery_app worker --loglevel=info --pool=solo
3. Start API:
   uvicorn app.main:app --reload
