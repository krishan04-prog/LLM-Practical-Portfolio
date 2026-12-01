"""Shared settings for the RAG app."""
DATA_DIR = "data"                     # folder with the university PDFs
CHROMA_DIR = "chroma_db"              # where ChromaDB stores the vectors
COLLECTION = "university_docs"
EMBED_MODEL = "qwen3-embedding:0.6b"  # Ollama embedding model
LLM_MODEL = "llama3.2:3b"             # Ollama chat model
CHUNK_SIZE = 1000                     # characters per chunk
CHUNK_OVERLAP = 200
TOP_K = 4                             # chunks retrieved per question
