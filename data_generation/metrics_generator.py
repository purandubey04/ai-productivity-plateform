import json
import random
from datetime import datetime, timedelta

from data_generation.config import METRICS_DIR


def generate_metrics(incidents):

    metrics = []

    for incident in incidents:

        start_time = datetime.fromisoformat(
            incident["started_at"]
        )

        for minute in range(-30, 121):

            timestamp = (
                start_time
                + timedelta(minutes=minute)
            )

            incident_window = (
                minute >= 0
                and minute <= 60
            )

            if incident_window:

                cpu = random.uniform(
                    70,
                    98,
                )

                memory = random.uniform(
                    65,
                    95,
                )

                latency = random.uniform(
                    800,
                    5000,
                )

                error_rate = random.uniform(
                    5,
                    40,
                )

                db_connections = random.uniform(
                    80,
                    100,
                )

            else:

                cpu = random.uniform(
                    20,
                    60,
                )

                memory = random.uniform(
                    30,
                    70,
                )

                latency = random.uniform(
                    80,
                    400,
                )

                error_rate = random.uniform(
                    0,
                    2,
                )

                db_connections = random.uniform(
                    20,
                    60,
                )

            metric = {
                "incident_number": incident[
                    "incident_number"
                ],
                "timestamp": timestamp.isoformat(),
                "service": incident["service"],
                "cpu_percent": round(cpu, 2),
                "memory_percent": round(memory, 2),
                "latency_ms": round(latency, 2),
                "error_rate_percent": round(
                    error_rate,
                    2,
                ),
                "db_connection_percent": round(
                    db_connections,
                    2,
                ),
            }

            metrics.append(metric)

    output_file = (
        METRICS_DIR / "metrics.json"
    )

    with output_file.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            metrics,
            file,
            indent=2,
        )

    return metrics