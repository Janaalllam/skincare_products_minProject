#!/usr/bin/env python3
"""
Batch Processing Script for Large Datasets

This script processes large datasets in smaller batches to avoid
overwhelming the classification system or API endpoints.
"""

import json
import sys
import argparse
import time
from pathlib import Path
from typing import List, Dict, Any
import pandas as pd

def load_dataset(file_path: str) -> List[Dict[str, Any]]:
    """Load dataset from CSV or JSON file"""
    file_path = Path(file_path)
    
    if not file_path.exists():
        raise FileNotFoundError(f"Dataset file not found: {file_path}")
    
    if file_path.suffix.lower() == '.csv':
        # Load CSV file
        df = pd.read_csv(file_path)
        return df.to_dict('records')
    elif file_path.suffix.lower() == '.json':
        # Load JSON file
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        if isinstance(data, dict) and 'products' in data:
            return data['products']
        elif isinstance(data, list):
            return data
        else:
            return [data]
    else:
        raise ValueError("Unsupported file format. Use CSV or JSON files.")

def create_batches(data: List[Dict[str, Any]], batch_size: int) -> List[List[Dict[str, Any]]]:
    """Split data into smaller batches"""
    batches = []
    for i in range(0, len(data), batch_size):
        batch = data[i:i + batch_size]
        batches.append(batch)
    return batches

def process_batch_locally(batch: List[Dict[str, Any]], output_dir: Path, batch_num: int):
    """Process a batch using the local Python classifier"""
    import subprocess
    import tempfile
    
    # Create temporary input file for this batch
    batch_data = {'products': batch}
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False, encoding='utf-8') as temp_file:
        json.dump(batch_data, temp_file, indent=2)
        temp_input_path = temp_file.name
    
    # Create output file path
    output_file = output_dir / f"batch_{batch_num:04d}_results.json"
    
    try:
        # Run the classifier
        result = subprocess.run([
            sys.executable,
            'scripts/product_classifier.py',
            '--input', temp_input_path,
            '--output', str(output_file),
            '--format', 'json'
        ], capture_output=True, text=True, check=True)
        
        print(f"✅ Batch {batch_num} processed successfully")
        print(f"   Products: {len(batch)}")
        print(f"   Output: {output_file}")
        
        return True, str(output_file)
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Batch {batch_num} failed: {e}")
        if e.stderr:
            print(f"   Error: {e.stderr}")
        return False, None
    
    finally:
        # Clean up temporary file
        Path(temp_input_path).unlink(missing_ok=True)

def combine_results(result_files: List[str], output_file: Path):
    """Combine all batch results into a single file"""
    combined_results = {
        'classification_results': [],
        'total_products': 0,
        'successful_classifications': 0,
        'failed_classifications': 0,
        'batch_files': result_files
    }
    
    for result_file in result_files:
        try:
            with open(result_file, 'r', encoding='utf-8') as f:
                batch_results = json.load(f)
            
            # Add batch results to combined results
            combined_results['classification_results'].extend(
                batch_results.get('classification_results', [])
            )
            combined_results['total_products'] += batch_results.get('total_products', 0)
            combined_results['successful_classifications'] += batch_results.get('successful_classifications', 0)
            combined_results['failed_classifications'] += batch_results.get('failed_classifications', 0)
            
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"⚠️  Warning: Could not read batch result file {result_file}: {e}")
    
    # Save combined results
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(combined_results, f, indent=2, ensure_ascii=False)
    
    print(f"📋 Combined results saved to: {output_file}")
    print(f"   Total products processed: {combined_results['total_products']}")
    print(f"   Successful classifications: {combined_results['successful_classifications']}")
    print(f"   Failed classifications: {combined_results['failed_classifications']}")

def main():
    """Main batch processing function"""
    parser = argparse.ArgumentParser(description='Batch process large skincare product datasets')
    parser.add_argument('input_file', help='Input dataset file (CSV or JSON)')
    parser.add_argument('--batch-size', '-b', type=int, default=100, 
                       help='Number of products per batch (default: 100)')
    parser.add_argument('--output-dir', '-o', type=str, default='exports/batch_results',
                       help='Output directory for results (default: exports/batch_results)')
    parser.add_argument('--delay', '-d', type=float, default=1.0,
                       help='Delay between batches in seconds (default: 1.0)')
    parser.add_argument('--combine', '-c', action='store_true',
                       help='Combine all batch results into single file')
    
    args = parser.parse_args()
    
    print("🔄 n8n Skincare Classifier - Batch Processor")
    print("=" * 50)
    
    try:
        # Load dataset
        print(f"📂 Loading dataset: {args.input_file}")
        dataset = load_dataset(args.input_file)
        print(f"✅ Loaded {len(dataset)} products")
        
        # Create output directory
        output_dir = Path(args.output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        print(f"📁 Output directory: {output_dir}")
        
        # Create batches
        batches = create_batches(dataset, args.batch_size)
        print(f"📦 Created {len(batches)} batches of up to {args.batch_size} products each")
        
        # Process each batch
        successful_batches = []
        result_files = []
        
        for i, batch in enumerate(batches, 1):
            print(f"\n🔄 Processing batch {i}/{len(batches)}...")
            
            success, result_file = process_batch_locally(batch, output_dir, i)
            
            if success:
                successful_batches.append(i)
                result_files.append(result_file)
            
            # Add delay between batches if specified
            if args.delay > 0 and i < len(batches):
                print(f"⏱️  Waiting {args.delay}s before next batch...")
                time.sleep(args.delay)
        
        print(f"\n📊 Processing Summary:")
        print(f"   Total batches: {len(batches)}")
        print(f"   Successful: {len(successful_batches)}")
        print(f"   Failed: {len(batches) - len(successful_batches)}")
        
        # Combine results if requested
        if args.combine and result_files:
            combined_file = output_dir / "combined_results.json"
            print(f"\n🔗 Combining results...")
            combine_results(result_files, combined_file)
        
        print(f"\n✅ Batch processing completed!")
        print(f"   Results saved in: {output_dir}")
        
    except Exception as e:
        print(f"\n❌ Batch processing failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
