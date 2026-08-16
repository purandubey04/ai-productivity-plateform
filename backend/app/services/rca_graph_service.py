from __future__ import annotations

from typing import Any

from app.agents.rca_graph import rca_graph
from app.config.settings import get_settings


class RCAGraphService:

    def __init__(self) -> None:

        self.settings = get_settings()

    def analyze(
        self,
        incident: dict[str, Any],
    ) -> dict[str, Any]:

        provider = (
            self.settings.default_llm_provider
        )

        initial_state = {
            "incident": incident,
            "provider": provider,
            "status": "RUNNING",
            "current_agent": "triage_agent",
            "execution_trace": [],
            "final_result": {},
        }

        result = rca_graph.invoke(
            initial_state
        )

        return {
            "incident": result.get(
                "incident",
                incident,
            ),
            "status": result.get(
                "status",
                "COMPLETED",
            ),
            "provider": result.get(
                "provider",
                provider,
            ),
            "agent_count": len(
                result.get(
                    "execution_trace",
                    [],
                )
            ),
            "execution_trace": result.get(
                "execution_trace",
                [],
            ),
            "final_result": result.get(
                "final_result",
                {},
            ),
        }