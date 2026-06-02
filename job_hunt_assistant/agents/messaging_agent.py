import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from crewai import Agent, Task, LLM
from utils.config import GOOGLE_API_KEY

llm = LLM(
    model="gemini/gemini-2.5-flash",
    temperature=0.5,
    api_key=GOOGLE_API_KEY,
)

def get_messaging_agent():
    return Agent(
        role='Outreach message writer',
        goal='Write outreach or cold messages',
        backstory='You are a professional specialized in career coaching or recruiting.',
        verbose=True,
        allow_delegation=False,
        max_iter=3,
        max_rpm=5,
        llm=llm,
    )

def create_messaging_task(agent, job_summary, agency_name, user_bio):
    return Task(
        description=f"""
        Analyze {job_summary} and {user_bio} to write a brief, professional message expressing interest in the job
        that the candidate can send to {agency_name}.
        """,
        expected_output="The final output should be kept under 150 words tailored for LinkedIn or email.",
        agent=agent,
    )