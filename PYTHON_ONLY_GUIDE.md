# 🐍 Python-Only Solution (No Node.js/n8n Required)

## ✅ **Yes! We can work without Node.js**

I've created a **pure Python solution** that does the same thing as the n8n workflow:

### **🔄 What it does:**
```
Google Sheets → Python Script → HTTP POST → Your External App
```

## 🚀 **Quick Setup (5 minutes)**

### **1. Run Python-Only Setup:**
```cmd
setup_python_only.bat
```

This will:
- ✅ Create Python virtual environment
- ✅ Install all necessary libraries (including Google Sheets)
- ✅ Set up directories and config files
- ✅ **No Node.js required!**

### **2. Set up Google Service Account (for Sheets access):**

**Option A: Service Account (Recommended for automation)**
1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create project → Enable Google Sheets API  
3. Create Service Account credentials
4. Download JSON file
5. Share your Google Sheet with the service account email

**Option B: OAuth (For personal use)**
- Use the same OAuth setup as before

## 📊 **Usage Examples**

### **Basic Usage:**
```cmd
# Activate Python environment
venv\Scripts\activate

# Send Google Sheets data to your app
python scripts\python_only_sheets_to_http.py ^
  --sheet-id "1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms" ^
  --credentials "path\to\credentials.json" ^
  --app-url "https://your-app.com/api/products"
```

### **Test with Mock Server:**
```cmd
# Terminal 1: Start mock server
python scripts\mock_external_app.py --port 5000

# Terminal 2: Send data to mock server
python scripts\python_only_sheets_to_http.py ^
  --sheet-id "YOUR_SHEET_ID" ^
  --credentials "credentials.json" ^
  --app-url "http://localhost:5000/api/products/classify"
```

### **Advanced Usage:**
```cmd
python scripts\python_only_sheets_to_http.py ^
  --sheet-id "YOUR_SHEET_ID" ^
  --credentials "credentials.json" ^
  --app-url "https://your-app.com/api/products" ^
  --api-key "YOUR_API_KEY" ^
  --worksheet "Products" ^
  --timeout 60
```

## 📋 **Command Line Options**

| Option | Description | Required |
|--------|-------------|----------|
| `--sheet-id` | Google Sheet ID from URL | ✅ Yes |
| `--credentials` | Path to Google credentials JSON | ✅ Yes |
| `--app-url` | Your external app endpoint URL | ✅ Yes |
| `--api-key` | API key for authentication | ❌ Optional |
| `--worksheet` | Sheet name (default: "Sheet1") | ❌ Optional |
| `--range` | Data range (default: "A:E") | ❌ Optional |
| `--timeout` | HTTP timeout in seconds (default: 30) | ❌ Optional |

## 🆚 **Python vs n8n Comparison**

| Feature | Python-Only | n8n Workflow |
|---------|-------------|--------------|
| **Setup** | ✅ Simpler (no Node.js) | ❌ More complex |
| **Visual Interface** | ❌ Command line only | ✅ Visual workflow |
| **Scheduling** | ❌ Manual or cron jobs | ✅ Built-in scheduler |
| **Error Handling** | ✅ Custom Python logic | ✅ Visual error nodes |
| **Flexibility** | ✅ Full Python power | ✅ Node-based flexibility |
| **Deployment** | ✅ Simple Python script | ❌ Requires n8n server |

## 🔧 **Scheduling (Optional)**

### **Windows Task Scheduler:**
1. Open Task Scheduler
2. Create Basic Task
3. Set trigger (daily, hourly, etc.)
4. Action: Start Program
5. Program: `C:\path\to\your\venv\Scripts\python.exe`
6. Arguments: `scripts\python_only_sheets_to_http.py --sheet-id YOUR_ID --credentials creds.json --app-url YOUR_URL`

### **Python Cron (Alternative):**
```python
# Add to a scheduler.py file
import schedule
import subprocess

def run_sheets_sender():
    subprocess.run([
        "python", "scripts/python_only_sheets_to_http.py",
        "--sheet-id", "YOUR_SHEET_ID",
        "--credentials", "credentials.json", 
        "--app-url", "https://your-app.com/api/products"
    ])

schedule.every().hour.do(run_sheets_sender)  # Run every hour
schedule.every().day.at("09:00").do(run_sheets_sender)  # Run at 9 AM daily

while True:
    schedule.run_pending()
    time.sleep(60)
```

## 📝 **Logging & Monitoring**

The script automatically logs to `logs/python_sender.log`:

```json
{"timestamp": "2025-08-16T20:47:58", "success": true, "response": {...}}
```

**Check logs:**
```cmd
type logs\python_sender.log
```

## 🎯 **Next Steps**

1. **Run the Python-only setup:** `setup_python_only.bat`
2. **Create Google Service Account** and download credentials
3. **Test with mock server** first
4. **Switch to your real app** URL when ready
5. **Set up scheduling** if you want automation

## 📞 **Your Choice:**

**Option 1: Python-Only** (Simpler, no Node.js needed)
- ✅ Works with just Python
- ✅ Easier to set up and deploy
- ✅ Full control over the code

**Option 2: Install Node.js + n8n** (More powerful)
- ✅ Visual workflow interface
- ✅ Built-in scheduling and monitoring
- ✅ Easier to modify workflows

**Which would you prefer?**
