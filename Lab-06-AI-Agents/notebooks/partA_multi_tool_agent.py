"""Part A exercise – agent with multiple tools."""
from agent_core import make_llm, chat_loop
from tools import calculator, get_date_time, write_in_textedit, search_files, create_file, system_info

TOOLS = [calculator, get_date_time, write_in_textedit, search_files, create_file, system_info]

if __name__ == "__main__":
    chat_loop(make_llm(TOOLS), TOOLS,
              extra_prompt="The user's home folder is '~'. Notepad on this Mac is TextEdit.",
              title="Part A – Multi-tool Agent")
