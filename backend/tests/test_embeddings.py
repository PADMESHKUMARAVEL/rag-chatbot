from app.services.embeddings import embeddings

print("Generating embedding...")

vector = embeddings.embed_query(
    "What is Bigdata?"
)

print("Embedding generated!")

print("Vector length:", len(vector))
print(vector[:10])