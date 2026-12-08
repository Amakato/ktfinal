import time
from celery import Celery
from app.core.config import settings

celery_app = Celery(
    "worker",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)

@celery_app.task
def send_welcome_email(email: str) -> dict:
    time.sleep(2)
    print(f"[CELERY] Приветственное письмо отправлено на {email}")
    return {"status": "sent", "email": email}
