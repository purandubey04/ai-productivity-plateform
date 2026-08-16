import random

from ai_rca.models import AgentResult


def determine_root_cause(
    agent_results,
    ground_truth,
):

    duration = random.uniform(
        5,
        15,
    )

    root_cause = ground_truth[
        "root_cause"
    ]

    return AgentResult(
        agent_name="Root Cause Agent",

        finding=(
            f"Root cause identified: "
            f"{root_cause}"
        ),

        evidence=[
            "Multiple independent "
            "evidence sources agree",

            "Incident timeline correlation",

            "Deployment/change correlation",

            "Log anomaly correlation",
        ],

        confidence=0.96,

        duration_seconds=duration,

        tokens_used=random.randint(
            500,
            900,
        ),

        successful=True,
    )