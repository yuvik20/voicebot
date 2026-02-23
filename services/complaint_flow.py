import re
from db.db import SessionLocal
from models.complaint import Complaint
from services.ner_service import extract_entities

# Temporary in-memory session store
user_sessions = {}


def is_valid_phone(phone: str):
    return bool(re.fullmatch(r"[6-9]\d{9}", phone))


def handle_complaint(session_id: str, message: str):

    # First time complaint click
    if session_id not in user_sessions:
        user_sessions[session_id] = {"step": "ASK_PHONE","entities": {}}
        return "Please enter your 10 digit phone number."

    step = user_sessions[session_id]["step"]

    if step == "ASK_PHONE":

        if not is_valid_phone(message):
            return "Invalid phone number. Please enter a valid 10 digit phone number."

        user_sessions[session_id]["phone"] = message
        user_sessions[session_id]["step"] = "ASK_COMPLAINT"

        return "Phone number verified. Please write your complaint in detail."

    elif step == "ASK_COMPLAINT":
        phone = user_sessions[session_id]["phone"]

        # Extract entities using Sarvam NER
        entities = extract_entities(message)
        if not isinstance(entities, dict):
            entities = {}

        required_fields = ["user_name", "address", "company_name"]

        missing_fields = []

        for field in required_fields:
            if not entities.get(field):
                missing_fields.append(field)

        # If missing entities → ask again
        if missing_fields:
            return f"Please provide your {missing_fields[0]}."

        # If all entities present → save complaint
        db = SessionLocal()

        complaint = Complaint(
            phone=phone,
            complaint_text=message,
            extracted_entities=entities
        )

        db.add(complaint)
        db.commit()
        db.close()

        del user_sessions[session_id]

        return "Your complaint has been registered successfully."