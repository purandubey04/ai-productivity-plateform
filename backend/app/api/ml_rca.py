from fastapi import APIRouter

from app.services.ml_rca_service import (
    MLRCAService,
)


router = APIRouter(
    prefix="/ml-rca",
    tags=["ML RCA"],
)


service = MLRCAService()


@router.post("/analyze")
def analyze_with_ml(
    incident: dict,
):

    return service.analyze(
        incident
    )