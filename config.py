"""
Configuration for the application.
Loads settings from environment variables.

For email service setup, see:
- Yandex: https://yandex.ru/support/mail/mail-clients/others.html
- Google: https://support.google.com/mail/answer/7126229
"""

import os
from dotenv import load_dotenv

load_dotenv()

# SMTP Configuration
SMTP_USER = os.getenv("SMTP_USER", "your-email@gmail.com")
SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "your-app-password")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))

# Redis Configuration
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

# Celery Configuration
CELERY_BROKER = os.getenv("CELERY_BROKER", REDIS_URL)
CELERY_BACKEND = os.getenv("CELERY_BACKEND", REDIS_URL)
