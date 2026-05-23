def enrich_metadata(documents):
    for i, doc in enumerate(documents):
        client_id = doc.metadata.get("client_id")
        file_name = doc.metadata.get("file_name", "file")

        doc.metadata["chunk_id"] = f"{client_id}_{file_name}_{i}"

    return documents