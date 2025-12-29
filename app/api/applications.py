from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.db.models import Application
from app.workers.email_tasks import send_email
from app.services.application_service import update_application_stage
router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def submit_application(job_id: int, candidate_id: int, db: Session = Depends(get_db)):
    application = Application(
        job_id=job_id,
        candidate_id=candidate_id
    )
    db.add(application)
    db.commit()
    db.refresh(application)

    # async email
    send_email.delay(
        to_email="candidate@example.com",
        subject="Application Submitted",
        message="Your application was successfully submitted."
    )

    return application

@router.put("/{application_id}/stage")
def update_stage(
    application_id: int,
    new_stage: str,
    db: Session = Depends(get_db)
):
    application = db.query(Application).filter(
        Application.id == application_id
    ).first()

    if not application:
        raise HTTPException(status_code=404, detail="Application not found")

    updated = update_application_stage(
        db=db,
        application=application,
        new_stage=new_stage,
        changed_by_user_id=1  # recruiter (demo)
    )

    return {
        "application_id": updated.id,
        "new_stage": updated.stage
    }
