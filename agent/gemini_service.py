import os
import time
import logging
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GEMINI_API_KEY")
)

# Retry config
MAX_RETRIES = 4
BASE_DELAY = 2  # seconds


def generate_email(user_request):
    prompt = f"""
    Generate an email.

    Return ONLY in this format:

    SUBJECT: <subject>

    BODY:
    <body>

    User Request:
    {user_request}
    """

    last_error = None

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = llm.invoke(prompt)
            return response.content

        except Exception as e:
            last_error = e
            error_str = str(e)

            # Only retry on transient server-side errors (503, 429, 500)
            is_retryable = any(code in error_str for code in ["503", "429", "500", "UNAVAILABLE", "RESOURCE_EXHAUSTED"])

            if is_retryable and attempt < MAX_RETRIES:
                delay = BASE_DELAY * (2 ** (attempt - 1))  # 2s, 4s, 8s
                logger.warning(
                    f"Attempt {attempt}/{MAX_RETRIES} failed (retryable). "
                    f"Retrying in {delay}s... Error: {error_str[:120]}"
                )
                time.sleep(delay)
            else:
                logger.error(f"Attempt {attempt}/{MAX_RETRIES} failed (non-retryable or max retries reached).")
                break

    raise RuntimeError(
        f"Gemini API unavailable after {MAX_RETRIES} attempts. "
        f"Last error: {str(last_error)}"
    )