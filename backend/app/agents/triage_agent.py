from app.agents.base_agent import BaseAgent


class TriageAgent(BaseAgent):

    name = "triage_agent"

    def execute(
        self,
        context: dict,
    ) -> dict:

        incident = context[
            "incident"
        ]

        prompt = f"""
You are an Enterprise Production Incident Triage Agent.

Analyze the following production incident.

Incident ID:
{incident.get("incident_id")}

Title:
{incident.get("title")}

Description:
{incident.get("description")}

Severity:
{incident.get("severity")}

Service:
{incident.get("service")}

Determine:

1. Business/operational priority
2. Incident severity
3. Affected service
4. Immediate recommended action

Return ONLY valid JSON:

{{
  "priority": "CRITICAL|HIGH|MEDIUM|NORMAL",
  "severity": "P1|P2|P3|P4",
  "service": "string",
  "recommended_action": "string",
  "triage_summary": "string"
}}
"""

        response = self.call_llm(
            prompt=prompt,
            context=context,
            system_prompt=(
                "You are an enterprise ITSM "
                "production incident triage specialist. "
                "Return concise structured JSON only."
            ),
            temperature=0.0,
            max_tokens=1000,
            execution_sequence=1,
        )

        result = self.parse_json_response(
            response
        )

        # Synthetic fallback information is retained
        # if the model returns incomplete data.

        if not result.get(
            "severity"
        ):
            result["severity"] = incident.get(
                "severity",
                "P2",
            )

        if not result.get(
            "service"
        ):
            result["service"] = incident.get(
                "service"
            )

        result["llm_provider"] = response.provider
        result["llm_model"] = response.model

        return result