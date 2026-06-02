import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from crewai import Agent, Task, LLM
from utils.config import GOOGLE_API_KEY

llm = LLM(
    model="gemini/gemini-2.5-flash",
    temperature=0.7,
    api_key=GOOGLE_API_KEY,
)

def get_jd_analyst_agent():
    return Agent(
        role='Job Description Analyst',
        goal='Summarize a job description',
        backstory='You used to work at an HR department. You were an expert at writing job descriptions',
        verbose=True,
        allow_delegation=False,
        max_iter=3,
        max_rpm=5,
        llm=llm,
    )

def create_jd_analysis_task(agent, job_description):
    return Task(
        description=f"""
        Analyze the following USAJobs job posting and extract:
        - A summary of the role
        - Key skills required
        - Any specific qualifications or eligibility
        \n\nJob Description:\n{job_description}
        """,
        expected_output="A structured markdown summary containing sections for Qualifications, Required Skills, and Responsibilities.",
        agent=agent,
        output_file='data/report.md',
    )