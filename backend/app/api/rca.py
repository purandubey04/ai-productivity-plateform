from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException

from app.services.rca_graph_service import (
    RCAGraphService,
)


router = APIRouter(
    prefix="/rca",
    tags=["RCA"],
)


service = RCAGraphService()


@router.post("/analyze")
def analyze_rca(
    incident: dict[str, Any],
):

    try:

        return service.analyze(
            incident
        )

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail=str(exc),
        ) from exc