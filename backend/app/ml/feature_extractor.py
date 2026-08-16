import re
import numpy as np


class FeatureExtractor:

    def tokenize(self, text: str):

        text = text.lower()

        return set(
            re.findall(
                r"[a-zA-Z0-9]+",
                text,
            )
        )

    def build_vocabulary(
        self,
        incidents,
    ):

        vocabulary = set()

        for incident in incidents:

            text = (
                incident.get(
                    "description",
                    "",
                )
            )

            vocabulary.update(
                self.tokenize(text)
            )

        return sorted(vocabulary)

    def vectorize(
        self,
        text,
        vocabulary,
    ):

        tokens = self.tokenize(text)

        vector = np.array(
            [
                1.0 if word in tokens else 0.0
                for word in vocabulary
            ],
            dtype=float,
        )

        return vector