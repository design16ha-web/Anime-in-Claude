@echo off
rem Double-click to run. (start)
setlocal
cd /d "%~dp0.."
set "PY="
where py >nul 2>nul && set "PY=py -3"
if not defined PY where python >nul 2>nul && set "PY=python"
if not defined PY (
  echo Python 3 is not installed. Please install it from https://www.python.org/downloads/
  pause
  exit /b 1
)
%PY% studio\launcher.py start
if errorlevel 1 (
  pause
  exit /b 1
)
timeout /t 3 >nul
