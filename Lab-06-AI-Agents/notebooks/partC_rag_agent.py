"""Part C – RAG-powered agent: calculator + memory + university knowledge base from Lab 5."""
from pathlib import Path
from langchain_core.tools import tool
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

from agent_core import make_llm, chat_loop
from memory_store import memory_search, save_memory
from tools import calculator

LAB5_DB = Path(__file__).resolve().parent.parent / "Lab sheet 05" / "chroma_db"
_store = Chroma(collection_name="university_docs",
                embedding_function=OllamaEmbeddings(model="qwen3-embedding:0.6b"),
                persist_directory=str(LAB5_DB))


@tool
def rag_search(question: str) -> str:
    """Search the university knowledge base (handbooks, modules, programmes, rules) for information."""
    docs = _store.similarity_search(question, k=4)
    if not docs:
        return "The knowledge base is empty."
    return "\n\n".join(f"[{d.metadata.get('source')}, page {d.metadata.get('page')}]\n{d.page_content}"
                       for d in docs)


TOOLS = [calculator, memory_search, rag_search]

PROMPT = ("For questions about the university, its programmes or modules, call rag_search and answer "
          "only from what it returns, mentioning the source page. For questions about the user, call memory_search. "
          "For maths, call calculator.")

if __name__ == "__main__":
    if not LAB5_DB.exists():
        print(f"Could not find the Lab 5 database at {LAB5_DB}. Run ingest.py in Lab sheet 05 first.")
    chat_loop(make_llm(TOOLS), TOOLS, extra_prompt=PROMPT,
              on_user_message=save_memory, title="Part C – RAG-powered Agent")
