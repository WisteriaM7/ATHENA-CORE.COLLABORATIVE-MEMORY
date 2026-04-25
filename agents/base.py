"""
Base — AthenaCore Collaborative Multi-Agent Memory System
Shared utilities: LLM calls, TinyDB access, and shared memory logging.
All agents import from this module.
"""

import requests
import os
from datetime import datetime
from tinydb import TinyDB, Query

# Resolve DB path relative to this file — works regardless of working directory
_DB_PATH = os.path.join(os.path.dirname(__file__), "..", "memory", "memory_store.json")
db = TinyDB(os.path.abspath(_DB_PATH))
Topic = Query()

OLLAMA_URL = "http://localhost:11434/api/generate"
MAX_CONTEXT_ENTRIES = 12  # Max log entries injected as context per agent call


def call_llm(prompt: str, model: str = "llama2", timeout: int = 120) -> str:
    """Send a prompt to the local Ollama model and return the response."""
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            },
            timeout=timeout
        )
        return response.json().get("response", "").strip()
    except requests.exceptions.ConnectionError:
        raise ConnectionError(
            "Could not connect to Ollama. Make sure it is running on port 11434."
        )
    except Exception as e:
        raise RuntimeError(f"LLM error: {str(e)}")


def log_agent_response(topic: str, agent: str, content: str) -> None:
    """Append an agent's output to the shared topic log with a timestamp."""
    entry = {
        "agent": agent,
        "content": content,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    if db.contains(Topic.name == topic):
        db.update(
            lambda t: t["log"].append(entry),
            Topic.name == topic
        )
    else:
        db.insert({
            "name": topic,
            "log": [entry],
            "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
        })


def get_topic_log(topic: str) -> list[dict]:
    """Return the full shared log for a topic, or empty list."""
    result = db.search(Topic.name == topic)
    return result[0]["log"] if result else []


def get_all_topics() -> list[str]:
    """Return all topic names sorted alphabetically."""
    return sorted([item["name"] for item in db.all()])


def delete_topic(topic: str) -> None:
    """Permanently remove a topic and all its memory."""
    db.remove(Topic.name == topic)


def get_memory_context(topic: str) -> str:
    """
    Build a formatted context string from the most recent log entries.
    Used by agents that need awareness of prior contributions.
    """
    log = get_topic_log(topic)
    recent = log[-MAX_CONTEXT_ENTRIES:]
    if not recent:
        return "(No prior research on this topic yet.)"
    lines = []
    for entry in recent:
        lines.append(f"[{entry['agent']} @ {entry.get('timestamp', '')}]")
        lines.append(entry["content"])
        lines.append("")
    return "\n".join(lines)
