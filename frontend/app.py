import os
import streamlit as st
import requests
from dotenv import load_dotenv

load_dotenv()

BACKEND_URL = os.getenv("BACKEND_URL")
#BACKEND_URL = "https://rag-backend-app-eaeddbgegfgpdhbm.westeurope-01.azurewebsites.net"
st.set_page_config(page_title="RAG Chat", page_icon="💬", layout="centered")
st.title("💬 RAG Chat")

if "history" not in st.session_state:
    st.session_state.history = []
if "last_interaction_id" not in st.session_state:
    st.session_state.last_interaction_id = None

q = st.text_input("Zeptej se:", placeholder="Např. Jak funguje Azure AI Search?")
if st.button("Odeslat", type="primary"):
    if q.strip():
        with st.spinner("Dotazuji se…"):
            try:
                r = requests.post(f"{BACKEND_URL}/ask", json={"question": q}, timeout=60)
                r.raise_for_status()
                data = r.json()
                st.session_state.history.append(("Ty", q))
                st.session_state.history.append(("Asistent", data["answer"]))
                st.session_state.last_interaction_id = data["interaction_id"]
            except Exception as e:
                st.error(f"Chyba: {e}")

st.divider()
st.sidebar.info(f"📡 Backend URL: {BACKEND_URL}")
st.subheader("Konverzace")
for who, msg in st.session_state.history:
    st.markdown(f"**{who}:** {msg}")

st.divider()
st.subheader("Feedback na poslední odpověď")
col1, col2 = st.columns(2)
with col1:
    rating = st.slider("Hodnocení", 1, 5, 5)
with col2:
    comment = st.text_input("Komentář (volitelné)")

if st.button("Odeslat feedback"):
    if st.session_state.last_interaction_id:
        try:
            r = requests.post(
                f"{BACKEND_URL}/feedback",
                json={
                    "interaction_id": st.session_state.last_interaction_id,
                    "rating": rating,
                    "comment": comment or None,
                },
                timeout=30
            )
            r.raise_for_status()
            st.success("Díky! Uloženo.")
        except Exception as e:
            st.error(f"Chyba: {e}")
    else:
        st.warning("Nejdřív polož otázku, ať máme co hodnotit.")
