# PowerShell Setup Script for Windows
# Run this after activating virtual environment

Write-Host "🚀 Setting up Agricultural Income Optimization System..." -ForegroundColor Green
Write-Host ""

Write-Host "📦 Step 1: Initializing database..." -ForegroundColor Cyan
python scripts/init_db.py

Write-Host ""
Write-Host "📚 Step 2: Populating knowledge base..." -ForegroundColor Cyan
python scripts/populate_knowledge.py

Write-Host ""
Write-Host "✅ Setup complete!" -ForegroundColor Green
Write-Host ""
Write-Host "📝 Next steps:" -ForegroundColor Yellow
Write-Host "1. Start backend: uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
Write-Host "2. Register a user at http://localhost:8080/login.html"
Write-Host "3. Populate forum: python scripts/populate_forum.py"
Write-Host "4. Start frontend: cd ..\web_app; python -m http.server 8080"
Write-Host ""
Write-Host "🎉 All features are ready!" -ForegroundColor Green

