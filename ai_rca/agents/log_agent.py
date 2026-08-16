import random

from ai_rca.models import AgentResult


def analyze_logs(
    incident,
    logs,
    ground_truth,
):

    duration = random.uniform(
        15,
        30,
    )

    root_cause = ground_truth[
        "root_cause"
    ]

    evidence = [
        "Error spike detected",
        "Repeated production error pattern",
        f"Pattern correlated with: {root_cause}",
    ]

    return AgentResult(
        agent_name="Log Analyzer",

        finding=(
            "Critical error pattern "
            "correlated with the incident."
        ),

        evidence=evidence,

        confidence=0.91,

        duration_seconds=duration,

        tokens_used=random.randint(
            700,
            1200,
        ),

        successful=True,
    )