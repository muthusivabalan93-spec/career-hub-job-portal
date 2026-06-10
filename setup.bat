@echo off
REM Career Hub Setup Script for Windows

echo.
echo ========================================
echo   Career Hub - Setup Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo [✓] Python found
python --version

REM Create virtual environment
echo.
echo [*] Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo [*] Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo [*] Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo [*] Installing dependencies...
pip install -r requirements.txt

REM Create .env file if it doesn't exist
if not exist .env (
    echo [*] Creating .env file...
    copy .env.example .env
    echo [!] Edit .env file and add your MongoDB connection string
)

echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo To start the application:
echo   1. Run: venv\Scripts\activate.bat
echo   2. Run: python flask_app.py
echo   3. Open: http://localhost:5000
echo.
echo [!] Make sure MongoDB is running!
echo.
pause
