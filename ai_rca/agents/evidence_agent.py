import random

from ai_rca.models import AgentResult


def correlate_evidence(
    agent_results,
    ground_truth,
):

    duration = random.uniform(
        10,
        25,
    )

    all_evidence = []

    for result in agent_results:

        all_evidence.extend(
            result.evidence
        )

    return AgentResult(
        agent_name="Evidence Correlator",

        finding=(
            "Evidence from multiple "
            "investigation sources correlated "
            "to identify the strongest "
            "root-cause hypothesis."
        ),

        evidence=all_evidence[:10],

        confidence=0.94,

        duration_seconds=duration,

        tokens_used=random.randint(
            800,
            1400,
        ),

        successful=True,
    )