# Agent RAG App

Agent RAG App is a local MVP for LLM chat, tool calling, and knowledge-base retrieval.

## Stack

- Frontend: Vite, React, TypeScript
- Backend: FastAPI, LangChain, LangGraph
- LLM provider: DeepSeek first, TokenHub-ready provider interface
- RAG: local uploads and retriever foundation

## Backend

```powershell
cd D:\Projects\agent-rag-app\backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

Set `DEEPSEEK_API_KEY` in `.env` before real model calls.

Health check:

```powershell
Invoke-RestMethod http://localhost:8000/api/health
```

Run tests:

```powershell
cd D:\Projects\agent-rag-app\backend
python -m pytest tests -q
```

## Frontend

```powershell
cd D:\Projects\agent-rag-app\frontend
npm install
npm run dev
```

Open http://localhost:5173.

## Current MVP Behavior

- Chat endpoint is wired through the provider factory.
- DeepSeek and TokenHub provider classes share the same interface.
- The app returns a helpful configuration message until API keys are set.
- Time and calculator tools are implemented.
- Document upload stores files and indexes text chunks in an in-memory retriever.
- The React app can send messages, upload knowledge files, and show tool traces and sources.
