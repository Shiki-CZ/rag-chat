from datetime import datetime
from typing import Optional, Dict, Any
from pymongo import MongoClient
from config import settings

_cfg = settings()
_client = MongoClient("mongodb+srv://rag_user:strong_password@cluster0.2sqotml.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0") # _cfg["MONGODB_URI"]
_db = _client["ragbot"] # _cfg["MONGODB_DB"]
_coll = _db["conversations"] # _cfg["MONGODB_COLLECTION"]

def save_interaction(user_question: str, answer: str, retrieved_docs: list[dict]) -> str:
    doc = {
        "type": "interaction",
        "question": user_question,
        "answer": answer,
        "retrieved_docs": retrieved_docs,
        "created_at": datetime.utcnow(),
    }
    res = _coll.insert_one(doc)
    return str(res.inserted_id)

def save_feedback(interaction_id: str, rating: Optional[int], comment: Optional[str]):
    fb = {
        "type": "feedback",
        "interaction_id": interaction_id,
        "rating": rating,
        "comment": comment,
        "created_at": datetime.utcnow(),
    }
    _coll.insert_one(fb)

def healthcheck() -> Dict[str, Any]:
    return {"ok": _db.command("ping")["ok"] == 1}