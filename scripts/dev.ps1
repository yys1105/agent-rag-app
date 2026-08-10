$ErrorActionPreference = "Stop"

Write-Host "Start backend with:"
Write-Host "  cd backend"
Write-Host "  python -m uvicorn app.main:app --reload"
Write-Host ""
Write-Host "Start frontend in another terminal with:"
Write-Host "  cd frontend"
Write-Host "  npm run dev"
