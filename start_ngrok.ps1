# Start ngrok and get tunnel URL
Write-Host "Starting ngrok tunnel for port 5000..." -ForegroundColor Green
Write-Host "Please wait..." -ForegroundColor Yellow

# Start ngrok in the background
$ngrokProcess = Start-Process -FilePath ".\ngrok.exe" -ArgumentList "http", "5000" -PassThru -WindowStyle Hidden

# Wait for ngrok to start
Start-Sleep -Seconds 8

try {
    # Get tunnel information
    $response = Invoke-WebRequest -Uri "http://localhost:4040/api/tunnels" -Method GET
    $tunnels = $response.Content | ConvertFrom-Json
    
    if ($tunnels.tunnels.Count -gt 0) {
        $publicUrl = $tunnels.tunnels[0].public_url
        Write-Host "✅ Ngrok tunnel is running successfully!" -ForegroundColor Green
        Write-Host "🌐 Public URL: $publicUrl" -ForegroundColor Cyan
        Write-Host "🔧 Local URL: http://localhost:5000" -ForegroundColor Yellow
        Write-Host "📊 Ngrok Dashboard: http://localhost:4040" -ForegroundColor Magenta
        
        # Save URL to file for easy access
        $publicUrl | Out-File -FilePath "ngrok_url.txt" -Encoding UTF8
        Write-Host "📄 URL saved to ngrok_url.txt" -ForegroundColor Blue
        
        return $publicUrl
    } else {
        Write-Host "❌ No tunnels found" -ForegroundColor Red
        return $null
    }
} catch {
    Write-Host "❌ Error connecting to ngrok API: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "🔄 Ngrok might still be starting up. Check http://localhost:4040 manually." -ForegroundColor Yellow
    return $null
}
