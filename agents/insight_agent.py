"""
Insight Agent — AthenaCore
Extracts strategic takeaways and actionable implications from shared memory.
"""

from .base import call_llm, log_agent_response, get_memory_context, get_topic_log

AGENT_NAME = "Insight Agent"


def run(topic: str, model: str = "llama2") -> str:
    """
    Synthesize the full team discussion into strategic insights and recommendations.
    """
    log = get_topic_log(topic)
    if not log:
        return "No contributions to extract insights from yet. Run other agents first."

    context = get_memory_context(topic)

    prompt = (
        f"You are the Insight Agent on the AthenaCore strategic research team, "
        f"working on the topic: '{topic}'.\n\n"
        f"Your role is to extract the highest-value strategic takeaways from "
        f"the team's full discussion — including research findings, summaries, "
        f"and devil's advocate challenges.\n\n"
        f"Produce your output under these headings:\n"
        f"- Strategic Insights: 3 key takeaways that a senior decision-maker should know\n"
        f"- Actionable Recommendations: 3 concrete next steps or actions\n"
        f"- Watch List: 2 developments or signals to monitor going forward\n\n"
        f"Full team discussion:\n{context}"
    )

    insight = call_llm(prompt, model=model)
    log_agent_response(topic, AGENT_NAME, insight)
    return insight
