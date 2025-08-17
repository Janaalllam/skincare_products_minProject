#!/usr/bin/env python3
"""
API Testing Script for n8n Skincare Product Classifier

This script helps test the webhook API endpoint with sample data
to ensure the workflow is working correctly.
"""

import requests
import json
import sys
import argparse
from pathlib import Path

def load_sample_data(file_path):
    """Load sample data from JSON file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"❌ Sample data file not found: {file_path}")
        return None
    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON in file {file_path}: {e}")
        return None

def test_webhook(webhook_url, data, timeout=30):
    """Test the webhook with sample data"""
    headers = {
        'Content-Type': 'application/json',
        'User-Agent': 'n8n-skincare-classifier-test/1.0'
    }
    
    try:
        print(f"🚀 Sending request to: {webhook_url}")
        print(f"📦 Payload: {json.dumps(data, indent=2)}")
        
        response = requests.post(
            webhook_url,
            json=data,
            headers=headers,
            timeout=timeout
        )
        
        print(f"\n📡 Response Status: {response.status_code}")
        print(f"⏱️  Response Time: {response.elapsed.total_seconds():.2f}s")
        
        if response.headers.get('content-type', '').startswith('application/json'):
            response_data = response.json()
            print(f"📄 Response Data:\n{json.dumps(response_data, indent=2)}")
        else:
            print(f"📄 Response Text:\n{response.text}")
        
        return response.status_code == 200, response
        
    except requests.exceptions.Timeout:
        print("❌ Request timed out")
        return False, None
    except requests.exceptions.ConnectionError:
        print("❌ Connection error - check if n8n is running and webhook URL is correct")
        return False, None
    except requests.exceptions.RequestException as e:
        print(f"❌ Request error: {e}")
        return False, None

def main():
    """Main testing function"""
    parser = argparse.ArgumentParser(description='Test n8n Skincare Classifier API')
    parser.add_argument('webhook_url', help='Webhook URL to test')
    parser.add_argument('--data', '-d', help='JSON data file path (default: data/sample_products.json)')
    parser.add_argument('--timeout', '-t', type=int, default=30, help='Request timeout in seconds')
    parser.add_argument('--single', '-s', action='store_true', help='Test with single product only')
    
    args = parser.parse_args()
    
    # Default data file
    data_file = args.data or 'data/sample_products.json'
    
    print("🧪 n8n Skincare Classifier API Test")
    print("=" * 50)
    
    # Load sample data
    sample_data = load_sample_data(data_file)
    if not sample_data:
        sys.exit(1)
    
    # Prepare test data
    if 'products' in sample_data:
        products = sample_data['products']
    else:
        products = [sample_data] if isinstance(sample_data, dict) else sample_data
    
    # Test with single product if requested
    if args.single:
        products = products[:1]
        print(f"🔍 Testing with single product: {products[0].get('Product_Name', 'Unknown')}")
    else:
        print(f"🔍 Testing with {len(products)} products")
    
    test_payload = {
        'products': products,
        'test_run': True,
        'timestamp': '2025-08-16T16:51:34.000Z'
    }
    
    # Run the test
    success, response = test_webhook(args.webhook_url, test_payload, args.timeout)
    
    if success:
        print("\n✅ Test completed successfully!")
    else:
        print("\n❌ Test failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()
