from typing import Dict, Any


def incident_to_text(incident: Dict[str, Any]) -> str:
    """
    Converts incident information into a searchable text representation.
    """

    title = incident.get("title", "")
    description = incident.get("description", "")
    severity = incident.get("severity", "")

    return f"{title} {description} severity {severity}".lower()


def evidence_to_text(evidence: Dict[str, Any]) -> str:
    """
    Converts RCA evidence into searchable text.
    """

    parts = []

    for log in evidence.get("logs", []):
        parts.append(
            str(log.get("message", ""))
        )

    for metric in evidence.get("metrics", []):
        parts.append(
            f"{metric.get('metric', '')} "
            f"{metric.get('value', '')} "
            f"{metric.get('status', '')}"
        )

    for change in evidence.get("changes", []):
        parts.append(
            f"{change.get('type', '')} "
            f"{change.get('service', '')}"
        )

    return " ".join(parts).lower()