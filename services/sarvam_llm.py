"""
Sarvam API integration for beautifying FAQ answers.
Replace the implementation below with actual Sarvam LLM API call when ready.
"""
import os


def beautify_answer(raw_answer: str) -> str:
    """
    Beautify the raw FAQ answer using Sarvam API.
    TODO: Call Sarvam API (SARVAM_BASE_URL, SARVAM_API_KEY) to rewrite/beautify the answer.
    """
    # Placeholder: return as-is until Sarvam API is wired
    return raw_answer

def extract_entities_from_text(text):
    prompt = f"""
    Extract the following entities from the text:
    - user_name
    - address
    - company_name

    Return JSON format.

    Text: {text}
    """

    # call sarvam api here
    # return parsed json
