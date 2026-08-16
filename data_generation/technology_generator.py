import json

from data_generation.config import TECHNOLOGY_DIR


SERVICE_TECHNOLOGY = {
    "Policy Service": [
        "Python",
        "FastAPI",
        "PostgreSQL",
        "Redis",
    ],
    "Claims Service": [
        "Java",
        "Spring Boot",
        "PostgreSQL",
        "Kafka",
    ],
    "Payment Service": [
        "Java",
        "Spring Boot",
        "PostgreSQL",
        "Kafka",
        "Redis",
    ],
    "Customer Service": [
        "Python",
        "FastAPI",
        "PostgreSQL",
    ],
    "Document Service": [
        "Java",
        "Spring Boot",
        "Object Storage",
    ],
    "Notification Service": [
        "Python",
        "Kafka",
        "Email Gateway",
    ],
}


def generate_technologies(incidents):

    technologies = []

    processed = set()

    for incident in incidents:

        service = incident["service"]

        for technology in SERVICE_TECHNOLOGY.get(
            service,
            ["Python", "PostgreSQL"],
        ):

            key = (
                service,
                technology,
            )

            if key in processed:
                continue

            processed.add(key)

            technologies.append(
                {
                    "service": service,
                    "technology": technology,
                    "version": "mock",
                    "environment": "production",
                }
            )

    output_file = (
        TECHNOLOGY_DIR
        / "technologies.json"
    )

    with output_file.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            technologies,
            file,
            indent=2,
        )

    return technologies