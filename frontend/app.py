import streamlit as st
import requests

API_URL = "http://localhost:8000"

# Check if user is logged in
if "token" not in st.session_state:
    # Show login sidebar only if not logged in
    st.sidebar.header("Přihlášení")
    user = st.sidebar.text_input("Uživatel")
    pwd = st.sidebar.text_input("Heslo", type="password")
    
    if st.sidebar.button("Přihlásit"):
        r = requests.post(f"{API_URL}/login", json={"username": user, "password": pwd})
        if r.status_code == 200:
            st.session_state["token"] = r.json()["access_token"]
            st.session_state["username"] = user  # Store username
            st.sidebar.success("✅ Přihlášeno")
            st.rerun()  # Refresh the page to hide login form
        else:
            st.sidebar.error("❌ Chyba přihlášení")
else:
    st.sidebar.header(f"Přihlášen jako:  {st.session_state.get('username', 'Neznámý')}")
    # Show logout option if logged in
    if st.sidebar.button("Odhlásit"):
        del st.session_state["token"]
        if "username" in st.session_state:
            del st.session_state["username"]
        st.rerun()  # Refresh the page to show login form again

st.title("💬 RAG Chat (Frontend)")
    
# Only show chat interface if logged in
if "token" in st.session_state:
    user_input = st.text_input("Tvůj dotaz:")

    if st.button("Odeslat"):
        with st.spinner("Zpracovávám..."):
            headers = {"Authorization": f"Bearer {st.session_state['token']}"}
            response = requests.post(f"{API_URL}/ask", json={"question": user_input}, headers=headers)
            if response.status_code == 200:
                st.success(response.json()["answer"])
            else:
                st.error("Chyba při volání API.")
else:
    st.info("Prosím, přihlaste se pro použití chatu.")