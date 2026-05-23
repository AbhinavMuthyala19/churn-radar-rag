import os
from docx import Document as DocxDocument
from langchain_core.documents import Document


def load_docx(file_path: str) -> str:
    doc = DocxDocument(file_path)
    full_text = []
    for para in doc.paragraphs:
        if para.text.strip():
            full_text.append(para.text)
    return "\n".join(full_text)


def detect_source(file_name: str, parent_folder: str):
    name = file_name.lower()

    if "asana" in name:
        return "asana_summary"
    elif "innovation" in name:
        return "innovation_form"
    elif "scholarly" in name:
        return "scholarly_articles"
    elif "intake" in name:
        return "project_intake"
    elif "hubspot" in name:
        return "hubspot_summary"
    elif parent_folder.lower() == "transcripts":
        return "transcript"
    else:
        return "unknown"


def load_client_documents(data_path: str):
    documents = []

    for client_folder in os.listdir(data_path):
        client_path = os.path.join(data_path, client_folder)

        if not os.path.isdir(client_path):
            continue

        client_id = client_folder.lower()
        client_name = client_folder.replace("_", " ")

        for root, _, files in os.walk(client_path):
            for file in files:
                if not file.endswith(".docx"):
                    continue

                file_path = os.path.join(root, file)
                parent_folder = os.path.basename(root)

                try:
                    text = load_docx(file_path)

                    if not text.strip():
                        continue

                    source = detect_source(file, parent_folder)

                    doc = Document(
                        page_content=text,
                        metadata={
                            "client_id": client_id,
                            "client_name": client_name,
                            "source": source,
                            "file_name": file,
                        },
                    )

                    documents.append(doc)

                except Exception as e:
                    print(f"Error loading {file_path}: {e}")

    return documents