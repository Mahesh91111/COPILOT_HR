# text_splitter.py
from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(documents):
    """split documents in to smaller chunks"""
    
    splitter =  RecursiveCharacterTextSplitter(
        chubk_sixe = 1000,
        chunk_overlap = 200
    )
    
    chunk = splitter.split_documents(documents)
    return chunk

