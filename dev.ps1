# AI Music Generator - Start Backend and Frontend
# Usage: .\dev.ps1

$RootDir = $PSScriptRoot
Write-Host "Starting AI Music Generator..." -ForegroundColor Green

# Start Backend - use venv python directly
$BackendDir = Join-Path $RootDir "backend"
$PythonExe = Join-Path $BackendDir ".venv\Scripts\python.exe"
Start-Process -FilePath "cmd" -ArgumentList "/k", "cd /d `"$BackendDir`" && `"$PythonExe`" -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000" -WindowStyle Normal

# Start Frontend
$FrontendDir = Join-Path $RootDir "frontend"
Start-Process -FilePath "cmd" -ArgumentList "/k", "cd /d `"$FrontendDir`" && npm run dev" -WindowStyle Normal

Write-Host ""
Write-Host "  Backend:  http://localhost:8000" -ForegroundColor Cyan
Write-Host "  Frontend: http://localhost:5173" -ForegroundColor Cyan
Write-Host "  API Docs: http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host ""
Write-Host "  Services started in separate windows" -ForegroundColor Yellow
Write-Host "  Close the windows to stop services" -ForegroundColor Yellow
Write-Host ""
