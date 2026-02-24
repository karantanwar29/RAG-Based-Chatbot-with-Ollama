from fastapi import FastAPI
from pydantic import BaseModel

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA

from utils.guardrails import guardrail_check


# ---------------- LOAD DOCUMENT ----------------

loader = TextLoader("data/data.txt")
documents = loader.load()


# ---------------- SPLIT INTO CHUNKS ----------------

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

docs = splitter.split_documents(documents)


# ---------------- CREATE EMBEDDINGS ----------------

embedding = OllamaEmbeddings(model="llama3")


# ---------------- CREATE VECTOR DATABASE ----------------

vectorstore = Chroma.from_documents(
    docs,
    embedding,
    persist_directory="./chroma_db"
)


# ---------------- CREATE LLM ----------------

llm = Ollama(model="llama3")


# ---------------- CREATE RETRIEVER ----------------

retriever = vectorstore.as_retriever(search_kwargs={"k": 3})


# ---------------- CREATE RAG CHAIN ----------------

qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever
)


# ---------------- ASK FUNCTION ----------------

def ask_question(query):
    if not guardrail_check(query):
        return "This question is not allowed."

    response = qa_chain.run(query)
    return response


# ---------------- FASTAPI APP ----------------

app = FastAPI()


class QueryRequest(BaseModel):
    question: str


@app.post("/ask")
def ask(req: QueryRequest):
    answer = ask_question(req.question)
    return {"answer": answer}