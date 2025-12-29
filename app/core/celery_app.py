from celery import Celery
from app.core.config import settings

celery_app = Celery(
    "ats_worker",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL
)

# Explicit task import (FIXES KeyError)
celery_app.conf.imports = (
    "app.workers.email_tasks",
)
