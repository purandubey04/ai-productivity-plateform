from app.agents.base_agent import BaseAgent


class ReportAgent(BaseAgent):

    name = "report_agent"

    def execute(
        self,
        context: dict,
    ) -> dict:

        incident = context[
            "incident"
        ]

        rca = context.get(
            "rca_agent",
            {},
        )

        validation = context.get(
            "validation_agent",
            {},
        )

        prompt = f"""
You are an Enterprise Production Incident RCA Reporting Agent.

Create an executive-ready RCA report.

Incident:
{incident}

Root Cause Analysis:
{rca}

Validation:
{validation}

Return ONLY valid JSON:

{{
  "title": "string",
  "executive_summary": "string",
  "root_cause": "string",
  "confidence": 0.0,
  "validated": true,
  "business_impact": "string",
  "recommendation": "string",
  "corrective_actions": [
    "string"
  ],
  "status": "RCA_COMPLETED"
}}
"""

        response = self.call_llm(
            prompt=prompt,
            context=context,
            system_prompt=(
                "You are an enterprise incident management "
                "reporting specialist. "
                "Create concise executive-level RCA output "
                "using only supplied evidence. "
                "Return JSON only."
            ),
            temperature=0.0,
            max_tokens=1800,
            execution_sequence=7,
        )

        result = self.parse_json_response(
            response
        )

        result.setdefault(
            "title",
            "Production Incident RCA",
        )

        result.setdefault(
            "root_cause",
            rca.get(
                "root_cause"
            ),
        )

        result.setdefault(
            "confidence",
            rca.get(
                "confidence"
            ),
        )

        result.setdefault(
            "validated",
            validation.get(
                "validated",
                False,
            ),
        )

        result.setdefault(
            "recommendation",
            rca.get(
                "recommendation"
            ),
        )

        result.setdefault(
            "status",
            "RCA_COMPLETED",
        )

        result["incident_id"] = (
            incident.get(
                "incident_id"
            )
        )

        result["llm_provider"] = response.provider
        result["llm_model"] = response.model

        return result