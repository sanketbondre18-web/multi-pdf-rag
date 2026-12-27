import chromadb
from sentence_transformers import SentenceTransformer


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Connect to persistent ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")


# Get or create collection
collection = client.get_or_create_collection(
    name="pdf_documents"
)


def store_documents(all_chunks, all_metadatas):

    # Generate embeddings
    embeddings = model.encode(all_chunks)

    # Delete old collection to avoid stale chunks
    try:
        client.delete_collection("pdf_documents")
    except Exception:
        pass

    # Recreate collection
    global collection

    collection = client.get_or_create_collection(
        name="pdf_documents"
    )

    # Generate unique IDs
    ids = [
        f"{metadata['source']}_chunk_{i}"
        for i, metadata in enumerate(all_metadatas)
    ]

    # Store everything
    collection.upsert(
        ids=ids,
        documents=all_chunks,
        embeddings=embeddings.tolist(),
        metadatas=all_metadatas
    )

    print("Documents successfully stored!")
    print("Total chunks:", collection.count())


def search_documents(query, n_results=3, source=None):

    # Generate query embedding
    query_embedding = model.encode(query).tolist()

    # Prepare query arguments
    search_args = {
        "query_embeddings": [query_embedding],
        "n_results": n_results
    }

    # Apply metadata filtering if source is specified
    if source:
        search_args["where"] = {"source": source}

    results = collection.query(**search_args)

    return results
