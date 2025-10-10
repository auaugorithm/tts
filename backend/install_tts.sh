#!/bin/bash

# Install TTS dependencies step by step

echo "🔧 Installing F5-TTS dependencies..."
source venv/bin/activate

echo "📦 Step 1: Installing PyTorch for Mac with Apple Silicon..."
pip install torch torchaudio

echo "📦 Step 2: Installing num2words for text preprocessing..."
pip install num2words

echo "📦 Step 3: Installing safetensors..."
pip install safetensors

echo "📦 Step 4: Installing F5-TTS (this may take a while)..."
pip install f5-tts

echo "✅ TTS dependencies installed successfully!"
echo "The backend can now use the real F5-TTS model for Portuguese text-to-speech."