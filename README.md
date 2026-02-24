## RAG-Based Chatbot with Ollama

A Retrieval-Augmented Generation (RAG) chatbot built using Ollama, LangChain, ChromaDB, FastAPI, and Streamlit.

This chatbot retrieves relevant information from custom documents and generates context-aware responses using a local Large Language Model (LLM). It also includes guardrails to ensure safe and controlled outputs.

## How It Works

1. User asks a question.

2. Question is converted into embeddings (vector format).
3. ChromaDB performs similarity search.

4. Top matching documents are retrieved.

5. Context + Question are sent to the LLM.

6. LLM generates answer based only on retrieved context.

7. Guardrails validate input and output.

## How to rum

1. Install Dependencies

pip install langchain langchain-community chromadb fastapi streamlit uvicorn

2. Install Ollama

from:https://ollama.com

Then pull the model:
ollama pull llama3

3. Running the Project

Start Backend (FastAPI)

uvicorn backend.main:app --reload

Start Frontend (Streamlit)

streamlit run frontend/app.py
