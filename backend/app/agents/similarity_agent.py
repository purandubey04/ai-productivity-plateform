from app.agents.base_agent import BaseAgent

from app.ml.vector_store import (
    VectorStore,
)

from app.ml.similarity_engine import (
    SimilarityEngine,
)


class SimilarityAgent(BaseAgent):

    name = "similarity_agent"

    def __init__(
        self,
        db=None,
        provider=None,
        model=None,
    ):

        super().__init__(
            db=db,
            provider=provider,
            model=model,
        )

        self.vector_store = (
            VectorStore()
        )

        self.similarity_engine = (
            SimilarityEngine()
        )

    def execute(
        self,
        context: dict,
    ) -> dict:

        incident = context[
            "incident"
        ]

        description = incident.get(
            "description",
            "",
        )

        query_vector, historical_vectors = (
            self.vector_store.search(
                description,
                top_k=3,
            )
        )

        matches = (
            self.similarity_engine.search(
                query_vector=query_vector,
                historical_vectors=historical_vectors,
                incidents=self.vector_store.incidents,
                top_k=3,
            )
        )

        if not matches:

            predicted_root_cause = "Unknown"
            confidence = 0.0

        else:

            root_cause_scores = {}

            for match in matches:

                root_cause = match.get(
                    "root_cause",
                    "Unknown",
                )

                score = match.get(
                    "similarity_score",
                    0.0,
                )

                root_cause_scores[
                    root_cause
                ] = (
                    root_cause_scores.get(
                        root_cause,
                        0,
                    )
                    + score
                )

            predicted_root_cause = max(
                root_cause_scores,
                key=root_cause_scores.get,
            )

            confidence = matches[0].get(
                "similarity_score",
                0.0,
            )

        # --------------------------------------------------------
        # LLM interpretation of similarity evidence
        # --------------------------------------------------------

        prompt = f"""
You are an Enterprise Historical Incident Similarity Agent.

Current incident:
{incident}

Historical similarity search results:
{matches}

Predicted root cause from deterministic similarity:
{predicted_root_cause}

Similarity confidence:
{confidence}

Interpret the historical evidence.

Return ONLY valid JSON:

{{
  "predicted_root_cause": "string",
  "confidence": 0.0,
  "historical_evidence_summary": "string",
  "similarity_assessment": "string",
  "recommended_next_investigation": "string"
}}
"""

        response = self.call_llm(
            prompt=prompt,
            context=context,
            system_prompt=(
                "You are an enterprise RCA specialist "
                "who interprets historical incident "
                "similarity results. "
                "Do not invent historical incidents. "
                "Return JSON only."
            ),
            temperature=0.0,
            max_tokens=1200,
            execution_sequence=4,
        )

        llm_result = self.parse_json_response(
            response
        )

        return {
            "similar_incidents": matches,

            "predicted_root_cause":
                llm_result.get(
                    "predicted_root_cause",
                    predicted_root_cause,
                ),

            "confidence":
                round(
                    float(
                        llm_result.get(
                            "confidence",
                            confidence,
                        )
                    ),
                    4,
                ),

            "matching_method":
                "Cosine similarity + LLM interpretation",

            "historical_incidents_searched":
                len(
                    self.vector_store.incidents
                ),

            "historical_evidence_summary":
                llm_result.get(
                    "historical_evidence_summary",
                    "",
                ),

            "similarity_assessment":
                llm_result.get(
                    "similarity_assessment",
                    "",
                ),

            "recommended_next_investigation":
                llm_result.get(
                    "recommended_next_investigation",
                    "",
                ),

            "llm_provider":
                response.provider,

            "llm_model":
                response.model,
        }