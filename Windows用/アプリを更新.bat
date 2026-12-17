@echo off
rem Double-click to run. (update - spare. Normally use the gear menu at the top right of the app screen.)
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
rem git pull may rewrite this file while it runs, so everything below is ONE line that ends with exit.
%PY% studio\launcher.py update && (timeout /t 5 >nul) || pause & exit /b
