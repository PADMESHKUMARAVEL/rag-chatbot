import os
from google import genai
from dotenv import load_dotenv

from app.services.vector_store import load_vector_store

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

def retrieve(question, k=3):
    db = load_vector_store()
    return db.similarity_search(question, k=k)


def build_context(docs):
    """
    Combine retrieved chunks into a single context string.
    """
    return "\n\n".join(doc.page_content for doc in docs)


def ask_gemini(question, context):
    """
    Ask Gemini using the retrieved context.
    """

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the information in the context below.

If the answer is not found in the context, reply exactly:

I don't know based on the provided documents.

Context:
{context}

Question:
{question}
"""

    response = client.models.generate_content(
    model="gemini-flash-lite-latest",
    contents=prompt,
)

    return response.text

def answer_question(question):
    docs = retrieve(question)

    print(f"Retrieved {len(docs)} documents")

    for doc in docs:
        print(doc.page_content[:300])
        print("----------------")

    context = build_context(docs)

    return ask_gemini(question, context)

