@echo off
REM SQL Injection Demo - Startup Script

echo ===============================================
echo SQL Injection Detection and Prevention Demo
echo ===============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
    call venv\Scripts\activate.bat
    echo Installing dependencies...
    pip install -r requirements.txt
) else (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
)

REM Initialize databases
echo.
echo Initializing databases...
python database/init_db.py

echo.
echo ===============================================
echo Setup Complete!
echo ===============================================
echo.
echo To run the applications:
echo.
echo Terminal 1 - Vulnerable App:
echo   cd vulnerable_app
echo   python app.py
echo   Open http://localhost:5000
echo.
echo Terminal 2 - Protected App:
echo   cd protected_app
echo   python app.py
echo   Open http://localhost:5001
echo.
echo ===============================================
pause
