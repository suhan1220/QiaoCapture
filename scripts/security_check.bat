@echo off
setlocal
cd /d "%~dp0\.."
if not exist ".venv314-rc2\Scripts\pip-audit.exe" (
  echo [ERROR] Run build_exe.bat first.
  rem noninteractive
  exit /b 1
)
".venv314-rc2\Scripts\python.exe" -m pip check
if errorlevel 1 goto failed
".venv314-rc2\Scripts\python.exe" -m pip_audit --strict
if errorlevel 1 goto failed
echo [OK] No known vulnerabilities reported by pip-audit for installed packages.
rem noninteractive
exit /b 0
:failed
echo [WARN] Audit failed or reported issues. Review output.
rem noninteractive
exit /b 1
