@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Creating the Python environment, only needed once...
  py -3.14 -m venv .venv || goto :fail
  ".venv\Scripts\python.exe" -m pip install -r requirements.txt || goto :fail
)
echo Opening http://127.0.0.1:8765  -  close this window to stop the app.
".venv\Scripts\python.exe" -m sarprospect.server %*
if errorlevel 1 goto :fail
exit /b 0
:fail
echo.
echo Something went wrong. See the message above.
pause
exit /b 1
