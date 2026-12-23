

from pathlib import Path
from html import unescape

import pymupdf
from langchain_core.documents import Document


# Locate the folder containing our original PDFs
DATA_DIR = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "raw"
)


def load_pdf_pages(data_dir=DATA_DIR):
    """
    Load every PDF in the specified folder.
    Extract text page by page and preserve metadata.
    """

    # Find all PDF files in the folder
    pdf_paths = sorted(data_dir.glob("*.pdf"))

    if not pdf_paths:
        raise FileNotFoundError(f"No PDF files found in: {data_dir}")

    documents = []

    # Process each PDF
    for pdf_path in pdf_paths:

        print(f"Loading: {pdf_path.name}")

        with pymupdf.open(pdf_path) as pdf:

            # Process each page
            for page_number, page in enumerate(pdf, start=1):

                # Skip the modern introduction in Pride and Prejudice
                if pdf_path.stem == "Pride and Prejudice" and page_number < 24:
                    continue

                page_text = unescape(
                    page.get_text("text")
                ).strip()

                # Skip pages with very little extracted text
                if len(page_text) <= 50:
                    continue

                document = Document(
                    page_content=page_text,
                    metadata={
                        "source": pdf_path.name,
                        "novel": pdf_path.stem,
                        "page": page_number
                    }
                )

                documents.append(document)

    return documents
