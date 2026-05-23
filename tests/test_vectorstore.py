from app.config import *
from app.ingestion.loader import load_client_documents
from app.ingestion.chunker import chunk_documents
from app.ingestion.metadata import enrich_metadata

from app.rag.vectorstore import create_vector_store, load_vector_store
from app.rag.retriever import get_client_retriever

DATA_PATH = "data"


def run_test():
    docs = load_client_documents(DATA_PATH)
    chunks = chunk_documents(docs)
    chunks = enrich_metadata(chunks)

    print("Creating vector store...")
    create_vector_store(chunks)

    print("Loading vector store...")
    vs = load_vector_store()

    retriever = get_client_retriever(vs, "karthik_kumar_kandakumar")

    results = retriever.invoke("client progress issues")

    print("\nRetrieved chunks:\n")
    for r in results:
        print(r.page_content[:200])
        print(r.metadata)
        print("-" * 50)


if __name__ == "__main__":
    run_test()