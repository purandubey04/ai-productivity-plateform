import json
import random
from datetime import datetime, timedelta

from data_generation.config import INCIDENT_DIR


SERVICES = [
    "Policy Service",
    "Claims Service",
    "Payment Service",
    "Customer Service",
    "Document Service",
    "Notification Service",
]


ENVIRONMENTS = [
    "production",
]


REGIONS = [
    "UK-London",
    "UK-Manchester",
    "EU-Frankfurt",
]


SEVERITIES = [
    "SEV-1",
    "SEV-2",
    "SEV-3",
]


INCIDENT_TYPES = [
    "Performance Degradation",
    "Transaction Failure",
    "Database Connectivity",
    "API Failure",
    "Deployment Regression",
]


def generate_incident(
    incident_number: str,
    index: int,
):
    service = random.choice(SERVICES)

    severity = random.choices(
        SEVERITIES,
        weights=[0.15, 0.45, 0.40],
        k=1,
    )[0]

    incident_type = random.choice(
        INCIDENT_TYPES
    )

    start_time = datetime(
        2026,
        8,
        1,
        8,
        0,
    ) + timedelta(
        minutes=index * 37
    )

    duration_minutes = random.randint(
        35,
        240,
    )

    resolved_time = (
        start_time
        + timedelta(minutes=duration_minutes)
    )

    affected_users = random.randint(
        500,
        50000,
    )

    failed_transactions = random.randint(
        100,
        15000,
    )

    incident = {
        "incident_number": incident_number,
        "title": f"{service} {incident_type}",
        "service": service,
        "severity": severity,
        "environment": "production",
        "region": random.choice(REGIONS),
        "incident_type": incident_type,
        "started_at": start_time.isoformat(),
        "resolved_at": resolved_time.isoformat(),
        "affected_users": affected_users,
        "failed_transactions": failed_transactions,
        "business_impact": (
            f"{affected_users:,} customers potentially impacted. "
            f"{failed_transactions:,} transactions affected."
        ),
        "status": "RESOLVED",
    }

    return incident


def generate_incidents(count: int = 100):
    incidents = []

    for index in range(count):
        incident_number = (
            f"INC-2026-{index + 1:05d}"
        )

        incident = generate_incident(
            incident_number,
            index,
        )

        incidents.append(incident)

    output_file = (
        INCIDENT_DIR / "incidents.json"
    )

    with output_file.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            incidents,
            file,
            indent=2,
        )

    return incidents