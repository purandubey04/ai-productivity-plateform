from app.services.simulation_service import (
    SimulationService,
)

from app.services.enterprise_cost_service import (
    EnterpriseCostService,
)

from app.executive.capacity_engine import (
    CapacityEngine,
)

from app.executive.roi_engine import (
    ROIEngine,
)

from app.executive.executive_engine import (
    ExecutiveEngine,
)


class ExecutiveService:

    def __init__(self):

        self.simulation_service = (
            SimulationService()
        )

        self.cost_service = (
            EnterpriseCostService()
        )

        self.capacity_engine = (
            CapacityEngine()
        )

        self.roi_engine = (
            ROIEngine()
        )

        self.executive_engine = (
            ExecutiveEngine()
        )

    def calculate(
        self,
        monthly_incidents: int = 100,
    ):

        simulation = (
            self.simulation_service.run()
        )

        enterprise_cost = (
            self.cost_service.calculate()
        )

        summary = (
            self.executive_engine.calculate(
                simulation=simulation,
                enterprise_cost=enterprise_cost,
                monthly_incidents=monthly_incidents,
            )
        )

        manual_person_hours = (
            enterprise_cost[
                "manual_labor"
            ]["total_person_hours"]
        )

        ai_person_hours = (
            enterprise_cost[
                "ai_labor"
            ]["total_person_hours"]
        )

        capacity = (
            self.capacity_engine.calculate(
                manual_person_hours,
                ai_person_hours,
            )
        )

        roi = (
            self.roi_engine.calculate(
                manual_cost=enterprise_cost[
                    "comparison"
                ]["manual"]["total_cost"],

                ai_cost=enterprise_cost[
                    "comparison"
                ]["ai"]["total_cost"],

                monthly_incidents=monthly_incidents,
            )
        )

        return {
            "executive_summary": summary,

            "capacity": capacity,

            "roi": roi,

            "simulation": simulation,

            "enterprise_cost": enterprise_cost,
        }