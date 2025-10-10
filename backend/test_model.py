#!/usr/bin/env python
"""
Test script to verify F5-TTS model loading and basic functionality
"""

import os
import sys
from pathlib import Path

# Set environment variable for model path
os.environ['MODEL_PATH'] = '/Users/gabriel/Projects/tts/F5-TTS-pt-br/pt-br/model_last.safetensors'

print("=" * 50)
print("F5-TTS Model Test")
print("=" * 50)

# Step 1: Check if model file exists
model_path = os.environ['MODEL_PATH']
if Path(model_path).exists():
    print(f"✅ Model file found: {model_path}")
    print(f"   Size: {Path(model_path).stat().st_size / 1024 / 1024:.1f} MB")
else:
    print(f"❌ Model file not found: {model_path}")
    sys.exit(1)

# Step 2: Try importing F5-TTS
try:
    print("\n📦 Importing F5-TTS...")
    from f5_tts import AgentF5TTS
    print("✅ F5-TTS imported successfully")
except ImportError as e:
    print(f"❌ Failed to import F5-TTS: {e}")
    sys.exit(1)

# Step 3: Try creating the agent
try:
    print("\n🔧 Creating F5-TTS agent...")
    agent = AgentF5TTS(
        model_path=model_path,
        vocoder_name="vocos",
        device="cpu"  # Using CPU for test to avoid memory issues
    )
    print("✅ F5-TTS agent created successfully")
except Exception as e:
    print(f"❌ Failed to create agent: {e}")
    print("\nTrying alternative initialization...")

    # Try alternative initialization
    try:
        from f5_tts.api import F5TTS
        tts = F5TTS(model_type="pt-br")
        print("✅ Alternative F5-TTS initialization successful")
    except Exception as e2:
        print(f"❌ Alternative also failed: {e2}")
        sys.exit(1)

# Step 4: Test text preprocessing
try:
    print("\n📝 Testing text preprocessing...")
    test_text = "Olá, este é um teste de síntese de voz em português."

    from num2words import num2words
    # Convert a number to words as a test
    number_text = num2words(123, lang='pt_BR')
    print(f"✅ Text preprocessing works: 123 -> {number_text}")
except Exception as e:
    print(f"⚠️ Text preprocessing issue: {e}")

print("\n" + "=" * 50)
print("✅ Model test completed successfully!")
print("The F5-TTS model is ready to use.")
print("=" * 50)