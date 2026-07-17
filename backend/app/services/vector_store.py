from langchain_community.vectorstores import FAISS
from app.services.embeddings import embeddings

VECTOR_DB_PATH = "vector_db"

def create_vector_store(chunks):
    """
    Create a FAISS vector store from text chunks.
    """
    return FAISS.from_texts(
        texts=chunks,
        embedding=embeddings
    )


def save_vector_store(db):
    """
    Save FAISS index locally.
    """
    db.save_local(VECTOR_DB_PATH)


def load_vector_store():
    """
    Load FAISS index from disk.
    """
    return FAISS.load_local(
        VECTOR_DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )