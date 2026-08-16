from app.simulation.incident_scenario import (
    INCIDENT_SCENARIO,
)

from app.simulation.timeline_engine import (
    TimelineEngine,
)

from app.simulation.simulation_engine import (
    SimulationEngine,
)


class SimulationService:

    def __init__(self):

        self.timeline_engine = (
            TimelineEngine()
        )

        self.simulation_engine = (
            SimulationEngine()
        )

    def run(self):

        timeline = (
            self.timeline_engine.build_timeline(
                INCIDENT_SCENARIO
            )
        )

        summary = (
            self.simulation_engine.calculate(
                timeline
            )
        )

        return {
            "incident": {
                "incident_id": INCIDENT_SCENARIO[
                    "incident_id"
                ],
                "title": INCIDENT_SCENARIO[
                    "title"
                ],
                "severity": INCIDENT_SCENARIO[
                    "severity"
                ],
                "service": INCIDENT_SCENARIO[
                    "service"
                ],
                "description": INCIDENT_SCENARIO[
                    "description"
                ],
            },

            "timeline": timeline,

            "summary": summary,
        }