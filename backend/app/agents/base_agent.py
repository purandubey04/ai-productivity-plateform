from abc import ABC, abstractmethod
from datetime import datetime, timezone
import json
import time
from typing import Any

from sqlalchemy.orm import Session

from app.llm.models import LLMResponse
from app.services.llm_execution_service import (
    LLMExecutionService,
)


class BaseAgent(ABC):

    name = "base_agent"

    def __init__(
        self,
        db: Session | None = None,
        provider: str | None = None,
        model: str | None = None,
    ):

        self.db = db
        self.provider = provider
        self.model = model

    @abstractmethod
    def execute(
        self,
        context: dict,
    ) -> dict:
        raise NotImplementedError

    # ============================================================
    # LLM EXECUTION
    # ============================================================

    def call_llm(
        self,
        prompt: str,
        context: dict,
        system_prompt: str | None = None,
        temperature: float = 0.0,
        max_tokens: int = 2000,
        execution_sequence: int | None = None,
    ) -> LLMResponse:

        if self.db is None:
            raise RuntimeError(
                "Database session is required for LLM execution."
            )

        incident = context.get(
            "incident",
            {},
        )

        incident_id = incident.get(
            "incident_id"
        )

        service = LLMExecutionService(
            self.db
        )

        return service.execute(
            prompt=prompt,
            provider=self.provider,
            model=self.model,
            system_prompt=system_prompt,
            temperature=temperature,
            max_tokens=max_tokens,
            incident_id=incident_id,
            agent_id=self.name,
            agent_name=self.display_name(),
            execution_sequence=execution_sequence,
        )

    # ============================================================
    # JSON RESPONSE PARSER
    # ============================================================

    @staticmethod
    def parse_json_response(
        response: LLMResponse,
    ) -> dict[str, Any]:

        content = (
            response.content
            or ""
        ).strip()

        if not content:
            return {}

        try:

            parsed = json.loads(
                content
            )

            if isinstance(
                parsed,
                dict,
            ):
                return parsed

        except json.JSONDecodeError:
            pass

        # --------------------------------------------------------
        # Handle markdown JSON blocks
        # --------------------------------------------------------

        if "```" in content:

            cleaned = (
                content
                .replace(
                    "```json",
                    "",
                )
                .replace(
                    "```",
                    "",
                )
                .strip()
            )

            try:

                parsed = json.loads(
                    cleaned
                )

                if isinstance(
                    parsed,
                    dict,
                ):
                    return parsed

            except json.JSONDecodeError:
                pass

        return {
            "llm_output": content
        }

    # ============================================================
    # DISPLAY NAME
    # ============================================================

    def display_name(self) -> str:

        return (
            self.name
            .replace(
                "_",
                " ",
            )
            .title()
        )

    # ============================================================
    # AGENT EXECUTION WRAPPER
    # ============================================================

    def run(
        self,
        context: dict,
        execution_sequence: int | None = None,
    ) -> dict:

        started_at = datetime.now(
            timezone.utc
        )

        start = time.perf_counter()

        try:

            output = self.execute(
                context
            )

            status = "SUCCESS"

        except Exception as exc:

            output = {
                "error": str(exc)
            }

            status = "FAILED"

        elapsed = (
            time.perf_counter()
            - start
        )

        finished_at = datetime.now(
            timezone.utc
        )

        return {
            "agent": self.name,
            "agent_name": self.display_name(),

            "status": status,

            "sequence":
                execution_sequence,

            "started_at":
                started_at.isoformat(),

            "finished_at":
                finished_at.isoformat(),

            "execution_time_seconds":
                round(
                    elapsed,
                    4,
                ),

            "output":
                output,
        }