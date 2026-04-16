#!/usr/bin/env python
"""
Simple API test script for MiniMax Music API.
"""

import requests

# TODO: 填入你的 API Key
API_KEY = 'sk-cp-lksUSC2RqO7bqfA0UifU-AKSRCZQ_kprhh5EdZKclb2WRnk4QCd8-gyUDH0SitEOJAs-JbixmQi6RUZ6Mq_m2DIXpLc2AnOrvgjZYO1up3diosGcq_P5_-0'

url = "https://api.minimaxi.com/v1/lyrics_generation"

payload = {
    "mode": "write_full_song",
    "prompt": "一首关于夏日海边的轻快情歌"
}

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}"
}

print(f"Testing MiniMax API...")
print(f"URL: {url}")
print(f"Payload: {payload}")
print("-" * 50)

response = requests.post(url, json=payload, headers=headers, timeout=60)

print(f"Status Code: {response.status_code}")
print(f"Response:\n{response.text}")
