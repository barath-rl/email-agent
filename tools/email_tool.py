from langchain.tools import tool
import os
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

@tool
def send_email(
    recipient: str,
    subject: str,
    body: str
) -> str:
    """
    Send an email using Gmail SMTP.
    """

    sender = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_PASSWORD")

    msg = MIMEText(body)

    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = recipient

    try:
        with smtplib.SMTP(
            "smtp.gmail.com",
            587
        ) as server:

            server.starttls()

            server.login(
                sender,
                password
            )

            server.send_message(msg)

        return "Email Sent Successfully"

    except Exception as e:
        return f"Error: {str(e)}"