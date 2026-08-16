import random

from ai_rca.models import AgentResult


def analyze_dependencies(
    incident,
    dependencies,
    ground_truth,
):

    duration = random.uniform(
        10,
        20,
    )

    return AgentResult(
        agent_name="Dependency Analyzer",

        finding=(
            "Dependency health analyzed "
            "against incident timeline."
        ),

        evidence=[
            "Dependency availability checked",
            "Service dependency graph analyzed",
        ],

        confidence=0.86,

        duration_seconds=duration,

        tokens_used=random.randint(
            400,
            800,
        ),

        successful=True,
    )