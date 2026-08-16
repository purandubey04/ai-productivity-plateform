from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.agents.orchestrator import RCAOrchestrator
from app.measurement.measurement_engine import MeasurementEngine


router = APIRouter(
    prefix="/api/rca",
    tags=["RCA"],
)


# ============================================================
# REQUEST MODELS
# ============================================================


class IncidentRequest(BaseModel):
    incident_id: str = Field(
        ...,
        min_length=1,
    )

    title: str = Field(
        ...,
        min_length=1,
    )

    description: str = Field(
        ...,
        min_length=1,
    )

    severity: str = Field(
        default="P2",
    )

    service: str = Field(
        ...,
        min_length=1,
    )


class RCAAnalyzeRequest(BaseModel):

    incident: IncidentRequest

    provider: str | None = None

    model: str | None = None


# ============================================================
# RESPONSE HELPERS
# ============================================================


def _build_agent_timeline(
    execution_trace: list[dict[str, Any]],
) -> list[dict[str, Any]]:

    timeline = []

    for index, item in enumerate(
        execution_trace,
        start=1,
    ):

        timeline.append(
            {
                "sequence": index,

                "agent": item.get(
                    "agent",
                    "unknown_agent",
                ),

                "status": item.get(
                    "status",
                    "UNKNOWN",
                ),

                "started_at": item.get(
                    "started_at",
                ),

                "finished_at": item.get(
                    "finished_at",
                ),

                "execution_time_seconds": item.get(
                    "execution_time_seconds",
                    0,
                ),

                "output": item.get(
                    "output",
                    {},
                ),
            }
        )

    return timeline


def _build_enterprise_summary(
    result: dict[str, Any],
) -> dict[str, Any]:

    productivity = result.get(
        "productivity",
        {},
    )

    cost = result.get(
        "cost",
        {},
    )

    impact = result.get(
        "impact",
        {},
    )

    business_impact = result.get(
        "business_impact",
        {},
    )

    return {
        "time_saved_hours": impact.get(
            "time_saved_hours",
            productivity.get(
                "hours_saved",
                0,
            ),
        ),

        "productivity_gain_percentage": impact.get(
            "productivity_gain_percentage",
            productivity.get(
                "productivity_gain_percentage",
                0,
            ),
        ),

        "speed_multiplier": impact.get(
            "speed_multiplier",
            productivity.get(
                "speed_multiplier",
                0,
            ),
        ),

        "manual_cost": business_impact.get(
            "manual_cost",
            cost.get(
                "manual_cost",
                0,
            ),
        ),

        "ai_cost": business_impact.get(
            "total_ai_cost",
            cost.get(
                "ai_cost",
                0,
            ),
        ),

        "net_savings": business_impact.get(
            "net_savings",
            cost.get(
                "cost_saved",
                0,
            ),
        ),

        "roi_percentage": business_impact.get(
            "roi_percentage",
            0,
        ),

        "resource_efficiency_percentage": impact.get(
            "resource_efficiency_percentage",
            0,
        ),
    }


# ============================================================
# RCA ANALYSIS ENDPOINT
# ============================================================


@router.post("/analyze")
def analyze_rca(
    request: RCAAnalyzeRequest,
):

    incident = request.incident.model_dump()

    # --------------------------------------------------------
    # Normalize provider
    # --------------------------------------------------------

    provider = (
        request.provider.lower().strip()
        if request.provider
        else None
    )

    # --------------------------------------------------------
    # Validate provider
    # --------------------------------------------------------

    allowed_providers = {
        "anthropic",
        "openai",
        "vertex",
        "vertex_ai",
        "google",
        "gemini",
    }

    if provider and provider not in allowed_providers:

        raise HTTPException(
            status_code=400,
            detail={
                "message": "Unsupported LLM provider.",
                "provider": provider,
                "supported_providers": [
                    "anthropic",
                    "openai",
                    "vertex",
                ],
            },
        )

    try:

        # ====================================================
        # STEP 1
        # RCA ORCHESTRATION
        # ====================================================

        orchestrator = RCAOrchestrator()

        rca_result = orchestrator.run(
            incident
        )

        execution_trace = rca_result.get(
            "execution_trace",
            [],
        )

        # ====================================================
        # STEP 2
        # CHECK EXECUTION
        # ====================================================

        if not execution_trace:

            raise HTTPException(
                status_code=500,
                detail=(
                    "RCA orchestration returned "
                    "an empty execution trace."
                ),
            )

        failed_agents = [
            item
            for item in execution_trace
            if item.get("status") == "FAILED"
        ]

        if failed_agents:

            return {
                "incident": incident,

                "status": "FAILED",

                "provider": provider,

                "model": request.model,

                "agent_count": len(
                    execution_trace
                ),

                "execution_trace": (
                    _build_agent_timeline(
                        execution_trace
                    )
                ),

                "final_result": rca_result.get(
                    "final_result",
                    {},
                ),

                "measurement": None,

                "enterprise_summary": None,

                "error": {
                    "type": "RCA_AGENT_FAILURE",

                    "failed_agent": failed_agents[
                        0
                    ].get(
                        "agent"
                    ),

                    "message": failed_agents[
                        0
                    ].get(
                        "output",
                        {},
                    ).get(
                        "error",
                        "RCA agent execution failed.",
                    ),
                },
            }

        # ====================================================
        # STEP 3
        # MEASUREMENT ENGINE
        # ====================================================

        measurement_engine = (
            MeasurementEngine()
        )

        measurement_result = (
            measurement_engine.calculate(
                execution_trace
            )
        )

        # ====================================================
        # STEP 4
        # MERGE RCA + MEASUREMENT
        # ====================================================

        final_result = {
            **rca_result,

            "provider": provider,

            "model": request.model,

            "execution_trace": (
                _build_agent_timeline(
                    execution_trace
                )
            ),

            "measurement": (
                measurement_result
            ),

            "enterprise_summary": (
                _build_enterprise_summary(
                    measurement_result
                )
            ),
        }

        # ====================================================
        # STEP 5
        # ENTERPRISE RESPONSE
        # ====================================================

        return final_result

    except HTTPException:
        raise

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail={
                "message": (
                    "End-to-end RCA execution failed."
                ),

                "error": str(exc),

                "incident_id": incident.get(
                    "incident_id"
                ),
            },
        )