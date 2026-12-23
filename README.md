# Writer's Room AI
### A Literary Research Assistant Powered by RAG and LangGraph

Writer's Room AI is an AI-powered literary research assistant designed to help readers and researchers explore Jane Austen's six novels through natural-language questions.

The application combines **Retrieval-Augmented Generation (RAG)** with a **LangGraph-powered workflow** to retrieve relevant passages from the novels and generate evidence-based literary analysis.

## Features

- **Natural-language research:** Ask questions about characters, themes, relationships, and literary techniques.
- **Novel-specific search:** Select one of Jane Austen's six novels to narrow your research.
- **Context-aware retrieval:** Retrieve relevant passages using semantic similarity.
- **Evidence-based answers:** Generate literary interpretations grounded in retrieved text, with novel and page references.
- **Supporting passages:** Review the passages used to generate each answer.

## Literary Collection

The current collection includes:

- Pride and Prejudice
- Sense and Sensibility
- Emma
- Mansfield Park
- Northanger Abbey
- Persuasion

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | User interface |
| LangGraph | Agent workflow orchestration |
| LangChain | LLM and retrieval integration |
| ChromaDB | Vector storage and similarity search |
| Ollama | Local language and embedding models |
| PyMuPDF | PDF text extraction |

## Architecture

1. The user submits a literary research question and selects a novel.
2. The retrieval component searches the ChromaDB vector database for relevant passages.
3. The LangGraph workflow passes the retrieved evidence to the language model.
4. The model generates a literary research response grounded in the retrieved passages.
5. The application displays the answer alongside its supporting passages.

## Local Setup

### Prerequisites

- Python 3.12
- [Ollama](https://ollama.com/)
- Git

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/writers-room-ai.git
cd writers-room-ai
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the required Ollama models

```bash
ollama pull qwen2.5:7b
ollama pull nomic-embed-text
```

### 5. Configure the Ollama connection

Make sure Ollama is running and accessible from your Python environment.

Set the `OLLAMA_BASE_URL` environment variable to your Ollama server address.

For example, on a local machine:

```bash
export OLLAMA_BASE_URL="http://localhost:11434"
```

For WSL users connecting to Ollama running on Windows, use the Windows host address accessible from WSL.

The application uses this environment variable for both the language model and embedding model. If it is not set, the application defaults to `http://localhost:11434`.

### 6. Prepare the literary collection

Place the six Jane Austen novel PDFs in:

```text
data/raw/
```

The application uses these PDFs to build its searchable literary collection.

Run the following command from the project root to extract the text, split it into chunks, generate embeddings, and create the ChromaDB vector database:

```bash
PYTHONPATH=. python notebooks/test_chunking.py
```

Once the database has been created, you can run the application.

### 7. Run the application

```bash
streamlit run app.py
```

## Project Structure

```text
writers-room-ai/
├── app.py
├── assets/
├── data/
│   ├── raw/
│   └── chroma_db/
├── notebooks/
├── src/
│   ├── agent.py
│   └── rag/
├── tests/
├── evaluation/
├── requirements.txt
├── .gitignore
└── README.md
```

## Current Scope

The current version focuses on literary research across Jane Austen's six novels. It uses a single Literary Research Agent built with LangGraph.

Future improvements may include better evidence ranking, expanded literary collections, and more advanced research capabilities.

## Author

**Zainab Ali**

[GitHub](https://github.com/zainabalids)