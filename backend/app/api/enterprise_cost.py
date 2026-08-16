from fastapi import APIRouter

from app.services.enterprise_cost_service import (
    EnterpriseCostService,
)


router = APIRouter(
    prefix="/enterprise-cost",
    tags=["Enterprise Cost"],
)


service = EnterpriseCostService()


@router.get("")
def get_enterprise_cost():

    return service.calculate()