from app.core.celery_app import celery_app

@celery_app.task
def send_email(to_email: str, subject: str, message: str):
    """
    Simulated email sender (async).
    Replace with SendGrid / SMTP in real system.
    """
    print("📧 EMAIL SENT")
    print(f"To: {to_email}")
    print(f"Subject: {subject}")
    print(f"Message: {message}")
