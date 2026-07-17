from app.services.vector_store import (
    create_vector_store,
    save_vector_store,
    load_vector_store,
)

chunks = [
    "Python is a programming language.",
    "Transformers use self-attention.",
    "Machine learning is a subset of Artificial Intelligence.",
    "FAISS is used for vector similarity search."
]

print("Creating vector database...")

db = create_vector_store(chunks)

print("Saving database...")

save_vector_store(db)

print("Loading database...")

db = load_vector_store()

print("\nSearching...\n")

results = db.similarity_search(
    "How does self attention work?",
    k=2
)

for i, doc in enumerate(results, start=1):
    print(f"{i}. {doc.page_content}")