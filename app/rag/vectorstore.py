import os
from langchain_community.vectorstores import FAISS
from app.rag.embedder import get_embeddings


def create_vector_store(documents, save_path="embeddings/faiss_index"):
    embeddings = get_embeddings()

    vectorstore = FAISS.from_documents(documents, embeddings)

    os.makedirs(save_path, exist_ok=True)
    vectorstore.save_local(save_path)

    return vectorstore


def load_vector_store(load_path="embeddings/faiss_index"):
    embeddings = get_embeddings()

    return FAISS.load_local(
        load_path,
        embeddings,
        allow_dangerous_deserialization=True
    )