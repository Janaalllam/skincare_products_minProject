#!/usr/bin/env python3
"""
Google Sheets to HTTP Workflow Tester

This script helps test the complete workflow:
1. Populates a Google Sheet with sample data
2. Triggers the n8n workflow 
3. Monitors the mock external app for received data
4. Provides comprehensive testing results

Note: Requires Google Sheets API credentials
"""

import json
import requests
import time
import argparse
from pathlib import Path
import subprocess
import threading

def check_mock_server(host="localhost", port=5000, timeout=5):
    """Check if the mock server is running"""
    try:
        response = requests.get(f"http://{host}:{port}/api/health", timeout=timeout)
        return response.status_code == 200
    except:
        return False

def start_mock_server(host="localhost", port=5000):
    """Start the mock server in a separate process"""
    print(f"🚀 Starting mock server on {host}:{port}...")
    
    # Start the mock server
    process = subprocess.Popen([
        "python", "scripts/mock_external_app.py",
        "--host", host,
        "--port", str(port)
    ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    # Wait for server to start
    for i in range(10):  # Try for 10 seconds
        if check_mock_server(host, port):
            print(f"✅ Mock server started successfully")
            return process
        time.sleep(1)
    
    print("❌ Failed to start mock server")
    process.terminate()
    return None

def trigger_n8n_workflow(webhook_url):
    """Trigger the n8n workflow (if using webhook trigger)"""
    try:
        # Simple trigger - actual workflow reads from Google Sheets
        trigger_data = {
            "trigger": "manual",
            "timestamp": time.time()
        }
        
        response = requests.post(webhook_url, json=trigger_data, timeout=30)
        
        if response.status_code == 200:
            print(f"✅ Workflow triggered successfully")
            return True, response.json()
        else:
            print(f"❌ Failed to trigger workflow: {response.status_code}")
            return False, response.text
            
    except Exception as e:
        print(f"❌ Error triggering workflow: {e}")
        return False, str(e)

def check_mock_server_data(host="localhost", port=5000, timeout=10):
    """Check if the mock server received any data"""
    try:
        response = requests.get(f"http://{host}:{port}/api/stats", timeout=5)
        
        if response.status_code == 200:
            stats = response.json()
            return stats.get('total_requests', 0) > 0, stats
        else:
            return False, {"error": f"Status code: {response.status_code}"}
            
    except Exception as e:
        return False, {"error": str(e)}

def get_mock_server_data(host="localhost", port=5000):
    """Get all data received by the mock server"""
    try:
        response = requests.get(f"http://{host}:{port}/api/data", timeout=5)
        
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, {"error": f"Status code: {response.status_code}"}
            
    except Exception as e:
        return False, {"error": str(e)}

def display_test_results(mock_data):
    """Display comprehensive test results"""
    print("\n" + "="*60)
    print("📊 TEST RESULTS")
    print("="*60)
    
    if not mock_data or 'entries' not in mock_data:
        print("❌ No data received by mock server")
        return
    
    entries = mock_data['entries']
    print(f"📨 Total requests received: {len(entries)}")
    
    for i, entry in enumerate(entries, 1):
        print(f"\n📍 Request #{i}:")
        print(f"   ⏰ Timestamp: {entry['timestamp']}")
        print(f"   🔗 Source IP: {entry['source_ip']}")
        
        request_data = entry['request_data']
        print(f"   📦 Products sent: {request_data.get('total_products', 0)}")
        print(f"   📊 Source: {request_data.get('source', 'unknown')}")
        
        # Show sample products
        products = request_data.get('products', [])
        if products:
            print(f"   🧴 Sample product: {products[0].get('Product_Name', 'Unknown')}")
            if len(products) > 1:
                print(f"   📝 Other products: {[p.get('Product_Name', 'Unknown') for p in products[1:3]]}")
        
        response_data = entry['response_data']
        print(f"   ✅ Response status: {response_data.get('status', 'unknown')}")
        print(f"   🔄 Processed count: {response_data.get('processed_count', 0)}")

def main():
    """Main testing function"""
    parser = argparse.ArgumentParser(description='Test Google Sheets to HTTP workflow')
    parser.add_argument('--mock-host', default='localhost', help='Mock server host')
    parser.add_argument('--mock-port', type=int, default=5000, help='Mock server port')
    parser.add_argument('--n8n-webhook', help='n8n workflow webhook URL (if using webhook trigger)')
    parser.add_argument('--start-mock', action='store_true', help='Start mock server automatically')
    parser.add_argument('--wait-time', type=int, default=30, help='Time to wait for workflow execution (seconds)')
    
    args = parser.parse_args()
    
    print("🧪 Google Sheets to HTTP Workflow Tester")
    print("="*60)
    
    mock_process = None
    
    try:
        # Step 1: Check or start mock server
        if args.start_mock:
            if check_mock_server(args.mock_host, args.mock_port):
                print(f"⚠️  Mock server already running on {args.mock_host}:{args.mock_port}")
            else:
                mock_process = start_mock_server(args.mock_host, args.mock_port)
                if not mock_process:
                    print("❌ Failed to start mock server. Exiting.")
                    return
        else:
            if not check_mock_server(args.mock_host, args.mock_port):
                print(f"❌ Mock server not running on {args.mock_host}:{args.mock_port}")
                print("   Start it manually with: python scripts/mock_external_app.py")
                print("   Or use --start-mock flag")
                return
            else:
                print(f"✅ Mock server is running on {args.mock_host}:{args.mock_port}")
        
        # Clear any existing data in mock server
        try:
            requests.post(f"http://{args.mock_host}:{args.mock_port}/api/clear", timeout=5)
            print("🧹 Cleared existing mock server data")
        except:
            print("⚠️  Could not clear mock server data (continuing)")
        
        print(f"\n📋 Test Configuration:")
        print(f"   🖥️  Mock server: http://{args.mock_host}:{args.mock_port}")
        print(f"   🔗 Target endpoint: http://{args.mock_host}:{args.mock_port}/api/products/classify")
        if args.n8n_webhook:
            print(f"   🌐 n8n webhook: {args.n8n_webhook}")
        print(f"   ⏱️  Wait time: {args.wait_time} seconds")
        
        # Step 2: Update n8n workflow configuration reminder
        print(f"\n📝 IMPORTANT: Make sure your n8n workflow is configured with:")
        print(f"   • HTTP Request URL: http://{args.mock_host}:{args.mock_port}/api/products/classify")
        print(f"   • Google Sheets document ID and credentials")
        print(f"   • Workflow is activated in n8n")
        
        # Step 3: Trigger workflow if webhook provided
        if args.n8n_webhook:
            print(f"\n🎯 Triggering n8n workflow...")
            success, result = trigger_n8n_workflow(args.n8n_webhook)
            if not success:
                print(f"❌ Failed to trigger workflow: {result}")
                return
        else:
            print(f"\n⚡ Please manually trigger your n8n workflow now...")
            print(f"   (Execute the workflow in n8n interface)")
        
        # Step 4: Wait for workflow execution
        print(f"\n⏳ Waiting {args.wait_time} seconds for workflow to complete...")
        
        # Monitor mock server periodically
        for i in range(args.wait_time):
            time.sleep(1)
            
            # Check every 5 seconds
            if (i + 1) % 5 == 0:
                has_data, stats = check_mock_server_data(args.mock_host, args.mock_port)
                if has_data:
                    print(f"   📨 Data received! ({stats.get('total_requests', 0)} requests)")
                    break
                else:
                    print(f"   ⏳ Still waiting... ({i + 1}/{args.wait_time}s)")
        
        # Step 5: Get final results
        print(f"\n📊 Collecting results...")
        success, mock_data = get_mock_server_data(args.mock_host, args.mock_port)
        
        if success:
            display_test_results(mock_data)
        else:
            print(f"❌ Failed to get mock server data: {mock_data}")
        
        # Step 6: Provide summary
        print(f"\n🎯 TEST SUMMARY:")
        if success and mock_data.get('total_entries', 0) > 0:
            print(f"   ✅ Workflow executed successfully!")
            print(f"   📨 HTTP requests received: {mock_data.get('total_entries', 0)}")
            print(f"   📄 Check the detailed results above")
        else:
            print(f"   ❌ No data received by mock server")
            print(f"   🔍 Troubleshooting tips:")
            print(f"      • Check if n8n workflow is activated")
            print(f"      • Verify Google Sheets credentials")
            print(f"      • Check n8n execution logs")
            print(f"      • Verify HTTP Request URL in workflow")
        
    except KeyboardInterrupt:
        print(f"\n🛑 Test interrupted by user")
    
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
    
    finally:
        # Clean up mock server if we started it
        if mock_process:
            print(f"\n🧹 Stopping mock server...")
            mock_process.terminate()
            mock_process.wait()
            print(f"✅ Mock server stopped")

if __name__ == "__main__":
    main()
