@echo off
REM Batch script to start the backend server
REM Run this from backend_api directory

echo 🚀 Starting Agricultural Income Optimization System Backend...
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Set PYTHONPATH
set PYTHONPATH=%CD%

echo ✅ Starting server on http://localhost:8000
echo 📚 API Docs: http://localhost:8000/docs
echo.

REM Start uvicorn
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

pause

