import random

from ai_rca.models import AgentResult


def analyze_incident(incident):

    duration = random.uniform(
        10,
        20,
    )

    finding = (
        f"Incident {incident['incident_number']} "
        f"identified as a production "
        f"service degradation event."
    )

    evidence = [
        f"Service: {incident['service']}",
        f"Severity: {incident['severity']}",
        f"Environment: {incident['environment']}",
    ]

    return AgentResult(
        agent_name="Incident Analyzer",

        finding=finding,

        evidence=evidence,

        confidence=0.92,

        duration_seconds=duration,

        tokens_used=random.randint(
            400,
            700,
        ),

        successful=True,
    )