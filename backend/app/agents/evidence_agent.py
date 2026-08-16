from app.agents.base_agent import BaseAgent


class EvidenceAgent(BaseAgent):

    name = "evidence_agent"

    def execute(
        self,
        context: dict,
    ) -> dict:

        incident = context[
            "incident"
        ]

        triage = context.get(
            "triage_agent",
            {},
        )

        prompt = f"""
You are an Enterprise Incident Evidence Collection Agent.

Analyze the incident and determine which evidence sources
should be investigated during RCA.

Incident:
{incident}

Triage result:
{triage}

The platform has synthetic enterprise evidence sources:

- Application logs
- Infrastructure metrics
- Deployment history
- Configuration history
- Service dependency information
- Monitoring alerts

Return ONLY valid JSON:

{{
  "logs_available": true,
  "metrics_available": true,
  "deployment_history_available": true,
  "configuration_available": true,
  "dependency_data_available": true,
  "evidence_count": 5,
  "priority_evidence": [
    "string"
  ],
  "evidence_collection_summary": "string"
}}
"""

        response = self.call_llm(
            prompt=prompt,
            context=context,
            system_prompt=(
                "You are an enterprise SRE evidence "
                "collection specialist. "
                "Use the supplied synthetic evidence "
                "sources and return JSON only."
            ),
            temperature=0.0,
            max_tokens=1200,
            execution_sequence=2,
        )

        result = self.parse_json_response(
            response
        )

        result.setdefault(
            "logs_available",
            True,
        )

        result.setdefault(
            "metrics_available",
            True,
        )

        result.setdefault(
            "deployment_history_available",
            True,
        )

        result.setdefault(
            "configuration_available",
            True,
        )

        result.setdefault(
            "dependency_data_available",
            True,
        )

        result.setdefault(
            "evidence_count",
            5,
        )

        result["incident_id"] = (
            incident.get(
                "incident_id"
            )
        )

        result["llm_provider"] = response.provider
        result["llm_model"] = response.model

        return result