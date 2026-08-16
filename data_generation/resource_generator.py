import json
import random

from data_generation.config import RESOURCE_DIR


ROLES = [
    "L1 Support Engineer",
    "L2 Support Engineer",
    "Application Engineer",
    "DevOps Engineer",
    "Database Engineer",
    "Incident Manager",
    "Technical Lead",
]


HOURLY_RATES = {
    "L1 Support Engineer": 25,
    "L2 Support Engineer": 40,
    "Application Engineer": 55,
    "DevOps Engineer": 65,
    "Database Engineer": 70,
    "Incident Manager": 80,
    "Technical Lead": 100,
}


def generate_resources(incidents):

    resources = []

    for incident in incidents:

        resource_count = random.randint(
            3,
            8,
        )

        selected_roles = random.choices(
            ROLES,
            k=resource_count,
        )

        for index, role in enumerate(
            selected_roles,
            start=1,
        ):

            resource = {
                "resource_id": (
                    f"RES-{random.randint(10000, 99999)}"
                ),
                "incident_number": incident[
                    "incident_number"
                ],
                "role": role,
                "team": (
                    "Production Support"
                ),
                "hourly_rate": HOURLY_RATES[
                    role
                ],
                "hours_spent": round(
                    random.uniform(
                        0.5,
                        8.0,
                    ),
                    2,
                ),
            }

            resource["cost"] = round(
                resource["hourly_rate"]
                * resource["hours_spent"],
                2,
            )

            resources.append(resource)

    output_file = (
        RESOURCE_DIR / "resources.json"
    )

    with output_file.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            resources,
            file,
            indent=2,
        )

    return resources