@echo off
echo ========================================
echo  Portable Node.js Setup (No Install)
echo ========================================
echo.

REM Check if already exists
if exist portable-nodejs (
    echo [INFO] Portable Node.js already exists
    goto :test_nodejs
)

echo [INFO] This will download portable Node.js (no installation required)
echo [INFO] About 50MB download
echo.
set /p continue="Continue? (y/N): "
if /i not "%continue%"=="y" (
    echo Cancelled.
    pause
    exit /b 0
)

echo.
echo [INFO] Downloading portable Node.js...
echo [INFO] This may take a few minutes...

REM Create temp directory
if not exist temp mkdir temp

REM Download portable Node.js using PowerShell
powershell -Command "& { [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; Invoke-WebRequest -Uri 'https://nodejs.org/dist/v20.11.0/node-v20.11.0-win-x64.zip' -OutFile 'temp\nodejs-portable.zip' }"

if not exist temp\nodejs-portable.zip (
    echo [ERROR] Download failed. Check internet connection.
    pause
    exit /b 1
)

echo [INFO] Extracting Node.js...
powershell -Command "Expand-Archive -Path 'temp\nodejs-portable.zip' -DestinationPath 'temp\' -Force"

REM Move to final location
move "temp\node-v20.11.0-win-x64" "portable-nodejs"

REM Cleanup
rmdir /s /q temp

:test_nodejs
echo [INFO] Testing portable Node.js...

REM Test if Node.js works
portable-nodejs\node.exe --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Portable Node.js is not working
    pause
    exit /b 1
)

echo [SUCCESS] Portable Node.js is working!
portable-nodejs\node.exe --version
portable-nodejs\npm.cmd --version

echo.
echo [INFO] Installing n8n...
portable-nodejs\npm.cmd install -g n8n

echo.
echo ========================================
echo  Portable Setup Complete!
echo ========================================
echo.
echo To start n8n:
echo   portable-nodejs\npx.cmd n8n start
echo.
echo Or use the start script:
echo   start_portable_n8n.bat
echo.
pause
