# ASYLUM DIGITAL - avvio del server (poi aprire http://localhost:8000)
Set-Location (Join-Path (Split-Path $PSScriptRoot -Parent) "backend")
& ..\.venv\Scripts\uvicorn.exe app.main:app --reload
