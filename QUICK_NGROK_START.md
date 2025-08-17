# 🚀 Quick Ngrok Setup Guide

## ✅ Current Status
- **Ngrok Version**: 3.26.0 (Latest) ✅
- **Flask Server**: Running on port 5000 ✅ 
- **Ngrok Tunnel**: Starting/Ready ✅

## 🎯 Get Your API URL (3 Steps)

### Step 1: Open Ngrok Dashboard
Open your browser and go to: **http://localhost:4040**

### Step 2: Copy the HTTPS URL
Look for the "Forwarding" line that shows:
```
https://abc123-def456.ngrok.io -> http://localhost:5000
```
Copy the **HTTPS URL** (e.g., `https://abc123-def456.ngrok.io`)

### Step 3: Test Your API
Replace `YOUR_NGROK_URL` with the URL you copied:

**Health Check:**
```bash
curl -X GET "YOUR_NGROK_URL/api/health"
```

**Product Classification:**
```bash
curl -X POST "YOUR_NGROK_URL/api/products/classify" \
  -H "Content-Type: application/json" \
  -d '{"source":"google_sheets","total_products":1,"products":[{"Product_Name":"Hydrating Cream","Price":"199","Skin_Type":"Dry","Brand":"Test"}]}'
```

## 🛠️ Alternative Methods

### Method 1: Simple Batch Script
```bash
./run_ngrok.bat
```
Then look for the "Forwarding" line in the terminal output.

### Method 2: PowerShell Script
```powershell
.\setup_ngrok_simple.ps1
```

### Method 3: Manual Command
```bash
.\ngrok.exe http 5000
```

## 🧪 Test Scripts Available

### PowerShell Testing
```powershell
.\test_api.ps1 YOUR_NGROK_URL
```

### Batch/Curl Testing  
```bash
test_api_curl.bat YOUR_NGROK_URL
```

## 📋 Your API Endpoints

Once you have your ngrok URL, your endpoints are:

| Endpoint | URL | Method |
|----------|-----|---------|
| Health Check | `YOUR_NGROK_URL/api/health` | GET |
| Product Classification | `YOUR_NGROK_URL/api/products/classify` | POST |
| Statistics | `YOUR_NGROK_URL/api/stats` | GET |
| Clear Data | `YOUR_NGROK_URL/api/clear` | POST |

## 🔧 Management Commands

### Restart Everything
```bash
# 1. Stop ngrok (Ctrl+C in ngrok window)
# 2. Restart Flask server if needed
python scripts/mock_external_app.py --host 0.0.0.0 --port 5000

# 3. Start ngrok
.\ngrok.exe http 5000
```

### Add Authentication (Optional)
```powershell
.\ngrok.exe config add-authtoken YOUR_TOKEN_HERE
```
Get token from: https://dashboard.ngrok.com/get-started/your-authtoken

## ⚡ Quick Test (Copy & Paste Ready)

Replace `https://your-ngrok-url.ngrok.io` with your actual URL:

```bash
# Health Check
curl -X GET "https://your-ngrok-url.ngrok.io/api/health"

# Single Product Test
curl -X POST "https://your-ngrok-url.ngrok.io/api/products/classify" -H "Content-Type: application/json" -d '{"source":"google_sheets","total_products":1,"products":[{"Product_Name":"Moisturizer","Price":"199","Skin_Type":"Dry","Brand":"TestBrand"}]}'
```

## 🎉 Ready to Use!

Your ngrok tunnel is now running and ready to receive data from Google Sheets!

1. **Copy your HTTPS URL** from http://localhost:4040
2. **Use it in your Google Sheets workflow** as the HTTP endpoint
3. **Test it** with the curl commands above

## 📞 Troubleshooting

**Ngrok not working?**
- Check: http://localhost:4040
- Restart: `.\ngrok.exe http 5000`

**Flask server stopped?**
- Restart: `python scripts/mock_external_app.py --host 0.0.0.0 --port 5000`

**Need new URL?**  
- Each time you restart ngrok, you get a new URL
- Always check http://localhost:4040 for the current URL
