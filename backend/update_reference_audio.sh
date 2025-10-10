#!/bin/bash

echo "Portuguese Reference Audio Updater"
echo "=================================="
echo ""

# Check if user provided an audio file
if [ -z "$1" ]; then
    echo "Usage: ./update_reference_audio.sh <path_to_portuguese_audio_file>"
    echo ""
    echo "Example:"
    echo "  ./update_reference_audio.sh ~/Downloads/portuguese_sample.wav"
    echo ""
    echo "The audio should be:"
    echo "  - Clear Portuguese speech"
    echo "  - 5-10 seconds long"
    echo "  - WAV or MP3 format"
    exit 1
fi

SOURCE_FILE="$1"

# Check if file exists
if [ ! -f "$SOURCE_FILE" ]; then
    echo "Error: File not found: $SOURCE_FILE"
    exit 1
fi

# Get file extension
EXT="${SOURCE_FILE##*.}"

# Convert to WAV if needed
if [ "$EXT" = "mp3" ] || [ "$EXT" = "MP3" ]; then
    echo "Converting MP3 to WAV..."
    ffmpeg -i "$SOURCE_FILE" -acodec pcm_s16le -ar 44100 ./data/reference_voices/portuguese_real.wav -y
elif [ "$EXT" = "wav" ] || [ "$EXT" = "WAV" ]; then
    echo "Copying WAV file..."
    cp "$SOURCE_FILE" ./data/reference_voices/portuguese_real.wav
else
    echo "Unsupported format: $EXT (use WAV or MP3)"
    exit 1
fi

echo "✅ Audio copied to ./data/reference_voices/portuguese_real.wav"

# Create matching text file
echo "Creating matching text file..."
cat > ./data/reference_voices/portuguese_real.txt << 'EOF'
Olá, meu nome é assistente de voz. Eu falo português brasileiro fluentemente.
EOF

echo "✅ Text file created at ./data/reference_voices/portuguese_real.txt"
echo ""
echo "IMPORTANT: Make sure the audio file contains Portuguese speech saying:"
echo "  'Olá, meu nome é assistente de voz. Eu falo português brasileiro fluentemente.'"
echo ""
echo "Or update the text file to match what is actually said in the audio."
echo ""
echo "Now updating the API to use this reference..."

# Update the API to use the new reference
cat > ./update_api_reference.py << 'EOF'
import fileinput
import sys

# Update the API to use portuguese_real instead of portuguese_ref
with open('api/routes/tts.py', 'r') as f:
    content = f.read()

# Replace the reference audio path
content = content.replace(
    'portuguese_ref_audio = "./data/reference_voices/portuguese_ref.wav"',
    'portuguese_ref_audio = "./data/reference_voices/portuguese_real.wav"'
)

# Replace the text file path
content = content.replace(
    'portuguese_ref_text = "A inteligência artificial vem tornando a vida das pessoas cada vez mais simples."',
    'portuguese_ref_text = "Olá, meu nome é assistente de voz. Eu falo português brasileiro fluentemente."'
)

with open('api/routes/tts.py', 'w') as f:
    f.write(content)

print("✅ API updated to use new reference audio")
EOF

source venv/bin/activate && python update_api_reference.py

echo ""
echo "🎉 Done! The API is now using the real Portuguese audio as reference."
echo ""
echo "You may need to restart the backend server for changes to take effect:"
echo "  1. Press Ctrl+C to stop the current server"
echo "  2. Run: ./run.sh"