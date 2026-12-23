
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents):
    """
    Split extracted novel pages into smaller,
    overlapping text chunks.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=100,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = splitter.split_documents(documents)

    return chunks
