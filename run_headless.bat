@echo off
call "%~dp0_env.bat"
if errorlevel 1 goto done
".venv\Scripts\python.exe" main.py --headless %*
:done
pause
