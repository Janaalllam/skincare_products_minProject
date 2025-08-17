@echo off
echo ========================================
echo  Checking Software Installations
echo ========================================
echo.

echo Checking Python...
py --version >nul 2>&1
if %errorlevel% equ 0 (
    echo [SUCCESS] Python is installed:
    py --version
) else (
    python --version >nul 2>&1
    if %errorlevel% equ 0 (
        echo [SUCCESS] Python is installed:
        python --version
    ) else (
        echo [MISSING] Python is NOT installed
        echo Please install Python from: https://python.org/downloads/
        echo IMPORTANT: Check "Add Python to PATH" during installation!
    )
)

echo.
echo Checking Node.js...
node --version >nul 2>&1
if %errorlevel% equ 0 (
    echo [SUCCESS] Node.js is installed:
    node --version
) else (
    echo [MISSING] Node.js is NOT installed
    echo Please install Node.js from: https://nodejs.org/
)

echo.
echo Checking npm (comes with Node.js)...
npm --version >nul 2>&1
if %errorlevel% equ 0 (
    echo [SUCCESS] npm is installed:
    npm --version
) else (
    echo [MISSING] npm is NOT installed (should come with Node.js)
)

echo.
echo ========================================
echo Installation Status Summary:
echo ========================================

py --version >nul 2>&1 || python --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Python: READY
) else (
    echo ❌ Python: MISSING - Install from https://python.org
)

node --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Node.js: READY
) else (
    echo ❌ Node.js: MISSING - Install from https://nodejs.org
)

echo.
(py --version >nul 2>&1 || python --version >nul 2>&1) && node --version >nul 2>&1
if %errorlevel% equ 0 (
    echo 🎉 ALL SOFTWARE INSTALLED! Ready for Step 2.
    echo You can now run: setup_windows.bat
) else (
    echo ⚠️  Please install the missing software above first.
)

echo.
pause
