from typing import Dict, Any

from app.data.historical_incidents import (
    HISTORICAL_INCIDENTS,
)

from app.ml.feature_engineering import (
    incident_to_text,
)

from app.ml.similarity_engine import (
    SimilarityEngine,
)

from app.ml.scoring_engine import (
    MLScoringEngine,
)


class MLRCAAgent:

    def __init__(self):

        self.similarity_engine = (
            SimilarityEngine()
        )

        self.scoring_engine = (
            MLScoringEngine()
        )

    def analyze(
        self,
        incident: Dict[str, Any],
    ) -> Dict[str, Any]:

        current_text = incident_to_text(
            incident
        )

        historical = [
            {
                **item,
                "text": incident_to_text(item),
            }
            for item in HISTORICAL_INCIDENTS
        ]

        similar_incidents = (
            self.similarity_engine.find_similar_incidents(
                current_text=current_text,
                historical_incidents=historical,
                top_k=5,
            )
        )

        root_cause_scores = (
            self.scoring_engine.score_root_causes(
                similar_incidents
            )
        )

        best_prediction = (
            root_cause_scores[0]
            if root_cause_scores
            else None
        )

        return {
            "model": "TF-IDF + Cosine Similarity",
            "historical_incidents_analyzed": len(
                HISTORICAL_INCIDENTS
            ),
            "similar_incidents": similar_incidents,
            "root_cause_predictions": root_cause_scores,
            "best_prediction": best_prediction,
        }