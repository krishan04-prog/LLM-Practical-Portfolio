"""Step 1 – Ingestion: read PDFs, split them into chunks, embed them and store them in ChromaDB."""
import os
import pymupdf
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
import config


def get_vectorstore(embeddings=None):
    """Open (or create) the ChromaDB collection on disk."""
    embeddings = embeddings or OllamaEmbeddings(model=config.EMBED_MODEL)
    return Chroma(collection_name=config.COLLECTION,
                  embedding_function=embeddings,
                  persist_directory=config.CHROMA_DIR)


def load_pdf(path):
    """Read a PDF and return one Document per page, with the file name and page number."""
    docs = []
    with pymupdf.open(path) as pdf:
        for i, page in enumerate(pdf):
            text = page.get_text().strip()
            if text:
                docs.append(Document(page_content=text,
                                     metadata={"source": os.path.basename(path), "page": i + 1}))
    return docs


def split_documents(docs):
    splitter = RecursiveCharacterTextSplitter(chunk_size=config.CHUNK_SIZE,
                                              chunk_overlap=config.CHUNK_OVERLAP)
    return splitter.split_documents(docs)


def already_ingested(vectorstore, filename):
    return len(vectorstore.get(where={"source": filename}, limit=1)["ids"]) > 0


def ingest_file(path, vectorstore):
    """Add one PDF to the vector store. Skips files that were added before."""
    name = os.path.basename(path)
    if already_ingested(vectorstore, name):
        return 0
    chunks = split_documents(load_pdf(path))
    if chunks:
        vectorstore.add_documents(chunks)
    return len(chunks)


def ingest_folder(folder=config.DATA_DIR, vectorstore=None):
    vectorstore = vectorstore or get_vectorstore()
    pdfs = sorted(f for f in os.listdir(folder) if f.lower().endswith(".pdf"))
    if not pdfs:
        print(f"No PDFs found in '{folder}/'. Add some and run again.")
    for f in pdfs:
        n = ingest_file(os.path.join(folder, f), vectorstore)
        print(f"{f}: {n} new chunks" if n else f"{f}: already in the database, skipped")
    return vectorstore


if __name__ == "__main__":
    os.makedirs(config.DATA_DIR, exist_ok=True)
    ingest_folder()
    print("Ingestion complete.")
