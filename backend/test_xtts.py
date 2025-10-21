#!/usr/bin/env python3
"""
Test Coqui XTTS-v2 with Portuguese
"""

import torch
import os

# Set environment variable to auto-accept license
os.environ["COQUI_TOS_AGREED"] = "1"

from TTS.api import TTS

print("🚀 Testing Coqui XTTS-v2 for Portuguese TTS")
print("=" * 70)

# Get device
device = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
print(f"Using device: {device}")

# Initialize TTS with XTTS-v2
print("\n📥 Loading XTTS-v2 model (this may download ~2GB on first run)...")
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(device)

# Test text
text = "Olá! Agora estamos usando o modelo XTTS versão dois da Coqui. Este modelo suporta português brasileiro nativamente e deve produzir áudio de alta qualidade."

# Generate speech
print(f"\n🎯 Generating Portuguese speech...")
print(f"Text: {text}")

# Use the trimmed Portuguese reference audio
ref_audio = "./data/reference_voices/portuguese_real.wav"

if os.path.exists(ref_audio):
    print(f"Using reference audio: {ref_audio}")
    # Generate with voice cloning
    tts.tts_to_file(
        text=text,
        file_path="./test_output/xtts_portuguese.wav",
        speaker_wav=ref_audio,
        language="pt"  # Portuguese
    )
else:
    print("No reference audio found, using default voice")
    # Generate without voice cloning
    tts.tts_to_file(
        text=text,
        file_path="./test_output/xtts_portuguese.wav",
        language="pt"  # Portuguese
    )

print("\n✅ Success! Audio saved to ./test_output/xtts_portuguese.wav")
print("This should be clear, intelligible Portuguese speech!")