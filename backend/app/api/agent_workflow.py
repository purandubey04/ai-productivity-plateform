from fastapi import APIRouter

from app.orchestration.rca_orchestrator import (
    RCAOrchestrator,
)

from app.measurement.measurement_engine import (
    MeasurementEngine,
)


router = APIRouter(
    prefix="/agent-workflow",
    tags=["Agent Workflow"],
)


orchestrator = RCAOrchestrator()

measurement_engine = (
    MeasurementEngine()
)


@router.post("/run")
def run_agent_workflow(
    incident: dict,
):

    workflow = orchestrator.run(
        incident
    )

    measurement = (
        measurement_engine.calculate(
            workflow[
                "execution_trace"
            ]
        )
    )

    workflow["measurement"] = measurement

    return workflow