@echo off
echo Starting ngrok tunnel for port 5000...
echo.
echo Once started, you can:
echo - View the ngrok web interface at: http://localhost:4040
echo - Check tunnel status at: http://localhost:4040/api/tunnels
echo.
echo The tunnel URL will be displayed below:
echo.

ngrok http 5000
