@echo off
setlocal
cd /d "%~dp0"
echo Setting up Disaster Rescue Drone...
where py >nul 2>nul
if errorlevel 1 goto use_python
py -3 -m venv .venv
goto install
:use_python
python -m venv .venv
:install
if errorlevel 1 goto failed
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto failed
".venv\Scripts\python.exe" -c "import numpy, tkinter; print('Setup complete.')"
if errorlevel 1 goto failed
echo Run run_demo.bat to start.
pause
exit /b 0
:failed
echo Setup failed. Install Python 3.10 or newer with the Python launcher and Tk support.
pause
exit /b 1
