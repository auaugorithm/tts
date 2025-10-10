#!/bin/bash

# Quick start script for F5-TTS Backend

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}🚀 Starting F5-TTS Backend Server${NC}"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}⚠️  Virtual environment not found. Creating one...${NC}"
    python3 -m venv venv
    source venv/bin/activate
    echo -e "${YELLOW}📦 Installing minimal dependencies...${NC}"
    pip install -r requirements-minimal.txt
else
    source venv/bin/activate
fi

# Check if .env exists
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}⚠️  .env file not found. Creating from template...${NC}"
    cp .env.example .env
fi

# Create necessary directories
mkdir -p temp generated_audio data/reference_voices models

echo -e "${GREEN}✅ Starting server...${NC}"
echo -e "${GREEN}📡 API will be available at: http://localhost:8000${NC}"
echo -e "${GREEN}📚 API Documentation at: http://localhost:8000/docs${NC}"
echo -e "${YELLOW}Press Ctrl+C to stop the server${NC}"
echo ""

# Run the server
python main.py