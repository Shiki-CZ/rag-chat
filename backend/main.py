import os
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor

conn_str = os.getenv("APPLICATIONINSIGHTS_CONNECTION_STRING")
if conn_str:
    print("[INFO] Initializing Azure Monitor telemetry...")
    configure_azure_monitor(connection_string=conn_str)
else:
    print("[WARN] Application Insights connection string not found.")

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from rag import retrieve, generate_answer
from db import save_interaction, save_feedback, healthcheck

app = FastAPI(title="RAG Chat Backend")
FastAPIInstrumentor.instrument_app(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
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
    rating: int | None = None 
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
    docs = retrieve(q, k=5)
    answer = generate_answer(q, docs)
    interaction_id = save_interaction(q, answer, docs)
    return AskResponse(interaction_id=interaction_id, answer=answer)

@app.post("/feedback")
def feedback(req: FeedbackRequest):
    if not req.interaction_id:
        raise HTTPException(status_code=400, detail="Missing interaction_id")
    save_feedback(req.interaction_id, req.rating, req.comment)
    return {"status": "ok"}
