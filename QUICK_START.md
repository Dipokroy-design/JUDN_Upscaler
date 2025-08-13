# Quick Start Guide

## 🚀 Get Started in 3 Steps

### 1. Setup (One-time)

```bash
# Run the automated setup
python3 setup.py
```

This will:

- ✅ Create a virtual environment
- ✅ Install all dependencies
- ✅ Download AI models (64MB + 17MB)
- ✅ Set up the project structure

### 2. Launch the Web App

```bash
# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Start the web application
streamlit run app.py
```

Then open your browser to: **http://localhost:8501**

### 3. Use the Tool

1. **Upload** an image (JPEG, PNG, BMP, TIFF, WebP)
2. **Choose** upscaling factor (2x, 3x, or 4x)
3. **Click** "Enhance Image"
4. **Download** your enhanced image

## 🎯 Features

- **AI-Powered Enhancement**: Uses Real-ESRGAN for superior quality
- **Multiple Formats**: Supports all common image formats
- **Offline Operation**: Works completely offline
- **User-Friendly**: Simple web interface
- **Fast Processing**: Optimized for both CPU and GPU

## 🔧 Command Line Usage

```bash
# Enhance a single image
python enhancer.py input.jpg output.jpg --scale 4

# Options:
# --scale: 2, 3, or 4 (default: 4)
# --device: cpu, cuda, or auto (default: auto)
```

## 🧪 Testing

```bash
# Run the test suite
python test_enhancer.py
```

## 📁 Project Structure

```
JUDN_Upscaler/
├── app.py              # 🖥️ Web interface (Streamlit)
├── enhancer.py         # 🔧 Core enhancement engine
├── download_models.py  # 📥 Model downloader
├── setup.py           # ⚙️ Automated setup
├── test_enhancer.py   # 🧪 Test suite
├── requirements.txt   # 📦 Dependencies
├── README.md         # 📖 Full documentation
├── weights/          # 🤖 AI models (64MB + 17MB)
└── temp/            # 📁 Temporary files
```

## 🆘 Troubleshooting

### Common Issues

1. **"Models not found"**

   ```bash
   python download_models.py
   ```

2. **"Import errors"**

   ```bash
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **"Memory errors"**

   - Use smaller images
   - Reduce scale factor (2x instead of 4x)
   - Close other applications

4. **"Slow processing"**
   - Use GPU if available (set device to 'cuda')
   - Process smaller images
   - Reduce scale factor

### System Requirements

- **Python**: 3.7 or higher
- **RAM**: 4GB+ (8GB+ recommended)
- **Storage**: 100MB+ for models
- **OS**: Windows, macOS, or Linux

## 🎉 Success!

Your photo enhancement tool is now ready! The AI model can:

- Upscale images by 2x, 3x, or 4x
- Remove noise and artifacts
- Enhance details and sharpness
- Process photos, artwork, and screenshots

Enjoy enhancing your photos! 🖼️✨
