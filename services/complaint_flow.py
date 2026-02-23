import re
from db.db import SessionLocal
from models.complaint import Complaint
from services.ner_service import extract_entities

# Temporary in-memory session store
user_sessions = {}

def is_valid_phone(phone: str):
    # Static rule → exactly 10 digits
    return bool(re.fullmatch(r"\d{10}", phone))


def handle_complaint(session_id: str, message: str):

    # First time complaint click
    if session_id not in user_sessions:
        user_sessions[session_id] = {"step": "ASK_PHONE"}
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

    return "Something went wrong."