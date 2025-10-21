#!/usr/bin/env python3
"""
Test F5-TTS without specifying reference text - let the model infer it
"""

import subprocess
import os

print("Testing F5-TTS WITHOUT reference text (auto-transcription mode)")
print("=" * 70)

model_path = "/Users/gabriel/Projects/tts/F5-TTS-pt-br/pt-br/model_last.safetensors"
ref_audio = "./data/reference_voices/portuguese_real.wav"
gen_text = "Olá! Este é um teste de síntese de voz em português."
output_file = "./test_output/test_no_ref_text.wav"

# Test WITHOUT specifying ref_text - let model auto-transcribe
cmd = [
    "python", "-m", "f5_tts.infer.infer_cli",
    "--model", "F5TTS_v1_Base",
    "--ckpt_file", model_path,
    "--gen_text", gen_text,
    "--ref_audio", ref_audio,
    # NOT specifying --ref_text to let model auto-transcribe
    "--output_dir", "./test_output",
    "--output_file", "test_no_ref_text.wav",
    "--device", "cpu"
]

print(f"Reference audio: {ref_audio}")
print(f"Generated text: {gen_text}")
print(f"NOT providing reference text - letting model auto-transcribe")
print()

result = subprocess.run(cmd, capture_output=True, text=True)

if result.returncode == 0:
    print("✅ Success! Audio generated without explicit ref_text")
    print("This means the model will auto-transcribe the reference audio")
else:
    print(f"❌ Failed: {result.stderr}")
    print(f"stdout: {result.stdout}")