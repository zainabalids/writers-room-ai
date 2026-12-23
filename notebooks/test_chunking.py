
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.rag.document_loader import load_pdf_pages
from src.rag.text_splitter import split_documents
from src.rag.vector_store import create_vector_store

# 1. Load the novels
print("Loading novels...")
documents = load_pdf_pages()
print("Extracted pages:", len(documents))

# 2. Split into chunks
print("\nSplitting documents...")
chunks = split_documents(documents)
print("Total chunks:", len(chunks))

# 3. Generate embeddings and store them
print("\nCreating vector database...")
vector_store = create_vector_store(chunks)

# 4. Verify
print("\nDATABASE VERIFICATION")
print("Collection:", vector_store._collection.name)
print("Stored vectors:", vector_store._collection.count())
