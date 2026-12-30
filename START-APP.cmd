@echo off
setlocal
set PYTHONUTF8=1
cd /d "%~dp0backend_api"
if exist ".venv\Scripts\python.exe" goto launch
echo Setting up the app with Python 3.11.
if exist "..\.runtime\python\python.exe" (
    "..\.runtime\python\python.exe" -m venv .venv || exit /b 1
) else (
    py -3.11 -m venv .venv || exit /b 1
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt || exit /b 1
:launch
".venv\Scripts\python.exe" -c "import fastapi, uvicorn, sklearn" 2>nul || (
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt || exit /b 1
)
if not exist "uploads" mkdir "uploads"
".venv\Scripts\python.exe" -m scripts.init_db || exit /b 1
echo Open http://localhost:8000/app/ after the server starts.
".venv\Scripts\python.exe" -m uvicorn app.main:app --host 127.0.0.1 --port 8000
