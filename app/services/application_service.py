from sqlalchemy.orm import Session
from datetime import datetime
from app.db.models import Application, ApplicationHistory
from app.services.application_workflow import validate_stage_transition
from app.workers.email_tasks import send_email
def update_application_stage(
    db: Session,
    application: Application,
    new_stage: str,
    changed_by_user_id: int
):
    """
    Updates application stage with:
    - Workflow validation
    - Atomic DB transaction
    - Audit logging
    """

    # 1️⃣ Validate workflow transition
    validate_stage_transition(application.stage, new_stage)

    try:
        # 2️⃣ Store old stage
        old_stage = application.stage

        # 3️⃣ Update stage
        application.stage = new_stage

        # 4️⃣ Create audit history
        history = ApplicationHistory(
            application_id=application.id,
            from_stage=old_stage,
            to_stage=new_stage,
            changed_by=changed_by_user_id,
            changed_at=datetime.utcnow()
        )

        # 5️⃣ Commit transaction
        db.add(history)
        db.commit()
        send_email.delay(
    to_email="candidate@example.com",
    subject="Application Status Updated",
    message=f"Your application has moved to {new_stage}"
)
        db.refresh(application)

        return application

    except Exception:
        db.rollback()
        raise
