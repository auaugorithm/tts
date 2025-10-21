#!/usr/bin/env python3
"""
Test F5-TTS with DEFAULT reference audio (no custom Portuguese audio)
"""

import subprocess
import os

print("Testing F5-TTS with DEFAULT reference (no custom audio)")
print("=" * 70)

model_path = "/Users/gabriel/Projects/tts/F5-TTS-pt-br/pt-br/model_last.safetensors"
gen_text = "Olá! Este é um teste de síntese de voz em português brasileiro."
output_file = "./test_output/test_default_ref.wav"

# Test WITHOUT specifying ANY reference audio - use model defaults
cmd = [
    "python", "-m", "f5_tts.infer.infer_cli",
    "--model", "F5TTS_v1_Base",
    "--ckpt_file", model_path,
    "--gen_text", gen_text,
    # NOT specifying --ref_audio or --ref_text
    "--output_dir", "./test_output",
    "--output_file", "test_default_ref.wav",
    "--device", "cpu"
]

print(f"Generated text: {gen_text}")
print(f"Using DEFAULT reference (no custom audio)")
print()

result = subprocess.run(cmd, capture_output=True, text=True)

if result.returncode == 0:
    print("✅ Success! Audio generated with default reference")
    print("This uses the model's built-in reference audio")
else:
    print(f"❌ Failed: {result.stderr}")
    print(f"stdout: {result.stdout}")