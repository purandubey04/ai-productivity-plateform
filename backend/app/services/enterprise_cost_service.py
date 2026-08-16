from app.enterprise.resource_model import (
    ResourceModel,
)

from app.enterprise.labor_cost_model import (
    LaborCostModel,
)

from app.enterprise.technology_model import (
    TechnologyModel,
)

from app.enterprise.ai_cost_model import (
    AICostModel,
)

from app.enterprise.enterprise_cost_engine import (
    EnterpriseCostEngine,
)


class EnterpriseCostService:

    def __init__(self):

        self.resource_model = ResourceModel()

        self.labor_model = LaborCostModel()

        self.technology_model = (
            TechnologyModel()
        )

        self.ai_cost_model = AICostModel()

        self.engine = (
            EnterpriseCostEngine()
        )

    def calculate(self):

        # -----------------------------
        # MANUAL LABOR
        # -----------------------------

        manual_activities = [

            {
                "activity": "Incident triage",
                "role": "L1 Support Engineer",
                "people": 1,
                "hours": 1.0,
                "hourly_rate": 1000,
            },

            {
                "activity": "Application investigation",
                "role": "Application Engineer",
                "people": 1,
                "hours": 3.0,
                "hourly_rate": 1800,
            },

            {
                "activity": "Database investigation",
                "role": "Database Engineer",
                "people": 1,
                "hours": 2.0,
                "hourly_rate": 2200,
            },

            {
                "activity": "RCA validation",
                "role": "L2 Support Engineer",
                "people": 1,
                "hours": 1.0,
                "hourly_rate": 2000,
            },

            {
                "activity": "Incident coordination",
                "role": "Incident Manager",
                "people": 1,
                "hours": 0.5,
                "hourly_rate": 2500,
            },
        ]

        manual_labor = (
            self.labor_model.calculate(
                manual_activities
            )
        )

        # -----------------------------
        # MANUAL TECHNOLOGY
        # -----------------------------

        manual_technologies = [

            {
                "technology": "Log Management",
                "usage_hours": 3,
                "hourly_cost": 120,
            },

            {
                "technology": "Monitoring Platform",
                "usage_hours": 2,
                "hourly_cost": 100,
            },

            {
                "technology": "Ticketing Platform",
                "usage_hours": 1,
                "hourly_cost": 50,
            },

            {
                "technology": "Database Monitoring",
                "usage_hours": 2,
                "hourly_cost": 150,
            },
        ]

        manual_technology = (
            self.technology_model.calculate(
                manual_technologies
            )
        )

        # -----------------------------
        # AI LABOR
        # -----------------------------

        ai_activities = [

            {
                "activity": "AI-assisted investigation",
                "role": "Application Engineer",
                "people": 1,
                "hours": 0.25,
                "hourly_rate": 1800,
            },

            {
                "activity": "RCA validation",
                "role": "L2 Support Engineer",
                "people": 1,
                "hours": 0.20,
                "hourly_rate": 2000,
            },

            {
                "activity": "Incident coordination",
                "role": "Incident Manager",
                "people": 1,
                "hours": 0.10,
                "hourly_rate": 2500,
            },
        ]

        ai_labor = (
            self.labor_model.calculate(
                ai_activities
            )
        )

        # -----------------------------
        # AI TECHNOLOGY
        # -----------------------------

        ai_technologies = [

            {
                "technology": "Log Management",
                "usage_hours": 0.3,
                "hourly_cost": 120,
            },

            {
                "technology": "Monitoring Platform",
                "usage_hours": 0.2,
                "hourly_cost": 100,
            },

            {
                "technology": "Vector Database",
                "usage_hours": 0.1,
                "hourly_cost": 80,
            },

            {
                "technology": "AI Platform",
                "usage_hours": 0.2,
                "hourly_cost": 150,
            },
        ]

        ai_technology = (
            self.technology_model.calculate(
                ai_technologies
            )
        )

        # -----------------------------
        # MOCK AI USAGE
        # -----------------------------

        ai_usage = {
            "input_tokens": 18000,
            "output_tokens": 6000,
            "input_cost_per_1k": 0.20,
            "output_cost_per_1k": 0.80,
        }

        ai_cost = (
            self.ai_cost_model.calculate(
                ai_usage
            )
        )

        # -----------------------------
        # FINAL CALCULATION
        # -----------------------------

        result = self.engine.calculate(
            manual_labor=manual_labor,
            manual_technology=manual_technology,
            ai_labor=ai_labor,
            ai_technology=ai_technology,
            ai_cost=ai_cost,
        )

        return {
            "manual_labor": manual_labor,
            "manual_technology": manual_technology,
            "ai_labor": ai_labor,
            "ai_technology": ai_technology,
            "ai_usage": ai_cost,
            "comparison": result,
        }