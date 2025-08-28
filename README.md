# Smart Librarian – RAG + Tool (CLI & Streamlit)

## What it does
- Stores 10+ book summaries and performs semantic search (RAG) with **ChromaDB**.
- Uses **OpenAI embeddings** (`text-embedding-3-small`) with a non-OpenAI vector store (**ChromaDB**).
- Recommends a book and then calls a Python **tool** `get_summary_by_title(title)` to show a full summary.
- Includes a **GPT-powered** chat that uses **function calling** to trigger the tool.
- Optional extras included: **profanity filter** and **Text-to-Speech (TTS)**, plus a minimal **Streamlit** UI.

## Requirements
- Python 3.10+
- OpenAI API key

## Setup
```bash
## Add api key in a .env file 

# 1) Create & activate venv (Windows CMD)
python -m venv venv
venv\Scripts\activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run 
python load_books.py
python chatbot.py OR python chatbot_openai.py

# 4)Stramlit UI
streamlit run app.py

# + Example prompts:
Vreau o carte despre libertate și control social.

Ce-mi recomanzi dacă iubesc poveștile fantastice?

Ce este 1984?
