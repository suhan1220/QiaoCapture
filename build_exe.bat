@echo off
setlocal
cd /d "%~dp0"
set "RC=.venv314-rc2\Scripts\python.exe"
if not exist "%RC%" (
  if exist "build\psf3114\runtime\python.exe" (
    "build\psf3114\runtime\python.exe" -m venv .venv314-rc2
  ) else (
    py -3.14 -m venv .venv314-rc2
  )
  if errorlevel 1 exit /b 1
)
"%RC%" -c "import sys; sys.exit(sys.version_info[:3] != (3,14,11) or sys.maxsize < 2**32)"
if errorlevel 1 (echo Required CPython 3.14.11 x64 & exit /b 1)
"%RC%" -m pip install --disable-pip-version-check --only-binary=:all: -r requirements-lock.txt -r requirements.txt -r requirements-build.txt
if errorlevel 1 exit /b 1
"%RC%" -B -m scripts.candidate
exit /b %errorlevel%
