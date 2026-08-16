from fastapi import (
    APIRouter,
    HTTPException,
)

from pydantic import BaseModel

from app.llm.provider import (
    get_llm,
    get_llm_model_name,
    get_llm_provider_name,
    LLMConfigurationError,
)

from app.llm.prompts import (
    RCA_SYSTEM_PROMPT,
)

from app.llm.schemas import (
    RCAAnalysisOutput,
)


router = APIRouter(
    prefix="/llm",
    tags=["LLM"],
)


class LLMTestRequest(BaseModel):

    message: str


@router.get("/config")
def get_llm_config():

    try:

        return {
            "provider": get_llm_provider_name(),
            "model": get_llm_model_name(),
        }

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail=str(exc),
        ) from exc


@router.post("/test")
def test_llm(
    request: LLMTestRequest,
):

    try:

        llm = get_llm()

        response = llm.invoke(
            request.message
        )

        return {
            "status": "success",
            "provider": (
                get_llm_provider_name()
            ),
            "model": (
                get_llm_model_name()
            ),
            "response": response.content,
        }

    except LLMConfigurationError as exc:

        raise HTTPException(
            status_code=500,
            detail=str(exc),
        ) from exc

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail=(
                "LLM invocation failed: "
                f"{exc}"
            ),
        ) from exc


@router.post("/test-structured")
def test_structured_llm(
    request: LLMTestRequest,
):

    try:

        llm = get_llm()

        structured_llm = (
            llm.with_structured_output(
                RCAAnalysisOutput
            )
        )

        result = structured_llm.invoke(
            [
                (
                    "system",
                    RCA_SYSTEM_PROMPT,
                ),
                (
                    "human",
                    request.message,
                ),
            ]
        )

        return {
            "status": "success",
            "provider": (
                get_llm_provider_name()
            ),
            "model": (
                get_llm_model_name()
            ),
            "result": result.model_dump(),
        }

    except LLMConfigurationError as exc:

        raise HTTPException(
            status_code=500,
            detail=str(exc),
        ) from exc

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail=(
                "Structured LLM invocation "
                f"failed: {exc}"
            ),
        ) from exc