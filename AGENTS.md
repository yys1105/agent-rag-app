# Agent Application Development Rules

This project builds an Agent RAG application with Vite + React + TypeScript on the frontend and FastAPI + LangChain + LangGraph on the backend.

## Working Agreement

Before coding any non-trivial change:

1. Clarify the iteration goal.
2. Start from the templates in `docs/templates/`.
3. Write or update a lightweight design.
4. Write an implementation plan with verifiable tasks.
5. Implement in small vertical slices.
6. Run the agreed verification commands.
7. Update documentation when behavior, APIs, configuration, or workflows change.

Required iteration documents:

- PRD: copy `docs/templates/prd-template.md`.
- Design: copy `docs/templates/design-template.md`.
- Implementation plan: copy `docs/templates/implementation-plan-template.md`.
- Test plan: copy `docs/templates/test-plan-template.md`.
- Iteration review: copy `docs/templates/iteration-review-template.md` before closing the iteration.

Every feature must explicitly document:

- Goal
- Scope
- Out of scope
- Interface design
- Data structures
- Test plan
- Acceptance criteria
- Risks

## Architecture Rules

- Do not call model providers directly from Agent graph nodes, API routes, tools, or RAG code.
- All LLM calls must go through the provider abstraction in `backend/app/llm/`.
- DeepSeek is the first production provider.
- TokenHub support must remain an adapter behind the same provider interface.
- RAG, tools, model access, API routes, schemas, and UI state should remain separate modules.
- Agent graph state must make messages, tool calls, retrieval results, sources, and final answers observable.
- FastAPI routes should stay thin and delegate orchestration to app modules.
- React components should delegate HTTP calls to `frontend/src/api/` modules.

## Iteration Rules

- Every iteration must deliver something runnable and demonstrable.
- Follow `docs/workflow/iteration-workflow.md`: requirements clarification -> design document -> implementation plan -> development -> testing -> integration -> review.
- Prefer vertical slices over broad technical-layer batches.
- Each task must follow `docs/templates/task-template.md`.
- Each task must include background, goal, implementation scope, acceptance criteria, test commands, and related files.
- Keep changes scoped to the current iteration.
- Do not commit API keys, secrets, local credentials, virtual environments, generated caches, or dependency directories.

## Branch And Commit Rules

- `main` is the stable branch.
- `develop` is the integration branch.
- `feature/<name>` is for feature work.
- `fix/<name>` is for bug fixes.
- Commit messages should use conventional prefixes: `feat:`, `fix:`, `test:`, `docs:`, `refactor:`, or `chore:`.

Examples:

- `feat: add deepseek provider`
- `feat: add rag document ingestion`
- `fix: handle llm timeout`
- `test: add graph routing tests`
- `docs: add rag design notes`

## Verification Commands

Use these project-level commands when available:

- `powershell -ExecutionPolicy Bypass -File scripts/dev.ps1`
- `powershell -ExecutionPolicy Bypass -File scripts/test.ps1`
- `powershell -ExecutionPolicy Bypass -File scripts/verify.ps1`

Before merging, run the fixed verification set:

- Backend tests
- Frontend tests when available
- Type checks
- Lint when available
- Build
- End-to-end smoke test

## Definition Of Done

A task is done only when:

- The feature works locally.
- Relevant tests or manual verification have been run.
- Errors are handled with clear user-facing or API-facing messages.
- Documentation and config examples are updated when needed.
- DeepSeek and future TokenHub access remain behind the provider abstraction.
- Frontend and backend integration has been checked when the change crosses the API boundary.
- Key workflows can be demonstrated.
- No API key or secret is committed.

Agent RAG application additions:

- Normal chat works.
- Tool calls are observable.
- RAG answers return source references.
- Model provider can be replaced without changing Agent graph, RAG, tools, or API routes.
- Failure paths return clear errors.
