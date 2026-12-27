# Multi-PDF RAG Application

A Retrieval-Augmented Generation (RAG) application that allows users to ask questions about multiple PDF documents and receive AI-generated answers grounded in the retrieved document content.

## Features

- Extracts text from multiple PDF documents using PyMuPDF.
- Splits extracted text into smaller chunks with sentence overlap.
- Generates text embeddings using Sentence Transformers.
- Stores document chunks and metadata in ChromaDB.
- Retrieves relevant information using semantic search.
- Supports filtering documents by source PDF.
- Uses Groq API to generate answers based on retrieved context.
- Displays the source PDFs used for each response.

## Tech Stack

- Python
- PyMuPDF
- Sentence Transformers
- ChromaDB
- Groq API
- python-dotenv

## Project Structure

## Project Structure

```text
multi-pdf-rag/
├── documents/
├── document_loader.py
├── vector_store.py
├── rag.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How It Works

1. **Document Loading:** Extracts text from PDF files.
2. **Chunking:** Splits extracted text into smaller overlapping chunks.
3. **Embedding Generation:** Converts chunks into numerical vector representations.
4. **Vector Storage:** Stores embeddings, text chunks and metadata in ChromaDB.
5. **Retrieval:** Finds the most relevant chunks for a user's question.
6. **Generation:** Sends the retrieved context and question to the Groq API.
7. **Response:** Returns an answer along with the retrieved source filenames.

## Installation

Clone the repository:

git clone https://github.com/sanketbondre18-web/multi-pdf-rag.git
cd multi-pdf-rag

Create a virtual environment:

python -m venv .venv

Activate it on Windows:

.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

## Environment Variables

Create a `.env` file in the project root:

GROQ_API_KEY=your_groq_api_key

Replace the placeholder with your own Groq API key.

**Never upload your `.env` file or expose your API key.**

## Usage

1. Place your PDF files inside the `documents/` directory.
2. Run the application:

python main.py

3. Ask questions about your uploaded documents.
4. Type `exit` to stop the application.

## Future Improvements

- Add a FastAPI interface.
- Implement better retrieval relevance checks.
- Support more document formats.
- Build a web-based chat interface.