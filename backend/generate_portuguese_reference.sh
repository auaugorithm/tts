#!/bin/bash

echo "Generating Portuguese reference audio..."

source venv/bin/activate

MODEL_PATH="/Users/gabriel/Projects/tts/F5-TTS-pt-br/pt-br/model_last.safetensors"
REF_TEXT="A inteligência artificial vem tornando a vida das pessoas cada vez mais simples."
OUTPUT_DIR="./data/reference_voices"

mkdir -p $OUTPUT_DIR

# Generate the reference audio using Portuguese text for both gen and ref
python -m f5_tts.infer.infer_cli \
    --model F5TTS_v1_Base \
    --ckpt_file "$MODEL_PATH" \
    --gen_text "$REF_TEXT" \
    --ref_text "$REF_TEXT" \
    --output_dir "$OUTPUT_DIR" \
    --output_file "portuguese_ref.wav" \
    --device cpu

echo ""
echo "Reference audio created at: $OUTPUT_DIR/portuguese_ref.wav"
echo "Reference text saved at: $OUTPUT_DIR/portuguese_text.txt"

# Save the reference text
echo "$REF_TEXT" > "$OUTPUT_DIR/portuguese_ref.txt"

ls -lh $OUTPUT_DIR/portuguese_ref.*