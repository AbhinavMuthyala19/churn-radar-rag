from app.ingestion.loader import load_client_documents
from app.ingestion.chunker import chunk_documents
from app.ingestion.metadata import enrich_metadata

DATA_PATH = "data"


def run_test():
    docs = load_client_documents(DATA_PATH)
    print(f"Loaded documents: {len(docs)}")

    chunks = chunk_documents(docs)
    chunks = enrich_metadata(chunks)

    print(f"Total chunks: {len(chunks)}")

    print("\nSample chunk:\n")
    print(chunks[0].page_content[:500])
    print("\nMetadata:\n", chunks[0].metadata)


if __name__ == "__main__":
    run_test()