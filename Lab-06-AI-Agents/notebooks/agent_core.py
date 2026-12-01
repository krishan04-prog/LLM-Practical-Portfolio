"""Shared agent loop used by every part of Lab 6.

The LLM decides whether to call a tool. If it does, we run the tool, give the
result back to the LLM, and repeat until it answers in plain text.
"""
import json
import uuid
from datetime import datetime
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_ollama import ChatOllama

MODEL = "llama3.2:3b"


def make_llm(tools):
    llm = ChatOllama(model=MODEL, temperature=0)
    return llm.bind_tools(tools)


def system_prompt(extra=""):
    today = datetime.now().strftime("%A %d %B %Y, %H:%M")
    return SystemMessage(content=(
        f"You are a helpful assistant running on the user's Mac. The current date and time is {today}. "
        "Use a tool whenever one can answer the request. After a tool returns a result, "
        "give the user a short, clear answer based on it. " + extra))


def _text_tool_call(content, tool_map):
    """Small models sometimes write a tool call as JSON text instead of a real tool call.
    If the text is JSON naming one of our tools, treat it as a tool call."""
    text = (content or "").strip().strip("`")
    if text.startswith("json"):
        text = text[4:].strip()
    try:
        data = json.loads(text)
    except (ValueError, TypeError):
        return None
    if isinstance(data, dict) and data.get("name") in tool_map:
        args = data.get("parameters") or data.get("arguments") or {}
        return [{"name": data["name"], "args": args if isinstance(args, dict) else {},
                 "id": f"text_call_{uuid.uuid4().hex[:8]}"}]
    return None


def run_agent(llm_with_tools, tools, messages, max_steps=5, verbose=True):
    """Agent execution loop. `messages` is modified in place so it keeps the conversation."""
    tool_map = {t.name: t for t in tools}
    for _ in range(max_steps):
        response = llm_with_tools.invoke(messages)
        if not response.tool_calls:
            fixed = _text_tool_call(response.content, tool_map)
            if fixed:
                response = AIMessage(content="", tool_calls=fixed)
        messages.append(response)
        if not response.tool_calls:
            return response.content
        for call in response.tool_calls:
            tool = tool_map.get(call["name"])
            if verbose:
                print(f"  [tool] {call['name']}({call['args']})")
            try:
                result = tool.invoke(call["args"]) if tool else f"Unknown tool: {call['name']}"
            except Exception as e:  # show the error to the LLM instead of crashing
                result = f"Tool error: {e}"
            if verbose:
                print(f"  [result] {str(result)[:200]}")
            messages.append(ToolMessage(content=str(result), tool_call_id=call["id"]))
    return "Sorry, I could not finish that request."


def chat_loop(llm_with_tools, tools, extra_prompt="", on_user_message=None, title="AI Agent"):
    print(f"\n=== {title} === (type 'exit' to quit)")
    messages = [system_prompt(extra_prompt)]
    while True:
        text = input("\nYou: ").strip()
        if text.lower() in {"exit", "quit"}:
            break
        if not text:
            continue
        if on_user_message:
            on_user_message(text)
        messages.append(HumanMessage(content=text))
        print("Agent:", run_agent(llm_with_tools, tools, messages))
