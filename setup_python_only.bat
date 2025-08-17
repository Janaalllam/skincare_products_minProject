@echo off
echo ========================================
echo  Python-Only Setup (No Node.js needed)
echo ========================================
echo.

REM Check if Python is installed
py --version >nul 2>&1 || python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed
    echo Please install Python from: https://python.org
    pause
    exit /b 1
)
echo [OK] Python is installed

REM Create virtual environment
echo [INFO] Creating Python virtual environment...
if exist venv rmdir /s /q venv
py -m venv venv || python -m venv venv

REM Activate virtual environment and install dependencies
echo [INFO] Installing Python dependencies...
call venv\Scripts\activate.bat
py -m pip install --upgrade pip || python -m pip install --upgrade pip
pip install -r requirements.txt

REM Create necessary directories
if not exist logs mkdir logs
if not exist temp mkdir temp
if not exist exports mkdir exports

REM Copy environment template
if not exist .env copy config\.env.template .env

echo.
echo ========================================
echo  Python-Only Setup Complete!
echo ========================================
echo.
echo What you can do now:
echo.
echo 1. Read Google Sheets and send via HTTP (Python only):
echo    python scripts\python_only_sheets_to_http.py --help
echo.
echo 2. Test with mock server:
echo    python scripts\mock_external_app.py --port 5000
echo.
echo 3. Process data locally:
echo    python scripts\product_classifier.py --input data\sample_products.json
echo.
echo Files created:
echo - scripts\python_only_sheets_to_http.py (main script)
echo - scripts\mock_external_app.py (test server)
echo - All Python libraries installed
echo.
echo ⚠️  Note: This setup works without Node.js/n8n
echo    You'll use Python scripts directly instead of n8n workflows
echo.
pause
