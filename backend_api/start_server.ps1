# PowerShell script to start the backend server correctly
# Run this from backend_api directory

Write-Host "🚀 Starting Agricultural Income Optimization System Backend..." -ForegroundColor Green
Write-Host ""

# Activate virtual environment
Write-Host "📦 Activating virtual environment..." -ForegroundColor Cyan
& .\venv\Scripts\Activate.ps1

# Set PYTHONPATH to current directory
$env:PYTHONPATH = $PWD

Write-Host "✅ Starting server on http://localhost:8000" -ForegroundColor Green
Write-Host "📚 API Docs: http://localhost:8000/docs" -ForegroundColor Yellow
Write-Host ""

# Start uvicorn
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

