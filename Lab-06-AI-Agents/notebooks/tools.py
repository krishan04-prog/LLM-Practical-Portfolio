"""Tools for the Lab 6 agents (macOS versions of the lab sheet's Windows tools)."""
import ast
import glob
import operator
import os
import platform
import subprocess
import tempfile
import time
from datetime import datetime

from langchain_core.tools import tool

# ---------- safe maths (no eval) ----------
_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
        ast.Div: operator.truediv, ast.Pow: operator.pow, ast.Mod: operator.mod,
        ast.USub: operator.neg, ast.UAdd: operator.pos}


def _eval(node):
    if isinstance(node, ast.Expression):
        return _eval(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_eval(node.operand))
    raise ValueError("Only numbers and + - * / % ** ( ) are allowed")


def safe_calculate(expression: str):
    expr = expression.replace("×", "*").replace("x", "*").replace("÷", "/").replace("^", "**")
    result = _eval(ast.parse(expr, mode="eval"))
    return int(result) if isinstance(result, float) and result.is_integer() else result, expr


def _type_in_calculator(expr):
    """Open the macOS Calculator app and type the expression (needs Accessibility permission)."""
    try:
        import pyautogui
        subprocess.run(["open", "-a", "Calculator"], check=True)
        time.sleep(1.5)
        pyautogui.press("escape")          # clear the display
        pyautogui.write(expr.replace("**", "^").replace(" ", ""), interval=0.15)
        pyautogui.press("enter")
        return True
    except Exception:
        return False


@tool
def calculator(expression: str) -> str:
    """Calculate a maths expression such as '25*4' or '(10+5)/3'. Opens the Calculator app and shows the result."""
    result, expr = safe_calculate(expression)
    opened = _type_in_calculator(expr)
    note = "" if opened else " (Calculator app could not be controlled; check Accessibility permission)"
    return f"{expression} = {result}{note}"


@tool
def get_date_time() -> str:
    """Get the current date and time."""
    return datetime.now().strftime("Today is %A, %d %B %Y and the time is %H:%M")


@tool
def write_in_textedit(text: str) -> str:
    """Open TextEdit (the Mac version of Notepad) and write the given text in it."""
    path = os.path.join(tempfile.gettempdir(), f"agent_note_{int(time.time())}.txt")
    with open(path, "w") as f:
        f.write(text)
    subprocess.run(["open", "-a", "TextEdit", path], check=True)
    return f"Opened TextEdit with the text: {text}"


@tool
def search_files(directory: str, pattern: str) -> str:
    """Search a directory (and its sub-folders) for files matching a name or extension, e.g. pattern '*.pdf'."""
    directory = os.path.expanduser(directory)
    if not os.path.isdir(directory):
        return f"Folder not found: {directory}"
    if not any(c in pattern for c in "*?"):
        pattern = f"*{pattern}*"
    matches = glob.glob(os.path.join(directory, "**", pattern), recursive=True)
    if not matches:
        return f"No files matching '{pattern}' in {directory}"
    shown = "\n".join(matches[:20])
    more = f"\n...and {len(matches) - 20} more" if len(matches) > 20 else ""
    return f"Found {len(matches)} file(s):\n{shown}{more}"


@tool
def create_file(directory: str, filename: str, content: str) -> str:
    """Create a text file called `filename` inside `directory` containing `content`."""
    directory = os.path.expanduser(directory)
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, filename)
    with open(path, "w") as f:
        f.write(content)
    return f"Created {path}"


@tool
def system_info() -> str:
    """Get this computer's operating system, processor and memory information."""
    chip = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"],
                          capture_output=True, text=True).stdout.strip() or platform.processor()
    try:
        mem_gb = int(subprocess.run(["sysctl", "-n", "hw.memsize"], capture_output=True,
                                    text=True).stdout) / 1024 ** 3
        mem = f"{mem_gb:.0f} GB"
    except ValueError:
        mem = "unknown"
    return (f"OS: macOS {platform.mac_ver()[0]} ({platform.machine()})\n"
            f"Processor: {chip}, {os.cpu_count()} cores\nMemory: {mem}")
