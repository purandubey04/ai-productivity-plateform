import random

from manual_rca.models import (
    InvestigationStep,
)


MANUAL_STEPS = [

    {
        "name": "Incident Intake",
        "category": "triage",
        "role": "L1 Support Engineer",
        "tool": "ITSM",
        "range": (15, 30),
    },

    {
        "name": "Initial Log Investigation",
        "category": "logs",
        "role": "L2 Support Engineer",
        "tool": "Log Management",
        "range": (30, 75),
    },

    {
        "name": "Application Metrics Analysis",
        "category": "metrics",
        "role": "Application Engineer",
        "tool": "APM",
        "range": (20, 60),
    },

    {
        "name": "Deployment Investigation",
        "category": "deployment",
        "role": "DevOps Engineer",
        "tool": "CI/CD",
        "range": (20, 60),
    },

    {
        "name": "Git Change Investigation",
        "category": "git",
        "role": "Application Engineer",
        "tool": "Git",
        "range": (30, 90),
    },

    {
        "name": "Database Investigation",
        "category": "database",
        "role": "Database Engineer",
        "tool": "Database",
        "range": (30, 90),
    },

    {
        "name": "Dependency Investigation",
        "category": "dependency",
        "role": "DevOps Engineer",
        "tool": "Service Map",
        "range": (20, 60),
    },

    {
        "name": "Hypothesis Validation",
        "category": "validation",
        "role": "Technical Lead",
        "tool": "Multiple",
        "range": (30, 120),
    },

    {
        "name": "Root Cause Confirmation",
        "category": "confirmation",
        "role": "Technical Lead",
        "tool": "Multiple",
        "range": (20, 60),
    },

    {
        "name": "Resolution",
        "category": "resolution",
        "role": "Application Engineer",
        "tool": "Production",
        "range": (30, 120),
    },

    {
        "name": "RCA Documentation",
        "category": "documentation",
        "role": "Incident Manager",
        "tool": "ITSM",
        "range": (20, 60),
    },
]


def generate_investigation_steps(
    incident,
    ground_truth,
):

    steps = []

    actual_root_cause = (
        ground_truth["root_cause"]
    )

    for index, definition in enumerate(
        MANUAL_STEPS,
        start=1,
    ):

        duration = random.uniform(
            definition["range"][0],
            definition["range"][1],
        )

        successful = True

        finding = (
            "Investigation completed"
        )

        if (
            definition["category"]
            == "database"
        ):

            if "Database" in actual_root_cause:

                finding = (
                    "Database connection "
                    "anomaly detected"
                )

        if (
            definition["category"]
            == "git"
        ):

            finding = (
                "Recent production "
                "change identified"
            )

        if (
            definition["category"]
            == "validation"
        ):

            finding = (
                "Hypothesis validated "
                "against production evidence"
            )

        step = InvestigationStep(

            step_number=index,

            step_name=definition["name"],

            category=definition["category"],

            duration_minutes=round(
                duration,
                2,
            ),

            resource_role=definition[
                "role"
            ],

            tool=definition["tool"],

            finding=finding,

            successful=successful,
        )

        steps.append(step)

    return steps