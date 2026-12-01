# LLM Practical Portfolio

**Module:** PUSL3205 – Large Language Models and Generative AI
**Student:** [Dk Kanishka / 10965244]

This portfolio contains my practical work for PUSL3205. Each lab folder has its own README describing the task, what I did, the results, and how to run the code.

## Labs

| Lab | Topic | Main result | Folder |
|-----|-------|-------------|--------|
| 01 | Sentiment analysis with Bag of Words and traditional machine learning | Logistic Regression: 82.2% accuracy, F1 0.827 | [Lab-01-Machine-Learning](Lab-01-Machine-Learning/) |
| 02 | Using an LLM as a product-development partner | **PackPal AI** – a smart packing assistant for forgetful students | [Lab-02-LLM-Everyday-Life](Lab-02-LLM-Everyday-Life/) |
| 03 | Building and training a tiny Transformer language model from scratch | Validation perplexity 3.69 | [Lab-03-Tiny-Transformer](Lab-03-Tiny-Transformer/) |
| 04 | Fine-tuning Qwen2.5-0.5B-Instruct with LoRA | Model learned a fictional shop's information; tested on seen and unseen questions | [Lab-04-Fine-Tune](Lab-04-Fine-Tune/) |
| 05 | Retrieval-Augmented Generation (RAG) pipeline | University assistant answering from PDFs with page sources; users can upload their own PDFs | [Lab-05-RAG-Pipeline](Lab-05-RAG-Pipeline/) |
| 06 | Tool-using AI agents | Agents with tools, SQLite memory, RAG search and Google Calendar | [Lab-06-AI-Agents](Lab-06-AI-Agents/) |

My overall reflection on the module is in [Final-Reflection.md](Final-Reflection.md).

## Repository structure

```
LLM-Practical-Portfolio/
├── README.md
├── Lab-01-Machine-Learning/     README, notebook/, screenshots/
├── Lab-02-LLM-Everyday-Life/    README, group-activity/, screenshots/
├── Lab-03-Tiny-Transformer/     README, notebooks/, results/
├── Lab-04-Fine-Tune/            README, notebooks/, screenshots/
├── Lab-05-RAG-Pipeline/         README, notebooks/, screenshots/
├── Lab-06-AI-Agents/            README, notebooks/, screenshots/
└── Final-Reflection.md
```

## Tools

Python, Jupyter Notebook, PyTorch (Apple Silicon GPU via MPS), scikit-learn, pandas, matplotlib, seaborn, Hugging Face Transformers, Datasets, PEFT and TRL, LangChain, Ollama (Llama 3.2 3B, Qwen3 Embedding), ChromaDB, Streamlit, SQLite and the Google Calendar API.

## Datasets and models

- **Lab 1:** Sentiment Labelled Sentences (UCI Machine Learning Repository). Kotzias et al., "From Group to Individual Labels using Deep Features", KDD 2015.
- **Lab 3:** TinyStories (`roneneldan/TinyStories`, Hugging Face).
- **Lab 4:** `Qwen/Qwen2.5-0.5B-Instruct` (Hugging Face) and a fictional computer shop Q&A dataset that I created for the lab.
- **Labs 5 and 6:** Llama 3.2 3B and Qwen3 Embedding 0.6B via Ollama; the NSBM Computing Awards Handbook provided for the lab.
