#!/usr/bin/env python3
"""
Download Real-ESRGAN model weights automatically.
This script downloads the necessary model files for the photo enhancement tool.
"""

import os
import requests
import zipfile
from pathlib import Path

def download_file(url, filename):
    """Download a file with progress indication."""
    print(f"Downloading {filename}...")
    response = requests.get(url, stream=True)
    response.raise_for_status()
    
    total_size = int(response.headers.get('content-length', 0))
    downloaded = 0
    
    with open(filename, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
                downloaded += len(chunk)
                if total_size > 0:
                    percent = (downloaded / total_size) * 100
                    print(f"\rProgress: {percent:.1f}%", end='', flush=True)
    print(f"\nDownloaded {filename} successfully!")

def main():
    """Download Real-ESRGAN model weights."""
    # Create weights directory
    weights_dir = Path("weights")
    weights_dir.mkdir(exist_ok=True)
    
    # Model URLs (using smaller models for faster download)
    models = {
        "RealESRGAN_x4plus.pth": "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth",
        "RealESRGAN_x4plus_anime_6B.pth": "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth"
    }
    
    print("Downloading Real-ESRGAN model weights...")
    print("This may take a few minutes depending on your internet connection.")
    
    for model_name, url in models.items():
        model_path = weights_dir / model_name
        
        if model_path.exists():
            print(f"{model_name} already exists, skipping...")
            continue
            
        try:
            download_file(url, model_path)
        except Exception as e:
            print(f"Error downloading {model_name}: {e}")
            print("You can manually download the model from:")
            print(f"  {url}")
            print(f"  And place it in the {weights_dir} directory.")
    
    print("\nModel download completed!")
    print(f"Models are stored in: {weights_dir.absolute()}")
    
    # Create temp directory
    temp_dir = Path("temp")
    temp_dir.mkdir(exist_ok=True)
    print(f"Created temp directory: {temp_dir.absolute()}")

if __name__ == "__main__":
    main() 