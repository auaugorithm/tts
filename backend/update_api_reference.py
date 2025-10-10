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
