# Backend Setup Instructions

## ✅ Quick Setup (Already Complete!)

The minimal dependencies have been installed successfully! You can now run the API server in demo mode.

### Running the API Server (Demo Mode)

1. **Activate the virtual environment:**
```bash
source venv/bin/activate
```

2. **Run the server:**
```bash
python main.py
```

The API will be available at:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs

## 📦 Full TTS Model Setup

To enable actual text-to-speech generation, you need to install the complete TTS dependencies:

### Option 1: Install All TTS Dependencies (Recommended for production)

This will install PyTorch, F5-TTS, and all required ML libraries. **Note: This can take 10-20 minutes.**

```bash
# Activate virtual environment
source venv/bin/activate

# Install full requirements
pip install -r requirements.txt
```

### Option 2: Install TTS Dependencies Separately (For testing)

If you want to install dependencies step by step:

```bash
# Activate virtual environment
source venv/bin/activate

# 1. Install PyTorch (choose based on your system)
# For Mac with Apple Silicon (M1/M2):
pip install torch torchaudio

# For CPU only:
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu

# 2. Install num2words for text preprocessing
pip install num2words

# 3. Install F5-TTS (this will pull many dependencies)
pip install f5-tts
```

### Download the F5-TTS Model

1. Go to: https://huggingface.co/firstpixel/F5-TTS-pt-br
2. Download the model file (`.safetensors` format)
3. Place it in: `backend/models/F5-TTS-pt-br.safetensors`

### Configure Environment

1. Copy the environment template:
```bash
cp .env.example .env
```

2. Edit `.env` and update:
- `MODEL_PATH`: Path to your downloaded model
- `DEVICE`: Set to `mps` for Mac, `cuda` for NVIDIA GPU, or `cpu`
- Other settings as needed

## 🎯 Testing the Setup

### 1. Test API Health
```bash
curl http://localhost:8000/health
```

### 2. Test TTS Generation (with model)
```bash
curl -X POST http://localhost:8000/api/tts/generate \
  -H "Content-Type: application/json" \
  -d '{"text": "Olá, este é um teste"}'
```

## 🐛 Troubleshooting

### "Model not found" error
- Ensure the model file is in the correct location
- Check the `MODEL_PATH` in your `.env` file

### FFmpeg not installed
```bash
# Mac
brew install ffmpeg

# Ubuntu/Debian
sudo apt-get install ffmpeg

# Windows
# Download from https://ffmpeg.org/
```

### Out of memory errors
- Try setting `DEVICE=cpu` in `.env` if GPU memory is limited
- Reduce `CHUNK_SIZE_SECONDS` in `.env`

### Slow generation
- Use GPU if available (`DEVICE=cuda` or `DEVICE=mps`)
- Consider using a smaller chunk size

## 📚 Additional Resources

- F5-TTS Documentation: https://github.com/F5-TTS/F5-TTS
- FastAPI Documentation: https://fastapi.tiangolo.com/
- Model on HuggingFace: https://huggingface.co/firstpixel/F5-TTS-pt-br

## 🔄 Next Steps

1. Install the frontend dependencies:
```bash
cd ../frontend
npm install
```

2. Run the frontend:
```bash
npm run dev
```

3. Open http://localhost:3000 in your browser

The application will work in demo mode without the full TTS model, returning mock audio files. Once you install the complete dependencies and download the model, it will generate real audio.