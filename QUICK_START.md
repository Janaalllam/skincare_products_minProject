# 🚀 QUICK START - Get Your Workflow Running in 15 Minutes!

## 📥 **Step 1: Install Required Software (5 minutes)**

**Download and install these (in order):**

1. **Python** → [Download here](https://python.org/downloads/) 
   - ✅ **IMPORTANT:** Check "Add Python to PATH" during installation

2. **Node.js** → [Download here](https://nodejs.org/en/download/)
   - Choose the LTS version

## ⚙️ **Step 2: Run Auto Setup (2 minutes)**

1. **Double-click:** `setup_windows.bat`
2. **Wait** for it to complete (installs everything automatically)
3. **Done!** ✅

## 📊 **Step 3: Create Google Sheet (3 minutes)**

1. **Go to:** [Google Sheets](https://sheets.google.com)
2. **Create new sheet** named "Skincare Products"
3. **Import data:** Upload the `google_sheet_template.csv` file I created for you
4. **Copy your Sheet ID** from the URL: `https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit`

## 🔑 **Step 4: Set up Google API (5 minutes)**

1. **Go to:** [Google Cloud Console](https://console.cloud.google.com)
2. **Create project** (if you don't have one)
3. **Enable API:** Search "Google Sheets API" → Enable it
4. **Create credentials:** Credentials → Create → OAuth client ID → Desktop app
5. **Download** the JSON file

## 🎯 **Step 5: Start Everything & Test (2 minutes)**

1. **Double-click:** `start_test_environment.bat`
2. **Wait** for it to open n8n and mock server
3. **Go to:** http://localhost:5678 in your browser
4. **Import workflow:** Click "Import from file" → Select `workflows\google_sheets_to_http_workflow.json`

## 🔧 **Step 6: Configure & Run**

**In n8n interface:**

1. **Click** "Read Google Sheets" node
   - Add your Google OAuth credentials
   - Enter your Sheet ID
   - Set range: `A:E`

2. **Click** "Send to External App" node
   - URL should be: `http://localhost:5000/api/products/classify`
   - Headers are already set correctly

3. **Click** "Test workflow" button

## ✅ **Success! Your workflow should:**

- ✅ Read data from your Google Sheet
- ✅ Send it to the mock server via HTTP
- ✅ Show "Execution successful" in n8n
- ✅ Display received data at: http://localhost:5000/api/stats

## 🔄 **Replace Mock with Your Real App**

When ready to use your actual external app:

1. **Change URL** in "Send to External App" node from:
   - `http://localhost:5000/api/products/classify`
   - **TO:** `https://your-actual-app.com/api/your-endpoint`

2. **Add authentication** if needed:
   - Authorization header: `Bearer YOUR_API_KEY`

## 📱 **Your App Should Expect This JSON:**

```json
{
  "source": "google_sheets",
  "timestamp": "2025-08-16T19:02:28.000Z",
  "total_products": 10,
  "products": [
    {
      "Product_ID": 1,
      "Product_Name": "Hydrating Cream",
      "Skin_Type": "Dry",
      "Price": 200,
      "Brand": "GlowCare"
    }
    // ... more products
  ],
  "metadata": {
    "sheet_read_time": "2025-08-16T19:02:28.000Z",
    "workflow_id": "workflow-123",
    "execution_id": "exec-456"
  }
}
```

## 🆘 **If Something Goes Wrong:**

**Python not found?**
- Reinstall Python, check "Add to PATH" ✅

**n8n won't start?**
- Make sure Node.js is installed first

**Google Sheets won't connect?**
- Double-check your Sheet ID
- Make sure Google Sheets API is enabled
- Verify OAuth credentials

**Need help?**
- Check the detailed guide: `GOOGLE_SHEETS_TO_HTTP_SETUP.md`

---

## 🎯 **Files You Need:**

- ✅ `setup_windows.bat` - Auto setup everything
- ✅ `start_test_environment.bat` - Start n8n + mock server  
- ✅ `workflows\google_sheets_to_http_workflow.json` - Import this into n8n
- ✅ `google_sheet_template.csv` - Upload this to Google Sheets
- ✅ `GOOGLE_SHEETS_TO_HTTP_SETUP.md` - Detailed guide

**Total time: ~15 minutes** ⏱️
