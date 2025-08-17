@echo off
echo Starting Flask Mock Server for Skincare Classifier...
echo Server will be available at http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

cd /d "%~dp0"
python scripts\mock_external_app.py --host 0.0.0.0 --port 5000

pause
