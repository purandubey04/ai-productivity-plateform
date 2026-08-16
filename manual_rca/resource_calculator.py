from collections import defaultdict

from manual_rca.config import (
    RESOURCE_RATES,
)


def calculate_resources(steps):

    resources = defaultdict(
        lambda: {
            "hours": 0,
            "cost": 0,
        }
    )

    for step in steps:

        role = step.resource_role

        hours = (
            step.duration_minutes
            / 60
        )

        rate = RESOURCE_RATES.get(
            role,
            50,
        )

        resources[role]["hours"] += hours

        resources[role]["cost"] += (
            hours * rate
        )

    for role in resources:

        resources[role]["hours"] = round(
            resources[role]["hours"],
            2,
        )

        resources[role]["cost"] = round(
            resources[role]["cost"],
            2,
        )

    return dict(resources)