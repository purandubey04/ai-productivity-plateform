import random

from ai_rca.models import AgentResult


def analyze_deployment(
    incident,
    deployments,
    ground_truth,
):

    duration = random.uniform(
        10,
        20,
    )

    return AgentResult(
        agent_name="Deployment Analyzer",

        finding=(
            "Recent production deployment "
            "was identified near the "
            "incident window."
        ),

        evidence=[
            "Recent deployment detected",
            "Deployment timestamp correlated",
            "Production version changed",
        ],

        confidence=0.87,

        duration_seconds=duration,

        tokens_used=random.randint(
            400,
            800,
        ),

        successful=True,
    )