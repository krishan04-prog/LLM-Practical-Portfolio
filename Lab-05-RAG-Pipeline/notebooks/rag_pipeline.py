"""Step 2 – RAG pipeline: retrieve relevant chunks from ChromaDB and ask the LLM to answer using them."""
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from ingest import get_vectorstore
import config

PROMPT = ChatPromptTemplate.from_template(
    "You are a helpful university assistant. Answer the question using ONLY the context below.\n"
    "If the answer is not in the context, say you could not find it in the documents.\n\n"
    "Context:\n{context}\n\nQuestion: {question}\n\nAnswer:"
)


def format_context(docs):
    return "\n\n".join(f"[{d.metadata.get('source')}, page {d.metadata.get('page')}]\n{d.page_content}"
                       for d in docs)


def answer_question(question, vectorstore=None, llm=None, k=config.TOP_K):
    """Return the answer text and the retrieved source chunks."""
    vectorstore = vectorstore or get_vectorstore()
    llm = llm or ChatOllama(model=config.LLM_MODEL, temperature=0)
    docs = vectorstore.similarity_search(question, k=k)
    if not docs:
        return "The document database is empty. Add PDFs and run ingest.py first.", []
    message = PROMPT.format_messages(context=format_context(docs), question=question)
    return llm.invoke(message).content, docs


if __name__ == "__main__":
    vs = get_vectorstore()
    while True:
        q = input("\nAsk a university question (or exit): ").strip()
        if q.lower() in {"exit", "quit"}:
            break
        if not q:
            continue
        answer, docs = answer_question(q, vectorstore=vs)
        print(f"\nAnswer: {answer}")
        print("Sources: " + ", ".join(sorted({f"{d.metadata['source']} p.{d.metadata['page']}" for d in docs})))
