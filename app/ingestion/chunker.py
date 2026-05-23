from langchain_text_splitters import RecursiveCharacterTextSplitter


def get_text_splitter():
    return RecursiveCharacterTextSplitter(
        chunk_size=1200,
        chunk_overlap=300
    )


def chunk_documents(documents):
    splitter = get_text_splitter()
    return splitter.split_documents(documents)