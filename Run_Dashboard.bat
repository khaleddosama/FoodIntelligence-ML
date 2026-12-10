@echo off
setlocal
cd /d "%~dp0" || exit /b 1
if not exist ".venv\Scripts\python.exe" (
    echo Run Setup.bat first.
    exit /b 1
)
".venv\Scripts\python.exe" "app\main.py"
exit /b %errorlevel%
