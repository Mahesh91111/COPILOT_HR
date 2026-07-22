# retriever.py
from app.rag.vector_store import get_vector_store

def get_retiver():
    vector_store = get_vector_store()
    
    retiver =  vector_store.as_retiever(
        search_kwargs={
            "k" : 5
        }
    )
    return retiver