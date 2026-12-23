
import os
from src.rag.retriever import retrieve_chunks
from langchain_ollama import ChatOllama


def get_language_model():
    """
    Initialise Qwen 2.5 7B through Ollama.
    """

    return ChatOllama(
        model="qwen2.5:7b",
        temperature=0.1,
        num_ctx=4096,
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    )


def answer_question(question, novel=None, k=4):
    """
    Answer a question using retrieved Jane Austen passages.
    """

    # Step 1: Retrieve relevant passages
    retrieved_docs = retrieve_chunks(
        question,
        k=k,
        novel=novel
    )

    # Step 2: Prepare the retrieved context
    context = ""

    for doc in retrieved_docs:
        source = doc.metadata["novel"]
        page = doc.metadata["page"]

        context += (
            f"\nSource: {source}, Page: {page}\n"
            f"{doc.page_content}\n"
        )

    # Step 3: Create the language model
    llm = get_language_model()

    # Step 4: Prepare the prompt
    prompt = f"""
You are a literary research assistant specialising
in Jane Austen's novels.

Answer the question using ONLY the provided context.

If the context does not contain enough information,
clearly say that you cannot establish the answer
from the retrieved passages.

Do not invent quotations, events, or evidence.

Cite the novel and page number for your claims.

Context:
{context}

Question:
{question}

Answer:
"""

    # Step 5: Generate the answer
    response = llm.invoke(prompt)

    return response.content
