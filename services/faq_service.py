# FAQ flow uses rag_service: ChromaDB (persistent) + Q&A from db/en.json, db/hi.json + Sarvam beautify
from services.rag_service import run_rag

# Re-export for any code that imports from faq_service
__all__ = ["run_rag"]