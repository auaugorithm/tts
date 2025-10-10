#!/bin/bash

echo "Testing F5-TTS with Portuguese reference text..."

source venv/bin/activate

# Configuration
MODEL_PATH="/Users/gabriel/Projects/tts/F5-TTS-pt-br/pt-br/model_last.safetensors"
OUTPUT_DIR="./test_output"
TEXT="Olá! Agora estou falando português corretamente. A inteligência artificial é incrível."
REF_TEXT="Olá, meu nome é assistente de voz. Eu falo português brasileiro fluentemente."

mkdir -p $OUTPUT_DIR

echo "Text: $TEXT"
echo "Reference text: $REF_TEXT"
echo ""

# Run with Portuguese reference text
python -m f5_tts.infer.infer_cli \
    --model F5TTS_v1_Base \
    --ckpt_file "$MODEL_PATH" \
    --gen_text "$TEXT" \
    --ref_text "$REF_TEXT" \
    --output_dir "$OUTPUT_DIR" \
    --output_file "test_portuguese.wav" \
    --device cpu

echo ""
echo "Done! Audio should now be proper Portuguese speech."
ls -lh $OUTPUT_DIR/test_portuguese.wav