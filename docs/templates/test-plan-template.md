# <Feature Name> Test Plan

## Scope

<What feature or iteration this plan verifies.>

## Test Objectives

- <Behavior or contract to prove>
- <Behavior or contract to prove>

## Test Matrix

| Area | Case | Type | Command Or Check | Expected Result |
| --- | --- | --- | --- | --- |
| Backend | <case> | Unit | `<command>` | <expected> |
| Frontend | <case> | Build/type | `<command>` | <expected> |
| Integration | <case> | Smoke | <manual check> | <expected> |

## Backend Tests

- File: `<path>`
- Covers: <provider, API, graph, tools, RAG, schemas>
- Failure cases: <timeouts, invalid input, missing config, retrieval misses>

## Frontend Tests

- File: `<path>`
- Covers: <rendering, state, API client, errors, streaming>
- Failure cases: <network errors, empty state, malformed response>

## Integration And Smoke Tests

1. Start backend.
2. Start frontend.
3. Run the main user workflow.
4. Verify visible output, errors, tool traces, and RAG sources.

## Acceptance Criteria Coverage

- Criterion: <criterion>
  Covered by: <test or manual check>

## Test Data

- Input: <document, prompt, fixture, or env config>
- Expected output: <answer, status, source, trace>

## Risks

- Risk: <untested or fragile area>
  Mitigation: <how to reduce risk>
