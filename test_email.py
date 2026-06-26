from tools.email_tool import send_email

result = send_email(
    recipient="YOUR_OTHER_EMAIL@gmail.com",
    subject="Test Email",
    body="Hello from AI Email Agent"
)

print(result)