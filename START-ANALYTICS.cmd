@echo off
setlocal
set PYTHONUTF8=1
set REACT_APP_API_URL=http://localhost:8001
set PORT=3000
cd /d "%~dp0anti"
if not exist ".venv\Scripts\python.exe" (
    if exist "..\.runtime\python\python.exe" (
        "..\.runtime\python\python.exe" -m venv .venv || exit /b 1
    ) else (
        py -3.11 -m venv .venv || exit /b 1
    )
    ".venv\Scripts\python.exe" -m pip install -r requirements_minimal.txt || exit /b 1
)
if not exist "frontend\build\index.html" (
    pushd frontend
    if not exist "node_modules\react-scripts\bin\react-scripts.js" (
        call npm.cmd install || exit /b 1
    )
    call npm.cmd run build || exit /b 1
    popd
)
start "AI Kisan Sathi Sathi Analytics API" "%CD%\.venv\Scripts\python.exe" -m uvicorn backend.api.main:app --host 127.0.0.1 --port 8001
".venv\Scripts\python.exe" frontend\serve_build.py
