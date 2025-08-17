#!/usr/bin/env python3
"""
Skincare Product Classifier Script

This script classifies skincare products based on various attributes like
product name, skin type, price range, and brand. It can be called from n8n
workflows to process product data and add classification labels.
"""

import json
import sys
import argparse
import re
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import pandas as pd


@dataclass
class ProductClassification:
    """Data class to hold product classification results"""
    product_id: int
    product_name: str
    skin_type: str
    price: float
    brand: str
    price_category: str
    product_category: str
    age_group: str
    ingredients_focus: str
    usage_time: str


class ProductClassifier:
    """Main classifier class for skincare products"""
    
    def __init__(self):
        # Define classification rules
        self.price_ranges = {
            "budget": (0, 150),
            "mid-range": (150, 250),
            "premium": (250, 400),
            "luxury": (400, float('inf'))
        }
        
        self.product_categories = {
            "moisturizer": ["cream", "lotion", "moisturizer", "hydrating"],
            "cleanser": ["cleanser", "wash", "foam", "gel", "oil control"],
            "treatment": ["serum", "treatment", "repair", "mask", "essence"],
            "sunscreen": ["spf", "sunscreen", "sun protection", "uv"],
            "toner": ["toner", "astringent", "essence"],
            "exfoliant": ["scrub", "peel", "exfoliant", "acid"]
        }
        
        self.age_groups = {
            "teen": ["acne", "oil control", "pore"],
            "young_adult": ["brightening", "vitamin c", "glow"],
            "mature": ["anti-aging", "repair", "night", "wrinkle", "firm"],
            "all_ages": ["sunscreen", "moisturizer", "hydrating", "gentle"]
        }
        
        self.ingredient_focus = {
            "hydrating": ["hydrating", "moisture", "hyaluronic", "ceramide"],
            "brightening": ["vitamin c", "brightening", "glow", "radiance"],
            "anti-aging": ["retinol", "peptide", "collagen", "repair", "night"],
            "protective": ["spf", "antioxidant", "sunscreen", "protection"],
            "clarifying": ["salicylic", "oil control", "pore", "acne"]
        }
        
        self.usage_time = {
            "morning": ["spf", "sunscreen", "vitamin c", "brightening"],
            "evening": ["night", "repair", "retinol", "mask"],
            "both": ["moisturizer", "hydrating", "cleanser", "toner"]
        }

    def classify_price_category(self, price: float) -> str:
        """Classify product based on price range"""
        for category, (min_price, max_price) in self.price_ranges.items():
            if min_price <= price < max_price:
                return category
        return "unknown"

    def classify_product_category(self, product_name: str) -> str:
        """Classify product based on its name and type"""
        product_name_lower = product_name.lower()
        
        for category, keywords in self.product_categories.items():
            if any(keyword in product_name_lower for keyword in keywords):
                return category
        
        return "general_skincare"

    def classify_age_group(self, product_name: str, skin_type: str) -> str:
        """Classify target age group based on product characteristics"""
        combined_text = f"{product_name} {skin_type}".lower()
        
        for age_group, keywords in self.age_groups.items():
            if any(keyword in combined_text for keyword in keywords):
                return age_group
        
        # Default classification based on skin type
        if skin_type.lower() == "oily":
            return "teen"
        elif skin_type.lower() in ["dry", "combination"]:
            return "young_adult"
        else:
            return "all_ages"

    def classify_ingredient_focus(self, product_name: str) -> str:
        """Classify based on main ingredient focus"""
        product_name_lower = product_name.lower()
        
        for focus, keywords in self.ingredient_focus.items():
            if any(keyword in product_name_lower for keyword in keywords):
                return focus
        
        return "general"

    def classify_usage_time(self, product_name: str) -> str:
        """Classify recommended usage time"""
        product_name_lower = product_name.lower()
        
        for time, keywords in self.usage_time.items():
            if any(keyword in product_name_lower for keyword in keywords):
                return time
        
        return "both"

    def classify_single_product(self, product_data: Dict[str, Any]) -> ProductClassification:
        """Classify a single product and return classification results"""
        try:
            product_id = int(product_data.get('Product_ID', 0))
            product_name = str(product_data.get('Product_Name', ''))
            skin_type = str(product_data.get('Skin_Type', ''))
            price = float(product_data.get('Price', 0))
            brand = str(product_data.get('Brand', ''))
            
            # Perform classifications
            price_category = self.classify_price_category(price)
            product_category = self.classify_product_category(product_name)
            age_group = self.classify_age_group(product_name, skin_type)
            ingredients_focus = self.classify_ingredient_focus(product_name)
            usage_time = self.classify_usage_time(product_name)
            
            return ProductClassification(
                product_id=product_id,
                product_name=product_name,
                skin_type=skin_type,
                price=price,
                brand=brand,
                price_category=price_category,
                product_category=product_category,
                age_group=age_group,
                ingredients_focus=ingredients_focus,
                usage_time=usage_time
            )
        except Exception as e:
            raise ValueError(f"Error classifying product: {str(e)}")

    def classify_products(self, products_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Classify multiple products and return results"""
        results = []
        
        for product_data in products_data:
            try:
                classification = self.classify_single_product(product_data)
                result = {
                    "product_id": classification.product_id,
                    "product_name": classification.product_name,
                    "skin_type": classification.skin_type,
                    "price": classification.price,
                    "brand": classification.brand,
                    "price_category": classification.price_category,
                    "product_category": classification.product_category,
                    "age_group": classification.age_group,
                    "ingredients_focus": classification.ingredients_focus,
                    "usage_time": classification.usage_time,
                    "classification_status": "success"
                }
                results.append(result)
            except Exception as e:
                # Add error result for failed classifications
                error_result = {
                    "product_id": product_data.get('Product_ID', 0),
                    "product_name": product_data.get('Product_Name', ''),
                    "classification_status": "error",
                    "error_message": str(e)
                }
                results.append(error_result)
        
        return results


def main():
    """Main function to handle command line arguments and process data"""
    parser = argparse.ArgumentParser(description='Classify skincare products')
    parser.add_argument('--input', '-i', type=str, help='Input JSON string or file path')
    parser.add_argument('--output', '-o', type=str, help='Output file path (optional)')
    parser.add_argument('--format', '-f', choices=['json', 'csv'], default='json', 
                       help='Output format (json or csv)')
    
    args = parser.parse_args()
    
    try:
        # Initialize classifier
        classifier = ProductClassifier()
        
        # Handle input data
        if args.input:
            # Try to parse as JSON string first
            try:
                input_data = json.loads(args.input)
            except json.JSONDecodeError:
                # If not JSON string, try to read as file
                try:
                    with open(args.input, 'r', encoding='utf-8') as f:
                        input_data = json.load(f)
                except FileNotFoundError:
                    raise ValueError(f"Could not find input file: {args.input}")
        else:
            # Read from stdin
            input_data = json.load(sys.stdin)
        
        # Handle different input formats
        if isinstance(input_data, dict):
            if 'products' in input_data:
                products_data = input_data['products']
            else:
                products_data = [input_data]
        elif isinstance(input_data, list):
            products_data = input_data
        else:
            raise ValueError("Invalid input format. Expected JSON object or array.")
        
        # Classify products
        results = classifier.classify_products(products_data)
        
        # Prepare output
        output_data = {
            "classification_results": results,
            "total_products": len(results),
            "successful_classifications": len([r for r in results if r.get('classification_status') == 'success']),
            "failed_classifications": len([r for r in results if r.get('classification_status') == 'error'])
        }
        
        # Handle output
        if args.format == 'json':
            output_json = json.dumps(output_data, indent=2, ensure_ascii=False)
            
            if args.output:
                with open(args.output, 'w', encoding='utf-8') as f:
                    f.write(output_json)
                print(f"Results saved to {args.output}")
            else:
                print(output_json)
        
        elif args.format == 'csv':
            # Convert to DataFrame for CSV output
            df = pd.DataFrame(results)
            
            if args.output:
                df.to_csv(args.output, index=False, encoding='utf-8')
                print(f"Results saved to {args.output}")
            else:
                print(df.to_csv(index=False))
    
    except Exception as e:
        error_response = {
            "error": str(e),
            "classification_results": [],
            "total_products": 0,
            "successful_classifications": 0,
            "failed_classifications": 0
        }
        print(json.dumps(error_response, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
