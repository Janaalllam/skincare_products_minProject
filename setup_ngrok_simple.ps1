param(
    [string]$AuthToken = "",
    [switch]$SetupAuth = $false
)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "     ENHANCED NGROK SETUP v3.26.0" -ForegroundColor Cyan  
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check ngrok version
Write-Host "Checking ngrok version..." -ForegroundColor White
try {
    $version = & ".\ngrok.exe" version
    Write-Host "SUCCESS: $version" -ForegroundColor Green
}
catch {
    Write-Host "ERROR: Ngrok executable not found!" -ForegroundColor Red
    exit 1
}

# Check Flask server
Write-Host ""
Write-Host "Checking Flask server..." -ForegroundColor White
try {
    $response = Invoke-WebRequest -Uri "http://localhost:5000/api/health" -TimeoutSec 5
    if ($response.StatusCode -eq 200) {
        Write-Host "SUCCESS: Flask server is running on port 5000" -ForegroundColor Green
    }
}
catch {
    Write-Host "ERROR: Flask server is not running on port 5000" -ForegroundColor Red
    Write-Host "Please start it with: python scripts/mock_external_app.py --host 0.0.0.0 --port 5000" -ForegroundColor Yellow
    exit 1
}

# Setup authentication if provided
if ($AuthToken) {
    Write-Host ""
    Write-Host "Setting up ngrok authentication..." -ForegroundColor Yellow
    try {
        & ".\ngrok.exe" config add-authtoken $AuthToken
        Write-Host "SUCCESS: Authentication token configured" -ForegroundColor Green
    }
    catch {
        Write-Host "ERROR: Failed to configure auth token" -ForegroundColor Red
    }
}

# Start ngrok tunnel
Write-Host ""
Write-Host "Starting ngrok tunnel for port 5000..." -ForegroundColor Green
Write-Host "Please wait for tunnel to establish..." -ForegroundColor Yellow

# Start ngrok
$ngrokProcess = Start-Process -FilePath ".\ngrok.exe" -ArgumentList "http", "5000" -PassThru -WindowStyle Normal

# Wait and try to get tunnel info
Start-Sleep -Seconds 10

$maxRetries = 5
$retryCount = 0

while ($retryCount -lt $maxRetries) {
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:4040/api/tunnels" -TimeoutSec 5
        $tunnels = $response.Content | ConvertFrom-Json
        
        if ($tunnels.tunnels -and $tunnels.tunnels.Count -gt 0) {
            $publicUrl = $tunnels.tunnels[0].public_url
            $httpsUrl = $tunnels.tunnels | Where-Object { $_.public_url -like "https://*" } | Select-Object -First 1
            
            if ($httpsUrl) {
                $publicUrl = $httpsUrl.public_url
            }
            
            Write-Host ""
            Write-Host "SUCCESS! Ngrok tunnel is running!" -ForegroundColor Green
            Write-Host "Public URL: $publicUrl" -ForegroundColor Cyan
            Write-Host "Local URL: http://localhost:5000" -ForegroundColor Yellow
            Write-Host "Dashboard: http://localhost:4040" -ForegroundColor Magenta
            Write-Host ""
            
            # Save URL to file
            $publicUrl | Out-File -FilePath "ngrok_url.txt" -Encoding UTF8
            Write-Host "URL saved to: ngrok_url.txt" -ForegroundColor Blue
            
            # Show API endpoints
            Write-Host "Your API Endpoints:" -ForegroundColor White
            Write-Host "  Health Check: $publicUrl/api/health" -ForegroundColor Gray
            Write-Host "  Main API: $publicUrl/api/products/classify" -ForegroundColor Gray
            Write-Host ""
            
            Write-Host "Setup complete! Test with:" -ForegroundColor Green
            Write-Host "  .\test_api.ps1 $publicUrl" -ForegroundColor Gray
            
            break
        }
    }
    catch {
        $retryCount++
        if ($retryCount -lt $maxRetries) {
            Write-Host "Retrying... ($retryCount/$maxRetries)" -ForegroundColor Yellow
            Start-Sleep -Seconds 3
        } else {
            Write-Host "Could not retrieve tunnel information" -ForegroundColor Red
            Write-Host "Ngrok may still be starting. Check: http://localhost:4040" -ForegroundColor Yellow
        }
    }
}
