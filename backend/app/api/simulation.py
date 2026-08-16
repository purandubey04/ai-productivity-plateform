from fastapi import APIRouter

from app.services.simulation_service import (
    SimulationService,
)


router = APIRouter(
    prefix="/simulation",
    tags=["Incident Simulation"],
)


service = SimulationService()


@router.get("/incident")
def simulate_incident():

    return service.run()