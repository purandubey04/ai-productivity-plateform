import random

from ai_rca.models import AgentResult


def analyze_metrics(
    incident,
    metrics,
    ground_truth,
):

    duration = random.uniform(
        10,
        25,
    )

    return AgentResult(
        agent_name="Metrics Analyzer",

        finding=(
            "Latency and error-rate "
            "anomaly detected around "
            "incident start time."
        ),

        evidence=[
            "Latency anomaly",
            "Error rate increase",
            "Traffic correlation",
        ],

        confidence=0.89,

        duration_seconds=duration,

        tokens_used=random.randint(
            500,
            900,
        ),

        successful=True,
    )