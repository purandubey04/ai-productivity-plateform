import numpy as np

from app.ml.incident_repository import (
    IncidentRepository,
)

from app.ml.feature_extractor import (
    FeatureExtractor,
)


class VectorStore:

    def __init__(self):

        self.repository = (
            IncidentRepository()
        )

        self.extractor = (
            FeatureExtractor()
        )

        self.incidents = (
            self.repository.load()
        )

        self.vocabulary = (
            self.extractor.build_vocabulary(
                self.incidents
            )
        )

        self.vectors = np.array(
            [
                self.extractor.vectorize(
                    incident["description"],
                    self.vocabulary,
                )
                for incident
                in self.incidents
            ]
        )

    def search(
        self,
        description,
        top_k=3,
    ):

        query_vector = (
            self.extractor.vectorize(
                description,
                self.vocabulary,
            )
        )

        return (
            query_vector,
            self.vectors,
        )