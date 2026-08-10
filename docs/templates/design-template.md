# <Feature Name> Design

## Context

<Link to PRD or describe the requirement this design satisfies.>

## Goals

- <Technical or product goal>
- <Technical or product goal>

## Non-Goals

- <What this design intentionally avoids>
- <What this design intentionally avoids>

## Proposed Design

<High-level shape of the solution.>

## Frontend Design

- Pages/components: `<path>`
- State model: <local state, server state, streaming state, error state>
- API client modules: `<path>`
- User-visible states: loading, success, empty, error, retry

## Backend Design

- API routes: `<method> <path>`
- Schemas: `<path>`
- Orchestration modules: `<path>`
- Persistence or local data: `<path>`
- Error handling: <expected errors and response behavior>

## Agent Graph Design

- State fields: messages, tool calls, retrieval results, sources, final answer
- Nodes: <graph nodes and responsibilities>
- Routing: <deterministic or model-assisted decisions>
- Observability: <what is returned or logged>

## Provider Design

- Provider interface changes: `<path>`
- DeepSeek adapter changes: `<path>`
- TokenHub compatibility: <how the provider remains replaceable>
- Rule: no direct provider calls from API routes, graph nodes, tools, or RAG modules.

## RAG Design

- Input documents: <formats and limits>
- Chunking: <strategy>
- Retrieval: <query, filters, scoring>
- Sources: <metadata returned to UI>

## Tool Design

- Tool name: `<name>`
- Args schema: `<schema>`
- Return shape: `<schema>`
- Error behavior: <how failures are exposed>

## Data Structures

```text
<Type or entity>
- field: type - meaning
```

## Interface Contract

```http
<METHOD> <PATH>
```

```json
{
  "request": "shape"
}
```

```json
{
  "response": "shape"
}
```

## Alternatives Considered

- Option: <Alternative>
  Reason not chosen: <Tradeoff>

## Risks And Mitigations

- Risk: <Risk>
  Mitigation: <Mitigation>

## Acceptance Criteria Mapping

- PRD criterion: <criterion>
  Design support: <how this design satisfies it>
