import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import logging

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)
logging.basicConfig(level=logging.INFO)

st.title("💬 Simple Chatbot with memory")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

for msg in st.session_state["messages"]:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("Zeptej se..."):
    st.session_state["messages"].append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    with st.spinner("Generuji odpověď..."):
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=st.session_state["messages"],
        )
        answer = response.choices[0].message.content

    st.session_state["messages"].append({"role": "assistant", "content": answer})
    st.chat_message("assistant").write(answer)
    logging.info(f"User asked: {prompt}")
    logging.info(f"Assistant answered: {answer}")

with st.sidebar:
    st.header("📜 Historie konverzace")
    if "messages" in st.session_state:
        for i, msg in enumerate(st.session_state["messages"], 1):
            st.markdown(f"**{i}. {msg['role'].capitalize()}:** {msg['content']}")

if st.sidebar.button("♻️ Reset chat"):
    st.session_state["messages"] = []
    st.rerun()