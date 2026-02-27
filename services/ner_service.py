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
    You are a strict complaint data validator and extractor.

    Extract the following fields from the complaint text:

    - name (must be a real human name, not random words)
    - address (must be a real city/state/full address, not random text)
    - company_name (must be a realistic company/shop/platform name)
    - complaint_summary (clear 1-line complaint description)

    STRICT RULES:
    - If a value is unclear, incomplete, fake, or random text → return null.
    - If address is something like "livin", "uno", "abc", return null.
    - If company name looks fake or meaningless, return null.
    - If name is not a proper human name, return null.

    Return ONLY valid JSON in this format:

    {{
        "name": null,
        "address": null,
        "company_name": null,
        "complaint_summary": null
    }}
    
    Complaint text:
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