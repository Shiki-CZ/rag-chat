from typing import List, Dict
from openai import AzureOpenAI
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery
from config import settings

_cfg = settings()

# --- Azure OpenAI client ---
aoai_client = AzureOpenAI(
    azure_endpoint=_cfg["AOAI_ENDPOINT"],
    api_key=_cfg["AOAI_API_KEY"],
    api_version=_cfg["AOAI_API_VERSION"],
)

CHAT_DEPLOY = _cfg["AOAI_CHAT_DEPLOY"]
EMB_DEPLOY  = _cfg["AOAI_EMB_DEPLOY"]

# --- Azure AI Search client ---
search_client = SearchClient(
    endpoint=_cfg["SEARCH_ENDPOINT"],
    index_name=_cfg["SEARCH_INDEX"],
    credential=AzureKeyCredential(_cfg["SEARCH_KEY"]),
)


# --- Embedding function ---
def embed(text: str) -> List[float]:
    emb = aoai_client.embeddings.create(
        model=EMB_DEPLOY,
        input=text
    )
    return emb.data[0].embedding  # type: ignore

# --- RAG retrieval ---
def retrieve(question: str, k: int = 5) -> List[Dict]:
    """Provádí vektorové vyhledávání pomocí Azure AI Search."""
    q_vec = embed(question)
    vector_query = VectorizedQuery(
        vector=q_vec,
        k_nearest_neighbors=k,
        fields="embedding"  # přesně podle názvu pole v indexu
    )

    results = search_client.search(
        search_text=question,  # None = čistě vektorové vyhledávání
        vector_queries=[vector_query],
        top=k,
        select=["id", "question", "answer"]
    )

    docs = []
    for r in results:
        docs.append({
            "id": r.get("id"),
            "content": f"Q: {r.get('question')}\nA: {r.get('answer')}"
        })
    return docs


# --- Prompt builder ---
def build_prompt(question: str, docs: List[Dict]) -> str:
    snippets = "\n\n".join(f"- {d['content']}" for d in docs if d.get("content"))
    system = (
        "Jsi asistent, který odpovídá stručně a věcně. "
        "Používej pouze fakta z poskytnutého kontextu. "
        "Pokud si nejsi jistý, odpověz, že to nevíš."
    )
    user = f"""Otázka: {question}

KONTEXT (relevantní dokumenty):
{snippets}
"""
    return system, user


# --- Answer generation ---
def generate_answer(question: str, docs: List[Dict]) -> str:
    system, user = build_prompt(question, docs)
    resp = aoai_client.chat.completions.create(
        model=CHAT_DEPLOY,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        max_completion_tokens=600,
    )
    return resp.choices[0].message.content.strip()  # type: ignore
