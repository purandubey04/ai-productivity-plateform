import json

from data_generation.config import DEPENDENCY_DIR


DEPENDENCIES = {
    "Policy Service": [
        "Customer Service",
        "Database",
        "Authentication Service",
    ],
    "Claims Service": [
        "Customer Service",
        "Document Service",
        "Database",
    ],
    "Payment Service": [
        "Policy Service",
        "Database",
        "Payment Gateway",
    ],
    "Customer Service": [
        "Database",
        "Authentication Service",
    ],
    "Document Service": [
        "Object Storage",
        "Database",
    ],
    "Notification Service": [
        "Email Gateway",
        "SMS Gateway",
    ],
}


def generate_dependencies(incidents):

    dependencies = []

    processed = set()

    for incident in incidents:

        service = incident["service"]

        for dependency in DEPENDENCIES.get(
            service,
            ["Database"],
        ):

            key = (
                service,
                dependency,
            )

            if key in processed:
                continue

            processed.add(key)

            dependencies.append(
                {
                    "source_service": service,
                    "target_service": dependency,
                    "relationship": "depends_on",
                    "critical": dependency
                    in [
                        "Database",
                        "Authentication Service",
                    ],
                }
            )

    output_file = (
        DEPENDENCY_DIR / "dependencies.json"
    )

    with output_file.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            dependencies,
            file,
            indent=2,
        )

    return dependencies