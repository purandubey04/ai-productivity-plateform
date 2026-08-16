import json
from pathlib import Path


class IncidentRepository:

    def __init__(self):

        self.file_path = (
            Path(__file__)
            .resolve()
            .parents[3]
            / "ml"
            / "historical_incidents"
            / "incidents.json"
        )

    def load(self):

        with open(
            self.file_path,
            "r",
            encoding="utf-8",
        ) as file:

            return json.load(file)