#!/usr/bin/env python3
"""
Photo Enhancement Tool - Streamlit Web Application
A user-friendly web interface for enhancing images using Real-ESRGAN.
"""

import streamlit as st
import os
import sys
import tempfile
import time
from pathlib import Path
from PIL import Image
import io
import base64

# Import our enhancement module
from enhancer import ImageEnhancer

# Page configuration
st.set_page_config(
    page_title="JUDN Photo Enhancement Tool",
    page_icon="🖼️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .info-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    .error-box {
        background-color: #f8d7da;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #dc3545;
        margin: 1rem 0;
    }
    .image-container {
        text-align: center;
        margin: 1rem 0;
    }
    .download-button {
        background-color: #28a745;
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 0.25rem;
        text-decoration: none;
        display: inline-block;
        margin: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_enhancer():
    """Load the image enhancer model (cached for performance)."""
    try:
        return ImageEnhancer()
    except Exception as e:
        st.error(f"Failed to load enhancement model: {e}")
        return None

def get_image_info(image_path):
    """Get basic information about an image."""
    try:
        with Image.open(image_path) as img:
            width, height = img.size
            file_size = os.path.getsize(image_path) / (1024 * 1024)  # MB
            return width, height, f"{file_size:.2f} MB"
    except Exception:
        return None, None, "Unknown"

def create_download_link(file_path, filename):
    """Create a download link for a file."""
    with open(file_path, "rb") as f:
        data = f.read()
    b64 = base64.b64encode(data).decode()
    href = f'<a href="data:application/octet-stream;base64,{b64}" download="{filename}" class="download-button">Download Enhanced Image</a>'
    return href

def main():
    """Main application function."""
    
    # Header
    st.markdown('<h1 class="main-header">🖼️ JUDN Photo Enhancement Tool</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Enhance your photos using AI-powered Real-ESRGAN super-resolution</p>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Scale factor selection
        scale_factor = st.selectbox(
            "Upscaling Factor",
            options=[2, 3, 4],
            index=2,  # Default to 4x
            help="Choose how much to upscale your image (2x, 3x, or 4x)"
        )
        
        # Device selection
        device_options = ["auto", "cpu"]
        if st.checkbox("Show advanced options"):
            device = st.selectbox(
                "Processing Device",
                options=device_options,
                index=0,
                help="Choose CPU for compatibility or auto for best performance"
            )
        else:
            device = "auto"
        
        # Model selection
        model_path = None
        if st.checkbox("Use custom model"):
            uploaded_model = st.file_uploader(
                "Upload Model Weights (.pth file)",
                type=['pth'],
                help="Upload a custom Real-ESRGAN model file"
            )
            if uploaded_model:
                # Save uploaded model temporarily
                with tempfile.NamedTemporaryFile(delete=False, suffix='.pth') as tmp_file:
                    tmp_file.write(uploaded_model.getvalue())
                    model_path = tmp_file.name
        
        st.markdown("---")
        st.markdown("### 📊 System Info")
        
        # Check if models are available
        weights_dir = Path("weights")
        if weights_dir.exists() and any(weights_dir.glob("*.pth")):
            st.success("✅ Models available")
        else:
            st.error("❌ Models not found")
            if st.button("Download Models"):
                with st.spinner("Downloading models..."):
                    try:
                        import subprocess
                        result = subprocess.run([sys.executable, "download_models.py"], 
                                              capture_output=True, text=True)
                        if result.returncode == 0:
                            st.success("Models downloaded successfully!")
                            st.rerun()
                        else:
                            st.error(f"Download failed: {result.stderr}")
                    except Exception as e:
                        st.error(f"Download error: {e}")
        
        # Show current device info
        try:
            import torch
            if torch.cuda.is_available():
                device_info = "🚀 CUDA GPU (Fastest)"
            elif torch.backends.mps.is_available() and torch.backends.mps.is_built():
                device_info = "🍎 Apple Silicon GPU (Fast)"
            else:
                device_info = "🐌 CPU (Slow - consider using smaller images)"
            st.info(f"**Processing Device:** {device_info}")
        except:
            st.info("**Processing Device:** 🐌 CPU (Slow)")
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📤 Upload Image")
        
        # File uploader
        uploaded_file = st.file_uploader(
            "Choose an image file",
            type=['png', 'jpg', 'jpeg', 'bmp', 'tiff', 'webp'],
            help="Upload an image to enhance (max 50MB)"
        )
        
        if uploaded_file is not None:
            # Display original image info
            st.markdown('<div class="info-box">', unsafe_allow_html=True)
            st.subheader("📋 Original Image Info")
            
            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix=f'.{uploaded_file.name.split(".")[-1]}') as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                input_path = tmp_file.name
            
            # Get image info
            width, height, size = get_image_info(input_path)
            if width and height:
                st.write(f"**Dimensions:** {width} × {height} pixels")
                st.write(f"**File Size:** {size}")
                st.write(f"**Format:** {uploaded_file.type}")
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Display original image
            st.markdown('<div class="image-container">', unsafe_allow_html=True)
            st.subheader("🖼️ Original Image")
            st.image(uploaded_file, caption="Original Image", use_column_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.header("🚀 Enhancement")
        
        if uploaded_file is not None:
            # Enhancement button
            if st.button("✨ Enhance Image", type="primary", use_container_width=True):
                
                # Check if enhancer is available
                enhancer = load_enhancer()
                if enhancer is None:
                    st.error("Enhancement model not available. Please check the sidebar for model status.")
                    return
                
                # Progress bar
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                try:
                    # Update status
                    status_text.text("Loading model...")
                    progress_bar.progress(20)
                    
                    # Create output path
                    output_filename = f"enhanced_{uploaded_file.name}"
                    output_path = os.path.join("temp", output_filename)
                    os.makedirs("temp", exist_ok=True)
                    
                    status_text.text("Enhancing image...")
                    progress_bar.progress(50)
                    
                    # Enhance image
                    success = enhancer.enhance_image(input_path, output_path, scale_factor)
                    
                    if success:
                        progress_bar.progress(100)
                        status_text.text("Enhancement completed!")
                        
                        # Display enhanced image info
                        enhanced_width, enhanced_height, enhanced_size = get_image_info(output_path)
                        
                        st.markdown('<div class="success-box">', unsafe_allow_html=True)
                        st.subheader("✅ Enhancement Complete!")
                        st.write(f"**New Dimensions:** {enhanced_width} × {enhanced_height} pixels")
                        st.write(f"**File Size:** {enhanced_size}")
                        st.write(f"**Upscaling:** {scale_factor}x")
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                        # Display enhanced image
                        st.markdown('<div class="image-container">', unsafe_allow_html=True)
                        st.subheader("✨ Enhanced Image")
                        st.image(output_path, caption="Enhanced Image", use_column_width=True)
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                        # Download button
                        st.markdown(create_download_link(output_path, output_filename), unsafe_allow_html=True)
                        
                        # Side-by-side comparison
                        st.subheader("🔄 Comparison")
                        comp_col1, comp_col2 = st.columns(2)
                        with comp_col1:
                            st.image(uploaded_file, caption="Original", use_column_width=True)
                        with comp_col2:
                            st.image(output_path, caption="Enhanced", use_column_width=True)
                        
                    else:
                        st.error("Enhancement failed. Please try again with a different image.")
                        
                except Exception as e:
                    st.error(f"Error during enhancement: {e}")
                finally:
                    # Cleanup temporary files
                    try:
                        os.unlink(input_path)
                    except:
                        pass
        else:
            st.info("👆 Please upload an image to get started!")
    
    # Performance tips
    with st.expander("🚀 Performance Tips"):
        st.markdown("""
        **To speed up image enhancement:**
        
        - **Use smaller images** (under 1000x1000 pixels for CPU)
        - **Choose lower scale factors** (2x or 3x instead of 4x)
        - **Close other applications** to free up memory
        - **Use GPU acceleration** if available (automatic on Mac with Apple Silicon)
        
        **Processing times (approximate):**
        - **CPU**: 30-120 seconds per image
        - **Apple Silicon GPU**: 5-20 seconds per image
        - **NVIDIA GPU**: 2-10 seconds per image
        """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 2rem;">
        <p>Powered by <strong>Real-ESRGAN</strong> • Built with <strong>Streamlit</strong></p>
        <p>This tool uses AI to enhance image quality and resolution</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main() 