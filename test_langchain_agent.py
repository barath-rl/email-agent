from agent.email_agent import (
    agent_executor
)

response = agent_executor.invoke(
    {
        "input":
        """
        Send an email to
        barathrl007@gmail.com

        Tell them the project
        is completed.
        """
    }
)

print(response)