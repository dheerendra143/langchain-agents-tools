from langchain.agents import create_agent
import os
os.environ['OPENAI_API_KEY'] = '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'

def send_email(to: str, subject: str, body: str):
    """Send an email"""
    email = {
        "to": to,
        "subject": subject,
        "body": body
    }
    # ... email sending logic

    return f"Email sent to {to}"

agent = create_agent(
    "gpt-4o",
    tools=[send_email],
    system_prompt="You are an email assistant. Always use the send_email tool.",
)