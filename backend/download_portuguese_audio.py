#!/usr/bin/env python3
"""
Download a real Portuguese audio sample for use as reference
"""

import requests
import os

# Create a simple Portuguese text and save it
portuguese_text = "Olá, meu nome é assistente de voz. Eu falo português brasileiro fluentemente."

# Save the text file
with open("./data/reference_voices/portuguese_real.txt", "w", encoding="utf-8") as f:
    f.write(portuguese_text)

print("Created portuguese_real.txt")
print(f"Text: {portuguese_text}")
print()
print("Now you need to provide a real Portuguese audio file.")
print("Options:")
print()
print("1. Record your own voice saying the text above")
print("   - Use QuickTime, Voice Memos, or any recording app")
print("   - Save as portuguese_real.wav in ./data/reference_voices/")
print()
print("2. Download from a Portuguese podcast or YouTube video")
print("   - Find a clear Portuguese speech sample (5-10 seconds)")
print("   - Extract the audio and save as portuguese_real.wav")
print()
print("3. Use a text-to-speech service to generate clean Portuguese audio")
print("   - Google Cloud TTS, Amazon Polly, or Azure TTS")
print("   - Generate audio for the text above")
print()
print("The audio file should be:")
print("- Clear Portuguese speech (Brazilian or European)")
print("- 5-10 seconds long")
print("- Good quality (no background noise)")
print("- WAV or MP3 format")