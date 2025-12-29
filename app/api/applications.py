from fastapi import APIRouter, Depends, HTTPException
from app.services.application_service import update_application_stage

router = APIRouter()

@router.put("/{application_id}/stage")
def change_stage(application_id: int, new_stage: str):
    # RBAC + DB logic simplified for demo
    pass
