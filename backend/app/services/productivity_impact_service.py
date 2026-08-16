from app.data.productivity_config import (
    PRODUCTIVITY_CONFIG,
)

from app.productivity.manual_model import (
    ManualProcessModel,
)

from app.productivity.ai_model import (
    AIProcessModel,
)

from app.productivity.impact_engine import (
    ProductivityImpactEngine,
)


class ProductivityImpactService:

    def __init__(self):

        self.manual_model = (
            ManualProcessModel()
        )

        self.ai_model = (
            AIProcessModel()
        )

        self.impact_engine = (
            ProductivityImpactEngine()
        )

    def calculate(self):

        manual = self.manual_model.calculate(
            PRODUCTIVITY_CONFIG["manual"]
        )

        ai = self.ai_model.calculate(
            PRODUCTIVITY_CONFIG["ai"]
        )

        impact = self.impact_engine.calculate(
            manual,
            ai,
        )

        return {
            "manual": manual,
            "ai": ai,
            "impact": impact,
        }