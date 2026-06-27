# India Runs Hackathon – Candidate Ranking System

## Problem Statement
Build an AI-powered system to rank the top 100 candidates for a given job description.

## Approach
We built a hybrid scoring system that evaluates candidates using multiple signals:

- Job title relevance (AI/ML roles)
- Skills matching (LLM, RAG, NLP, PyTorch, etc.)
- Years of experience
- Company quality
- Recruiter behavioral signals
- Duplicate profile detection

Each candidate is assigned a score based on these factors, and the top 100 candidates are selected.

## Tech Stack
- Python
- JSON
- CSV
- Rule-based ranking engine

## Output
The final ranked candidate list is stored in `submission.csv`.
