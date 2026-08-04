import streamlit as st
from dotenv import load_dotenv
import os

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# -------------------------
# Load API Key
# -------------------------
# -------------------------
# Load API Key
# -------------------------
# -------------------------
# Load API Key
# -------------------------
load_dotenv()

api_key = os.getenv("MISTRAL_API_KEY")

try:
    api_key = st.secrets["MISTRAL_API_KEY"]
except Exception:
    pass
# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="CampusBuddy",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 CampusBuddy")
st.caption("Your AI Campus Buddy")

# -------------------------
# Initialize Model
# -------------------------
model = ChatMistralAI(
    model="mistral-small-latest",
    api_key=api_key,
)

# -------------------------
# Chat History
# -------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content="You are a helpful assistant.")]

# -------------------------
# Display Chat
# -------------------------
for message in st.session_state.messages:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(message.content)

# -------------------------
# User Input
# -------------------------
prompt = st.chat_input("Ask me anything...")

if prompt:
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.spinner("Thinking..."):
        try:
            response = model.invoke(st.session_state.messages)
            st.session_state.messages.append(AIMessage(content=response.content))
        except Exception as e:
            st.session_state.messages.append(AIMessage(content=f"⚠️ Error: {str(e)}"))
    st.rerun()
