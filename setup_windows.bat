@echo off
echo ========================================
echo  n8n Skincare Classifier Auto Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python from: https://python.org
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)
echo [OK] Python is installed

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Node.js is not installed
    echo Please install Node.js from: https://nodejs.org
    echo.
    pause
    exit /b 1
)
echo [OK] Node.js is installed

REM Check if n8n is installed
n8n --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [INFO] Installing n8n globally...
    npm install -g n8n
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install n8n
        pause
        exit /b 1
    )
)
echo [OK] n8n is installed

REM Create virtual environment
echo [INFO] Creating Python virtual environment...
if exist venv rmdir /s /q venv
python -m venv venv

REM Activate virtual environment and install dependencies
echo [INFO] Installing Python dependencies...
call venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt

REM Create necessary directories
if not exist logs mkdir logs
if not exist temp mkdir temp
if not exist exports mkdir exports

REM Copy environment template
if not exist .env copy config\.env.template .env

echo.
echo ========================================
echo  Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Edit .env file with your configuration
echo 2. Create Google Sheet with sample data
echo 3. Set up Google Sheets API credentials
echo 4. Start n8n: n8n start
echo 5. Import the workflow JSON file
echo.
echo Ready-to-use files created:
echo - workflows\google_sheets_to_http_workflow.json
echo - GOOGLE_SHEETS_TO_HTTP_SETUP.md (detailed guide)
echo.
pause
