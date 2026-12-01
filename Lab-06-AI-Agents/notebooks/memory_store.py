"""Long-term memory stored in SQLite (memory.db)."""
import re
import sqlite3
from datetime import datetime
from langchain_core.tools import tool

DB = "memory.db"
STOP = {"what", "is", "my", "the", "a", "an", "do", "you", "i", "me", "your", "know", "about",
        "tell", "remember", "who", "am", "are", "of", "and", "to", "in"}


def _conn():
    conn = sqlite3.connect(DB)
    conn.execute("CREATE TABLE IF NOT EXISTS memories (id INTEGER PRIMARY KEY, "
                 "content TEXT NOT NULL, created_at TEXT NOT NULL)")
    return conn


def save_memory(text):
    """Store something the user said."""
    with _conn() as conn:
        conn.execute("INSERT INTO memories (content, created_at) VALUES (?, ?)",
                     (text, datetime.now().isoformat(timespec="seconds")))


@tool
def memory_search(query: str) -> str:
    """Search what the user has told you before (name, preferences, facts about them)."""
    words = [w for w in re.findall(r"[a-zA-Z0-9]+", query.lower()) if w not in STOP] or [query.lower()]
    sql = "SELECT content, created_at FROM memories WHERE " + " OR ".join(["lower(content) LIKE ?"] * len(words))
    with _conn() as conn:
        rows = conn.execute(sql + " ORDER BY id DESC LIMIT 5", [f"%{w}%" for w in words]).fetchall()
    if not rows:
        return "No matching memories found."
    return "Things the user said before:\n" + "\n".join(f"- ({d}) {c}" for c, d in rows)


def all_memories():
    with _conn() as conn:
        return conn.execute("SELECT id, content, created_at FROM memories ORDER BY id").fetchall()
