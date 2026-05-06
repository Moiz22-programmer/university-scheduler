@echo off
echo ============================================================
echo   SmartTimetable AI - University Scheduler
echo ============================================================
echo.

REM Check if virtual environment exists
if exist ".venv\Scripts\python.exe" (
    echo Using virtual environment...
) else (
    echo WARNING: Virtual environment not found!
    echo Please run: py -3.12 -m venv .venv
    pause
    exit /b
)

echo.
echo Starting the application...
echo Access the application at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo ============================================================
echo.

".venv\Scripts\python.exe" "run.py"
pause
