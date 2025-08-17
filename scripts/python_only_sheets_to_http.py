#!/usr/bin/env python3
"""
Python-Only Google Sheets to HTTP Sender
No n8n required - pure Python solution

This script:
1. Reads data from Google Sheets
2. Formats it for HTTP transmission
3. Sends it to your external app via HTTP POST
4. Handles responses and errors
"""

import json
import requests
import time
import argparse
import os
from datetime import datetime
from pathlib import Path

# Google Sheets API (simple approach)
try:
    import gspread
    from google.oauth2.service_account import Credentials
    GSPREAD_AVAILABLE = True
except ImportError:
    GSPREAD_AVAILABLE = False
    print("⚠️  Google Sheets libraries not installed. Install with: pip install gspread google-auth")

class SheetsToHttpSender:
    """Send Google Sheets data to external app via HTTP"""
    
    def __init__(self, credentials_file=None):
        self.credentials_file = credentials_file
        self.gc = None
        
    def setup_google_sheets(self, credentials_file):
        """Setup Google Sheets connection"""
        if not GSPREAD_AVAILABLE:
            raise ImportError("Google Sheets libraries not installed. Run: pip install gspread google-auth")
        
        if not os.path.exists(credentials_file):
            raise FileNotFoundError(f"Credentials file not found: {credentials_file}")
        
        # Define the scope
        scope = [
            "https://spreadsheets.google.com/feeds",
            "https://www.googleapis.com/auth/drive"
        ]
        
        # Load credentials
        creds = Credentials.from_service_account_file(credentials_file, scopes=scope)
        self.gc = gspread.authorize(creds)
        print("✅ Google Sheets connection established")
        
    def read_sheet_data(self, sheet_id, worksheet_name="Sheet1", range_name="A:E"):
        """Read data from Google Sheet"""
        if not self.gc:
            raise ValueError("Google Sheets not set up. Call setup_google_sheets() first.")
        
        try:
            # Open the sheet
            sheet = self.gc.open_by_key(sheet_id)
            worksheet = sheet.worksheet(worksheet_name)
            
            # Get all records (assumes first row is headers)
            records = worksheet.get_all_records()
            
            print(f"✅ Read {len(records)} rows from Google Sheets")
            return records
            
        except Exception as e:
            print(f"❌ Error reading Google Sheets: {e}")
            raise
    
    def format_data_for_http(self, sheet_data):
        """Format sheet data for HTTP transmission"""
        formatted_products = []
        
        for row in sheet_data:
            product = {
                "Product_ID": row.get('Product_ID') or row.get('product_id', ''),
                "Product_Name": row.get('Product_Name') or row.get('product_name', ''),
                "Skin_Type": row.get('Skin_Type') or row.get('skin_type', ''),
                "Price": float(row.get('Price', 0)) if row.get('Price') else 0,
                "Brand": row.get('Brand') or row.get('brand', '')
            }
            
            # Only include products with ID and Name
            if product['Product_ID'] and product['Product_Name']:
                formatted_products.append(product)
        
        payload = {
            "source": "python_google_sheets",
            "timestamp": datetime.now().isoformat(),
            "total_products": len(formatted_products),
            "products": formatted_products,
            "metadata": {
                "script_name": "python_only_sheets_to_http.py",
                "execution_time": datetime.now().isoformat(),
                "python_version": f"{os.sys.version_info.major}.{os.sys.version_info.minor}"
            }
        }
        
        return payload
    
    def send_to_external_app(self, data, app_url, api_key=None, timeout=30):
        """Send data to external app via HTTP POST"""
        headers = {
            "Content-Type": "application/json",
            "X-Source": "python-google-sheets",
            "User-Agent": "Python-Sheets-Sender/1.0"
        }
        
        # Add authorization if API key provided
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"
        
        try:
            print(f"🚀 Sending {data['total_products']} products to {app_url}")
            
            response = requests.post(
                app_url,
                json=data,
                headers=headers,
                timeout=timeout
            )
            
            print(f"📡 Response Status: {response.status_code}")
            print(f"⏱️  Response Time: {response.elapsed.total_seconds():.2f}s")
            
            if response.status_code == 200:
                print("✅ Data sent successfully!")
                return True, response.json() if response.headers.get('content-type', '').startswith('application/json') else response.text
            else:
                print(f"❌ Failed with status code: {response.status_code}")
                return False, response.text
                
        except requests.exceptions.Timeout:
            print("❌ Request timed out")
            return False, "Request timed out"
        except requests.exceptions.ConnectionError:
            print("❌ Connection error")
            return False, "Connection error"
        except Exception as e:
            print(f"❌ Error sending data: {e}")
            return False, str(e)
    
    def log_results(self, success, response_data, log_file="logs/python_sender.log"):
        """Log execution results"""
        log_dir = Path(log_file).parent
        log_dir.mkdir(exist_ok=True)
        
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "success": success,
            "response": response_data
        }
        
        try:
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry) + '\n')
            print(f"📝 Results logged to {log_file}")
        except Exception as e:
            print(f"⚠️  Could not write to log file: {e}")

def main():
    """Main function"""
    parser = argparse.ArgumentParser(description='Send Google Sheets data to external app via HTTP')
    parser.add_argument('--sheet-id', required=True, help='Google Sheet ID')
    parser.add_argument('--credentials', required=True, help='Path to Google service account credentials JSON file')
    parser.add_argument('--app-url', required=True, help='External app URL endpoint')
    parser.add_argument('--api-key', help='API key for external app (optional)')
    parser.add_argument('--worksheet', default='Sheet1', help='Worksheet name (default: Sheet1)')
    parser.add_argument('--range', default='A:E', help='Data range (default: A:E)')
    parser.add_argument('--timeout', type=int, default=30, help='HTTP request timeout (default: 30)')
    
    args = parser.parse_args()
    
    print("🐍 Python-Only Google Sheets to HTTP Sender")
    print("=" * 50)
    
    try:
        # Initialize sender
        sender = SheetsToHttpSender()
        
        # Setup Google Sheets
        sender.setup_google_sheets(args.credentials)
        
        # Read data from sheet
        sheet_data = sender.read_sheet_data(args.sheet_id, args.worksheet, args.range)
        
        if not sheet_data:
            print("⚠️  No data found in Google Sheet")
            return
        
        # Format data for HTTP
        http_data = sender.format_data_for_http(sheet_data)
        
        # Send to external app
        success, response = sender.send_to_external_app(
            http_data, 
            args.app_url, 
            args.api_key, 
            args.timeout
        )
        
        # Log results
        sender.log_results(success, response)
        
        # Print summary
        print("\n" + "=" * 50)
        print("📊 EXECUTION SUMMARY")
        print("=" * 50)
        print(f"Products processed: {http_data['total_products']}")
        print(f"Status: {'✅ Success' if success else '❌ Failed'}")
        print(f"Response: {response}")
        
        if success:
            print("\n🎉 Data successfully sent to external app!")
        else:
            print("\n❌ Failed to send data. Check the error above.")
            
    except Exception as e:
        print(f"\n❌ Script failed: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
