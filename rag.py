from groq import Groq
from dotenv import load_dotenv

from vector_store import search_documents

load_dotenv()

groq_client = Groq()


def generate_answer(query, source=None):

    # Retrieve relevant chunks
    results = search_documents(
        query,
        n_results=3,
        source=source
    )

    retrieved_chunks = results["documents"][0]
    retrieved_sources = results["metadatas"][0]

    # Handle empty results
    if not retrieved_chunks:
        return {
            "answer": "No relevant information found.",
            "sources": []
        }

    # Extract unique source filenames
    unique_sources = list(set(
        metadata["source"] for metadata in retrieved_sources
    ))

    # Build context
    context = ""

    for i in range(len(retrieved_chunks)):
        context += f"""
Source: {retrieved_sources[i]['source']}

Content:
{retrieved_chunks[i]}

"""

    # Create prompt
    prompt = f"""
You are an AI assistant that answers questions using uploaded PDF documents.

Rules:
1. Answer using ONLY the provided context.
2. If the answer is not present in the context, say:
   "I couldn't find the answer in the provided documents."
3. Keep your answers clear and informative.

Context:
{context}

Question:
{query}
"""

    # Generate response
    response = groq_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    answer = response.choices[0].message.content

    return {
        "answer": answer,
        "sources": unique_sources
    }
