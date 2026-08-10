# Definition Of Done

Use this checklist before marking any iteration or task complete.

## Iteration Documents

- PRD exists and states goal, scope, out of scope, acceptance criteria, and risks.
- Design exists for non-trivial behavior, API, data, provider, Agent graph, RAG, or tool changes.
- Implementation plan exists and tasks use the fixed task structure.
- Test plan exists and records actual verification commands.
- Iteration review is completed before closing the iteration.
- ADR exists for significant technical decisions.

## Product

- The requested workflow is runnable locally.
- The happy path is demonstrable from the UI or API.
- Loading and error states are visible where users can be blocked.
- User-facing text is clear and specific.

## Backend

- FastAPI routes validate inputs and return consistent errors.
- LLM calls go through the provider abstraction.
- DeepSeek-specific code is isolated in the DeepSeek provider.
- TokenHub can be added or changed as another provider without changing Agent graph logic.
- LangGraph state captures messages, tool calls, retrieval context, sources, and final output.
- Tools have clear names, schemas, and return values.
- RAG retrieval returns source metadata when available.

## Frontend

- React components match the current workflow.
- API calls are centralized in client modules.
- Chat messages, streaming output, tool calls, retrieval citations, and errors render predictably.
- Layout works on normal desktop and mobile widths.

## RAG

- Documents can be ingested or rejected with clear reasons.
- Chunks are stored with source metadata.
- Retrieval results can be traced back to source documents.
- The answer generation step receives only relevant retrieved context.

## Security And Config

- No API keys or secrets are committed.
- `.env.example` documents required variables.
- Local data directories are clearly named.
- Logs avoid printing secrets.

## Verification

- Backend tests pass.
- Frontend tests pass when present.
- Type checks pass when present.
- Lint passes when present.
- Build passes when present.
- Manual smoke test passes for the main workflow.
- Frontend and backend integration passes when the change crosses the API boundary.
- Known limitations are documented.

## Agent RAG Specific

- Normal chat works.
- Tool calls are observable in API responses or UI state.
- RAG answers return source references when retrieval is used.
- Model provider remains replaceable behind `backend/app/llm/`.
- Failure paths have clear user-facing or API-facing error messages.
- Agent graph state keeps messages, tool calls, retrieval results, sources, and final answers observable.
