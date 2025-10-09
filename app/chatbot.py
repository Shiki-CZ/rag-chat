import streamlit as st
from openai import AzureOpenAI
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential
from dotenv import load_dotenv
import os

from bson.objectid import ObjectId
from backend.db import save_conversation

load_dotenv()

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
key = os.getenv("AZURE_OPENAI_KEY")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
api_version = os.getenv("AZURE_OPENAI_API_VERSION")
search_endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
search_key = os.getenv("AZURE_SEARCH_KEY")

client = AzureOpenAI(
    azure_endpoint=endpoint,
    api_key=key,
    api_version=api_version,
)

search_client = SearchClient(
    endpoint=search_endpoint,
    index_name="faqs-index",
    credential=AzureKeyCredential(search_key)
)


def search_knowledge(query: str) -> str:
    results = search_client.search(query)
    context = "\n".join([r["answer"] for r in results])
    return context

st.title("💬 Chatbot – Azure OpenAI with RAG")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

for msg in st.session_state["messages"]:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("Zeptej se..."):
    st.session_state["messages"].append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    # vyhledání v Azure AI Search
    context = search_knowledge(prompt)

    with st.spinner("Generuji odpověď..."):
        response = client.chat.completions.create(
            model=deployment,   # používáme název deploymentu!
            messages=[
                {"role": "system", "content": f"Použij následující znalosti k odpovědi:\n{context}"},
                *st.session_state["messages"]
            ],
        )
        answer = response.choices[0].message.content
        save_conversation(prompt, answer)

        col1, col2 = st.columns(2)
        if col1.button("👍 Užitečné"):
            save_conversation(prompt, answer, feedback="positive")
        if col2.button("👎 Nepřesné"):
            save_conversation(prompt, answer, feedback="negative")

        

    st.session_state["messages"].append({"role": "assistant", "content": answer})
    st.chat_message("assistant").write(answer)
