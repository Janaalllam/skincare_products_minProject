#!/usr/bin/env python3
"""
Mock External App Server

This script creates a simple Flask server that simulates an external app
receiving HTTP requests from the n8n workflow. Use this for testing
the Google Sheets to HTTP workflow.
"""

from flask import Flask, request, jsonify
import json
import datetime
import logging
import argparse
from pathlib import Path

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Store received data for inspection
received_data = []

@app.route('/api/products/classify', methods=['POST'])
def classify_products():
    """
    Mock endpoint that receives product data from n8n workflow
    """
    try:
        # Get the request data
        data = request.get_json()
        
        if not data:
            return jsonify({
                "error": "No JSON data received",
                "status": "error"
            }), 400
        
        # Log the received data
        logger.info(f"Received request from: {request.headers.get('X-Source', 'unknown')}")
        logger.info(f"Products received: {data.get('total_products', 0)}")
        
        # Validate required fields
        required_fields = ['source', 'products', 'total_products']
        missing_fields = [field for field in required_fields if field not in data]
        
        if missing_fields:
            return jsonify({
                "error": f"Missing required fields: {missing_fields}",
                "status": "error"
            }), 400
        
        # Process the products (simulate classification)
        products = data.get('products', [])
        processed_products = []
        
        for product in products:
            # Simulate processing each product
            processed_product = {
                **product,  # Keep original data
                "processed_at": datetime.datetime.now().isoformat(),
                "classification_status": "processed",
                # Simulate some classification results
                "price_category": classify_price(product.get('Price', 0)),
                "product_type": classify_product_type(product.get('Product_Name', '')),
                "skin_match": product.get('Skin_Type', 'Unknown').lower()
            }
            processed_products.append(processed_product)
        
        # Create response
        response = {
            "status": "success",
            "message": "Products processed successfully",
            "received_at": datetime.datetime.now().isoformat(),
            "source": data.get('source'),
            "original_count": data.get('total_products'),
            "processed_count": len(processed_products),
            "processing_details": {
                "workflow_id": data.get('metadata', {}).get('workflow_id'),
                "execution_id": data.get('metadata', {}).get('execution_id')
            },
            "processed_products": processed_products
        }
        
        # Store for inspection (optional)
        received_entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "request_data": data,
            "response_data": response,
            "source_ip": request.remote_addr,
            "user_agent": request.headers.get('User-Agent')
        }
        received_data.append(received_entry)
        
        # Keep only last 100 entries to avoid memory issues
        if len(received_data) > 100:
            received_data.pop(0)
        
        logger.info(f"Successfully processed {len(processed_products)} products")
        
        return jsonify(response), 200
        
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        
        error_response = {
            "status": "error",
            "message": "Internal server error while processing products",
            "error_details": str(e),
            "received_at": datetime.datetime.now().isoformat()
        }
        
        return jsonify(error_response), 500

def classify_price(price):
    """Simple price classification logic"""
    price = float(price) if price else 0
    
    if price < 150:
        return "budget"
    elif price < 250:
        return "mid-range"
    elif price < 400:
        return "premium"
    else:
        return "luxury"

def classify_product_type(product_name):
    """Simple product type classification based on name"""
    name_lower = product_name.lower()
    
    if any(word in name_lower for word in ['cream', 'moisturizer', 'hydrating']):
        return "moisturizer"
    elif any(word in name_lower for word in ['gel', 'cleanser', 'oil control']):
        return "cleanser"
    elif any(word in name_lower for word in ['serum', 'treatment', 'mask']):
        return "treatment"
    elif any(word in name_lower for word in ['spf', 'sunscreen', 'sun']):
        return "sunscreen"
    else:
        return "general"

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.datetime.now().isoformat(),
        "service": "Mock External App",
        "version": "1.0.0"
    }), 200

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get statistics about received requests"""
    return jsonify({
        "total_requests": len(received_data),
        "recent_requests": received_data[-10:] if received_data else [],
        "service_uptime": datetime.datetime.now().isoformat()
    }), 200

@app.route('/api/data', methods=['GET'])
def get_all_data():
    """Get all received data (for debugging)"""
    return jsonify({
        "total_entries": len(received_data),
        "entries": received_data
    }), 200

@app.route('/api/clear', methods=['POST'])
def clear_data():
    """Clear stored data"""
    global received_data
    count = len(received_data)
    received_data = []
    
    return jsonify({
        "message": f"Cleared {count} stored entries",
        "timestamp": datetime.datetime.now().isoformat()
    }), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "error": "Endpoint not found",
        "status": "error",
        "available_endpoints": [
            "POST /api/products/classify",
            "GET /api/health",
            "GET /api/stats",
            "GET /api/data",
            "POST /api/clear"
        ]
    }), 404

@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({
        "error": "Method not allowed",
        "status": "error"
    }), 405

def main():
    """Main function to start the mock server"""
    parser = argparse.ArgumentParser(description='Mock External App Server for n8n Testing')
    parser.add_argument('--port', '-p', type=int, default=5000, help='Port to run server on (default: 5000)')
    parser.add_argument('--host', type=str, default='localhost', help='Host to bind to (default: localhost)')
    parser.add_argument('--debug', action='store_true', help='Run in debug mode')
    
    args = parser.parse_args()
    
    print("🚀 Starting Mock External App Server")
    print("=" * 50)
    print(f"📡 Server will run on: http://{args.host}:{args.port}")
    print(f"🎯 Main endpoint: http://{args.host}:{args.port}/api/products/classify")
    print(f"💊 Health check: http://{args.host}:{args.port}/api/health")
    print(f"📊 Statistics: http://{args.host}:{args.port}/api/stats")
    print("=" * 50)
    print("💡 Use this URL in your n8n HTTP Request node:")
    print(f"   http://{args.host}:{args.port}/api/products/classify")
    print()
    print("Press Ctrl+C to stop the server")
    print()
    
    try:
        app.run(
            host=args.host,
            port=args.port,
            debug=args.debug
        )
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"\n❌ Server error: {e}")

if __name__ == "__main__":
    main()
