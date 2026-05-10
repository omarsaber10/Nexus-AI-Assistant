# Nexus AI Assistant

<p align="center">
  <img src="https://img.shields.io/badge/AI-Chatbot-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Powered%20by-Groq-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-red?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Language-Python-green?style=for-the-badge" />
</p>

---

## Overview

**Nexus AI** is a modern AI-powered conversational assistant built using Streamlit and LangChain. It integrates powerful large language models via Groq and supports Retrieval-Augmented Generation (RAG) with PDF documents.

The system is designed to replicate a professional AI experience similar to ChatGPT and Claude, with a clean UI, multi-model selection, and scalable architecture.

---

## Demo

<p align="center">
  <img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExd2V1d3F2b2x0bWJ0bG1kY2V0b2V2bW1qY2V6b3R4bW5zY3B3aCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/3o7aD2saalBwwftBIY/giphy.gif" width="700" />
</p>

---

## Features

- ChatGPT-like modern UI
- Multi-model support (Groq LLMs)
- Conversational memory (session-based)
- PDF-based RAG system
- Real-time streaming-like responses
- Clean Markdown-formatted answers
- Sidebar configuration panel
- Scalable architecture for AI extensions

---

## Tech Stack

- Python
- Streamlit
- LangChain
- Groq API
- FAISS Vector Database
- HuggingFace Embeddings
- PyPDF

---

## Project Structure

```
finalchat/
│── app.py              # Streamlit frontend
│── chatbot.py          # AI backend logic + RAG pipeline
│── .env                # API keys
│── requirements.txt    # Dependencies
```

---

## Installation

### 1. Clone Repository
```bash
git clone <repo-url>
cd finalchat
```

### 2. Create Virtual Environment
```bash
python -m venv venv
```

### 3. Activate Environment

Windows:
```bash
venv\Scripts\activate
```

Mac/Linux:
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

## Run Project

```bash
streamlit run app.py
```

---

## How It Works

### 1. Chat System
User input is stored in session state and passed with conversation history to the LLM.

### 2. RAG System
- PDF is uploaded
- Text is split into chunks
- Embeddings are generated
- FAISS retrieves relevant context
- Context is injected into prompts

### 3. Multi-Model Support
Users can switch between different Groq LLMs dynamically.

---

## Future Improvements

- True token-by-token streaming
- Voice input/output integration
- Persistent database memory (SQLite / MongoDB)
- Authentication system
- Multi-agent AI system

---

## Author

Developed as a professional AI chatbot project for learning and portfolio demonstration.

