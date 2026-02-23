import os
import json
import uuid
import chromadb
from sentence_transformers import SentenceTransformer

# =========================
# Paths
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Vector DB at project root (voice_bot/chroma_db) so it's visible next to db/, app/, etc.
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))
CHROMA_PATH = os.path.join(PROJECT_ROOT, "chroma_db")
# db folder (en.json, hi.json) is at project root
DB_DIR = os.path.join(PROJECT_ROOT, "db")

# =========================
# Embedding Model
# =========================
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# =========================
# Chroma Persistent Client
# =========================
client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = client.get_or_create_collection(name="faq_collection")


# =========================
# Initialize Vector DB
# =========================
def initialize_vector_db():

    if collection.count() > 0:
        print("✅ Vector DB already initialized (chroma_db at:", CHROMA_PATH, ")")
        return

    print("🚀 Initializing Vector DB at:", CHROMA_PATH)

    en_path = os.path.join(DB_DIR, "en.json")
    hi_path = os.path.join(DB_DIR, "hi.json")

    print("EN Path:", en_path)
    print("HI Path:", hi_path)

    all_data = []

    if os.path.exists(en_path):
        with open(en_path, "r", encoding="utf-8") as f:
            all_data.extend(json.load(f))
    else:
        print("❌ en.json not found")

    if os.path.exists(hi_path):
        with open(hi_path, "r", encoding="utf-8") as f:
            all_data.extend(json.load(f))
    else:
        print("❌ hi.json not found")

    if not all_data:
        print("❌ No data loaded. Check JSON files.")
        return

    for item in all_data:
        question = item["question"]
        answer = item["answer"]

        # Embed question + answer (better retrieval)
        text_to_embed = question + " " + answer
        embedding = model.encode(text_to_embed).tolist()

        collection.add(
            ids=[str(uuid.uuid4())],
            embeddings=[embedding],
            documents=[answer],
            metadatas=[{"question": question}]
        )

    print("✅ Total vectors stored:", collection.count())


# =========================
# RAG Search
# =========================
def run_rag(query: str):
    # If vector DB not initialized (empty), initialize once and embed all Q&A from JSON
    initialize_vector_db()

    query_embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=1
    )

    documents = results.get("documents", [[]])[0]

    if not documents:
        print("📭 Vector DB: No similar FAQ found for query.")
        return "Sorry, no FAQ found."

    raw_answer = documents[0]
    print("📚 Vector DB: Answer retrieved from ChromaDB (similarity search).")
    print("   → Raw answer (from vector DB):", raw_answer[:80] + "..." if len(raw_answer) > 80 else raw_answer)

    try:
        from services.sarvam_llm import beautify_answer
        print("✨ Sarvam API: Beautifying the retrieved answer (not the user question).")
        beautified = beautify_answer(raw_answer)
        print("   → Beautified answer sent to user.")
        return beautified
    except Exception as e:
        print("⚠️ Sarvam beautify failed, returning raw answer:", e)
        return raw_answer


# =========================
# Run
# =========================
if __name__ == "__main__":
    initialize_vector_db()