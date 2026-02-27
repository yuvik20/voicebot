from fastapi import APIRouter
from pydantic import BaseModel
from services.rag_service import run_rag
from services.complaint_flow import handle_complaint

router = APIRouter()

class ChatRequest(BaseModel):
    session_id: str
    mode: str   # "faq" or "complaint"
    message: str


@router.post("/chat")
def chat(request: ChatRequest):

    if request.mode == "faq":
        answer = run_rag(request.message)
        return {"response": answer}

    elif request.mode == "complaint":
        response = handle_complaint(request.session_id, request.message)
        
        
        return {"response": response}

    return {"response": "Invalid mode selected."}