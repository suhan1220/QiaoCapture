@echo off
setlocal
cd /d "%~dp0"
py -3.14 --version >nul 2>&1
if errorlevel 1 (echo [ERROR] Python 3.14 required & pause & exit /b 1)
if not exist ".venv314-release\Scripts\python.exe" (
  py -3.14 -m venv .venv314-release
  if errorlevel 1 (pause & exit /b 1)
)
".venv314-release\Scripts\python.exe" -m pip install -r requirements.txt -c requirements-lock.txt
if errorlevel 1 (pause & exit /b 1)
".venv314-release\Scripts\python.exe" main.py
pause
