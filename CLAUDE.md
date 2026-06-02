# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the App

The Streamlit app must be launched from inside the `job_hunt_assistant/` directory because it uses flat (non-package) imports:

```bash
cd job_hunt_assistant
streamlit run streamlit_app.py
```

## Environment Setup

Create a `.env` file inside `job_hunt_assistant/` with:

```
USAJOBS_API_KEY=<your_key>
GOOGLE_API_KEY=<your_key>
```

Loaded via `python-dotenv` in `utils/config.py`. Keys are accessed project-wide through `USAJOBS_API_KEY` and `GOOGLE_API_KEY` constants from that module.

## Architecture

The app is a single-page Streamlit UI that drives a **CrewAI sequential pipeline** of three LLM agents, all backed by `gemini-2.5-flash` via `langchain_google_genai`.

**Data flow:**
1. `streamlit_app.py` — collects keyword/location/resume input, calls `fetch_usajobs()` to display job listings, then calls `run_pipeline()` per selected job.
2. `usajobs_api.py` — thin wrapper around the USAJobs REST API; returns raw `SearchResultItems`.
3. `orchestrator.py` → `run_pipeline(job_data, resume_text, user_bio)` — builds three agents and tasks, assembles a `Crew`, and kicks off sequential execution.

**Agents** (each in `agents/`):
- `jd_analyst.py` — summarizes the job description into qualifications/skills/responsibilities; writes to `/data/report.md`.
- `resume_cl_agent.py` — tailors a resume summary and cover letter; output is delimited by `<<RESUME_SUMMARY>>` and `<<COVER_LETTER>>` markers; writes to `/data/resume_agent_output.txt`.
- `messaging_agent.py` — drafts a ≤150-word LinkedIn/email outreach message; no file output.

**Utilities** (`utils/`):
- `config.py` — loads env vars.
- `tracking.py` — `save_cover_letter_file()` and `log_application()` write to `data/cover_letters/` and `data/applications_log.csv`; these are not yet wired into `run_pipeline()`.

## Key Constraints

- `max_rpm=5` is set both on the LLM objects and on individual agents/tasks to respect Gemini rate limits.
- The `Crew` runs with `memory=False` and `cache=False` to avoid stale context across pipeline runs.
- Agent output parsing relies on exact marker strings (`<<RESUME_SUMMARY>>`, `<<COVER_LETTER>>`); changing these breaks `load_summary()` in `orchestrator.py`.
