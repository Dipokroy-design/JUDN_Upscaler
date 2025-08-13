#!/usr/bin/env python3
"""
Setup script for JUDN Photo Enhancement Tool
Automates the installation and setup process.
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors."""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, 
                              capture_output=True, text=True)
        print(f"✅ {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed!")
        print(f"Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python 3.7 or higher is required!")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python version {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def create_virtual_environment():
    """Create a virtual environment."""
    if os.path.exists("venv"):
        print("✅ Virtual environment already exists")
        return True
    
    return run_command("python3 -m venv venv", "Creating virtual environment")

def install_dependencies():
    """Install required packages."""
    # Determine the correct pip command
    if platform.system() == "Windows":
        pip_cmd = "venv\\Scripts\\pip"
    else:
        pip_cmd = "venv/bin/pip"
    
    return run_command(f"{pip_cmd} install -r requirements.txt", "Installing dependencies")

def download_models():
    """Download Real-ESRGAN models."""
    if os.path.exists("weights") and any(Path("weights").glob("*.pth")):
        print("✅ Models already exist")
        return True
    
    # Determine the correct python command
    if platform.system() == "Windows":
        python_cmd = "venv\\Scripts\\python"
    else:
        python_cmd = "venv/bin/python"
    
    return run_command(f"{python_cmd} download_models.py", "Downloading AI models")

def create_directories():
    """Create necessary directories."""
    directories = ["weights", "temp"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")

def main():
    """Main setup function."""
    print("🚀 Setting up JUDN Photo Enhancement Tool")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Create virtual environment
    if not create_virtual_environment():
        print("❌ Failed to create virtual environment")
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Failed to install dependencies")
        sys.exit(1)
    
    # Download models
    if not download_models():
        print("❌ Failed to download models")
        print("You can manually download them later by running: python download_models.py")
    
    print("\n" + "=" * 50)
    print("🎉 Setup completed successfully!")
    print("\nTo start the application:")
    
    if platform.system() == "Windows":
        print("1. Activate virtual environment: venv\\Scripts\\activate")
        print("2. Run the app: streamlit run app.py")
    else:
        print("1. Activate virtual environment: source venv/bin/activate")
        print("2. Run the app: streamlit run app.py")
    
    print("\nOr run the command line tool:")
    if platform.system() == "Windows":
        print("venv\\Scripts\\python enhancer.py input.jpg output.jpg")
    else:
        print("venv/bin/python enhancer.py input.jpg output.jpg")
    
    print("\nFor testing, run:")
    if platform.system() == "Windows":
        print("venv\\Scripts\\python test_enhancer.py")
    else:
        print("venv/bin/python test_enhancer.py")

if __name__ == "__main__":
    main() 