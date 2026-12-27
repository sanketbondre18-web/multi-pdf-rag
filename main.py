from document_loader import load_and_chunk_pdfs
from vector_store import store_documents
from rag import generate_answer


def main():

    print("Initializing RAG application...")

    # Step 1: Load and chunk PDFs
    all_chunks, all_metadatas = load_and_chunk_pdfs()

    if not all_chunks:
        print("No PDF documents found!")
        return

    # Step 2: Store documents in ChromaDB
    store_documents(all_chunks, all_metadatas)

    print("\nRAG application is ready!")

    # Step 3: Chat loop
    while True:

        query = input("\nAsk something (type 'exit' to quit): ")

        if query.lower() == "exit":
            print("Goodbye!")
            break

        # Generate answer
        result = generate_answer(query)

        print("\nAI Answer:")
        print(result["answer"])

        print("\nSources used:")

        for source in result["sources"]:
            print("-", source)


if __name__ == "__main__":
    main()
