"""
Celery tasks for image processing and email notifications.
"""

from celery import Celery
import redis
from celery.schedules import crontab
from image import blur_image
from typing import Optional
from mail import send_email, send_text_email
from config import CELERY_BROKER, CELERY_BACKEND, REDIS_URL


app = Celery(
    "image_processing_tasks",
    broker=CELERY_BROKER,
    backend=CELERY_BACKEND,
)

cache = redis.Redis.from_url(REDIS_URL, decode_responses=True)


@app.task
def blur_image_task(
    order_id: str,
    receiver: str,
    src_filename: str,
    dst_filename: Optional[str] = None,
) -> str:
    final_name = dst_filename or f"blur_{src_filename}"
    blur_image(src_filename, final_name)
    send_email(order_id, receiver, final_name)
    return final_name


@app.task
def weekly_task() -> int:

    emails = cache.smembers("subscribers") or []
    for email in emails:

        send_text_email(
            receiver=email,
            subject="Еженедельное письмо о сервисе",
            body="Спасибо, что пользуетесь сервисом обработки изображений!",
        )


app.conf.beat_schedule = {
    "weekly_task": {
        "task": "tasks.weekly_task",
        "schedule": crontab(minute=0, hour=9, day_of_week="monday"),
    },
}
