from sqlalchemy.orm import Session

from app.agents.triage_agent import (
    TriageAgent,
)

from app.agents.evidence_agent import (
    EvidenceAgent,
)

from app.agents.log_analysis_agent import (
    LogAnalysisAgent,
)

from app.agents.similarity_agent import (
    SimilarityAgent,
)

from app.agents.rca_agent import (
    RCAAgent,
)

from app.agents.validation_agent import (
    ValidationAgent,
)

from app.agents.report_agent import (
    ReportAgent,
)


class RCAOrchestrator:

    def __init__(
        self,
        db: Session,
        provider: str | None = None,
        model: str | None = None,
    ):

        self.db = db

        self.provider = provider
        self.model = model

        self.agents = [
            TriageAgent(
                db=db,
                provider=provider,
                model=model,
            ),

            EvidenceAgent(
                db=db,
                provider=provider,
                model=model,
            ),

            LogAnalysisAgent(
                db=db,
                provider=provider,
                model=model,
            ),

            SimilarityAgent(
                db=db,
                provider=provider,
                model=model,
            ),

            RCAAgent(
                db=db,
                provider=provider,
                model=model,
            ),

            ValidationAgent(
                db=db,
                provider=provider,
                model=model,
            ),

            ReportAgent(
                db=db,
                provider=provider,
                model=model,
            ),
        ]

    def run(
        self,
        incident: dict,
    ) -> dict:

        context = {
            "incident": incident
        }

        execution_trace = []

        for sequence, agent in enumerate(
            self.agents,
            start=1,
        ):

            result = agent.run(
                context=context,
                execution_sequence=sequence,
            )

            execution_trace.append(
                result
            )

            if (
                result["status"]
                == "FAILED"
            ):
                break

            context[
                agent.name
            ] = result[
                "output"
            ]

        completed = (
            len(execution_trace)
            == len(self.agents)
            and execution_trace[-1][
                "status"
            ]
            == "SUCCESS"
        )

        return {
            "incident":
                incident,

            "status":
                (
                    "COMPLETED"
                    if completed
                    else "FAILED"
                ),

            "agent_count":
                len(
                    execution_trace
                ),

            "execution_trace":
                execution_trace,

            "provider":
                self.provider,

            "model":
                self.model,

            "final_result":
                context.get(
                    "report_agent",
                    {},
                ),
        }