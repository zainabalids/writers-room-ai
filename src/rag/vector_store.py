
import os
import hashlib
from pathlib import Path
import hashlib
from pathlib import Path
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma


PROJECT_DIR = Path(__file__).resolve().parents[2]
CHROMA_DIR = PROJECT_DIR / "data" / "chroma_db"

EMBEDDING_MODEL = "nomic-embed-text"
COLLECTION_NAME = "jane_austen_novels_cleaned"


def get_embedding_model():
    """Initialise the local Nomic embedding model."""
    return OllamaEmbeddings(
        model=EMBEDDING_MODEL,
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    )




def create_vector_store(chunks):
    """
    Create or resume a ChromaDB collection.
    Only embed chunks that are not already stored.
    """

    embeddings = get_embedding_model()

    # Open the existing collection or create it
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR)
    )

    # Generate stable IDs for every chunk
    chunk_ids = []

    for index, chunk in enumerate(chunks):

        identifier = (
            f"{index}|"
            f"{chunk.metadata['source']}|"
            f"{chunk.metadata['page']}|"
            f"{chunk.page_content}"
        )

        chunk_id = hashlib.sha256(
            identifier.encode("utf-8")
        ).hexdigest()

        chunk_ids.append(chunk_id)

    # Find chunks already stored in ChromaDB
    existing_ids = set(vector_store.get()["ids"])

    # Keep only chunks that still need embedding
    pending = [
        (chunk, chunk_id)
        for chunk, chunk_id in zip(chunks, chunk_ids)
        if chunk_id not in existing_ids
    ]

    print(f"Already stored: {len(existing_ids)}")
    print(f"Remaining to embed: {len(pending)}")

    # Process missing chunks in batches of 32
    batch_size = 32

    for start in range(0, len(pending), batch_size):

        batch = pending[start:start + batch_size]

        batch_documents = [item[0] for item in batch]
        batch_ids = [item[1] for item in batch]

        vector_store.add_documents(
            documents=batch_documents,
            ids=batch_ids
        )

        completed = min(start + batch_size, len(pending))

        print(
            f"Processed {completed}/{len(pending)} "
            f"remaining chunks"
        )

    return vector_store

