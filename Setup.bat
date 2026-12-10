@echo off
setlocal
cd /d "%~dp0" || exit /b 1

where py >nul 2>&1 && py -3.11 -c "import tkinter" >nul 2>&1 && set "PYTHON=py -3.11"
if not defined PYTHON where python3.11 >nul 2>&1 && python3.11 -c "import tkinter" >nul 2>&1 && set "PYTHON=python3.11"
if not defined PYTHON where python >nul 2>&1 && python -c "import sys, tkinter; sys.exit(sys.version_info[:2] != (3, 11))" >nul 2>&1 && set "PYTHON=python"
if not defined PYTHON (
    echo Install Python 3.11 with Tcl/Tk and make it available on PATH.
    exit /b 1
)

call :install .venv requirements_image.txt || exit /b 1
call :install .venv_spam requirements_spam.txt || exit /b 1
call :install .venv_numeric requirements_numeric.txt || exit /b 1
".venv_spam\Scripts\python.exe" -c "import nltk, sys; from pathlib import Path; target = Path(sys.prefix) / 'share' / 'nltk_data'; sys.exit(not nltk.download('stopwords', download_dir=str(target), raise_on_error=True))" || exit /b 1

echo Setup complete. Run Run_Dashboard.bat to open the dashboard.
exit /b 0

:install
%PYTHON% -m venv "%~1" || exit /b 1
"%~1\Scripts\python.exe" -m pip install -r "%~2" || exit /b 1
"%~1\Scripts\python.exe" -m pip check
exit /b %errorlevel%
