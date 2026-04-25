"""
Research Agent — AthenaCore
Answers factual questions and gathers background context on a topic.
"""

from .base import call_llm, log_agent_response, get_memory_context

AGENT_NAME = "Research Agent"


def run(topic: str, query: str, model: str = "llama2") -> str:
    """
    Respond to a research question with awareness of prior team contributions.
    """
    context = get_memory_context(topic)

    prompt = (
        f"You are the Research Agent on the AthenaCore strategic research team, "
        f"working on the topic: '{topic}'.\n\n"
        f"Your role is to answer questions factually, cite relevant background, "
        f"and surface concrete evidence or data points.\n\n"
        f"Prior team contributions on this topic:\n{context}\n\n"
        f"Research question: {query}\n\n"
        f"Provide a thorough, factual response that builds on or complements "
        f"prior contributions where relevant."
    )

    answer = call_llm(prompt, model=model)
    log_agent_response(topic, AGENT_NAME, answer)
    return answer
