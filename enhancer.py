#!/usr/bin/env python3
"""
Photo Enhancement Tool using Real-ESRGAN
Core functionality for enhancing images using AI super-resolution.
"""

import os
import sys
import argparse
import torch
import cv2
import numpy as np
from PIL import Image
from pathlib import Path
from typing import Optional, Tuple

# Import Real-ESRGAN components with error handling
try:
    # Try importing from realesrgan package first
    from realesrgan import RealESRGANer
    from basicsr.archs.rrdbnet_arch import RRDBNet
except ImportError:
    try:
        # Alternative import path
        import sys
        sys.path.append('realesrgan')
        from realesrgan import RealESRGANer
        from basicsr.archs.rrdbnet_arch import RRDBNet
    except ImportError as e:
        print(f"Error importing Real-ESRGAN components: {e}")
        print("Please install the required packages:")
        print("pip install basicsr realesrgan")
        sys.exit(1)

class ImageEnhancer:
    """Main class for image enhancement using Real-ESRGAN."""
    
    def __init__(self, model_path: Optional[str] = None, device: str = 'auto'):
        """
        Initialize the image enhancer.
        
        Args:
            model_path: Path to the Real-ESRGAN model weights
            device: Device to use ('cpu', 'cuda', or 'auto')
        """
        self.device = self._get_device(device)
        self.model_path = model_path or self._get_default_model_path()
        self.upsampler = None
        self._load_model()
    
    def _get_device(self, device: str) -> torch.device:
        """Determine the best device to use."""
        if device == 'auto':
            # Check for CUDA first (NVIDIA GPUs)
            if torch.cuda.is_available():
                return torch.device('cuda')
            # Check for MPS (Apple Silicon/Intel Macs)
            elif torch.backends.mps.is_available() and torch.backends.mps.is_built():
                return torch.device('mps')
            else:
                return torch.device('cpu')
        else:
            return torch.device(device)
    
    def _get_default_model_path(self) -> str:
        """Get the default model path."""
        weights_dir = Path("weights")
        model_path = weights_dir / "RealESRGAN_x4plus.pth"
        
        if not model_path.exists():
            print(f"Model not found at {model_path}")
            print("Please run 'python download_models.py' to download the models.")
            sys.exit(1)
        
        return str(model_path)
    
    def _load_model(self):
        """Load the Real-ESRGAN model."""
        try:
            print(f"Loading Real-ESRGAN model from {self.model_path}")
            print(f"Using device: {self.device}")
            
            # Initialize the model
            model = RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64, 
                           num_block=23, num_grow_ch=32, scale=4)
            
            # Use half precision for CUDA and MPS devices
            use_half = self.device.type in ['cuda', 'mps']
            
            # Create the upsampler
            self.upsampler = RealESRGANer(
                scale=4,
                model_path=self.model_path,
                model=model,
                tile=0,  # Set to 0 for no tiling
                tile_pad=10,
                pre_pad=0,
                half=use_half,  # Use half precision for GPU devices
                device=self.device
            )
            
            print("Model loaded successfully!")
            
        except Exception as e:
            print(f"Error loading model: {e}")
            raise
    
    def enhance_image(self, input_path: str, output_path: str, scale: int = 4) -> bool:
        """
        Enhance an image using Real-ESRGAN.
        
        Args:
            input_path: Path to input image
            output_path: Path to save enhanced image
            scale: Upscaling factor (2, 3, or 4)
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Validate input file
            if not os.path.exists(input_path):
                print(f"Error: Input file '{input_path}' not found.")
                return False
            
            # Read image
            print(f"Loading image: {input_path}")
            img = cv2.imread(input_path, cv2.IMREAD_UNCHANGED)
            
            if img is None:
                print(f"Error: Could not read image '{input_path}'")
                return False
            
            # Convert RGBA to RGB if necessary
            if len(img.shape) == 3 and img.shape[-1] == 4:
                print("Converting RGBA to RGB...")
                img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
            
            # Enhance image
            print("Enhancing image...")
            output, _ = self.upsampler.enhance(img, outscale=scale)
            
            # Save enhanced image
            print(f"Saving enhanced image: {output_path}")
            cv2.imwrite(output_path, output)
            
            # Print image information
            original_size = img.shape[:2]
            enhanced_size = output.shape[:2]
            print(f"Original size: {original_size[1]}x{original_size[0]}")
            print(f"Enhanced size: {enhanced_size[1]}x{enhanced_size[0]}")
            print(f"Enhancement completed successfully!")
            
            return True
            
        except Exception as e:
            print(f"Error enhancing image: {e}")
            return False
    
    def get_image_info(self, image_path: str) -> Optional[Tuple[int, int, str]]:
        """Get basic information about an image."""
        try:
            img = cv2.imread(image_path)
            if img is not None:
                height, width = img.shape[:2]
                file_size = os.path.getsize(image_path) / (1024 * 1024)  # MB
                return width, height, f"{file_size:.2f} MB"
            return None
        except Exception:
            return None

def main():
    """Command-line interface for the image enhancer."""
    parser = argparse.ArgumentParser(description="Enhance images using Real-ESRGAN")
    parser.add_argument("input", help="Input image path")
    parser.add_argument("output", help="Output image path")
    parser.add_argument("--scale", type=int, default=4, choices=[2, 3, 4],
                       help="Upscaling factor (default: 4)")
    parser.add_argument("--device", default="auto", choices=["cpu", "cuda", "auto"],
                       help="Device to use (default: auto)")
    parser.add_argument("--model", help="Path to model weights file")
    
    args = parser.parse_args()
    
    # Validate input file
    if not os.path.exists(args.input):
        print(f"Error: Input file '{args.input}' not found.")
        sys.exit(1)
    
    # Create output directory if needed
    output_dir = os.path.dirname(args.output)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    try:
        # Initialize enhancer
        enhancer = ImageEnhancer(model_path=args.model, device=args.device)
        
        # Get input image info
        info = enhancer.get_image_info(args.input)
        if info:
            width, height, size = info
            print(f"Input image: {width}x{height}, {size}")
        
        # Enhance image
        success = enhancer.enhance_image(args.input, args.output, args.scale)
        
        if success:
            print(f"Enhancement completed! Output saved to: {args.output}")
        else:
            print("Enhancement failed!")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\nEnhancement interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 