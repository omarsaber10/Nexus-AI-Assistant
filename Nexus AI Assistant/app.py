import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage

from chatbot import get_ai_response, create_vector_store

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Nexus AI",
    page_icon="🤖",
    layout="centered",
)

st.title("Nexus AI Assistant")


# =========================
# SIDEBAR (PRO SETTINGS)
# =========================

st.sidebar.header("⚙️ Settings")

model_name = st.sidebar.selectbox(
    "Choose Model",
    [
        "llama-3.3-70b-versatile",
        "llama3-70b-8192",
        "gemma2-9b-it",
    ],
)

temperature = st.sidebar.slider(
    "Creativity (Temperature)",
    0.0,
    1.0,
    0.7,
)

uploaded_file = st.sidebar.file_uploader(
    "Upload PDF (RAG)",
    type=["pdf"],
)

vectorstore = None

if uploaded_file:
    with st.spinner("Processing PDF..."):
        vectorstore = create_vector_store(uploaded_file)
    st.sidebar.success("PDF Ready")


# =========================
# SESSION STATE (MEMORY)
# =========================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "display_history" not in st.session_state:
    st.session_state.display_history = []


# =========================
# CHAT DISPLAY (CLEAN UI)
# =========================

for role, message in st.session_state.display_history:

    with st.chat_message(role):
        st.markdown(message)


# =========================
# USER INPUT
# =========================

user_input = st.chat_input("Ask anything...")

if user_input:

    # show user message
    st.session_state.display_history.append(("user", user_input))
    st.session_state.chat_history.append(HumanMessage(content=user_input))

    with st.chat_message("assistant"):

        placeholder = st.empty()
        full_response = ""

        # get response from backend
        response = get_ai_response(
            user_input=user_input,
            chat_history=st.session_state.chat_history,
            model_name=model_name,
            vectorstore=vectorstore,
            temperature=temperature,
        )

        # =========================
        # STREAMING EFFECT (IMPROVED)
        # =========================

        for chunk in response.split(" "):

            full_response += chunk + " "

            placeholder.markdown(full_response)

        # save assistant response
        st.session_state.chat_history.append(AIMessage(content=response))

        st.session_state.display_history.append(("assistant", response))


# =========================
# CLEAR CHAT
# =========================

st.sidebar.divider()

if st.sidebar.button("Clear Conversation"):

    st.session_state.chat_history = []
    st.session_state.display_history = []

    st.rerun()
