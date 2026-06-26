import re
import logging

from agent.gemini_service import generate_email
from tools.email_tool import send_email

logger = logging.getLogger(__name__)


class EmailAgent:

    def run(self, recipient, user_request):
        try:
            generated = generate_email(user_request)
        except RuntimeError as e:
            logger.error(f"Email generation failed: {e}")
            return {
                "subject": "N/A",
                "body": "N/A",
                "status": f"Error: Could not generate email. The AI service is currently unavailable. Please try again in a moment."
            }

        subject_match = re.search(r"SUBJECT:\s*(.*)", generated)
        subject = subject_match.group(1).strip() if subject_match else "AI Email"

        body_match = re.search(r"BODY:\s*(.*)", generated, re.DOTALL)
        body = body_match.group(1).strip() if body_match else generated

        try:
            result = send_email.invoke({
                "recipient": recipient,
                "subject": subject,
                "body": body
            })
        except Exception as e:
            logger.error(f"Email sending failed: {e}")
            result = f"Error: Could not send email — {str(e)}"

        return {
            "subject": subject,
            "body": body,
            "status": result
        }