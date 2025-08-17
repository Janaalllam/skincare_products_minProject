# Enhanced Ngrok Setup Script
# This script sets up ngrok with the latest version and proper configuration

param(
    [string]$AuthToken = "",
    [switch]$SetupAuth = $false,
    [switch]$StartTunnel = $true
)

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "     ENHANCED NGROK SETUP v3.26.0" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Function to check if Flask server is running
function Test-FlaskServer {
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:5000/api/health" -TimeoutSec 5
        if ($response.StatusCode -eq 200) {
            Write-Host "✅ Flask server is running on port 5000" -ForegroundColor Green
            return $true
        }
    }
    catch {
        Write-Host "❌ Flask server is not running on port 5000" -ForegroundColor Red
        Write-Host "   Please start it with: python scripts/mock_external_app.py --host 0.0.0.0 --port 5000" -ForegroundColor Yellow
        return $false
    }
}

# Function to setup ngrok auth token
function Set-NgrokAuth {
    param([string]$token)
    
    if ($token) {
        Write-Host "🔐 Setting up ngrok authentication..." -ForegroundColor Yellow
        try {
            & ".\ngrok.exe" config add-authtoken $token
            Write-Host "✅ Authentication token configured successfully" -ForegroundColor Green
            return $true
        }
        catch {
            Write-Host "❌ Failed to configure auth token: $($_.Exception.Message)" -ForegroundColor Red
            return $false
        }
    }
    return $false
}

# Function to start ngrok tunnel
function Start-NgrokTunnel {
    Write-Host "🚀 Starting ngrok tunnel for port 5000..." -ForegroundColor Green
    Write-Host "   Please wait for tunnel to establish..." -ForegroundColor Yellow
    
    # Start ngrok in the background
    $ngrokProcess = Start-Process -FilePath ".\ngrok.exe" -ArgumentList "http", "5000", "--log=stdout" -PassThru -WindowStyle Normal
    
    # Wait for ngrok to start
    Start-Sleep -Seconds 10
    
    # Try to get tunnel information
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
                Write-Host "🎉 SUCCESS! Ngrok tunnel is running!" -ForegroundColor Green
                Write-Host "🌐 Public URL: $publicUrl" -ForegroundColor Cyan
                Write-Host "🔧 Local URL: http://localhost:5000" -ForegroundColor Yellow
                Write-Host "📊 Dashboard: http://localhost:4040" -ForegroundColor Magenta
                Write-Host ""
                
                # Save URL to file
                $publicUrl | Out-File -FilePath "ngrok_url.txt" -Encoding UTF8
                Write-Host "📄 URL saved to: ngrok_url.txt" -ForegroundColor Blue
                
                # Show API endpoints
                Write-Host "🔗 Your API Endpoints:" -ForegroundColor White
                Write-Host "   Health Check: $publicUrl/api/health" -ForegroundColor Gray
                Write-Host "   Main API: $publicUrl/api/products/classify" -ForegroundColor Gray
                Write-Host ""
                
                return $publicUrl
            }
        }
        catch {
            $retryCount++
            if ($retryCount -lt $maxRetries) {
                Write-Host "   Retrying... ($retryCount/$maxRetries)" -ForegroundColor Yellow
                Start-Sleep -Seconds 3
            }
        }
    }
    
    Write-Host "❌ Could not retrieve tunnel information" -ForegroundColor Red
    Write-Host "   Ngrok may still be starting. Check: http://localhost:4040" -ForegroundColor Yellow
    return $null
}

# Main execution
Write-Host "🔍 Checking ngrok version..." -ForegroundColor White
try {
    $version = & ".\ngrok.exe" version
    Write-Host "✅ $version" -ForegroundColor Green
}
catch {
    Write-Host "❌ Ngrok executable not found!" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "🔍 Checking Flask server..." -ForegroundColor White
if (-not (Test-FlaskServer)) {
    Write-Host ""
    Write-Host "⚠️  Please start the Flask server first:" -ForegroundColor Yellow
    Write-Host "   python scripts/mock_external_app.py --host 0.0.0.0 --port 5000" -ForegroundColor White
    Write-Host ""
    exit 1
}

Write-Host ""

# Setup authentication if requested
if ($SetupAuth -or $AuthToken) {
    if (-not $AuthToken) {
        Write-Host "🔐 To use ngrok with authentication (recommended):" -ForegroundColor Yellow
        Write-Host "1. Sign up at: https://dashboard.ngrok.com/signup" -ForegroundColor White
        Write-Host "2. Get your auth token from: https://dashboard.ngrok.com/get-started/your-authtoken" -ForegroundColor White
        Write-Host "3. Run this script again with: -AuthToken 'your_token_here'" -ForegroundColor White
        Write-Host ""
        $token = Read-Host "Enter your ngrok auth token (or press Enter to skip)"
        if ($token) {
            Set-NgrokAuth -token $token
        }
    } else {
        Set-NgrokAuth -token $AuthToken
    }
}

if ($StartTunnel) {
    Write-Host "🚀 Starting tunnel..." -ForegroundColor Green
    $tunnelUrl = Start-NgrokTunnel
    
    if ($tunnelUrl) {
        Write-Host "✨ Setup complete! Your API is now accessible at:" -ForegroundColor Green
        Write-Host "   $tunnelUrl" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "🧪 To test your API, run:" -ForegroundColor White
        Write-Host "   .\test_api.ps1 $tunnelUrl" -ForegroundColor Gray
        Write-Host ""
        Write-Host "📖 For more information, see: NGROK_API_SETUP.md" -ForegroundColor Blue
    }
} else {
    Write-Host "✅ Ngrok setup complete!" -ForegroundColor Green
    Write-Host "   Run with -StartTunnel to start the tunnel" -ForegroundColor Yellow
}
