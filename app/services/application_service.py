from app.services.application_workflow import validate_stage_transition
from app.db.models import ApplicationHistory
from datetime import datetime

def update_application_stage(db, application, new_stage, user_id):
    validate_stage_transition(application.stage, new_stage)

    try:
        old_stage = application.stage
        application.stage = new_stage

        history = ApplicationHistory(
            application_id=application.id,
            from_stage=old_stage,
            to_stage=new_stage,
            changed_by=user_id,
            changed_at=datetime.utcnow()
        )

        db.add(history)
        db.commit()
        return application
    except:
        db.rollback()
        raise
