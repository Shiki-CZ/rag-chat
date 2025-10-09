from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import Request
from fastapi import HTTPException
from backend.auth import create_access_token
from backend.rag import ask_llm
from backend.config import Config

app = FastAPI(title="RAG Chat Backend")
config = Config()

OPENAI_KEY = config.get_secret("OPENAI-API-KEY")
MONGODB_URI = config.get_secret("MONGODB-URI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # pro vývoj povoleno vše
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/ask")
async def ask(request: Request):
    data = await request.json()
    question = data.get("question", "")
    answer = ask_llm(question)
    return {"answer": answer}

@app.post("/login")
async def login(credentials: dict):
    username = credentials.get("username")
    password = credentials.get("password")
    if username == "admin" and password == "1234":
        token = create_access_token({"sub": username})
        return {"access_token": token, "token_type": "bearer"}
    raise HTTPException(status_code=401, detail="Neplatné přihlašovací údaje")

@app.get("/secrets-test")
async def test():
    return {"openai_key_exists": bool(OPENAI_KEY), "mongo_uri_exists": bool(MONGODB_URI)}