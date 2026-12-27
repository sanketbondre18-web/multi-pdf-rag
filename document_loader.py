import pymupdf
import re
from pathlib import Path


def load_and_chunk_pdfs():

    documents_folder = Path("documents")
    pdf_files = list(documents_folder.glob("*.pdf"))

    all_chunks = []
    all_metadatas = []

    for pdf_path in pdf_files:

        print("Processing:", pdf_path.name)

        doc = pymupdf.open(pdf_path)

        text = ""

        for page in doc:
            text += page.get_text()

        doc.close()

        # Clean text
        clean_text = re.sub(r"\s+", " ", text).strip()

        # Split into sentences
        sentences = re.split(r'(?<=[.!?])\s+', clean_text)

        # Sentence-based chunking with overlap
        chunk_size = 200
        overlap = 1

        chunks = []
        current_chunk = []
        current_length = 0

        for sentence in sentences:

            sentence_length = len(sentence) + 1

            if current_length + sentence_length <= chunk_size:

                current_chunk.append(sentence)
                current_length += sentence_length

            else:

                if current_chunk:
                    chunks.append(" ".join(current_chunk))

                    current_chunk = current_chunk[-overlap:]

                    current_length = sum(
                        len(s) + 1 for s in current_chunk
                    )

                current_chunk.append(sentence)
                current_length += sentence_length

        if current_chunk:
            chunks.append(" ".join(current_chunk))

        all_chunks.extend(chunks)

        all_metadatas.extend([
            {"source": pdf_path.name}
            for _ in chunks
        ])

    print("Total chunks:", len(all_chunks))
    print("Total metadata entries:", len(all_metadatas))

    return all_chunks, all_metadatas
