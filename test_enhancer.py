#!/usr/bin/env python3
"""
Test script for the photo enhancement tool.
This script creates a simple test image and enhances it to verify functionality.
"""

import numpy as np
from PIL import Image
import os
from pathlib import Path

def create_test_image():
    """Create a simple test image for enhancement testing."""
    # Create a 100x100 test image with some patterns
    img_array = np.zeros((100, 100, 3), dtype=np.uint8)
    
    # Add some colored rectangles
    img_array[10:30, 10:30] = [255, 0, 0]    # Red
    img_array[40:60, 40:60] = [0, 255, 0]    # Green
    img_array[70:90, 70:90] = [0, 0, 255]    # Blue
    
    # Add some text-like patterns
    for i in range(0, 100, 20):
        img_array[i:i+2, :] = [128, 128, 128]  # Gray lines
    
    # Convert to PIL Image and save
    test_img = Image.fromarray(img_array)
    test_path = "test_image.png"
    test_img.save(test_path)
    
    print(f"Created test image: {test_path}")
    return test_path

def test_enhancer():
    """Test the image enhancer functionality."""
    print("Testing Photo Enhancement Tool...")
    
    # Check if models exist
    weights_dir = Path("weights")
    if not weights_dir.exists() or not any(weights_dir.glob("*.pth")):
        print("❌ Models not found. Please run 'python download_models.py' first.")
        return False
    
    # Create test image
    test_input = create_test_image()
    test_output = "test_enhanced.png"
    
    try:
        # Import and test enhancer
        from enhancer import ImageEnhancer
        
        print("Loading enhancer...")
        enhancer = ImageEnhancer()
        
        print("Enhancing test image...")
        success = enhancer.enhance_image(test_input, test_output, scale=2)
        
        if success:
            print("✅ Enhancement test successful!")
            print(f"Original: {test_input}")
            print(f"Enhanced: {test_output}")
            
            # Clean up test files
            os.remove(test_input)
            os.remove(test_output)
            
            return True
        else:
            print("❌ Enhancement test failed!")
            return False
            
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        return False

if __name__ == "__main__":
    test_enhancer() 