import re
from db.db import SessionLocal
from models.complaint import Complaint
from services.ner_service import extract_entities
import json

# Temporary in-memory session store
user_sessions = {}


def is_valid_phone(phone: str):
    return bool(re.fullmatch(r"[6-9]\d{9}", phone))


def handle_complaint(session_id: str, message: str):

    # First time complaint click
    if session_id not in user_sessions:
        user_sessions[session_id] = {
            "step": "ASK_PHONE",
            "entities": {
                "name": None,
                "address": None,
                "company_name": None,
                "complaint_summary": None
            }
        }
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
        entities = extract_entities(message)

        stored_entities = user_sessions[session_id]["entities"]

        for key, value in entities.items():
            if value and not stored_entities.get(key):
                stored_entities[key] = value

        missing_fields = [
            key for key, value in stored_entities.items() if not value
        ]

        if missing_fields:
            friendly_names = {
                "name": "full name",
                "address": "complete address",
                "company_name": "company name",
                "complaint_summary": "complaint details"
            }

            field = missing_fields[0]
            return f"Please provide your {friendly_names[field]}."
        # ✅ All entities collected → save complaint
        db = SessionLocal()

        complaint = Complaint(
            phone=phone,
            complaint_text=stored_entities["complaint_summary"],
            extracted_entities=json.dumps(stored_entities)
        )

        # complaint = Complaint(
        #     phone=phone,
        #     complaint_text=message,
        #     extracted_entities=stored_entities
        # )

        db.add(complaint)
        db.commit()
        db.close()

        del user_sessions[session_id]

        return "Your complaint has been registered successfully."