import time
from typing import Any

from sqlalchemy.orm import Session

from app.llm.factory import LLMProviderFactory
from app.llm.models import LLMResponse
from app.models.llm_execution import LLMExecution


class LLMExecutionService:
    """
    Centralized LLM execution service.

    Responsibilities:

    1. Select LLM provider.
    2. Execute LLM request.
    3. Capture provider/model information.
    4. Capture token usage.
    5. Capture latency.
    6. Capture estimated cost.
    7. Persist execution in PostgreSQL.
    8. Return normalized LLMResponse.
    """

    def __init__(
        self,
        db: Session,
    ):

        self.db = db

    def execute(
        self,
        prompt: str,
        provider: str | None = None,
        model: str | None = None,
        system_prompt: str | None = None,
        temperature: float = 0.0,
        max_tokens: int = 2000,
        incident_id: str | None = None,
        agent_id: str | None = None,
        agent_name: str | None = None,
        execution_sequence: int | None = None,
    ) -> LLMResponse:

        started = time.perf_counter()

        execution = LLMExecution(
            incident_id=incident_id,
            agent_id=agent_id,
            agent_name=agent_name,
            execution_sequence=execution_sequence,
            provider=provider or "default",
            model=model or "default",
            prompt=prompt,
            status="RUNNING",
        )

        self.db.add(execution)
        self.db.commit()
        self.db.refresh(execution)

        try:

            llm_provider = (
                LLMProviderFactory.create(
                    provider=provider,
                    model=model,
                )
            )

            response = llm_provider.generate(
                prompt=prompt,
                system_prompt=system_prompt,
                temperature=temperature,
                max_tokens=max_tokens,
            )

            elapsed = (
                time.perf_counter()
                - started
            )

            execution.provider = (
                response.provider
            )

            execution.model = (
                response.model
            )

            execution.response = (
                response.content
            )

            execution.input_tokens = (
                response.input_tokens
            )

            execution.output_tokens = (
                response.output_tokens
            )

            execution.total_tokens = (
                response.total_tokens
            )

            execution.latency_seconds = (
                response.latency_seconds
                or round(elapsed, 4)
            )

            execution.estimated_cost = (
                response.estimated_cost
            )

            execution.status = "SUCCESS"

            execution.error_message = None

            self.db.commit()
            self.db.refresh(execution)

            return response

        except Exception as exc:

            elapsed = (
                time.perf_counter()
                - started
            )

            execution.latency_seconds = round(
                elapsed,
                4,
            )

            execution.status = "FAILED"

            execution.error_message = str(
                exc
            )

            self.db.commit()

            raise

    def get_execution(
        self,
        execution_id: int,
    ) -> LLMExecution | None:

        return (
            self.db.query(LLMExecution)
            .filter(
                LLMExecution.id
                == execution_id
            )
            .first()
        )

    def get_incident_executions(
        self,
        incident_id: str,
    ) -> list[LLMExecution]:

        return (
            self.db.query(LLMExecution)
            .filter(
                LLMExecution.incident_id
                == incident_id
            )
            .order_by(
                LLMExecution.execution_sequence.asc()
            )
            .all()
        )

    def get_agent_executions(
        self,
        agent_id: str,
    ) -> list[LLMExecution]:

        return (
            self.db.query(LLMExecution)
            .filter(
                LLMExecution.agent_id
                == agent_id
            )
            .order_by(
                LLMExecution.created_at.asc()
            )
            .all()
        )

    def get_execution_summary(
        self,
        incident_id: str,
    ) -> dict[str, Any]:

        executions = (
            self.get_incident_executions(
                incident_id
            )
        )

        total_tokens = sum(
            execution.total_tokens
            for execution in executions
        )

        total_latency = sum(
            execution.latency_seconds
            for execution in executions
        )

        total_cost = sum(
            execution.estimated_cost
            for execution in executions
        )

        successful = sum(
            1
            for execution in executions
            if execution.status == "SUCCESS"
        )

        failed = sum(
            1
            for execution in executions
            if execution.status == "FAILED"
        )

        providers = sorted(
            {
                execution.provider
                for execution in executions
            }
        )

        models = sorted(
            {
                execution.model
                for execution in executions
            }
        )

        return {
            "incident_id": incident_id,

            "total_agent_executions":
                len(executions),

            "successful_executions":
                successful,

            "failed_executions":
                failed,

            "total_tokens":
                total_tokens,

            "total_latency_seconds":
                round(
                    total_latency,
                    4,
                ),

            "total_llm_cost":
                round(
                    total_cost,
                    6,
                ),

            "providers":
                providers,

            "models":
                models,
        }