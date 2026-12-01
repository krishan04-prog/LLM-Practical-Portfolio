# Lab 06 – Building a Tool-Using AI Agent with Ollama

## Objective
Build AI agents that decide for themselves when to call tools: a calculator agent, a multi-tool agent, an agent with long-term memory (SQLite), a RAG-powered agent that uses the Lab 5 university knowledge base, and an agent connected to Google Calendar.

## Setup
- **LLM:** Llama 3.2 3B, running locally with Ollama
- **Framework:** LangChain (`ChatOllama.bind_tools`)
- **Hardware:** MacBook Air (Apple Silicon)
- The lab sheet targets Windows, so the Mac versions use **TextEdit** instead of Notepad, the macOS **Calculator** app, and Mac file paths. `pygetwindow` is Windows-only and was not needed.

## How the agent works

```
User message ──► LLM (with tool descriptions)
                   │
        ┌──────────┴──────────┐
   needs a tool?          no → final answer
        │ yes
        ▼
   run the tool ──► result sent back to the LLM ──► (repeat until it answers)
```

The loop is in `notebooks/agent_core.py`. Each step prints `[tool]` (which tool the LLM chose and with what arguments) and `[result]` (what the tool returned). Small models sometimes write a tool call as JSON text instead of a real call; the loop detects this and runs the tool anyway.

## Files
| File | Purpose |
|------|---------|
| `agent_core.py` | Shared agent execution loop and chat loop |
| `tools.py` | Calculator, date/time, TextEdit, file search, file creation, system information |
| `memory_store.py` | SQLite memory (`memory.db`) and the memory search tool |
| `partA_calculator_agent.py` | Part A – calculator agent |
| `partA_multi_tool_agent.py` | Part A exercise – six tools |
| `partB_memory_agent.py` | Part B – agent with memory |
| `partC_rag_agent.py` | Part C – calculator + memory + RAG search over the Lab 5 ChromaDB |
| `partD_calendar_agent.py` | Part D – Google Calendar: check today's schedule and create events |

The calculator evaluates expressions with a restricted parser (numbers and `+ - * / % **` only) instead of `eval`, so the LLM cannot run arbitrary code.

## Part A – Calculator agent
Checked that the model is available, then asked the agent to calculate. It called the calculator tool, which opened the Calculator app and typed the expression.

![Model check](screenshots/A1_model_check.png)
![Calculator agent](screenshots/A2_calculator.png)

### Exercise – multiple tools
| No. | Query | Tool used | Screenshot |
|-----|-------|-----------|------------|
| 1 | Calculate 25 × 4 | `calculator` | [A3_q1](screenshots/A3_q1_calculator.png) |
| 2 | What is the date today? | `get_date_time` | [A3_q2](screenshots/A3_q2_date.png) |
| 3 | Open Notepad and write Hello Students | `write_in_textedit` | [A3_q3](screenshots/A3_q3_textedit.png) |
| 4 | Find all PDF files in ~/Downloads | `search_files` | [A3_q4](screenshots/A3_q4_search.png) |
| 5 | Create a file called test.txt in ~/Downloads with Hello World | `create_file` | [A3_q5](screenshots/A3_q5_create.png) |
| 6 | Show my computer specifications | `system_info` | [A3_q6](screenshots/A3_q6_specs.png) |

<details>
<summary>Show all six test screenshots</summary>

![Query 1 – calculator](screenshots/A3_q1_calculator.png)
![Query 2 – date and time](screenshots/A3_q2_date.png)
![Query 3 – TextEdit](screenshots/A3_q3_textedit.png)
![Query 4 – file search](screenshots/A3_q4_search.png)
![Query 5 – file creation](screenshots/A3_q5_create.png)
![Query 6 – system information](screenshots/A3_q6_specs.png)

</details>

## Part B – Memory with SQLite
Every user message is stored in `memory.db`. The agent was told "My name is Alex", closed, and restarted. When asked "What is my name?" it called `memory_search` and answered correctly, showing that the memory persists between sessions.

![Telling the agent](screenshots/B1_tell_memory.png)
![Recalling after restart](screenshots/B2_recall_memory.png)
![SQLite contents](screenshots/B3_sqlite_contents.png)

## Part C – RAG-powered agent
The agent has three tools: `calculator`, `memory_search` and `rag_search` (which searches the Lab 5 ChromaDB built from the Computing Awards Handbook). It chose the correct tool for maths, personal and university questions.

![RAG agent 1](screenshots/C1_rag_agent.png)
![RAG agent 2](screenshots/C2_rag_agent.png)

**Observation:** "What is the aim of the BSc Computer Science programme?" was answered correctly from the handbook. For "What are the core subjects?", the agent rewrote the search query and retrieved the handbook's cover page instead of page 12, then invented a generic list of subjects. Lab 5's direct pipeline, which searched with the exact question, answered this correctly. This shows two risks of agentic RAG with a small model: poor query rewriting and hallucination when the retrieved text does not contain the answer.

## Part D – Google Calendar
Set up a Google Cloud project, enabled the Google Calendar API, configured the OAuth consent screen with a test user, and created a Desktop OAuth client. On first run the agent opens a browser to sign in and stores the access token locally. It can check today's schedule and create new events.

![Calendar agent](screenshots/D1_calendar_agent.png)
![Event in Google Calendar](screenshots/D2_calendar_event.png)

`credentials.json` and `token.json` are private and are **not** included in this repository.

## Reflection
- Tool calling lets a small local model do things it cannot do alone: exact maths, reading the clock, using files and apps, remembering the user and reading private documents.
- The 3B model sometimes chose no tool, wrote tool calls as text, or rewrote search queries badly. Clear tool descriptions, a system prompt and rephrasing the request improved reliability.
- Giving an agent tools that act on the computer or on a real calendar needs care: inputs should be validated (for example the safe calculator) and credentials must be kept out of version control.

## How to run (macOS)
```bash
cd notebooks
source "../../Lab-05-RAG-Pipeline/notebooks/rag_env/bin/activate"   # or any env with the Lab 5 libraries
pip install langchain langchain-ollama langchain-chroma pyautogui google-api-python-client google-auth-oauthlib
ollama pull llama3.2:3b
python partA_calculator_agent.py
python partA_multi_tool_agent.py
python partB_memory_agent.py
python partC_rag_agent.py        # needs the Lab 5 chroma_db at ../"Lab sheet 05"/chroma_db
python partD_calendar_agent.py   # needs credentials.json from Google Cloud
```
Terminal needs Accessibility permission (System Settings → Privacy & Security → Accessibility) for the Calculator app to be controlled.
