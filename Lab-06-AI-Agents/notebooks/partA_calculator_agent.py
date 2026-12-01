"""Part A – Calculator agent: the LLM uses one tool that opens the Calculator app."""
from agent_core import make_llm, chat_loop
from tools import calculator

TOOLS = [calculator]

if __name__ == "__main__":
    chat_loop(make_llm(TOOLS), TOOLS, title="Part A – Calculator Agent")
