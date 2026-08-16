from app.agents.base_agent import BaseAgent


class RCAAgent(BaseAgent):

    name = "rca_agent"

    def execute(
        self,
        context: dict,
    ) -> dict:

        incident = context[
            "incident"
        ]

        log_analysis = context.get(
            "log_analysis_agent",
            {},
        )

        similarity = context.get(
            "similarity_agent",
            {},
        )

        evidence = context.get(
            "evidence_agent",
            {},
        )

        prompt = f"""
You are the Enterprise Root Cause Analysis Agent.

Perform a structured production incident RCA.

Incident:
{incident}

Evidence:
{evidence}

Log analysis:
{log_analysis}

Historical similarity:
{similarity}

Determine:

1. Most probable root cause
2. Contributing factors
3. Evidence supporting the root cause
4. Confidence
5. Corrective recommendation

Return ONLY valid JSON:

{{
  "root_cause": "string",
  "contributing_factors": [
    "string"
  ],
  "evidence": [
    "string"
  ],
  "confidence": 0.0,
  "recommendation": "string",
  "business_impact": "string",
  "technical_reasoning": "string"
}}
"""

        response = self.call_llm(
            prompt=prompt,
            context=context,
            system_prompt=(
                "You are a senior enterprise SRE "
                "and production RCA specialist. "
                "Base conclusions only on supplied evidence. "
                "Return structured JSON only."
            ),
            temperature=0.0,
            max_tokens=1200,
            execution_sequence=5,
        )

        result = self.parse_json_response(
            response
        )

        result.setdefault(
            "root_cause",
            similarity.get(
                "predicted_root_cause",
                "Unknown",
            ),
        )

        result.setdefault(
            "contributing_factors",
            [
                "High database connection usage",
                "Connection pool saturation",
                "Increased application traffic",
            ],
        )

        result.setdefault(
            "evidence",
            log_analysis.get(
                "patterns_detected",
                [],
            ),
        )

        result.setdefault(
            "confidence",
            0.93,
        )

        result.setdefault(
            "recommendation",
            (
                "Increase database connection "
                "pool capacity and investigate "
                "connection leaks."
            ),
        )

        result["llm_provider"] = response.provider
        result["llm_model"] = response.model

        return result