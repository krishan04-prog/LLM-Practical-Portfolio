"""Part B – agent with long-term memory in SQLite.

Every user message is saved to memory.db. The agent can look things up with
the memory_search tool, so it still remembers after the program is restarted.
"""
from agent_core import make_llm, chat_loop
from memory_store import memory_search, save_memory
from tools import calculator

TOOLS = [calculator, memory_search]

PROMPT = ("If the user asks about themselves or something they told you earlier, "
          "call memory_search first. If the user only tells you a fact, acknowledge it briefly.")

if __name__ == "__main__":
    chat_loop(make_llm(TOOLS), TOOLS, extra_prompt=PROMPT,
              on_user_message=save_memory, title="Part B – Agent with Memory")
