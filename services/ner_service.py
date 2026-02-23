import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

SARVAM_API_KEY = os.getenv("SARVAM_API_KEY")

def extract_entities(text: str):

    url = "https://api.sarvam.ai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {SARVAM_API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = f"""
    Extract the following entities from the complaint text:
    - name
    - address
    - company_name

    Return output strictly in JSON format:
    {{
        "name": "",
        "address": "",
        "company_name": ""
    }}

    Complaint:
    {text}
    """

    payload = {
        "model": "sarvam-m",   # apna model name daalo
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0
    }

    response = requests.post(url, headers=headers, json=payload)

    result = response.json()

    try:
        content = result["choices"][0]["message"]["content"]
        return json.loads(content)
    except:
        return {}