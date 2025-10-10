# backend/main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from .rag import retrieve, generate_answer
from .db import save_interaction, save_feedback, healthcheck

app = FastAPI(title="RAG Chat Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # pro produkci omez na FE host
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AskRequest(BaseModel):
    question: str

class AskResponse(BaseModel):
    interaction_id: str
    answer: str

class FeedbackRequest(BaseModel):
    interaction_id: str
    rating: int | None = None  # např. 1–5
    comment: str | None = None

@app.get("/health")
def health():
    ok = healthcheck()
    return {"status": "ok" if ok["ok"] else "down"}

@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    q = req.question.strip()
    if not q:
        raise HTTPException(status_code=400, detail="Question is empty.")
    # 1) RAG retrieve
    docs = retrieve(q, k=5)
    # 2) Generate answer
    answer = generate_answer(q, docs)
    # 3) Save to Mongo
    interaction_id = save_interaction(q, answer, docs)
    return AskResponse(interaction_id=interaction_id, answer=answer)

@app.post("/feedback")
def feedback(req: FeedbackRequest):
    if not req.interaction_id:
        raise HTTPException(status_code=400, detail="Missing interaction_id")
    save_feedback(req.interaction_id, req.rating, req.comment)
    return {"status": "ok"}
