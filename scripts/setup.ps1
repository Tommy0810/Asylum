# ASYLUM DIGITAL - installazione su Windows
# Eseguire dalla cartella del progetto:  powershell -ExecutionPolicy Bypass -File scripts\setup.ps1
# Prima: creare il database (database\create_database.sql) e il file .env (copia di .env.example).
$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot -Parent)
if (-not (Test-Path ".env")) { Write-Host "Manca il file .env: copia .env.example in .env e completalo." -ForegroundColor Yellow; exit 1 }
if (-not (Test-Path ".venv")) { python -m venv .venv }
& .\.venv\Scripts\pip.exe install -r backend\requirements-dev.txt
Set-Location backend
& ..\.venv\Scripts\python.exe init_db.py
Write-Host "Installazione completata. Avvio: powershell -ExecutionPolicy Bypass -File scripts\start.ps1" -ForegroundColor Green
