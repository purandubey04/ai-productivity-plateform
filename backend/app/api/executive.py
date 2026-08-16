from fastapi import APIRouter, Query

from app.services.executive_service import (
    ExecutiveService,
)


router = APIRouter(
    prefix="/executive",
    tags=["Executive Dashboard"],
)


service = ExecutiveService()


@router.get("/summary")
def get_executive_summary(
    monthly_incidents: int = Query(
        default=100,
        ge=1,
        le=100000,
    )
):

    return service.calculate(
        monthly_incidents=monthly_incidents
    )