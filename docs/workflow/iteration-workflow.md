# Iteration Workflow

Use this workflow for every Agent RAG App iteration. Each iteration starts from the templates in `docs/templates/` and ends with a runnable, demonstrable result.

## Workflow Overview

```text
Requirements clarification -> Design document -> Implementation plan -> Development -> Testing -> Integration -> Review
```

## 1. Requirements Clarification

Input:

- User request, bug report, roadmap item, or task idea.
- Existing product behavior and code constraints.

Output:

- PRD copied from `docs/templates/prd-template.md`.
- Clear goal, scope, out of scope, acceptance criteria, risks, and open questions.

Owner:

- Product owner or requesting developer.
- AI agent may draft, but the human owner resolves ambiguous product decisions.

Acceptance Criteria:

- One iteration goal is stated in a single sentence.
- Scope and out of scope are explicit.
- Every acceptance criterion is observable.
- Open questions are either answered or marked as implementation risks.

## 2. Design Document

Input:

- Approved or sufficiently clear PRD.
- Current architecture rules from `AGENTS.md`.

Output:

- Design doc copied from `docs/templates/design-template.md`.
- Interface design, data structures, frontend/backend responsibilities, Agent graph behavior, provider boundaries, RAG/tool behavior, and risks.
- ADR copied from `docs/templates/adr-template.md` when a decision changes architecture, storage, provider contracts, routing, or deployment behavior.

Owner:

- Tech lead or implementing developer.
- AI agent may propose design but must keep LLM access behind `backend/app/llm/`.

Acceptance Criteria:

- API contracts and data structures are documented before implementation.
- Provider, RAG, tools, Agent graph, API routes, schemas, and UI state remain separated.
- Risks and alternatives are recorded for non-obvious decisions.

## 3. Implementation Plan

Input:

- PRD.
- Design document.
- Relevant ADRs.

Output:

- Implementation plan copied from `docs/templates/implementation-plan-template.md`.
- Fixed task list using prefixes such as `[Feature]`, `[Test]`, `[Docs]`, `[Refactor]`, and `[Fix]`.
- Each task includes background, goal, implementation scope, acceptance criteria, test commands, and related files.

Owner:

- Implementing developer or AI agent.

Acceptance Criteria:

- Tasks are vertical slices with independently verifiable outcomes.
- Each task has exact verification commands or manual checks.
- Work can be stopped after any completed task with the project still runnable.

## 4. Development

Input:

- Implementation plan.
- Task template from `docs/templates/task-template.md`.

Output:

- Code, docs, config examples, and tests for the current vertical slice.
- Updated implementation plan as tasks are completed or descoped.

Owner:

- Implementing developer or AI agent.

Acceptance Criteria:

- Changes stay scoped to the active task.
- FastAPI routes stay thin and delegate orchestration to app modules.
- React components delegate HTTP calls to `frontend/src/api/`.
- LLM calls go only through the provider abstraction in `backend/app/llm/`.
- No secrets, local credentials, virtual environments, generated caches, or dependency directories are committed.

## 5. Testing

Input:

- Completed development slice.
- Test plan copied from `docs/templates/test-plan-template.md`.

Output:

- Passing relevant tests or documented skipped tests with reasons.
- Updated test plan with actual commands and results.

Owner:

- Implementing developer or AI agent.

Acceptance Criteria:

- Backend tests cover changed provider, API, graph, tool, RAG, or schema behavior where practical.
- Frontend build/type checks pass when frontend code changes.
- Error paths are tested or manually verified for user-facing clarity.

Recommended command:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/test.ps1
```

## 6. Integration

Input:

- Tested backend and frontend slices.
- Local configuration from `.env.example`.

Output:

- End-to-end smoke verification notes.
- Updated docs or config examples when integration behavior changes.

Owner:

- Implementing developer or AI agent.

Acceptance Criteria:

- Backend starts.
- Frontend starts.
- Main workflow works locally.
- Frontend and backend contracts match.
- Agent-specific outputs are observable: messages, tool calls, retrieval results, sources, and final answer.

Recommended command:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/verify.ps1
```

## 7. Review

Input:

- Completed implementation plan.
- Test and integration results.
- Definition of Done checklist.

Output:

- Iteration review copied from `docs/templates/iteration-review-template.md`.
- Release checklist when preparing a merge or release.
- Follow-up tasks for anything deferred.

Owner:

- Implementing developer, reviewer, or AI agent.

Acceptance Criteria:

- What shipped and what did not ship are recorded.
- Verification results are recorded.
- Remaining risks and next iteration candidates are explicit.
- `docs/workflow/definition-of-done.md` is satisfied or exceptions are documented.

## Recommended Iteration Sequence

Choose the next vertical slice only after the current one is runnable.

1. Project skeleton
2. DeepSeek chat
3. Streaming responses
4. Tool calling
5. RAG ingestion and retrieval
6. RAG citation display
7. TokenHub provider hardening
8. Model configuration UI
