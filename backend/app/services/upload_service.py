from app.services.pdf_loader import load_and_split_pdf
from app.services.vector_store import (
    create_vector_store,
    save_vector_store,
)

def process_pdf(pdf_path):
    chunks = load_and_split_pdf(pdf_path)

    print(f"Number of chunks: {len(chunks)}")

    db = create_vector_store(chunks)

    save_vector_store(db)