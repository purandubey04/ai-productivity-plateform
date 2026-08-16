from fastapi import APIRouter

from app.services.productivity_impact_service import (
    ProductivityImpactService,
)


router = APIRouter(
    prefix="/productivity-impact",
    tags=["Productivity Impact"],
)


service = ProductivityImpactService()


@router.get("")
def get_productivity_impact():

    return service.calculate()