from app.core.celery_app import celery_app

@celery_app.task
def send_email(to, subject, body):
    print(f"Email sent to {to}: {subject}")
