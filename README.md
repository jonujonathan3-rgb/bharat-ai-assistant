# Bharat AI Assistant — Project 01

A responsive public-service discovery prototype built with HTML, CSS, JavaScript, and FastAPI.

## What works in this version

- Chat-style question interface.
- Quick prompts and service cards.
- A small curated knowledge base for common public-service topics.
- Official portal links included with answers.
- Input length validation and basic error handling.
- Health-check endpoint at `/api/health`.

## Important honesty note

This version is **not connected to an AI model**. It uses transparent keyword matching against a small curated knowledge base. It does not submit applications, collect payments, determine eligibility, or replace official department guidance. This is intentional: the first milestone gives us a working, testable foundation before adding an AI provider.

## Run locally

Requires Python 3.10 or newer.

### macOS / Linux

```bash
cd bharat-ai-assistant
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Windows PowerShell

```powershell
cd bharat-ai-assistant
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000`.

## Test the API

Open `http://127.0.0.1:8000/docs` for interactive API documentation.

Example request body for `POST /api/chat`:

```json
{"message": "How do I apply for a passport?"}
```

Health check: `http://127.0.0.1:8000/api/health`

## Project structure

```text
bharat-ai-assistant/
├── main.py
├── requirements.txt
├── README.md
└── static/
    ├── index.html
    ├── style.css
    └── app.js
```

## Next milestones

1. Expand and review the service knowledge base against official sources.
2. Add multilingual interface and answer support.
3. Add a real AI model through a backend-only API integration. Never put secret API keys in browser JavaScript.
4. Add tests, rate limiting, logging, deployment configuration, and privacy notices before public launch.
