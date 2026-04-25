"""
Orchestrator — AthenaCore Collaborative Multi-Agent Memory System
Routes requests to specialized agents and exposes a full team-workflow option.
"""

from agents import research_agent, summarizer_agent, devil_agent, insight_agent
from agents.base import get_topic_log, get_all_topics, delete_topic

AGENT_LABELS = {
    "Research":   "🔬 Research Agent",
    "Summarizer": "📝 Summarizer Agent",
    "Devil":      "😈 Devil's Advocate",
    "Insight":    "💡 Insight Agent",
}


def run_agent(
    agent: str,
    topic: str,
    query: str = "",
    model: str = "llama2"
) -> str:
    """Run a single named agent on a topic."""
    if agent == "Research":
        if not query.strip():
            return "⚠️ The Research Agent requires a query."
        return research_agent.run(topic, query, model=model)
    elif agent == "Summarizer":
        return summarizer_agent.run(topic, model=model)
    elif agent == "Devil":
        return devil_agent.run(topic, model=model)
    elif agent == "Insight":
        return insight_agent.run(topic, model=model)
    return "Unknown agent."


def run_full_team(
    topic: str,
    query: str,
    model: str = "llama2",
    on_step: callable = None
) -> dict:
    """
    Run the full 4-agent collaborative workflow in sequence:
    Research → Summarizer → Devil's Advocate → Insight

    Args:
        topic:    The research topic.
        query:    Initial research question for the Research Agent.
        model:    Ollama model name.
        on_step:  Optional callback(agent_name) after each agent completes.
    """
    results = {}

    results["Research"] = research_agent.run(topic, query, model=model)
    if on_step:
        on_step("Research")

    results["Summarizer"] = summarizer_agent.run(topic, model=model)
    if on_step:
        on_step("Summarizer")

    results["Devil"] = devil_agent.run(topic, model=model)
    if on_step:
        on_step("Devil")

    results["Insight"] = insight_agent.run(topic, model=model)
    if on_step:
        on_step("Insight")

    return results


def fetch_log(topic: str) -> list[dict]:
    return get_topic_log(topic)


def list_topics() -> list[str]:
    return get_all_topics()


def remove_topic(topic: str) -> None:
    delete_topic(topic)
