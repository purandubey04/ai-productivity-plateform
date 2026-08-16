from collections import defaultdict
from typing import List, Dict, Any


class MLScoringEngine:

    def score_root_causes(
        self,
        similar_incidents: List[Dict[str, Any]],
    ) -> List[Dict[str, Any]]:

        scores = defaultdict(float)

        for incident in similar_incidents:

            root_cause = incident["root_cause"]
            similarity = incident["similarity"]

            scores[root_cause] += similarity

        total = sum(scores.values())

        if total == 0:
            return []

        results = []

        for root_cause, score in scores.items():

            confidence = score / total

            results.append(
                {
                    "root_cause": root_cause,
                    "ml_score": round(
                        score,
                        4,
                    ),
                    "confidence": round(
                        confidence,
                        4,
                    ),
                }
            )

        results.sort(
            key=lambda item: item["confidence"],
            reverse=True,
        )

        return results