---
title: AI Job Hunt Assistant
emoji: 💼
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: 1.58.0
app_file: job_hunt_assistant/streamlit_app.py
pinned: false
---

# AI Job Hunt Assistant

A Streamlit web app that uses a multi-agent AI pipeline to help you apply for federal government jobs. It searches [USAJobs](https://www.usajobs.gov/), analyzes job postings, tailors your resume, and drafts outreach messages — all from one interface.

## How it works

The app orchestrates three sequential AI agents (powered by Google Gemini via [CrewAI](https://www.crewai.com/)):

1. **JD Analyst** — Reads the job description and extracts a structured summary of qualifications, required skills, and responsibilities.
2. **Resume & Cover Letter Writer** — Compares the job requirements against your resume and produces a tailored professional summary and cover letter.
3. **Messaging Agent** — Drafts a concise (≤150 words) LinkedIn or email outreach message addressed to the hiring agency.

## Setup

### Prerequisites

- Python 3.10+
- A [USAJobs API key](https://developer.usajobs.gov/apirequest/) (free)
- A [Google AI Studio API key](https://aistudio.google.com/app/apikey) for Gemini

### Install dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Configure environment

Copy the example env file and fill in your credentials:

```bash
cp job_hunt_assistant/.env.example job_hunt_assistant/.env
```

Edit `job_hunt_assistant/.env`:

```
USAJOBS_API_KEY=your_usajobs_api_key_here
USAJOBS_USER_EMAIL=your_email@example.com
GOOGLE_API_KEY=your_google_api_key_here
```

> `USAJOBS_USER_EMAIL` is required by the USAJobs API as the `User-Agent` header to identify your requests.

### Run

```bash
cd job_hunt_assistant
streamlit run streamlit_app.py
```

The app opens at `http://localhost:8501`.

## Usage

1. Enter a **job keyword** and **location** and click **Search Jobs**.
2. Check the jobs you want to apply for.
3. Paste your resume (or edit the pre-loaded sample) and add a short bio for outreach tone.
4. Click **Apply to Selected Jobs** — the agent pipeline runs for each selected job and displays the outreach message when complete.

## Project structure

```
job_hunt_assistant/
├── streamlit_app.py        # UI entry point
├── orchestrator.py         # Assembles and runs the CrewAI pipeline
├── usajobs_api.py          # USAJobs REST API wrapper
├── agents/
│   ├── jd_analyst.py       # Job description analysis agent
│   ├── resume_cl_agent.py  # Resume & cover letter agent
│   └── messaging_agent.py  # Outreach message agent
├── utils/
│   ├── config.py           # Loads env vars
│   └── tracking.py         # Helpers to log applications and save cover letters
├── data/
│   └── sample_resume.txt   # Pre-loaded sample resume
└── .env.example            # Environment variable template
```
