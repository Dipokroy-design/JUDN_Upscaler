#!/usr/bin/env python3
"""
Install Real-ESRGAN and its dependencies.
This script handles the installation of Real-ESRGAN components separately.
"""

import subprocess
import sys
import os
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

def main():
    """Install Real-ESRGAN dependencies."""
    print("Installing Real-ESRGAN dependencies...")
    
    # Determine the correct pip command
    if os.path.exists("venv"):
        if os.name == 'nt':  # Windows
            pip_cmd = "venv\\Scripts\\pip"
        else:  # Unix/Linux/macOS
            pip_cmd = "venv/bin/pip"
    else:
        pip_cmd = "pip"
    
    # Upgrade pip first
    run_command(f"{pip_cmd} install --upgrade pip", "Upgrading pip")
    
    # Install basic dependencies first
    basic_deps = [
        "torch",
        "torchvision", 
        "pillow",
        "opencv-python",
        "numpy",
        "requests"
    ]
    
    for dep in basic_deps:
        run_command(f"{pip_cmd} install {dep}", f"Installing {dep}")
    
    # Try to install basicsr
    print("\n🔄 Installing BasicSR...")
    try:
        # Try installing from PyPI first
        result = subprocess.run(f"{pip_cmd} install basicsr", shell=True, 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ BasicSR installed successfully!")
        else:
            print("⚠️ BasicSR installation failed, trying alternative method...")
            # Try installing from git
            run_command(f"{pip_cmd} install git+https://github.com/xinntao/BasicSR.git", 
                       "Installing BasicSR from git")
    except Exception as e:
        print(f"❌ Failed to install BasicSR: {e}")
    
    # Try to install realesrgan
    print("\n🔄 Installing Real-ESRGAN...")
    try:
        # Try installing from PyPI first
        result = subprocess.run(f"{pip_cmd} install realesrgan", shell=True, 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Real-ESRGAN installed successfully!")
        else:
            print("⚠️ Real-ESRGAN installation failed, trying alternative method...")
            # Try installing from git
            run_command(f"{pip_cmd} install git+https://github.com/xinntao/Real-ESRGAN.git", 
                       "Installing Real-ESRGAN from git")
    except Exception as e:
        print(f"❌ Failed to install Real-ESRGAN: {e}")
    
    # Try to install gfpgan (optional)
    print("\n🔄 Installing GFPGAN (optional)...")
    try:
        run_command(f"{pip_cmd} install gfpgan", "Installing GFPGAN")
    except Exception as e:
        print(f"⚠️ GFPGAN installation failed (optional): {e}")
    
    print("\n🎉 Real-ESRGAN dependencies installation completed!")
    print("You can now run the photo enhancement tool.")

if __name__ == "__main__":
    main() 