import json
import random
from datetime import datetime, timedelta

from data_generation.config import DEPLOYMENT_DIR


VERSIONS = [
    "v4.6.0",
    "v4.6.1",
    "v4.7.0",
    "v4.7.1",
    "v4.8.0",
    "v4.8.1",
    "v4.8.2",
    "v4.9.0",
]


ENVIRONMENTS = [
    "production",
]


DEPLOYERS = [
    "release-bot",
    "devops-team",
    "platform-team",
]


def generate_deployments(incidents):

    deployments = []

    for incident in incidents:

        incident_start = datetime.fromisoformat(
            incident["started_at"]
        )

        deployment_time = (
            incident_start
            - timedelta(
                minutes=random.randint(5, 90)
            )
        )

        version = random.choice(VERSIONS)

        deployment = {
            "deployment_id": (
                f"DEP-{random.randint(10000, 99999)}"
            ),
            "incident_number": incident[
                "incident_number"
            ],
            "service": incident["service"],
            "version": version,
            "environment": "production",
            "deployed_at": deployment_time.isoformat(),
            "deployed_by": random.choice(
                DEPLOYERS
            ),
            "deployment_status": "SUCCESS",
            "rollback": False,
        }

        deployments.append(deployment)

    output_file = (
        DEPLOYMENT_DIR / "deployments.json"
    )

    with output_file.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            deployments,
            file,
            indent=2,
        )

    return deployments