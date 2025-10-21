#!/bin/bash

echo "🎯 Trimming Portuguese audio to proper length for F5-TTS"
echo "========================================================="
echo ""

# Backup original files
echo "📦 Creating backups of original files..."
mkdir -p data/reference_voices/backup
cp data/reference_voices/portuguese_real.wav data/reference_voices/backup/portuguese_real_original.wav 2>/dev/null
cp data/reference_voices/portuguese_ref.wav data/reference_voices/backup/portuguese_ref_original.wav 2>/dev/null

echo ""
echo "✂️  Trimming audio files to 10 seconds (from the beginning)..."
echo ""

# Trim portuguese_real.wav to first 10 seconds
if [ -f "data/reference_voices/portuguese_real.wav" ]; then
    echo "Processing portuguese_real.wav..."
    ffmpeg -i data/reference_voices/backup/portuguese_real_original.wav \
           -t 10 \
           -acodec pcm_s16le \
           -ar 44100 \
           data/reference_voices/portuguese_real_trimmed.wav -y

    # Replace original with trimmed version
    mv data/reference_voices/portuguese_real_trimmed.wav data/reference_voices/portuguese_real.wav
    echo "✅ portuguese_real.wav trimmed to 10 seconds"
fi

# Also create a 7-second version for testing
echo ""
echo "Creating alternate 7-second version..."
ffmpeg -i data/reference_voices/backup/portuguese_real_original.wav \
       -t 7 \
       -acodec pcm_s16le \
       -ar 44100 \
       data/reference_voices/portuguese_real_7s.wav -y

echo "✅ portuguese_real_7s.wav created (7 seconds)"

echo ""
echo "📊 Checking new file sizes..."
ls -lh data/reference_voices/portuguese_real*.wav

echo ""
echo "🔍 Verifying durations..."
for file in data/reference_voices/portuguese_real.wav data/reference_voices/portuguese_real_7s.wav; do
    if [ -f "$file" ]; then
        duration=$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$file")
        echo "  $(basename $file): ${duration}s"
    fi
done

echo ""
echo "✨ Done! Audio files trimmed successfully."
echo ""
echo "⚠️  IMPORTANT: The trimmed audio should contain:"
echo "   - Clear Portuguese speech"
echo "   - A single speaker"
echo "   - No music or background noise"
echo ""
echo "If the first 10 seconds don't contain good speech, you can:"
echo "1. Use ffmpeg to extract a different segment:"
echo "   ffmpeg -i input.wav -ss START_TIME -t 10 output.wav"
echo "   (where START_TIME is in seconds, e.g., -ss 30 for starting at 30s)"
echo ""
echo "2. Or use the 7-second version if it's cleaner:"
echo "   cp data/reference_voices/portuguese_real_7s.wav data/reference_voices/portuguese_real.wav"