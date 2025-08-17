@echo off
echo ========================================
echo     ENHANCED NGROK TUNNEL SETUP v3.26.0
echo ========================================
echo.
echo Starting ngrok tunnel for port 5000...
echo.
echo Once started:
echo 1. Look for the "Forwarding" line in the output below
echo 2. Copy the HTTPS URL (e.g., https://abc123.ngrok.io)
echo 3. Use that URL as your API endpoint
echo.
echo Your API endpoints will be:
echo - Health Check: [NGROK_URL]/api/health
echo - Main API: [NGROK_URL]/api/products/classify
echo.
echo Web Interface: http://localhost:4040
echo.
echo TIP: For enhanced setup with auth, run: setup_ngrok.ps1
echo ========================================

ngrok http 5000
