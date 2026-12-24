@echo off
setlocal
cd /d "%~dp0"
set "PYTHON="
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" --version >nul 2>&1
  if not errorlevel 1 set "PYTHON=.venv\Scripts\python.exe"
)
if not defined PYTHON (
  py -3 --version >nul 2>&1
  if not errorlevel 1 set "PYTHON=py -3"
)
if not defined PYTHON (
  python --version >nul 2>&1
  if not errorlevel 1 set "PYTHON=python"
)
if not defined PYTHON (
  echo [ERROR] Python 3 not found. Install Python 3 or create a .venv first.
  goto failed
)
echo [INFO] Using: %PYTHON%
%PYTHON% scripts\build_icon.py
if errorlevel 1 goto failed
if not exist "assets\app.ico" (
  echo [ERROR] Script finished but assets\app.ico was not found.
  goto failed
)
echo [OK] Generated: %CD%\assets\app.ico
pause
exit /b 0
:failed
echo [ERROR] ICO creation failed. Check the message above.
echo [INFO] Expected: assets\icon_16.png, icon_32.png, icon_48.png, icon_256.png
pause
exit /b 1
