import json

from pathlib import Path

from fastapi import APIRouter, HTTPException


router = APIRouter(
    prefix="/productivity",
    tags=["Productivity"],
)


PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "generated"
    / "productivity_results.json"
)


@router.get("")
def get_productivity():

    if not DATA_FILE.exists():

        raise HTTPException(
            status_code=404,
            detail=(
                "Productivity result file "
                "not found"
            ),
        )

    with open(
        DATA_FILE,
        "r",
        encoding="utf-8",
    ) as file:

        return json.load(file)