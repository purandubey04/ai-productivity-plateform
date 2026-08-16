from app.human_loop.approval_engine import (
    ApprovalEngine,
)

from app.human_loop.review_simulator import (
    HumanReviewSimulator,
)

from app.human_loop.rework_calculator import (
    ReworkCalculator,
)

from app.measurement.ai_cost_model import (
    AICostModel,
)


class HumanImpactEngine:

    def __init__(self):

        self.approval_engine = (
            ApprovalEngine()
        )

        self.review_simulator = (
            HumanReviewSimulator()
        )

        self.rework_calculator = (
            ReworkCalculator()
        )

        self.cost_model = (
            AICostModel()
        )

    def calculate(
        self,
        confidence,
        execution_seconds,
    ):

        approval = (
            self.approval_engine.decide(
                confidence
            )
        )

        review = (
            self.review_simulator.simulate(
                approval["decision"]
            )
        )

        rework = (
            self.rework_calculator.calculate(
                confidence=confidence,
                decision=approval["decision"],
            )
        )

        total_human_minutes = (
            review["total_human_minutes"]
        )

        total_rework_minutes = (
            rework["rework_minutes"]
        )

        total_human_minutes += (
            total_rework_minutes
        )

        costs = (
            self.cost_model.calculate(
                execution_seconds=
                    execution_seconds,

                human_minutes=
                    total_human_minutes,

                rework_minutes=
                    total_rework_minutes,
            )
        )

        return {
            "approval": approval,

            "human_review": review,

            "rework": rework,

            "cost": costs,

            "total_human_minutes":
                total_human_minutes,
        }