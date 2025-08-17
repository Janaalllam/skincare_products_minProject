# 📥 STEP 1: Install Python and Node.js (Detailed Guide)

## Current Status:
❌ Python: Not installed  
❌ Node.js: Not installed

---

## 🐍 **Install Python (5 minutes)**

### **Option A: Install from Python.org (Recommended)**

1. **Open your browser** and go to: **https://python.org/downloads/**

2. **You'll see a big yellow button** that says **"Download Python 3.12.x"**
   - Click this button to download the latest version

3. **Find the downloaded file** in your Downloads folder
   - Usually named something like: `python-3.12.1-amd64.exe`

4. **Right-click** the file and choose **"Run as administrator"**

5. **CRITICAL STEP** - In the installation window:
   - ✅ **CHECK the box** at the bottom that says **"Add Python to PATH"**
   - This is VERY important - don't skip this!

6. **Click "Install Now"** (the big button)

7. **Wait** for installation to complete (2-3 minutes)

8. **Test installation:**
   - Press `Win + R`
   - Type `cmd` and press Enter
   - Type `python --version` and press Enter
   - You should see something like: `Python 3.12.1`

### **Option B: Install from Microsoft Store (Easier)**

1. **Press `Win + S`** to open search
2. **Type:** "Microsoft Store" and open it
3. **Search for:** "Python"
4. **Install:** "Python 3.12" (or latest version)
5. **Wait** for installation
6. **Test:** Open Command Prompt and type `python --version`

---

## 🟢 **Install Node.js (3 minutes)**

1. **Open your browser** and go to: **https://nodejs.org/**

2. **You'll see two download buttons:**
   - Choose the **"LTS"** version (left button) - this is the stable version
   - Click the button to download

3. **Find the downloaded file** in your Downloads folder
   - Usually named: `node-v20.x.x-x64.msi`

4. **Double-click** the file to start installation

5. **Installation wizard:**
   - Click **"Next"** through all screens
   - Accept the license agreement
   - Keep all default settings
   - Click **"Install"**

6. **Wait** for installation (2-3 minutes)

7. **Test installation:**
   - Open Command Prompt (or restart if already open)
   - Type `node --version` and press Enter
   - You should see something like: `v20.11.0`

---

## ✅ **Verify Everything is Working**

After both installations, **open a new Command Prompt** and run these commands:

```cmd
python --version
node --version
npm --version
```

**You should see output like:**
```
Python 3.12.1
v20.11.0
10.2.4
```

---

## 🚨 **Troubleshooting**

### **"Python not found" after installation:**
1. **Restart your computer**
2. **Try again** - sometimes PATH changes need a reboot
3. **If still not working:**
   - Uninstall Python
   - Reinstall with "Add to PATH" checked ✅

### **"Node not found" after installation:**
1. **Close and reopen** Command Prompt
2. **Restart your computer**
3. **Try the command again**

### **Still having issues?**
- Try installing Python from Microsoft Store instead
- Make sure you're running Command Prompt as Administrator
- Restart your computer after installations

---

## 📋 **What These Do:**

**Python:** 
- Runs our classification scripts
- Powers the mock server for testing
- Required for data processing

**Node.js:** 
- Required to run n8n
- Comes with npm (package manager)
- Needed for the workflow automation

---

## ▶️ **Next Steps:**

Once you see version numbers for both Python and Node.js:

1. **Come back to this chat** and let me know they're installed
2. **I'll help you** run the automated setup script (Step 2)
3. **We'll continue** with the workflow setup

---

## 🔧 **Quick Install Commands (Alternative)**

If you have Windows Package Manager (winget), you can install both with these commands:

```cmd
winget install Python.Python.3.12
winget install OpenJS.NodeJS
```

Then restart your Command Prompt and test with `python --version` and `node --version`.
