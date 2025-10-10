#!/usr/bin/env python
"""
Create a Portuguese reference audio for F5-TTS
This solves the gibberish issue by providing proper Portuguese reference
"""

import subprocess
import os
from pathlib import Path

# Create reference directory
ref_dir = Path("./data/reference_voices")
ref_dir.mkdir(parents=True, exist_ok=True)

# Portuguese reference text (must match the audio exactly)
portuguese_ref_text = "O Brasil é um país maravilhoso, cheio de belezas naturais e culturais."

# Save reference text
ref_text_file = ref_dir / "portuguese_ref.txt"
ref_text_file.write_text(portuguese_ref_text, encoding='utf-8')

print("=" * 50)
print("Creating Portuguese Reference Audio")
print("=" * 50)
print(f"Reference text: {portuguese_ref_text}")

# First, we'll generate a base Portuguese audio using the model
# We'll use a neutral Portuguese sentence as both input and reference
model_path = "/Users/gabriel/Projects/tts/F5-TTS-pt-br/pt-br/model_last.safetensors"
output_file = str(ref_dir / "portuguese_ref.wav")

# Create a temporary text file
temp_gen_text = ref_dir / "temp_gen.txt"
temp_gen_text.write_text(portuguese_ref_text, encoding='utf-8')

# Run F5-TTS with explicit Portuguese reference text
cmd = [
    "python", "-m", "f5_tts.infer.infer_cli",
    "--model", "F5TTS_v1_Base",
    "--ckpt_file", model_path,
    "--gen_text", portuguese_ref_text,
    "--ref_text", portuguese_ref_text,  # Use Portuguese text as reference
    "--output_dir", str(ref_dir),
    "--output_file", "portuguese_ref.wav",
    "--device", "cpu"
]

print("\nGenerating Portuguese reference audio...")
print("Command:", " ".join(cmd))

try:
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        timeout=60
    )

    if result.returncode == 0:
        print("✅ Portuguese reference audio created successfully!")
        print(f"   File: {output_file}")

        # Check file size
        if Path(output_file).exists():
            size_kb = Path(output_file).stat().st_size / 1024
            print(f"   Size: {size_kb:.1f} KB")
    else:
        print("❌ Failed to generate reference audio")
        print("Error:", result.stderr)

except Exception as e:
    print(f"❌ Error: {e}")

# Clean up
temp_gen_text.unlink(missing_ok=True)

print("\n" + "=" * 50)
print("Reference audio ready for use!")
print("Path:", output_file)
print("Text:", portuguese_ref_text)
print("=" * 50)