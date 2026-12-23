
from langchain_chroma import Chroma

from src.rag.vector_store import (
    CHROMA_DIR,
    COLLECTION_NAME,
    get_embedding_model
)


def load_vector_store():
    """
    Connect to the existing Jane Austen vector database.
    Does not regenerate document embeddings.
    """

    embeddings = get_embedding_model()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR)
    )

    return vector_store


def retrieve_chunks(question, k=4, novel=None):
    """
    Retrieve the most relevant passages for a question.

    k: Number of passages to retrieve.
    novel: Optional novel title for filtering.
    """

    vector_store = load_vector_store()

    # Search all novels or filter by a specific novel
    search_filter = None

    if novel:
        search_filter = {"novel": novel}

    results = vector_store.similarity_search(
        query=question,
        k=k,
        filter=search_filter
    )

    return results
