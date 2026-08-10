# Release Checklist

Use this checklist before merging to `develop`, promoting to `main`, or publishing a release.

## Branch And History

- [ ] Work is on `feature/<name>` or `fix/<name>`.
- [ ] Target branch is correct: `develop` for integration, `main` for stable release.
- [ ] Commit messages use prefixes such as `feat:`, `fix:`, `test:`, `docs:`, `refactor:`, or `chore:`.
- [ ] Unrelated generated files, caches, virtual environments, and dependency directories are not included.

## Documentation

- [ ] PRD, design, implementation plan, test plan, and iteration review are updated.
- [ ] ADR is added or updated for architecture, provider, storage, routing, deployment, or workflow decisions.
- [ ] API docs or examples are updated when contracts change.
- [ ] `.env.example` is updated when configuration changes.
- [ ] README startup or demo instructions are updated when workflows change.

## Verification

- [ ] Backend tests pass.
- [ ] Frontend tests pass when present.
- [ ] Type checks pass.
- [ ] Lint passes when present.
- [ ] Build passes.
- [ ] End-to-end smoke test passes.

Recommended command:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/verify.ps1
```

## Product Smoke Test

- [ ] Backend starts locally.
- [ ] Frontend starts locally.
- [ ] Normal chat works.
- [ ] Tool-call path is visible when exercised.
- [ ] RAG answer includes source references when retrieval is used.
- [ ] Errors are clear when model config, network, upload, or retrieval fails.

## Security And Config

- [ ] No API keys or secrets are committed.
- [ ] Logs do not print secrets.
- [ ] Local data paths are documented and excluded from commits when appropriate.
- [ ] Provider configuration remains behind the provider abstraction.

## Release Notes

- [ ] User-visible changes are summarized.
- [ ] Breaking changes are called out.
- [ ] Known limitations and follow-ups are listed.
