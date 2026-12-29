# Architecture & Agent Responsibilities

## Agents

1. **Student Profile & Goal Analysis Agent** — converts profile inputs into structured learning state.
2. **Diagnostic Assessment Agent** — creates/evaluates topic-level diagnostic questions.
3. **Personalized Learning Planner Agent** — prioritizes gaps and creates a schedule.
4. **Interactive Tutor Agent** — provides explanations, examples and hints using retrieved learning material.
5. **Quiz & Evaluation Agent** — creates objective quizzes and deterministically grades them.
6. **Progress Monitoring & Adaptation Agent** — compares results and recommends the next learning activity.
7. **Content Verification Agent** — checks generated structures and answer-key presence.

## Explainable adaptation

A topic below 70% is treated as a learning gap in this MVP. Quiz scores below 70% trigger additional revision. These are demonstration thresholds and can be changed in `backend/app/agents.py`.

## RAG

The tutor searches approved learning material before responding. Retrieved topics are returned as source labels so the UI can show where the explanation came from.

## Security

For a production deployment, use PostgreSQL, authentication, authorization, encrypted secrets, HTTPS, rate limiting, audit logging, and a sandboxed code execution service. Do not execute arbitrary student code inside the FastAPI process.
