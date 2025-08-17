@echo off
echo Testing Node.js installation...
echo.

node --version
if %errorlevel% equ 0 (
    echo ✅ Node.js is working!
    echo.
    npm --version
    if %errorlevel% equ 0 (
        echo ✅ npm is working!
        echo.
        echo 🎉 Ready to install n8n!
        echo.
        echo Next step: Run setup_windows.bat
    ) else (
        echo ❌ npm not working
    )
) else (
    echo ❌ Node.js not found
    echo Please install Node.js from: https://nodejs.org
    echo Make sure to restart PowerShell after installation!
)

echo.
pause
