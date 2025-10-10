#!/bin/bash

# Backend Setup Script for F5-TTS Portuguese

echo "🚀 Setting up F5-TTS Backend..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📦 Installing dependencies from requirements.txt..."
pip install -r requirements.txt

# Create necessary directories
echo "📁 Creating necessary directories..."
mkdir -p temp
mkdir -p generated_audio
mkdir -p data/reference_voices
mkdir -p models

# Copy .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "⚙️ Creating .env file from template..."
    cp .env.example .env
    echo "📝 Please edit .env file with your configuration"
fi

echo "✅ Backend setup complete!"
echo ""
echo "Next steps:"
echo "1. Download the F5-TTS model from https://huggingface.co/firstpixel/F5-TTS-pt-br"
echo "2. Place the model file in: backend/models/F5-TTS-pt-br.safetensors"
echo "3. Edit the .env file with your configuration"
echo "4. Run the server with: source venv/bin/activate && python main.py"