# 🔧 Manual n8n Cloud Workflow Setup

## 🎯 **Alternative: Create Workflow Manually (Easier)**

Since import isn't working, let's create the workflow step by step in n8n Cloud:

### **Step 1: Create New Workflow**
1. In n8n Cloud dashboard, click **"Create workflow"**
2. **Name it:** "Google Sheets to HTTP"

### **Step 2: Add Schedule Trigger**
1. **Click the "+" button** to add first node
2. **Search for:** "Schedule Trigger"
3. **Click** on "Schedule Trigger"
4. **Configure:**
   - **Interval:** Every 1 hour (or your preference)
   - Click **"Save"**

### **Step 3: Add Google Sheets Node**
1. **Click the "+" button** after Schedule Trigger
2. **Search for:** "Google Sheets"
3. **Click** on "Google Sheets"
4. **Configure:**
   - **Operation:** Read
   - **Document ID:** Your Google Sheet ID
   - **Sheet Name:** Sheet1
   - **Range:** A:E
   - **Options:** Check "First row contains headers"
   - **Credentials:** Create new Google Sheets OAuth2 credential
   - Click **"Save"**

### **Step 4: Add Code Node (Format Data)**
1. **Click the "+" button** after Google Sheets
2. **Search for:** "Code"
3. **Click** on "Code" node
4. **Paste this JavaScript code:**

```javascript
// Process Google Sheets data and format for HTTP request
const sheetsData = $input.all();
const products = [];

// Process each row from Google Sheets
for (const item of sheetsData) {
  const product = {
    Product_ID: item.json.Product_ID || item.json.product_id,
    Product_Name: item.json.Product_Name || item.json.product_name || '',
    Skin_Type: item.json.Skin_Type || item.json.skin_type || '',
    Price: parseFloat(item.json.Price || item.json.price || 0),
    Brand: item.json.Brand || item.json.brand || ''
  };
  
  // Only add valid products (with at least Product_ID and Product_Name)
  if (product.Product_ID && product.Product_Name) {
    products.push(product);
  }
}

// Create the payload for the external app
const payload = {
  source: 'n8n_cloud_google_sheets',
  timestamp: new Date().toISOString(),
  total_products: products.length,
  products: products,
  metadata: {
    sheet_read_time: new Date().toISOString(),
    workflow_id: $workflow.id,
    execution_id: $execution.id,
    n8n_cloud: true
  }
};

console.log(`Prepared ${products.length} products for HTTP request`);

return { json: payload };
```

5. Click **"Save"**

### **Step 5: Add HTTP Request Node**
1. **Click the "+" button** after Code node
2. **Search for:** "HTTP Request"
3. **Click** on "HTTP Request"
4. **Configure:**
   - **Method:** POST
   - **URL:** Your external app URL (e.g., `https://your-app.com/api/products`)
   - **Body Content Type:** JSON
   - **Body:** `{{ $json }}`
   - **Headers:**
     - Content-Type: application/json
     - X-Source: n8n-cloud-google-sheets
   - Click **"Save"**

### **Step 6: Test the Workflow**
1. **Click "Test workflow"** button at bottom
2. **Watch the execution**
3. **Each node should turn green if successful**

## 🔧 **Alternative Import Methods**

### **Method 1: Copy-Paste JSON**
1. **Create new workflow** in n8n Cloud
2. **Switch to "Code" view** (if available)
3. **Copy the entire contents** of `n8n_cloud_workflow.json`
4. **Paste and save**

### **Method 2: Recreate Step by Step**
Follow the manual setup above - it's actually easier and you learn the workflow!

### **Method 3: Simple Version**
Create a minimal workflow with just:
1. **Schedule Trigger** → 
2. **Google Sheets** → 
3. **HTTP Request**

## 🎯 **Simplified Workflow (Minimal)**

If all else fails, create this super simple version:

### **Nodes:**
1. **Manual Trigger** (for testing)
2. **Google Sheets** (read your data)  
3. **HTTP Request** (send to your app)

### **Configuration:**

**Google Sheets Node:**
- Operation: Read
- Document ID: YOUR_SHEET_ID
- Sheet Name: Sheet1
- Range: A:E
- Headers: ✓ First row contains headers

**HTTP Request Node:**
- Method: POST  
- URL: https://your-external-app.com/api/endpoint
- Body: `{{ $json }}`
- Headers: Content-Type: application/json

## 🚨 **What's the exact error you're seeing?**

Tell me:
1. **What happens** when you try to import?
2. **Are you in the right place** in n8n Cloud?
3. **What does the screen look like?**
4. **Any error messages?**

I can provide more specific help once I know what's going wrong!
