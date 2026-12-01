# Lab 05 – RAG Pipeline (Retrieval-Augmented Generation)

## Objective
Build a university knowledge assistant that answers questions from PDF documents. Instead of relying only on what the LLM already knows, the app first **retrieves** the most relevant parts of the documents and then asks the LLM to **generate** an answer using only that text.

## Architecture

```
PDFs ──► Load pages (PyMuPDF) ──► Split into chunks (1,000 chars, 200 overlap)
                                          │
                                          ▼
                         Embed chunks (Qwen3 Embedding 0.6B via Ollama)
                                          │
                                          ▼
                                 Store in ChromaDB
                                          │
Question ──► Embed question ──► Retrieve top 4 similar chunks
                                          │
                                          ▼
                 Prompt = question + retrieved chunks ──► Llama 3.2 3B (Ollama) ──► Answer + sources
```

## Tools
| Component | Tool |
|-----------|------|
| Framework | LangChain |
| LLM | Llama 3.2 3B (run locally with Ollama) |
| Embedding model | Qwen3 Embedding 0.6B (Ollama) |
| Vector database | ChromaDB |
| PDF reading | PyMuPDF |
| Chat interface | Streamlit |

Everything runs locally on a MacBook Air (Apple Silicon); no data is sent to an external API.

## Files
| File | Purpose |
|------|---------|
| `notebooks/config.py` | Settings: model names, chunk size, number of retrieved chunks |
| `notebooks/ingest.py` | Reads every PDF in `data/`, splits it into chunks, embeds them and stores them in ChromaDB. Files that are already stored are skipped. |
| `notebooks/rag_pipeline.py` | Command-line question answering with sources |
| `notebooks/app.py` | Streamlit chat window with PDF upload |
| `notebooks/requirements.txt` | Exact library versions used |

## Steps and results

### 1. Environment setup
Created a Python virtual environment (`rag_env`), installed the libraries and checked ChromaDB.

![Setup](screenshots/step1_setup.png)

### 2. Models downloaded with Ollama
![Ollama models](screenshots/step2_ollama_list.png)

### 3. Ingestion
The Computing Awards Handbook was split into **40 chunks** and stored in ChromaDB.

![Ingestion](screenshots/step3_ingest.png)

### 4. Question answering in the terminal
The answers match the lab sheet's expected output and cite the handbook pages they came from (e.g. page 12 for the Computer Science programme and its core modules).

![RAG pipeline](screenshots/step4_pipeline.png)

### 5. Chat window
![Chat window](screenshots/step5_chat.png)

### 6. Task – multiple PDFs and user uploads
The app was extended so users can upload their own PDFs from the sidebar. Each upload is saved, split, embedded and added to the same ChromaDB collection, and the sidebar lists every document in the knowledge base. Answers then draw on all documents, and the **Sources** panel shows which file and page each chunk came from.

![Uploading a PDF](screenshots/step6_upload.png)

## Observations
- Grounding the LLM in retrieved text gives specific, checkable answers (module names and codes) that a small 3B model would not know on its own.
- Showing the source file and page makes it easy to verify each answer.
- **Limitations:** fixed-size chunking can split a table or list across chunks, and plain similarity search may miss exact terms such as module codes. Answer quality also depends on the small local LLM.

## How to run (macOS)
```bash
cd "Lab-05-RAG-Pipeline/notebooks"
python3 -m venv rag_env
source rag_env/bin/activate
pip install -r requirements.txt
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
mkdir -p data            # put your PDFs here
python ingest.py
python rag_pipeline.py   # terminal version
streamlit run app.py     # chat window
```
