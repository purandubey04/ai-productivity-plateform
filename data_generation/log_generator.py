import json
import random
from datetime import datetime, timedelta

from data_generation.config import LOG_DIR


LOG_LEVELS = [
    "INFO",
    "WARN",
    "ERROR",
]


ERROR_MESSAGES = [
    "Database connection timeout",
    "Connection pool exhausted",
    "Request timeout",
    "HTTP 500 returned",
    "Payment transaction failed",
    "Dependency unavailable",
    "Database query timeout",
    "Transaction rollback triggered",
]


INFO_MESSAGES = [
    "Request processed successfully",
    "Transaction completed",
    "Database query completed",
    "User request processed",
    "Service dependency responded successfully",
]


def generate_logs(incidents):

    all_logs = []

    for incident in incidents:

        start_time = datetime.fromisoformat(
            incident["started_at"]
        )

        service = incident["service"]

        for _ in range(100):

            timestamp = (
                start_time
                + timedelta(
                    seconds=random.randint(
                        -1800,
                        7200,
                    )
                )
            )

            level = random.choices(
                LOG_LEVELS,
                weights=[
                    0.70,
                    0.20,
                    0.10,
                ],
                k=1,
            )[0]

            if level == "ERROR":
                message = random.choice(
                    ERROR_MESSAGES
                )

            else:
                message = random.choice(
                    INFO_MESSAGES
                )

            log = {
                "incident_number": incident[
                    "incident_number"
                ],
                "timestamp": timestamp.isoformat(),
                "service": service,
                "level": level,
                "message": message,
                "host": (
                    f"prod-"
                    f"{random.randint(1, 20):02d}"
                ),
            }

            all_logs.append(log)

    output_file = (
        LOG_DIR / "logs.json"
    )

    with output_file.open(
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            all_logs,
            file,
            indent=2,
        )

    return all_logs