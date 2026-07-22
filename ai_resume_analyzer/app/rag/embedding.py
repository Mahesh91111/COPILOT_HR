# embedding.py
from langchain_openai import OpenAIEmbeddings

def get_embedding_model():
    """
    Initialize OpenAI embedding model.
    """

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    return embeddings
