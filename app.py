import streamlit as st
from src.config import Config
from src.vector_store import load_vector_store, build_vector_store
from src.retriever import get_retriever
from src.chatbot import build_qa_chain, ask
import os 

st.set_page_config(page_title="NovaCart FAQ Chatbot", page_icon="💬", layout="centered")

st.markdown("<h2 style='text-align:center;'>💬 Frequently Asked Questions Chatbot</h2>", unsafe_allow_html=True)
st.caption("Smart asisstant who is making responses from infromation base.")

if "messages" not in st.session_state:
    st.session_state.messages = []

chroma_path = Config.CHROMA_DB_PATH
if not os.path.exists(chroma_path) or not os.listdir(chroma_path):
    with st.spinner("Creating Database..."):
        db = build_vector_store()
else:
    db = load_vector_store()

retriever = get_retriever(chroma_path)
chain = build_qa_chain(retriever)

for msg in st.session_state.messages:
    role, text = msg["role"], msg["content"]
    if role == "user":
        st.markdown(f"<div style='background-color:#DCF8C6; padding:10px; border-radius:10px; margin-bottom:5px;'><b>👤 You:</b><br>{text}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div style='background-color:#E6E6E6; padding:10px; border-radius:10px; margin-bottom:5px;'><b>🤖 Assistant:</b><br>{text}</div>", unsafe_allow_html=True)

user_input = st.chat_input("Ask something about NovaCart...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.spinner("Assitant is thinking.."):
        response = ask(chain,user_input)
        answer = response["answer"]

    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.rerun()