import json
import random
from datetime import datetime, timedelta

from data_generation.config import GIT_DIR


DEVELOPERS = [
    "developer_01",
    "developer_02",
    "developer_03",
    "developer_04",
    "developer_05",
]


CHANGE_TYPES = [
    "configuration",
    "feature",
    "bug_fix",
    "dependency",
    "performance",
]


FILES = [
    "application.yml",
    "database-config.yml",
    "payment_service.py",
    "connection_pool.py",
    "transaction_manager.py",
    "api_controller.py",
]


def generate_git_changes(incidents):

    changes = []

    for incident in incidents:

        incident_start = datetime.fromisoformat(
            incident["started_at"]
        )

        change_time = (
            incident_start
            - timedelta(
                minutes=random.randint(
                    10,
                    120,
                )
            )
        )

        change = {
            "commit_id": (
                f"commit-{random.randint(100000, 999999)}"
            ),
            "incident_number": incident[
                "incident_number"
            ],
            "author": random.choice(
                DEVELOPERS
            ),
            "timestamp": change_time.isoformat(),
            "change_type": random.choice(
                CHANGE_TYPES
            ),
            "file": random.choice(FILES),
            "branch": "release/production",
            "message": (
                "Production configuration update"
            ),
        }

        changes.append(change)

    output_file = (
        GIT_DIR / "git_changes.json"
    )

    with output_file.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            changes,
            file,
            indent=2,
        )

    return changes