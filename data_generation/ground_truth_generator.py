import json
import random

from data_generation.config import GROUND_TRUTH_DIR


ROOT_CAUSES = [
    {
        "root_cause": (
            "Database connection pool "
            "misconfiguration"
        ),
        "category": "Configuration",
        "fix": (
            "Increase connection pool size "
            "and restore recommended timeout settings"
        ),
        "evidence": [
            "Database connection utilization > 90%",
            "Connection pool exhausted errors",
            "Latency increased after deployment",
            "Recent configuration change detected",
        ],
    },
    {
        "root_cause": (
            "Memory leak in application service"
        ),
        "category": "Application",
        "fix": (
            "Patch memory leak and restart affected pods"
        ),
        "evidence": [
            "Memory utilization continuously increasing",
            "Application restart temporarily resolves issue",
            "Recent application code change detected",
        ],
    },
    {
        "root_cause": (
            "External payment dependency degradation"
        ),
        "category": "Dependency",
        "fix": (
            "Failover to secondary payment provider"
        ),
        "evidence": [
            "External dependency latency increased",
            "Payment timeout errors increased",
            "Internal infrastructure remained healthy",
        ],
    },
    {
        "root_cause": (
            "Incorrect application configuration"
        ),
        "category": "Configuration",
        "fix": (
            "Restore validated production configuration"
        ),
        "evidence": [
            "Configuration changed immediately before incident",
            "Error rate increased after deployment",
            "Rollback restores service",
        ],
    },
]


def generate_ground_truth(incidents):

    ground_truth = []

    for incident in incidents:

        cause = random.choice(
            ROOT_CAUSES
        )

        record = {
            "incident_number": incident[
                "incident_number"
            ],
            "root_cause": cause[
                "root_cause"
            ],
            "category": cause[
                "category"
            ],
            "fix": cause["fix"],
            "evidence": cause[
                "evidence"
            ],
            "expected_confidence": round(
                random.uniform(
                    0.85,
                    0.99,
                ),
                3,
            ),
        }

        ground_truth.append(record)

    output_file = (
        GROUND_TRUTH_DIR
        / "ground_truth.json"
    )

    with output_file.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            ground_truth,
            file,
            indent=2,
        )

    return ground_truth