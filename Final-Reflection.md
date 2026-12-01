# Final Reflection

**Module:** PUSL3205 – Large Language Models and Generative AI

## What I learned
Across the six labs I moved from traditional machine learning to building and connecting modern LLM systems.

- **Lab 1 – Traditional ML:** I preprocessed text, built Bag of Words features and trained Logistic Regression, Linear SVM and Naive Bayes. Logistic Regression reached 82.2% accuracy (F1 0.827), but the model misclassified "Not bad at all", which showed me that Bag of Words ignores word order and cannot handle negation.
- **Lab 2 – LLMs in everyday life:** I used an LLM as a product-development partner to design **PackPal AI** for forgetful students. Asking the LLM to critique its own idea as a lecturer was more useful than accepting its first suggestion, and I had to make the final decisions myself.
- **Lab 3 – Tiny Transformer:** I built a GPT-style model from scratch (embeddings, masked multi-head attention, feed-forward layers, residual connections and layer normalization) and trained it on TinyStories. It reached a perplexity of 3.69. Experiments showed that training for longer improved the model more than changing the number of layers or heads.
- **Lab 4 – Fine-tuning with LoRA:** I fine-tuned Qwen2.5-0.5B-Instruct on 40 questions about a fictional computer shop while training only about 1.7% of the parameters. The model learned the exact training answers but did not generalise reliably to reworded questions and sometimes hallucinated, which showed the effect of a small dataset.
- **Lab 5 – RAG:** I built a retrieval-augmented generation pipeline with LangChain, ChromaDB, Ollama and Streamlit. Grounding the LLM in the university handbook gave specific answers with page sources, and I extended the app so users can upload their own PDFs.
- **Lab 6 – AI agents:** I built agents that choose tools themselves: a calculator, file and system tools, SQLite memory, RAG search over the Lab 5 database and Google Calendar.

## Most challenging part
Setting up the tools on a MacBook was harder than the lab sheets suggested, because they were written for Windows. I had to adapt commands, use TextEdit instead of Notepad, use LoRA instead of QLoRA (4-bit quantization needs an NVIDIA GPU), and configure Google OAuth for the Calendar agent. Getting small local models to use tools reliably was also difficult: the 3B model sometimes wrote tool calls as text or rewrote search queries badly.

## Key insights
- **Representation matters:** Bag of Words cannot understand negation, while Transformers use attention to model context.
- **Data and training time matter as much as architecture:** in Lab 3, training longer gave the biggest improvement; in Lab 4, a small dataset led to overfitting.
- **Retrieval reduces hallucination, but only if retrieval works:** in Lab 6 the agent hallucinated a list of subjects when its search returned the wrong page, while the Lab 5 pipeline answered the same question correctly.
- **Small local models are practical but limited:** they run privately on a laptop, but need clear prompts, good tool descriptions and checking of their output.
- **Agents need safety controls:** tools that act on a computer or a real calendar need validated inputs (such as a safe calculator) and private credentials kept out of version control.

## How I would apply this in future
I would use RAG to build assistants that answer questions from an organisation's own documents, with source references so answers can be checked. Tool-using agents could automate repetitive work such as scheduling and file handling, but I would keep a human approval step for actions that change real data, and evaluate the system with a set of test questions before relying on it.
