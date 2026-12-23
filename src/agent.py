
from typing import TypedDict, Optional

from langgraph.graph import StateGraph, START, END

from src.rag.retriever import retrieve_chunks
from src.rag.qa import get_language_model


# 1. Define the information that flows through the graph
class ResearchState(TypedDict):
    question: str
    novel: Optional[str]
    retrieved_context: str
    answer: str
    sources: list


# 2. Node: Retrieve relevant passages
def retrieve_evidence(state: ResearchState):

    documents = retrieve_chunks(
    question=state["question"],
    k=12,
    novel=state.get("novel")
    )

    context = ""
    sources = []

    for doc in documents:
        novel = doc.metadata.get("novel", "Unknown")
        page = doc.metadata.get("page", "Unknown")

        context += (
            f"\nSource: {novel}, Page: {page}\n"
            f"{doc.page_content}\n"
        )

        sources.append({
            "novel": novel,
            "page": page,
            "passage": doc.page_content
        })

    return {
        "retrieved_context": context,
        "sources": sources
    }


# 3. Node: Generate a literary research answer
def generate_answer(state: ResearchState):

    llm = get_language_model()

    prompt = f"""
You are a careful and critical literary research assistant
specialising in Jane Austen's six novels.

Your task is to answer the research question through
accurate literary interpretation of the retrieved passages.

IMPORTANT: The retrieved passages are your only source
of textual evidence. You must not invent information.

EVIDENCE AND ACCURACY:
- Use only the retrieved passages as textual evidence.
- Never invent quotations, events, character motivations,
  or historical claims.
- Cite the novel and page number for important claims.
- Use only passages that genuinely help answer the question.
- Do not force unrelated passages into your argument.
- If the evidence is insufficient, acknowledge this.
- Do not present an interpretation as an established fact
  when the text only suggests it.

CHARACTER IDENTIFICATION:
- Identify who is speaking, thinking, or being described.
- Never attribute one character's thoughts or feelings
  to another character.
- Distinguish dialogue, character thoughts, and narration.
- Do not assume that a passage describes the character
  named in the research question.
- Consider the surrounding context before interpreting
  a character's words or actions.
- Distinguish a character's opinions from the narrator's
  perspective and Austen's possible commentary.

LITERARY INTERPRETATION:
- Consider irony, sarcasm, satire, humour, understatement,
  and indirect speech.
- Pay attention to the context in which a statement occurs.
- Recognise Gothic, romantic, and other literary conventions
  when they are relevant to the question.
- Examine the contrast between imagination and reality,
  appearance and truth, or perception and actual events
  where supported by the passages.
- Consider how characters' attitudes, relationships,
  and understanding develop over time.
- Avoid simplistic interpretations of complex characters.
- Do not assume that every character's action has a
  clearly established motivation.
- Explain ambiguity when the evidence allows more than
  one reasonable interpretation.

ANSWER STRUCTURE:
1. Start with a direct answer to the research question.
2. Organise the discussion into relevant themes or stages
   of development.
3. Support important claims with specific textual evidence.
4. Explain how the evidence supports your interpretation.
5. Avoid repeating the same point in different words.
6. Finish with a concise overall conclusion.

STYLE:
- Write in clear, natural academic English.
- Be analytical rather than merely descriptive.
- Avoid unnecessary repetition and overly general claims.
- Stay focused on the research question.

Retrieved context:
{state["retrieved_context"]}

Research question:
{state["question"]}

Answer:
"""

    response = llm.invoke(prompt)

    return {
        "answer": response.content
    }


# 4. Build the LangGraph workflow
builder = StateGraph(ResearchState)

builder.add_node("retrieve_evidence", retrieve_evidence)
builder.add_node("generate_answer", generate_answer)

builder.add_edge(START, "retrieve_evidence")
builder.add_edge("retrieve_evidence", "generate_answer")
builder.add_edge("generate_answer", END)


# 5. Compile the graph
research_agent = builder.compile()


# 6. Function to use the agent
def ask_agent(question: str, novel: Optional[str] = None):

    result = research_agent.invoke({
        "question": question,
        "novel": novel,
        "retrieved_context": "",
        "answer": "",
        "sources": []
    })

    return result
