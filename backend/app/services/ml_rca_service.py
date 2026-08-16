from typing import Dict, Any

from app.agents.ml_rca_agent import (
    MLRCAAgent,
)


class MLRCAService:

    def __init__(self):

        self.agent = MLRCAAgent()

    def analyze(
        self,
        incident: Dict[str, Any],
    ) -> Dict[str, Any]:

        return self.agent.analyze(
            incident
        )