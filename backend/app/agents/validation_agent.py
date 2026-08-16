from app.agents.base_agent import BaseAgent


class ValidationAgent(BaseAgent):

    name = "validation_agent"

    def execute(
        self,
        context: dict,
    ) -> dict:

        rca = context.get(
            "rca_agent",
            {},
        )

        log_analysis = context.get(
            "log_analysis_agent",
            {},
        )

        similarity = context.get(
            "similarity_agent",
            {},
        )

        prompt = f"""
You are an Enterprise RCA Validation Agent.

Validate the proposed root cause.

RCA:
{rca}

Log analysis:
{log_analysis}

Historical similarity:
{similarity}

Validation threshold:
80%

Determine whether the RCA is sufficiently supported.

Return ONLY valid JSON:

{{
  "validated": true,
  "confidence": 0.0,
  "validation_method": [
    "string"
  ],
  "decision": "RCA approved|Manual review required",
  "validation_summary": "string"
}}
"""

        response = self.call_llm(
            prompt=prompt,
            context=context,
            system_prompt=(
                "You are an enterprise RCA governance "
                "and validation specialist. "
                "Validate evidence-based RCA conclusions. "
                "Return JSON only."
            ),
            temperature=0.0,
            max_tokens=1200,
            execution_sequence=6,
        )

        result = self.parse_json_response(
            response
        )

        confidence = float(
            result.get(
                "confidence",
                rca.get(
                    "confidence",
                    0,
                ),
            )
        )

        validated = result.get(
            "validated",
            confidence >= 0.80,
        )

        result["validated"] = (
            bool(validated)
        )

        result["confidence"] = (
            confidence
        )

        result.setdefault(
            "validation_method",
            [
                "Log evidence",
                "Historical incident similarity",
                "Service behavior correlation",
            ],
        )

        result.setdefault(
            "decision",
            (
                "RCA approved"
                if validated
                else "Manual review required"
            ),
        )

        result["llm_provider"] = response.provider
        result["llm_model"] = response.model

        return result