# JUDN Photo Enhancement Tool

A free, open-source photo enhancement tool powered by Real-ESRGAN super-resolution AI model. This tool can upscale and enhance low-resolution images to produce high-quality results.

## Features

- **AI-Powered Enhancement**: Uses Real-ESRGAN model for superior image upscaling
- **Web Interface**: Simple, intuitive Streamlit-based web application
- **Multiple Formats**: Supports common image formats (JPEG, PNG, BMP, etc.)
- **Offline Operation**: Works completely offline without requiring external APIs
- **Cross-Platform**: Compatible with Windows, macOS, and Linux

## Prerequisites

- Python 3.7 or higher
- 4GB+ RAM (8GB+ recommended for larger images)
- GPU support optional but recommended for faster processing

## Installation

1. **Clone or download this project**
2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Download Real-ESRGAN models**:
   ```bash
   python download_models.py
   ```

## Usage

### Web Interface (Recommended)

```bash
streamlit run app.py
```

Then open your browser to `http://localhost:8501`

### Command Line

```bash
python enhancer.py input_image.jpg output_image.jpg
```

## How It Works

Real-ESRGAN (Real-Enhanced Super-Resolution Generative Adversarial Networks) is a state-of-the-art AI model that can:

- **Upscale images** by 2x, 3x, or 4x resolution
- **Remove noise and artifacts** from low-quality images
- **Enhance details** while maintaining natural appearance
- **Process various image types** including photos, artwork, and screenshots

The model uses a sophisticated neural network architecture that has been trained on millions of image pairs to learn how to generate high-quality upscaled versions of low-resolution images.

## Project Structure

```
JUDN_Upscaler/
├── app.py              # Streamlit web application
├── enhancer.py         # Core enhancement functionality
├── download_models.py  # Model download script
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── weights/           # Model weights directory
└── temp/             # Temporary files directory
```

## Troubleshooting

- **Out of Memory**: Try processing smaller images or reducing the scale factor
- **Slow Processing**: Ensure you have sufficient RAM and consider using GPU acceleration
- **Model Download Issues**: Check your internet connection and try running the download script again

## License

This project uses open-source components and is provided as-is for educational and personal use.

## Acknowledgments

- Real-ESRGAN model by [Xinntao](https://github.com/xinntao/Real-ESRGAN)
- BasicSR framework for AI model implementation
- Streamlit for the web interface framework
