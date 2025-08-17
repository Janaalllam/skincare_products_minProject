@echo off
echo ========================================
echo  Starting n8n (Portable Version)
echo ========================================
echo.

REM Check if portable Node.js exists
if not exist portable-nodejs (
    echo [ERROR] Portable Node.js not found!
    echo Please run: setup_portable_nodejs.bat first
    pause
    exit /b 1
)

echo [INFO] Starting n8n...
echo [INFO] n8n will be available at: http://localhost:5678
echo [INFO] Press Ctrl+C to stop n8n
echo.

REM Start n8n using portable Node.js
portable-nodejs\npx.cmd n8n start

pause
