# Ngrok API Setup & Testing Guide

## 📋 Overview
This setup allows you to expose your local Flask API server to the internet using ngrok, enabling you to:
- Send data from Google Sheets to your API via HTTP requests
- Classify skincare product data before inserting into Supabase
- Test your workflow remotely

## 🚀 Quick Start

### Step 1: Start the Flask Server
The Flask server should already be running on port 5000. If not, run:
```bash
python scripts/mock_external_app.py --host 0.0.0.0 --port 5000
```

### Step 2: Start Ngrok Tunnel
Run the ngrok setup script:
```bash
./run_ngrok.bat
```

Look for the **Forwarding** line in the output, for example:
```
Forwarding  https://abc123.ngrok.io -> http://localhost:5000
```

Copy the HTTPS URL (e.g., `https://abc123.ngrok.io`) - this is your public API endpoint!

### Step 3: Test Your API
#### Option A: Using PowerShell
```powershell
.\test_api.ps1 https://your-ngrok-url.ngrok.io
```

#### Option B: Using Batch Script with curl
```bash
test_api_curl.bat https://your-ngrok-url.ngrok.io
```

## 🔗 API Endpoints

Once ngrok is running, your API endpoints will be:

### Health Check
```bash
GET https://your-ngrok-url.ngrok.io/api/health
```

### Product Classification (Main Endpoint)
```bash
POST https://your-ngrok-url.ngrok.io/api/products/classify
```

## 📝 Sample API Requests

### Health Check
```bash
curl -X GET "https://your-ngrok-url.ngrok.io/api/health"
```

### Single Product Classification
```bash
curl -X POST "https://your-ngrok-url.ngrok.io/api/products/classify" \
  -H "Content-Type: application/json" \
  -d '{
    "source": "google_sheets",
    "total_products": 1,
    "products": [{
      "Product_Name": "Hydrating Face Cream",
      "Price": "199",
      "Skin_Type": "Dry",
      "Brand": "TestBrand"
    }]
  }'
```

### Multiple Products
```bash
curl -X POST "https://your-ngrok-url.ngrok.io/api/products/classify" \
  -H "Content-Type: application/json" \
  -d '{
    "source": "google_sheets",
    "total_products": 2,
    "products": [
      {
        "Product_Name": "Hydrating Face Cream",
        "Price": "199",
        "Skin_Type": "Dry",
        "Brand": "TestBrand"
      },
      {
        "Product_Name": "Oil Control Gel",
        "Price": "150",
        "Skin_Type": "Oily",
        "Brand": "TestBrand2"
      }
    ],
    "metadata": {
      "workflow_id": "test-123",
      "execution_id": "exec-456"
    }
  }'
```

## 🔧 Management

### View Ngrok Dashboard
Visit: http://localhost:4040

### Stop Services
- **Flask Server**: Press Ctrl+C in the server window
- **Ngrok**: Press Ctrl+C in the ngrok window

### Restart Everything
1. Restart Flask server: `python scripts/mock_external_app.py --host 0.0.0.0 --port 5000`
2. Restart ngrok: `./run_ngrok.bat`
3. Get new ngrok URL and update your Google Sheets workflow

## 📊 Expected Response Format

The API returns responses in this format:

```json
{
  "status": "success",
  "message": "Products processed successfully",
  "received_at": "2025-08-17T02:30:00.000000",
  "source": "google_sheets",
  "original_count": 2,
  "processed_count": 2,
  "processing_details": {
    "workflow_id": "test-123",
    "execution_id": "exec-456"
  },
  "processed_products": [
    {
      "Product_Name": "Hydrating Face Cream",
      "Price": "199",
      "Skin_Type": "Dry",
      "Brand": "TestBrand",
      "processed_at": "2025-08-17T02:30:00.000000",
      "classification_status": "processed",
      "price_category": "mid-range",
      "product_type": "moisturizer",
      "skin_match": "dry"
    }
  ]
}
```

## 🔄 Integration with Google Sheets

Use your ngrok URL in your Google Sheets to HTTP workflow:
1. In your n8n workflow or Google Apps Script
2. Set the HTTP endpoint to: `https://your-ngrok-url.ngrok.io/api/products/classify`
3. Send POST requests with your product data
4. The API will classify and process the data before sending to Supabase

## ⚠️ Important Notes

- **Ngrok URL changes**: Each time you restart ngrok, you get a new URL
- **Free ngrok limitations**: 
  - Session timeout after 2 hours
  - URL changes on restart
  - Limited concurrent connections
- **Security**: Don't expose sensitive data through the free ngrok tunnel in production

## 🐛 Troubleshooting

### Flask server not responding
```bash
# Check if server is running
curl http://localhost:5000/api/health

# If not running, start it
python scripts/mock_external_app.py --host 0.0.0.0 --port 5000
```

### Ngrok tunnel not working
1. Check if ngrok is running: visit http://localhost:4040
2. Restart ngrok: `./run_ngrok.bat`
3. Get the new URL from the forwarding line

### API returning errors
1. Check the Flask server console for error messages
2. Ensure your JSON payload is properly formatted
3. Verify Content-Type header is set to application/json
