import smtplib
from email import encoders
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from config import SMTP_HOST, SMTP_PORT, SMTP_PASSWORD, SMTP_USER


def send_email(order_id: str, receiver: str, filename: str):
    """
    Отправляет пользователю `receiver` письмо по заказу `order_id` с приложенным файлом `filename`
    """
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)

        email = MIMEMultipart()
        email["Subject"] = f"Изображения. Заказ №{order_id}"
        email["From"] = SMTP_USER
        email["To"] = receiver

        with open(filename, "rb") as attachment:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(attachment.read())

        encoders.encode_base64(part)
        part.add_header("Content-Disposition", f"attachment; filename={filename}")
        email.attach(part)
        text = email.as_string()

        server.sendmail(SMTP_USER, receiver, text)


def send_text_email(receiver: str, subject: str, body: str):

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)

        email = MIMEMultipart()
        email["Subject"] = subject
        email["From"] = SMTP_USER
        email["To"] = receiver

        text_part = MIMEText(body, "plain", "utf-8")
        email.attach(text_part)

        server.sendmail(SMTP_USER, receiver, email.as_string())
