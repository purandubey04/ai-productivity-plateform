from typing import List, Dict, Any
import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class SimilarityEngine:
    

    def cosine_similarity(
        self,
        vector_a,
        vector_b,
    ):

        denominator = (
            np.linalg.norm(vector_a)
            * np.linalg.norm(vector_b)
        )

        if denominator == 0:

            return 0.0

        return float(
            np.dot(
                vector_a,
                vector_b,
            )
            / denominator
        )

    def search(
        self,
        query_vector,
        historical_vectors,
        incidents,
        top_k=3,
    ):

        results = []

        for incident, vector in zip(
            incidents,
            historical_vectors,
        ):

            score = self.cosine_similarity(
                query_vector,
                vector,
            )

            results.append(
                {
                    "incident_id":
                        incident[
                            "incident_id"
                        ],

                    "similarity_score":
                        round(
                            score,
                            4,
                        ),

                    "root_cause":
                        incident[
                            "root_cause"
                        ],

                    "description":
                        incident[
                            "description"
                        ],
                }
            )

        results.sort(
            key=lambda x:
                x["similarity_score"],
            reverse=True,
        )

        return results[:top_k]

    def find_similar_incidents(
        self,
        current_text: str,
        historical_incidents: List[Dict[str, Any]],
        top_k: int = 5,
    ) -> List[Dict[str, Any]]:

        if not historical_incidents:
            return []

        historical_texts = [
            item["text"]
            for item in historical_incidents
        ]

        documents = [
            current_text,
            *historical_texts,
        ]

        vectorizer = TfidfVectorizer(
            stop_words="english"
        )

        matrix = vectorizer.fit_transform(
            documents
        )

        current_vector = matrix[0]
        historical_vectors = matrix[1:]

        similarities = cosine_similarity(
            current_vector,
            historical_vectors,
        )[0]

        results = []

        for index, score in enumerate(similarities):

            incident = historical_incidents[index]

            results.append(
                {
                    "incident_id": incident["incident_id"],
                    "title": incident["title"],
                    "root_cause": incident["root_cause"],
                    "similarity": round(
                        float(score),
                        4,
                    ),
                }
            )

        results.sort(
            key=lambda item: item["similarity"],
            reverse=True,
        )

        return results[:top_k]