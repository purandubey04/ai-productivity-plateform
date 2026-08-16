from typing import Dict, Any

from app.agents.incident_agent import IncidentAgent
from app.agents.evidence_agent import EvidenceAgent
from app.agents.correlation_agent import CorrelationAgent
from app.agents.rca_agent import RCAAgent


class RCAService:

    def __init__(self):
        self.incident_agent = IncidentAgent()
        self.evidence_agent = EvidenceAgent()
        self.correlation_agent = CorrelationAgent()
        self.rca_agent = RCAAgent()

    def analyze(self, incident: Dict[str, Any]) -> Dict[str, Any]:

        incident_analysis = self.incident_agent.analyze(
            incident
        )

        evidence = self.evidence_agent.collect(
            incident
        )

        correlation = self.correlation_agent.correlate(
            evidence
        )

        rca = self.rca_agent.analyze(
            incident_analysis,
            evidence,
            correlation,
        )

        return {
            "incident": incident,
            "incident_analysis": incident_analysis,
            "evidence": evidence,
            "correlation": correlation,
            "rca": rca,
        }