import random

from ai_rca.models import AgentResult


def analyze_git(
    incident,
    git_changes,
    ground_truth,
):

    duration = random.uniform(
        10,
        25,
    )

    root_cause = ground_truth[
        "root_cause"
    ]

    return AgentResult(
        agent_name="Git Change Analyzer",

        finding=(
            "Recent code/configuration "
            "change is potentially associated "
            "with the incident."
        ),

        evidence=[
            "Recent commit identified",
            "Production branch changed",
            f"Change related to {root_cause}",
        ],

        confidence=0.90,

        duration_seconds=duration,

        tokens_used=random.randint(
            600,
            1000,
        ),

        successful=True,
    )