# AI Resume Analyzer

An intelligent resume screening system powered by LLMs, RAG, and multi-agent architecture.

## Features
- Resume parsing and skill extraction
- ATS scoring against job descriptions
- Candidate ranking and recommendations
- AI-generated interview questions
- Hiring summary dashboard

## Setup
1. Clone the repository
2. Create a virtual environment and install dependencies: `pip install -r requirements.txt`
3. Copy `.env` and fill in your API keys
4. Run the app: `python run.py`

## Project Structure
- `app/api` - FastAPI route handlers
- `app/services` - Business logic layer
- `app/agents` - LLM-powered agents
- `app/rag` - RAG pipeline components
- `app/prompts` - Prompt templates
- `app/llm` - LLM client wrappers
- `app/utils` - Utility helpers
- `app/core` - Security, constants, exceptions
- `app/database` - DB models and session
- `app/schemas` - Pydantic validation schemas
- `tests/` - Unit tests
