def get_client_retriever(vectorstore, client_id, mode="chat"):
    if mode == "risk":
        # Only critical sources
        return vectorstore.as_retriever(
            search_kwargs={
                "k": 4,
                "filter": {
                    "client_id": client_id,
                    "source": {"$in": ["asana_summary", "transcript"]}
                }
            }
        )
    else:
        # Chat mode → all data
        return vectorstore.as_retriever(
            search_kwargs={
                "k": 4,
                "filter": {"client_id": client_id}
            }
        )