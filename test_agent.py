import re

from agent.gemini_service import generate_email
from tools.email_tool import send_email

recipient = input("Recipient: ")

request = input(
    "What email should I write?\n"
)

generated = generate_email(
    request
)

print("\nGenerated Email:\n")
print(generated)

subject_match = re.search(
    r"SUBJECT:\s*(.*)",
    generated
)

subject = (
    subject_match.group(1).strip()
    if subject_match
    else "AI Email"
)

body_match = re.search(
    r"BODY:\s*(.*)",
    generated,
    re.DOTALL
)

body = (
    body_match.group(1).strip()
    if body_match
    else generated
)

result = send_email.invoke(
    {
        "recipient": recipient,
        "subject": subject,
        "body": body
    }
)

print(result)