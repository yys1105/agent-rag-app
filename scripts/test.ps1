$ErrorActionPreference = "Stop"

Push-Location backend
try {
    python -m pytest tests -q
}
finally {
    Pop-Location
}

Push-Location frontend
try {
    if (Test-Path package.json) {
        npm run build
    }
}
finally {
    Pop-Location
}
