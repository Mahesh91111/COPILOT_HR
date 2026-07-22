from langchain_community.document_loaders import PyPDFLoader


def load_resume(pdf_path: str):
    """
    Load PDF and return LangChain Documents.
    """
    
    loader  = PyPDFLoader(pdf_path)
    
    documents =  loader.load()
    
    return documents
