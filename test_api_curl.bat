@echo off
setlocal EnableDelayedExpansion

if "%1"=="" (
    echo Usage: test_api_curl.bat [NGROK_URL]
    echo Example: test_api_curl.bat https://abc123.ngrok.io
    echo.
    echo Get your ngrok URL by running: run_ngrok.bat
    echo Or check: http://localhost:4040
    pause
    exit /b 1
)

set NGROK_URL=%1

echo ========================================
echo     API TESTING WITH CURL
echo ========================================
echo.
echo Testing API at: %NGROK_URL%
echo.

REM Test 1: Health Check
echo 🏥 Testing Health Check...
echo curl -X GET "%NGROK_URL%/api/health"
curl -X GET "%NGROK_URL%/api/health"
echo.
echo.

REM Test 2: Sample Product Classification
echo 🧴 Testing Product Classification...
echo.
echo curl -X POST "%NGROK_URL%/api/products/classify" ^
echo   -H "Content-Type: application/json" ^
echo   -d "{\"source\":\"google_sheets\",\"total_products\":1,\"products\":[{\"Product_Name\":\"Hydrating Face Cream\",\"Price\":\"199\",\"Skin_Type\":\"Dry\",\"Brand\":\"TestBrand\"}]}"

curl -X POST "%NGROK_URL%/api/products/classify" ^
  -H "Content-Type: application/json" ^
  -d "{\"source\":\"google_sheets\",\"total_products\":1,\"products\":[{\"Product_Name\":\"Hydrating Face Cream\",\"Price\":\"199\",\"Skin_Type\":\"Dry\",\"Brand\":\"TestBrand\"}]}"
echo.
echo.

REM Test 3: Multiple Products
echo 🧴🧴 Testing Multiple Products...
echo.
curl -X POST "%NGROK_URL%/api/products/classify" ^
  -H "Content-Type: application/json" ^
  -d "{\"source\":\"google_sheets\",\"total_products\":2,\"products\":[{\"Product_Name\":\"Hydrating Face Cream\",\"Price\":\"199\",\"Skin_Type\":\"Dry\",\"Brand\":\"TestBrand\"},{\"Product_Name\":\"Oil Control Gel\",\"Price\":\"150\",\"Skin_Type\":\"Oily\",\"Brand\":\"TestBrand2\"}],\"metadata\":{\"workflow_id\":\"test-123\",\"execution_id\":\"exec-456\"}}"
echo.
echo.

echo ========================================
echo     TESTING COMPLETE
echo ========================================
pause
