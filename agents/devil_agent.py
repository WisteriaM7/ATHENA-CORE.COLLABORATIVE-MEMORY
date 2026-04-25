"""
Devil's Advocate Agent — AthenaCore
Challenges assumptions, surfaces risks, and raises counterarguments.
"""

from .base import call_llm, log_agent_response, get_memory_context, get_topic_log

AGENT_NAME = "Devil's Advocate"


def run(topic: str, model: str = "llama2") -> str:
    """
    Review all prior contributions and raise critical counterpoints.
    """
    log = get_topic_log(topic)
    if not log:
        return "No contributions to challenge yet. Run the Research Agent first."

    context = get_memory_context(topic)

    prompt = (
        f"You are the Devil's Advocate Agent on the AthenaCore strategic research team, "
        f"working on the topic: '{topic}'.\n\n"
        f"Your role is to think critically and challenge the team's assumptions. "
        f"You are NOT trying to be negative — you are stress-testing the analysis "
        f"so the team produces more rigorous, well-rounded conclusions.\n\n"
        f"Review the team's contributions and produce:\n"
        f"1. Challenged Assumptions: 2–3 claims the team is taking for granted\n"
        f"2. Counterarguments: 2–3 alternative interpretations or opposing views\n"
        f"3. Blind Spots: 1–2 important angles or stakeholders the team has ignored\n"
        f"4. Risk Flags: 1–2 risks if the current analysis is acted upon as-is\n\n"
        f"Team contributions:\n{context}"
    )

    challenge = call_llm(prompt, model=model)
    log_agent_response(topic, AGENT_NAME, challenge)
    return challenge
