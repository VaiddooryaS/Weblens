@echo off
echo.
echo ====================================
echo   WebLens - Installation & Setup
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.9+ from https://www.python.org
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Node.js is not installed or not in PATH
    echo Please install Node.js from https://nodejs.org
    pause
    exit /b 1
)

echo [OK] Python is installed
python --version
echo [OK] Node.js is installed
node --version
echo.

REM Backend setup
echo.
echo ====================================
echo Setting up Backend...
echo ====================================
cd backend
echo Installing Python dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install Python dependencies
    pause
    exit /b 1
)
echo [OK] Backend dependencies installed
cd ..

REM Frontend setup  
echo.
echo ====================================
echo Setting up Frontend...
echo ====================================
cd frontend
echo Installing Node.js dependencies...
npm install
if errorlevel 1 (
    echo [ERROR] Failed to install Node.js dependencies
    pause
    exit /b 1
)
echo [OK] Frontend dependencies installed
cd ..

echo.
echo ====================================
echo Setup Complete!
echo ====================================
echo.
echo To start the application:
echo.
echo 1. Terminal 1 (Backend):
echo    cd backend
echo    python run.py
echo.
echo 2. Terminal 2 (Frontend):
echo    cd frontend
echo    npm run dev
echo.
echo Then visit: http://localhost:5173
echo.
echo API Docs: http://localhost:8000/docs
echo.
pause
