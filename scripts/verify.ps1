$ErrorActionPreference = "Stop"

& "$PSScriptRoot\test.ps1"

Write-Host ""
Write-Host "Manual smoke checks still required before merge:"
Write-Host "  1. Start backend and frontend."
Write-Host "  2. Send a normal chat message."
Write-Host "  3. Exercise a tool-call path."
Write-Host "  4. Exercise RAG retrieval and confirm source references."
Write-Host "  5. Confirm clear error messages for failed provider or upload paths."
