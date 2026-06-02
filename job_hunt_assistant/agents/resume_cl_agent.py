import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from crewai import Agent, Task, LLM
from utils.config import GOOGLE_API_KEY

llm = LLM(
    model="gemini/gemini-2.5-flash",
    temperature=0.3,
    api_key=GOOGLE_API_KEY,
)

def get_resume_cl_agent():
    return Agent(
        role='Resume cover letter writer',
        goal='Create application material to target a specific job',
        backstory='You are a professional job application writer for tech and government roles.',
        verbose=True,
        allow_delegation=False,
        max_iter=3,
        max_rpm=5,
        llm=llm,
    )

def create_resume_cl_task(agent, job_summary, resume_text):
    return Task(
        description=f"""
        Analyze {job_summary} and {resume_text} to highlight where the applicant's qualifications meet the requirement.
        Make a compelling case that the applicant is an excellent fit.
        Your output should include:
        1. Updated professional summary for resume
        2. A personalized cover letter suitable for a government job
        """,
        expected_output="""The final output must be formatted with exact markers for parsing:

<<RESUME_SUMMARY>>
[Insert a 3-sentence professional summary here]

<<COVER_LETTER>>
[Insert the full tailored cover letter here]
""",
        agent=agent,
        output_file='data/resume_agent_output.txt',
    )