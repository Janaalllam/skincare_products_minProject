#!/usr/bin/env python3
"""
Setup script for n8n Skincare Product Classifier

This script helps set up the project environment, install dependencies,
and configure the necessary settings for the skincare product classification workflow.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def print_banner():
    """Print project banner"""
    banner = """
    ╔══════════════════════════════════════════════════════╗
    ║           n8n Skincare Product Classifier            ║
    ║                   Setup Script                       ║
    ╚══════════════════════════════════════════════════════╝
    """
    print(banner)

def check_python_version():
    """Check if Python version is compatible"""
    print("🐍 Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
        sys.exit(1)
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")

def check_requirements():
    """Check if required tools are available"""
    print("\n🔧 Checking required tools...")
    
    # Check if pip is available
    try:
        subprocess.run(['pip', '--version'], 
                      capture_output=True, check=True, text=True)
        print("✅ pip is available")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ pip is not available or not in PATH")
        sys.exit(1)
    
    # Check if git is available (optional)
    try:
        subprocess.run(['git', '--version'], 
                      capture_output=True, check=True, text=True)
        print("✅ git is available")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("⚠️  git is not available (optional)")

def create_virtual_environment():
    """Create Python virtual environment"""
    print("\n🌟 Creating virtual environment...")
    venv_path = Path("venv")
    
    if venv_path.exists():
        print("⚠️  Virtual environment already exists")
        response = input("   Do you want to recreate it? (y/N): ").lower()
        if response == 'y':
            print("   Removing existing virtual environment...")
            shutil.rmtree(venv_path)
        else:
            print("   Using existing virtual environment")
            return venv_path
    
    try:
        subprocess.run([sys.executable, '-m', 'venv', 'venv'], check=True)
        print("✅ Virtual environment created successfully")
        return venv_path
    except subprocess.CalledProcessError:
        print("❌ Failed to create virtual environment")
        sys.exit(1)

def install_dependencies(venv_path):
    """Install Python dependencies"""
    print("\n📦 Installing Python dependencies...")
    
    # Determine the correct pip path based on OS
    if os.name == 'nt':  # Windows
        pip_path = venv_path / "Scripts" / "pip.exe"
        python_path = venv_path / "Scripts" / "python.exe"
    else:  # Unix-like systems
        pip_path = venv_path / "bin" / "pip"
        python_path = venv_path / "bin" / "python"
    
    try:
        # Upgrade pip first
        subprocess.run([str(python_path), '-m', 'pip', 'install', '--upgrade', 'pip'], 
                      check=True)
        print("✅ pip upgraded successfully")
        
        # Install requirements
        subprocess.run([str(pip_path), 'install', '-r', 'requirements.txt'], 
                      check=True)
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        sys.exit(1)

def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating project directories...")
    
    directories = [
        "logs",
        "temp",
        "exports"
    ]
    
    for directory in directories:
        dir_path = Path(directory)
        if not dir_path.exists():
            dir_path.mkdir()
            print(f"✅ Created directory: {directory}")
        else:
            print(f"⚠️  Directory already exists: {directory}")

def setup_environment_file():
    """Set up environment configuration"""
    print("\n⚙️  Setting up environment configuration...")
    
    env_template = Path("config/.env.template")
    env_file = Path(".env")
    
    if not env_template.exists():
        print("❌ Environment template file not found!")
        return
    
    if env_file.exists():
        print("⚠️  .env file already exists")
        response = input("   Do you want to overwrite it? (y/N): ").lower()
        if response != 'y':
            print("   Keeping existing .env file")
            return
    
    # Copy template to .env
    shutil.copy2(env_template, env_file)
    print("✅ Environment file created from template")
    print("⚠️  Please edit .env file with your actual configuration values!")

def test_python_script():
    """Test the Python classification script"""
    print("\n🧪 Testing Python classification script...")
    
    # Determine python path
    venv_path = Path("venv")
    if os.name == 'nt':  # Windows
        python_path = venv_path / "Scripts" / "python.exe"
    else:  # Unix-like systems
        python_path = venv_path / "bin" / "python"
    
    # Test with sample data
    test_data = Path("data/sample_products.json")
    if not test_data.exists():
        print("❌ Sample data file not found!")
        return
    
    try:
        result = subprocess.run([
            str(python_path), 
            "scripts/product_classifier.py", 
            "--input", str(test_data),
            "--format", "json"
        ], capture_output=True, text=True, check=True)
        
        print("✅ Python script test successful!")
        print("📊 Sample output (first 200 characters):")
        print(f"   {result.stdout[:200]}...")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Python script test failed: {e}")
        if e.stderr:
            print(f"   Error details: {e.stderr}")

def print_next_steps():
    """Print next steps for the user"""
    next_steps = """
    🎉 Setup completed successfully!
    
    📋 Next Steps:
    
    1. Configure your environment:
       • Edit .env file with your actual API keys and URLs
       • Set up your Supabase database using config/supabase_schema.sql
       • Configure Google Sheets API credentials (if using)
    
    2. Set up n8n:
       • Install n8n if you haven't already: npm install -g n8n
       • Import the workflow: workflows/skincare_product_classifier_workflow.json
       • Configure credentials in n8n (Supabase, Google Sheets)
    
    3. Test the setup:
       • Activate virtual environment: 
         Windows: venv\\Scripts\\activate
         Unix: source venv/bin/activate
       • Test the Python script: python scripts/product_classifier.py --help
       • Send a test webhook request to your n8n workflow
    
    4. Run your workflow:
       • Start n8n: n8n start
       • Activate your imported workflow
       • Send data via webhook or Google Sheets
    
    📖 Documentation:
       • Check README.md for detailed instructions
       • Review the sample data in data/ folder
       • Examine the Python script for customization options
    
    🤝 Need help?
       • Check the logs in logs/ folder
       • Review the workflow in n8n editor
       • Test with the sample data provided
    """
    print(next_steps)

def main():
    """Main setup function"""
    print_banner()
    
    try:
        check_python_version()
        check_requirements()
        
        venv_path = create_virtual_environment()
        install_dependencies(venv_path)
        create_directories()
        setup_environment_file()
        test_python_script()
        
        print_next_steps()
        
    except KeyboardInterrupt:
        print("\n\n❌ Setup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Setup failed with error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
