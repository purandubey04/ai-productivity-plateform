from typing import Dict, Any


class IncidentAgent:
    """
    Normalizes and interprets production incident information.
    """

    def analyze(self, incident: Dict[str, Any]) -> Dict[str, Any]:
        title = incident.get("title", "")
        description = incident.get("description", "")
        severity = incident.get("severity", "UNKNOWN")

        text = f"{title} {description}".lower()

        symptoms = []

        if "latency" in text or "slow" in text:
            symptoms.append("high_latency")

        if "timeout" in text:
            symptoms.append("timeout_errors")

        if "error" in text or "5xx" in text:
            symptoms.append("application_errors")

        if "database" in text or "db" in text:
            symptoms.append("database_related")

        if not symptoms:
            symptoms.append("unknown_symptom")

        return {
            "incident_id": incident.get("incident_id"),
            "severity": severity,
            "symptoms": symptoms,
            "summary": description,
        }