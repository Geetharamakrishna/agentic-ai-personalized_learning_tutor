# Agentic AI Personalized Learning & Tutoring System

A working MVP for the Brightcone.ai assignment. The project implements a six-agent tutoring workflow, diagnostic assessment, learning-gap identification, personalized planning, interactive tutoring, quiz generation/evaluation, progress tracking, session memory, RAG-style educational retrieval, content verification, and report generation.

## Architecture

```mermaid
flowchart TD
    UI[React + TypeScript + Tailwind] --> API[FastAPI]
    API --> ORCH[Multi-Agent Orchestrator]
    ORCH --> A1[Profile & Goal Agent]
    ORCH --> A2[Diagnostic Agent]
    ORCH --> A3[Learning Planner Agent]
    ORCH --> A4[Interactive Tutor Agent]
    ORCH --> A5[Quiz & Evaluation Agent]
    ORCH --> A6[Progress & Adaptation Agent]
    ORCH --> A7[Content Verification Agent]
    A4 --> RAG[RAG Knowledge Base]
    RAG --> KB[Approved Learning Materials]
    API --> DB[(SQLite / PostgreSQL-ready)]
```

## Main workflow

Student profile -> diagnostic assessment -> learning gaps -> personalized plan -> tutoring/practice -> quiz/evaluation -> progress adaptation -> updated plan.

The assignment asks for minimum six specialized agents; this implementation has six required agents plus an optional content-verification agent.

## Tech stack

- Backend: Python, FastAPI, Pydantic, SQLAlchemy
- Agent orchestration: custom deterministic orchestrator with clear agent boundaries; easy to replace with LangGraph/CrewAI
- LLM: optional OpenAI-compatible API; deterministic fallback keeps the demo runnable without an API key
- RAG: local document retrieval with TF-IDF fallback; optional FAISS support
- Frontend: React + TypeScript + Tailwind CSS
- Database: SQLite by default for easy demonstration; PostgreSQL-ready through `DATABASE_URL`
- Reports: PDF generation with ReportLab
- Deployment-ready: Render/Vercel configuration included

## Quick start

### 1. Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

Backend: http://127.0.0.1:8000  
API docs: http://127.0.0.1:8000/docs

### 2. Frontend

Install Node.js 20+ first.

```bash
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:5173

The frontend automatically calls the FastAPI backend at `http://127.0.0.1:8000`.

## Optional LLM configuration

Copy `.env.example` to `.env` and set:

```env
OPENAI_API_KEY=your_key
OPENAI_MODEL=gpt-4o-mini
```

If no API key is supplied, the app uses deterministic demo responses. This is useful for testing the complete workflow without paid API access.

## Demo flow

1. Open the dashboard.
2. Enter a student profile.
3. Run the diagnostic assessment.
4. Review topic scores and learning gaps.
5. Generate the personalized plan.
6. Ask the tutor a question.
7. Generate a quiz.
8. Submit answers.
9. View progress and download a PDF report.

## Testing

```bash
cd backend
pytest -q
```

The test suite checks:
- profile creation
- diagnostic scoring
- learning-gap identification
- personalized plan creation
- quiz generation/evaluation
- progress adaptation

## Deployment

### Backend on Render

Use the included `render.yaml`. Build command:

```bash
pip install -r backend/requirements.txt
```

Start command:

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

### Frontend on Vercel

Set the environment variable:

```env
VITE_API_URL=https://YOUR-BACKEND-URL
```

Then run:

```bash
npm run build
```

## Important assignment alignment

The supplied problem statement requires a GitHub repository, deployed frontend/backend URLs, architecture diagram, sample learning materials, sample assessments, and a working demonstration. This repository contains the application source, sample material, architecture documentation, tests, and deployment configuration. Actual hosting URLs and GitHub URLs must be created from the user's accounts; they are not fabricated here.

Source assignment deadline: 25 September 2026.
