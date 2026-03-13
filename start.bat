@echo off
echo === Agent Monitor ===
echo Dashboard: http://localhost:5111
echo.

REM Start notification watcher in background
start /B python "%~dp0notify.py"

REM Start web dashboard
python "%~dp0server.py"
