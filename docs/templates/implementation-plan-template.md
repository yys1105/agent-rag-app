# <Feature Name> Implementation Plan

## References

- PRD: `<path>`
- Design: `<path>`
- Test plan: `<path>`
- ADRs: `<path or none>`

## Goal

<One sentence describing the iteration outcome.>

## Scope

- <Included implementation area>
- <Included implementation area>

## Out Of Scope

- <Excluded behavior>
- <Excluded behavior>

## Architecture

<Briefly describe the frontend, backend, Agent graph, provider, tools, and RAG changes.>

## Interface Design

- API: `<method> <path>`
- Request schema: `<schema>`
- Response schema: `<schema>`
- Error schema: `<schema>`

## Data Structures

```text
<Type or entity>
- field: type - meaning
```

## Test Strategy

- Unit tests: <coverage>
- Integration tests: <coverage>
- Manual smoke test: <workflow>

## Risks

- Risk: <risk>
  Mitigation: <mitigation>

## Files

- Create: `<path>` - <responsibility>
- Modify: `<path>` - <responsibility>
- Test: `<path>` - <coverage>

## Tasks

### [Feature] <Vertical Slice Name>

**Background**

<Why this task exists.>

**Goal**

<Observable outcome.>

**Implementation Scope**

- <File/module/workflow included>
- <File/module/workflow included>

**Acceptance Criteria**

- <Observable result>
- <Error or edge behavior>
- <Test or manual verification>

**Related Files**

- `<path>`
- `<path>`

**Steps**

- [ ] Write or update tests.
- [ ] Implement the smallest backend change.
- [ ] Implement the smallest frontend change if needed.
- [ ] Run verification.
- [ ] Update docs or config examples if needed.

**Verification**

```text
<Exact command or manual check>
Expected: <Expected result>
```

### [Test] <Test Slice Name>

**Background**

<What behavior needs coverage.>

**Goal**

<What confidence this task should provide.>

**Implementation Scope**

- <Tests included>
- <Fixtures or mocks included>

**Acceptance Criteria**

- <Observable result>
- <Error or edge behavior>
- <Test or manual verification>

**Related Files**

- `<path>`
- `<path>`

**Steps**

- [ ] Write or update tests.
- [ ] Run verification.
- [ ] Update docs or config examples if needed.

**Verification**

```text
<Exact command or manual check>
Expected: <Expected result>
```

## Completion Checklist

- [ ] Feature works locally.
- [ ] Relevant tests or smoke checks passed.
- [ ] No secrets are committed.
- [ ] Documentation is updated.
- [ ] DeepSeek and future TokenHub usage remain behind the provider abstraction.
- [ ] Frontend and backend integration is checked when applicable.
- [ ] Key workflow is demonstrable.
