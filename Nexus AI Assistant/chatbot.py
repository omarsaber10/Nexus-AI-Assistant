import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder,
)

from langchain_core.output_parsers import StrOutputParser

# from langchain.memory import ConversationBufferMemory
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv(override=True)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# =========================
# MULTI MODELS
# =========================


def load_llm(model_name="llama-3.3-70b-versatile"):

    return ChatGroq(
        model=model_name,
        groq_api_key=GROQ_API_KEY,
        temperature=0.7,
        max_tokens=1024,
    )


# =========================
# MEMORY
# =========================

# memory = ConversationBufferMemory(return_messages=True)


# =========================
# PROMPT
# =========================

template = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """

You are a world-class AI assistant like ChatGPT and Claude and Gemini.
You MUST:
    - Write clear structured answers
    - Use headings (###)
    - Use bullet points
    - Format code inside triple backticks
    - Keep responses clean and readable
    - Think step-by-step before answering
    - Avoid long unstructured text

            """,
        ),
        MessagesPlaceholder(variable_name="chat_history"),
        (
            "human",
            """
            Context:
            {context}

            Question:
            {user_input}
            """,
        ),
    ]
)

parser = StrOutputParser()

# =========================
# RAG SYSTEM
# =========================


def create_vector_store(uploaded_file):

    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    loader = PyPDFLoader("temp.pdf")

    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )

    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.from_documents(chunks, embeddings)

    return vectorstore


# =========================
# MAIN CHAT FUNCTION
# =========================


def get_ai_response(
    user_input,
    chat_history,
    model_name,
    vectorstore=None,
    temperature=0.7,
):

    try:

        llm = load_llm(model_name)

        chain = template | llm | parser

        context = "No additional context"

        if vectorstore:

            docs = vectorstore.similarity_search(user_input, k=3)

            context = "\n\n".join([doc.page_content for doc in docs])

        response = chain.invoke(
            {
                "user_input": user_input,
                "chat_history": chat_history[-6:],
                "context": context,
            }
        )

        # memory.save_context(
        #     {"input": user_input},
        #     {"output": response},
        # )

        return response

    except Exception as e:

        return f"Error: {str(e)}"
