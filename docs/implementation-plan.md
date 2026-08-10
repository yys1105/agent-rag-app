# Agent RAG App Implementation Plan

## 1. Goal
Build an Agent application with large model chat, tool calling, and RAG knowledge-base retrieval.

MVP stack:
- Frontend: Vite + React + TypeScript
- Backend: FastAPI + LangChain + LangGraph
- LLM: DeepSeek first
- Future provider: TokenHub
- RAG: local document ingestion + vector search

## 2. MVP Scope
The first version should support:
- Single-user chat UI
- Streaming model responses
- DeepSeek chat model integration
- Agent workflow powered by LangGraph
- Built-in tools: current time, calculator, knowledge-base search
- Knowledge-base upload for txt, md, pdf
- Document chunking and vector retrieval
- Source snippets shown with answers
- Provider abstraction prepared for TokenHub

Out of scope for MVP:
- Login and permissions
- Multi-tenant knowledge bases
- External marketplace tools
- Production observability
- Billing or token accounting dashboard

## 3. Project Structure

```text
agent-rag-app/
  backend/
    app/
      main.py
      core/
        config.py
      llm/
        base.py
        deepseek.py
        tokenhub.py
        factory.py
      agent/
        graph.py
        state.py
        prompts.py
      rag/
        loaders.py
        splitter.py
        vectorstore.py
        retriever.py
      tools/
        registry.py
        time_tool.py
        calculator_tool.py
        knowledge_tool.py
      api/
        chat.py
        documents.py
        health.py
      schemas/
        chat.py
        documents.py
    tests/
    requirements.txt
    .env.example
  frontend/
    src/
      api/
        client.ts
        chat.ts
        documents.ts
      components/
        ChatPanel.tsx
        MessageList.tsx
        Composer.tsx
        Sidebar.tsx
        ToolTrace.tsx
        SourceList.tsx
      pages/
        ChatPage.tsx
      types/
        chat.ts
        documents.ts
      App.tsx
      main.tsx
    package.json
    vite.config.ts
  data/
    uploads/
    vectorstore/
  docs/
    implementation-plan.md
```

## 4. Backend Plan

### 4.1 FastAPI Foundation
Create a FastAPI app with:
- CORS enabled for the Vite dev server
- `/api/health` health endpoint
- `/api/chat` for chat requests
- `/api/chat/stream` for SSE streaming
- `/api/documents/upload` for document ingestion
- `/api/documents` for listing uploaded documents

### 4.2 Configuration
Use environment variables:

```env
APP_ENV=development
LLM_PROVIDER=deepseek
DEEPSEEK_API_KEY=
DEEPSEEK_BASE_URL=https://api.deepseek.com
DEEPSEEK_MODEL=deepseek-chat
TOKENHUB_API_KEY=
TOKENHUB_BASE_URL=
TOKENHUB_MODEL=
VECTORSTORE_DIR=../data/vectorstore
UPLOAD_DIR=../data/uploads
```

### 4.3 LLM Provider Abstraction
Create a stable provider interface:

```python
class ChatProvider(Protocol):
    def chat(self, messages: list[dict[str, str]]) -> str: ...
    async def stream_chat(self, messages: list[dict[str, str]]) -> AsyncIterator[str]: ...
```

Implement:
- `DeepSeekProvider` for MVP
- `TokenHubProvider` as a placeholder adapter with the same interface
- `get_chat_provider()` factory based on `LLM_PROVIDER`

Business code must not import DeepSeek directly.

### 4.4 LangGraph Agent Flow
Use a graph with these nodes:
- `prepare_context`: normalize user input and conversation state
- `retrieve_knowledge`: search vector store when knowledge context is useful
- `call_tools`: call registered tools when needed
- `generate_answer`: call selected LLM provider
- `finalize`: format response, citations, and tool trace

MVP routing can be simple and deterministic:
- Always run RAG retrieval if the knowledge base is non-empty
- Let the LLM decide tool usage through bound LangChain tools where possible
- Return tool traces to frontend

### 4.5 RAG
Implement:
- File loader for `.txt`, `.md`, `.pdf`
- Recursive text splitting
- Embedding provider abstraction
- Local vector store using Chroma or FAISS
- Retriever returning `content`, `source`, `score`

If DeepSeek embedding is unavailable or not selected, keep embedding configurable separately from chat model.

### 4.6 Tools
Start with:
- `get_current_time`
- `calculate_expression`
- `search_knowledge_base`

Each tool should expose:
- name
- description
- args schema
- function implementation

## 5. Frontend Plan

### 5.1 UI Layout
Build a practical app screen, not a marketing page:
- Left sidebar: knowledge files, model/provider status, tool list
- Main area: message history and streaming assistant response
- Bottom composer: user input and send button
- Message details: citations and tool trace expandable under assistant messages

### 5.2 API Client
Create typed API functions:
- `sendChatMessage`
- `streamChatMessage`
- `uploadDocument`
- `listDocuments`
- `getHealth`

### 5.3 Chat UX
Support:
- Pending state
- Streaming response display
- Tool trace display
- RAG source display
- Error state with retry

## 6. Development Order

1. Initialize backend Python package and FastAPI app.
2. Add config and `.env.example`.
3. Add DeepSeek provider and provider factory.
4. Add basic chat endpoint without LangGraph.
5. Add LangGraph state and simple generate-answer graph.
6. Add built-in tools and tool registry.
7. Add RAG ingestion and retrieval.
8. Connect RAG and tools into Agent graph.
9. Initialize Vite React frontend.
10. Build chat UI and API client.
11. Add SSE streaming support.
12. Add document upload and knowledge list UI.
13. Add tests for provider factory, tools, RAG retrieval, and API endpoints.
14. Add README startup instructions.

## 7. Verification

Backend:
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest
uvicorn app.main:app --reload
```

Frontend:
```bash
cd frontend
npm install
npm run dev
npm run build
```

Manual checks:
- Open frontend app.
- Send a normal chat message.
- Upload a document.
- Ask a question about the uploaded document.
- Confirm answer includes retrieved source snippets.
- Ask a calculation question and confirm tool trace is shown.

## 8. TokenHub Migration Path

TokenHub should be added by implementing `TokenHubProvider` behind the existing provider interface.
Expected changes later:
- Add TokenHub env vars.
- Implement TokenHub auth and base URL handling.
- Add provider selection in frontend model settings.
- Reuse existing Agent, RAG, tool, and streaming response contracts.
