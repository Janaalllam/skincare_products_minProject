@echo off
echo ========================================
echo  Starting Test Environment
echo ========================================
echo.

REM Check if virtual environment exists
if not exist venv (
    echo [ERROR] Virtual environment not found!
    echo Please run setup_windows.bat first
    pause
    exit /b 1
)

REM Start mock server in background
echo [INFO] Starting mock external app server...
start "Mock Server" cmd /k "cd /d %~dp0 && venv\Scripts\activate && python scripts\mock_external_app.py --port 5000"

REM Wait for mock server to start
echo [INFO] Waiting for mock server to start...
timeout /t 3 /nobreak >nul

REM Start n8n in background
echo [INFO] Starting n8n...
start "n8n Server" cmd /k "n8n start"

REM Wait for n8n to start
echo [INFO] Waiting for n8n to start...
timeout /t 10 /nobreak >nul

echo.
echo ========================================
echo  Test Environment Ready!
echo ========================================
echo.
echo Services started:
echo - n8n: http://localhost:5678
echo - Mock Server: http://localhost:5000
echo - Mock API: http://localhost:5000/api/products/classify
echo.
echo Next steps:
echo 1. Open http://localhost:5678 in your browser
echo 2. Import workflows\google_sheets_to_http_workflow.json
echo 3. Configure Google Sheets credentials
echo 4. Test the workflow!
echo.
echo Press any key to run automated test...
pause >nul

REM Run automated test
echo [INFO] Running automated test...
venv\Scripts\activate && python scripts\test_sheets_to_http.py --mock-host localhost --mock-port 5000 --wait-time 30

echo.
echo Test complete! Check the results above.
pause
