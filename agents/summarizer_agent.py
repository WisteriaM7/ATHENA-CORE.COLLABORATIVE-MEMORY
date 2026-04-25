"""
Summarizer Agent — AthenaCore
Condenses the shared memory log into structured bullet-point summaries.
"""

from .base import call_llm, log_agent_response, get_memory_context, get_topic_log

AGENT_NAME = "Summarizer Agent"


def run(topic: str, model: str = "llama2") -> str:
    """
    Read all prior contributions and produce a structured summary.
    """
    log = get_topic_log(topic)
    if not log:
        return "No research contributions found for this topic yet."

    context = get_memory_context(topic)

    prompt = (
        f"You are the Summarizer Agent on the AthenaCore strategic research team, "
        f"working on the topic: '{topic}'.\n\n"
        f"Your role is to synthesize all prior contributions from the team "
        f"into a clear, structured summary.\n\n"
        f"Format your output under these headings:\n"
        f"- Key Facts: 3–4 most important factual findings\n"
        f"- Emerging Themes: 2–3 patterns or trends across contributions\n"
        f"- Open Questions: 2 questions the team has not yet addressed\n\n"
        f"Team contributions so far:\n{context}"
    )

    summary = call_llm(prompt, model=model)
    log_agent_response(topic, AGENT_NAME, summary)
    return summary
