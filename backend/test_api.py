#!/usr/bin/env python
import requests
import json
import time

# API endpoint
url = "http://localhost:8000/api/tts/generate"

# Request data
data = {
    "text": "Olá! Agora o sistema de síntese de voz está funcionando corretamente em português brasileiro.",
    "format": "mp3"
}

print("Testing API with Portuguese text...")
print(f"Text: {data['text']}")

# Send request
response = requests.post(url, json=data)

if response.status_code == 200:
    result = response.json()
    job_id = result['job_id']
    print(f"✅ Job created: {job_id}")

    # Wait for completion
    print("Waiting for audio generation...")
    time.sleep(2)

    # Check status
    status_url = f"http://localhost:8000/api/tts/status/{job_id}"

    for i in range(30):  # Wait up to 30 seconds
        status_response = requests.get(status_url)
        if status_response.status_code == 200:
            status = status_response.json()
            if status['status'] == 'completed':
                print(f"✅ Audio generated successfully!")
                print(f"   Audio URL: {status['result']['audio_url']}")
                print(f"   Duration: {status['result']['duration_seconds']} seconds")
                break
            elif status['status'] == 'failed':
                print(f"❌ Generation failed: {status}")
                break
        time.sleep(1)

else:
    print(f"❌ Error: {response.status_code}")
    print(response.text)