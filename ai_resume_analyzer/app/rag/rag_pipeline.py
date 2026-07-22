# rag_pipeline.py
from app.rag.document_loader import load_resume
from app.rag.text_splitter import split_documents
from app.rag.vector_store import get_vector_store


def index_resume(pdf_path: str):

    documents = load_resume(pdf_path)

    chunks = split_documents(documents)

    vector_store = get_vector_store()

    vector_store.add_documents(chunks)

    return {
        "message": "Resume Indexed Successfully",
        "chunks": len(chunks)
    }