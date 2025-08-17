param(
    [Parameter(Mandatory=$true)]
    [string]$NgrokUrl
)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "     API TESTING WITH POWERSHELL" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Testing API at: $NgrokUrl" -ForegroundColor Yellow
Write-Host ""

# Test 1: Health Check
Write-Host "🏥 Testing Health Check..." -ForegroundColor Green
try {
    $healthResponse = Invoke-WebRequest -Uri "$NgrokUrl/api/health" -Method GET
    Write-Host "✅ Status: $($healthResponse.StatusCode)" -ForegroundColor Green
    Write-Host "📄 Response: $($healthResponse.Content)" -ForegroundColor White
} catch {
    Write-Host "❌ Health check failed: $($_.Exception.Message)" -ForegroundColor Red
}
Write-Host ""

# Test 2: Single Product Classification
Write-Host "🧴 Testing Single Product Classification..." -ForegroundColor Green
$singleProductData = @{
    source = "google_sheets"
    total_products = 1
    products = @(
        @{
            Product_Name = "Hydrating Face Cream"
            Price = "199"
            Skin_Type = "Dry"
            Brand = "TestBrand"
        }
    )
} | ConvertTo-Json -Depth 10

try {
    $response = Invoke-WebRequest -Uri "$NgrokUrl/api/products/classify" -Method POST -Body $singleProductData -ContentType "application/json"
    Write-Host "✅ Status: $($response.StatusCode)" -ForegroundColor Green
    $responseObj = $response.Content | ConvertFrom-Json
    Write-Host "📄 Processed: $($responseObj.processed_count) products" -ForegroundColor White
    Write-Host "📄 Status: $($responseObj.status)" -ForegroundColor White
} catch {
    Write-Host "❌ Single product test failed: $($_.Exception.Message)" -ForegroundColor Red
}
Write-Host ""

# Test 3: Multiple Products
Write-Host "🧴🧴 Testing Multiple Products..." -ForegroundColor Green
$multipleProductData = @{
    source = "google_sheets"
    total_products = 2
    products = @(
        @{
            Product_Name = "Hydrating Face Cream"
            Price = "199"
            Skin_Type = "Dry"
            Brand = "TestBrand"
        },
        @{
            Product_Name = "Oil Control Gel"
            Price = "150"
            Skin_Type = "Oily"
            Brand = "TestBrand2"
        }
    )
    metadata = @{
        workflow_id = "test-123"
        execution_id = "exec-456"
    }
} | ConvertTo-Json -Depth 10

try {
    $response = Invoke-WebRequest -Uri "$NgrokUrl/api/products/classify" -Method POST -Body $multipleProductData -ContentType "application/json"
    Write-Host "✅ Status: $($response.StatusCode)" -ForegroundColor Green
    $responseObj = $response.Content | ConvertFrom-Json
    Write-Host "📄 Processed: $($responseObj.processed_count) products" -ForegroundColor White
    Write-Host "📄 Status: $($responseObj.status)" -ForegroundColor White
    Write-Host "📄 Products:" -ForegroundColor White
    foreach ($product in $responseObj.processed_products) {
        Write-Host "   - $($product.Product_Name): $($product.price_category)" -ForegroundColor Cyan
    }
} catch {
    Write-Host "❌ Multiple products test failed: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "     TESTING COMPLETE" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
