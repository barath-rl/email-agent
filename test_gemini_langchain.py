# test_gemini_langchain.py

from agent.email_agent import llm

response = llm.invoke(
    "Write a professional leave request email."
)

print(response.content)