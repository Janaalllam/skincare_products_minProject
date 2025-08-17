# Google Sheets to HTTP Workflow Setup Guide

This guide explains how to set up the n8n workflow that reads data from Google Sheets and sends it to an external application via HTTP requests.

## 📋 Overview

**Workflow Flow:**
```
Google Sheets → n8n Reads Data → Format for HTTP → Send to External App → Log Results
```

**What it does:**
1. Reads skincare product data from Google Sheets
2. Formats the data for HTTP transmission
3. Sends data to your external application via POST request
4. Handles success/error responses
5. Logs execution results to Supabase

## 🛠️ Prerequisites

- **n8n installed and running**
- **Google Sheets API access**
- **External application with HTTP endpoint**
- **Supabase account** (for logging)
- **Python 3.8+** (for testing tools)

## 🚀 Quick Start

### 1. Install Dependencies

```bash
# Install Python dependencies (includes Flask for mock server)
pip install -r requirements.txt

# Or install Flask separately for mock server
pip install Flask>=2.3.0
```

### 2. Set Up Google Sheets

#### Create Sample Sheet
1. Create a new Google Sheet
2. Add headers in row 1: `Product_ID`, `Product_Name`, `Skin_Type`, `Price`, `Brand`
3. Add sample data:

| Product_ID | Product_Name | Skin_Type | Price | Brand |
|------------|--------------|-----------|-------|-------|
| 1 | Hydrating Cream | Dry | 200 | GlowCare |
| 2 | Oil Control Gel | Oily | 180 | PureSkin |
| 3 | SPF 50 Sunscreen | Combination | 250 | SunShield |

4. Note your Google Sheet ID from the URL:
   `https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit`

#### Set Up Google Sheets API
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable Google Sheets API
4. Create credentials (OAuth 2.0 or Service Account)
5. Download credentials JSON file

### 3. Configure n8n Workflow

#### Import Workflow
1. Open n8n in browser (`http://localhost:5678`)
2. Import `workflows/google_sheets_to_http_workflow.json`

#### Configure Nodes

**Google Sheets Node:**
- Set your Google Sheet ID
- Configure OAuth2 credentials
- Set range to `A:E` (or adjust for your data)

**HTTP Request Node:**
- URL: `https://your-external-app.com/api/products/classify`
- Method: `POST`
- Headers:
  - `Content-Type: application/json`
  - `Authorization: Bearer YOUR_API_KEY` (if needed)
  - `X-Source: n8n-google-sheets`

**Supabase Node (optional):**
- Configure your Supabase credentials for logging

### 4. Test with Mock Server

For testing, use the included mock external app:

```bash
# Start mock server
python scripts/mock_external_app.py --port 5000

# The server runs at: http://localhost:5000
# API endpoint: http://localhost:5000/api/products/classify
```

Update your n8n HTTP Request node URL to: `http://localhost:5000/api/products/classify`

### 5. Run Complete Test

```bash
# Test the entire workflow
python scripts/test_sheets_to_http.py --start-mock --wait-time 30

# Or if mock server is already running
python scripts/test_sheets_to_http.py --mock-host localhost --mock-port 5000
```

## 📡 External App Integration

### Expected HTTP Request Format

Your external app should expect POST requests with this JSON structure:

```json
{
  "source": "google_sheets",
  "timestamp": "2025-08-16T18:54:28.000Z",
  "total_products": 5,
  "products": [
    {
      "Product_ID": 1,
      "Product_Name": "Hydrating Cream",
      "Skin_Type": "Dry", 
      "Price": 200,
      "Brand": "GlowCare"
    }
  ],
  "metadata": {
    "sheet_read_time": "2025-08-16T18:54:28.000Z",
    "workflow_id": "workflow-123",
    "execution_id": "exec-456"
  }
}
```

### Expected HTTP Response Format

Your app should respond with:

**Success Response (200):**
```json
{
  "status": "success",
  "message": "Products processed successfully",
  "processed_count": 5,
  "processing_details": {
    "classification_results": [...],
    "processing_time_ms": 1500
  }
}
```

**Error Response (400/500):**
```json
{
  "status": "error", 
  "message": "Error description",
  "error_code": "VALIDATION_ERROR",
  "details": {...}
}
```

## 🔧 Configuration Options

### Environment Variables

Update your `.env` file:

```env
# External App Configuration  
EXTERNAL_APP_API_KEY=your-api-key-here
EXTERNAL_APP_URL=https://your-app.com/api/products/classify

# Google Sheets Configuration
GOOGLE_SHEETS_CLIENT_ID=your-client-id
GOOGLE_SHEETS_CLIENT_SECRET=your-client-secret
GOOGLE_SHEETS_REFRESH_TOKEN=your-refresh-token

# Supabase (for logging)
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_ANON_KEY=your-anon-key
```

### n8n Workflow Settings

You can customize the workflow by modifying:

**Google Sheets Range:** Change from `A:E` to include more columns
**HTTP Timeout:** Adjust timeout in HTTP Request node (default: 30 seconds)
**Error Handling:** Modify error response handling logic
**Logging:** Enable/disable Supabase logging

## 🔄 Scheduling & Triggers

### Manual Execution
Execute the workflow manually from n8n interface

### Scheduled Execution
Add a Schedule Trigger node:
1. Add "Schedule Trigger" as first node
2. Configure frequency (e.g., every hour, daily)
3. Connect to "Read Google Sheets" node

### Webhook Trigger
Add a Webhook Trigger for external triggering:
1. Add "Webhook" node as first node  
2. Configure webhook path
3. Connect to "Read Google Sheets" node

## 📊 Monitoring & Logging

### n8n Execution Logs
- Check execution history in n8n interface
- View detailed node execution data
- Monitor success/failure rates

### Mock Server Monitoring
```bash
# Check server health
curl http://localhost:5000/api/health

# Get request statistics  
curl http://localhost:5000/api/stats

# Get all received data
curl http://localhost:5000/api/data
```

### Supabase Logs
Query the `processing_logs` table:
```sql
SELECT * FROM processing_logs 
WHERE source_type = 'google_sheets_to_http' 
ORDER BY execution_timestamp DESC;
```

## 🔍 Troubleshooting

### Common Issues

**1. Google Sheets Authentication Error**
- Verify OAuth2 credentials in n8n
- Check Google Sheets API is enabled
- Ensure correct sheet ID and permissions

**2. HTTP Request Fails**
- Verify external app URL is accessible
- Check authentication headers
- Confirm external app accepts JSON POST requests

**3. No Data Found**
- Verify Google Sheet has data in specified range
- Check column headers match expected format
- Ensure sheet permissions allow reading

**4. Timeout Errors**
- Increase HTTP request timeout
- Check external app response time
- Verify network connectivity

### Debug Steps

1. **Test Google Sheets Connection:**
   ```bash
   # Execute only Google Sheets node in n8n
   # Check if data is read correctly
   ```

2. **Test HTTP Request:**
   ```bash
   # Start mock server and test HTTP node
   python scripts/mock_external_app.py --debug
   ```

3. **Check n8n Logs:**
   ```bash
   # View n8n execution logs in interface
   # Look for error messages and stack traces
   ```

4. **Validate Data Format:**
   ```bash
   # Test with minimal dataset
   # Check JSON structure matches expectations
   ```

## 🔐 Security Considerations

### API Keys
- Store API keys in environment variables
- Use n8n credentials manager for sensitive data
- Rotate keys regularly

### Network Security
- Use HTTPS for external API calls
- Implement request rate limiting
- Add authentication headers

### Data Privacy
- Ensure Google Sheets contains no sensitive data
- Implement data encryption if required
- Follow data retention policies

## 📈 Performance Optimization

### Large Datasets
- Use batch processing for 1000+ products
- Implement pagination if external API has limits
- Consider splitting large sheets

### Request Optimization
- Use connection pooling
- Implement request retries with backoff
- Monitor response times

## 🤝 Support & Next Steps

### Getting Help
- Check n8n documentation
- Review Google Sheets API docs
- Test with mock server first

### Extending the Workflow
- Add data validation nodes
- Implement conditional routing
- Add notification nodes for errors
- Create dashboard for monitoring

---

**Ready to test?** Start with the mock server and gradually move to your actual external application!

```bash
# Quick test command
python scripts/test_sheets_to_http.py --start-mock --wait-time 30
```
