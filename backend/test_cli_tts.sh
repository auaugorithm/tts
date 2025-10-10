#!/bin/bash

echo "Testing F5-TTS CLI with Portuguese model..."

source venv/bin/activate

# Configuration
MODEL_PATH="/Users/gabriel/Projects/tts/F5-TTS-pt-br/pt-br/model_last.safetensors"
OUTPUT_DIR="./test_output"
TEXT="Olá! Este é um teste de síntese de voz em português brasileiro. A tecnologia de inteligência artificial está evoluindo rapidamente."

mkdir -p $OUTPUT_DIR

echo "Model: $MODEL_PATH"
echo "Text: $TEXT"
echo "Output: $OUTPUT_DIR/test_cli.wav"

# Run TTS generation without reference audio (will use model defaults)
python -m f5_tts.infer.infer_cli \
    --model F5TTS_v1_Base \
    --ckpt_file "$MODEL_PATH" \
    --gen_text "$TEXT" \
    --output_dir "$OUTPUT_DIR" \
    --output_file "test_cli.wav" \
    --device cpu

echo "Done! Check $OUTPUT_DIR/test_cli.wav"
ls -lh $OUTPUT_DIR/