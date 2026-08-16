from app.measurement.manual_baseline import (
    ManualBaseline,
)

from app.measurement.ai_measurement import (
    AIMeasurement,
)

from app.measurement.productivity_calculator import (
    ProductivityCalculator,
)

from app.measurement.cost_calculator import (
    CostCalculator,
)

from app.human_loop.human_impact_engine import (
    HumanImpactEngine,
)


class MeasurementEngine:

    def __init__(self):

        self.ai_measurement = AIMeasurement()

        self.human_impact_engine = HumanImpactEngine()

        self.productivity_calculator = (
            ProductivityCalculator()
        )

        self.cost_calculator = CostCalculator()

    def calculate(self, execution_trace):

        # ==================================================
        # 1. MANUAL BASELINE
        # ==================================================

        manual_hours = (
            ManualBaseline.total_hours()
        )

        manual_person_hours = (
            ManualBaseline.total_person_hours()
        )

        # ==================================================
        # 2. AI MEASUREMENT
        # ==================================================

        ai_result = (
            self.ai_measurement.calculate(
                execution_trace
            )
        )

        ai_hours = (
            ai_result["execution_minutes"] / 60
        )

        # One AI orchestration workflow
        # is treated as one active AI resource.
        ai_person_hours = ai_hours

        # ==================================================
        # 3. PRODUCTIVITY CALCULATION
        # ==================================================

        productivity = (
            self.productivity_calculator.calculate(
                manual_hours=manual_hours,
                ai_hours=ai_hours,
            )
        )

        # ==================================================
        # 4. BASE COST CALCULATION
        # ==================================================

        cost = (
            self.cost_calculator.calculate(
                manual_person_hours=manual_person_hours,
                ai_person_hours=ai_person_hours,
            )
        )

        # ==================================================
        # 5. EXTRACT AI CONFIDENCE
        # ==================================================

        confidence = 0.0

        for item in execution_trace:

            if item.get("agent") == "similarity_agent":

                output = item.get("output", {})

                confidence = output.get(
                    "confidence",
                    0.0,
                )

                break

        # ==================================================
        # 6. HUMAN-IN-THE-LOOP IMPACT
        # ==================================================

        execution_seconds = (
            ai_result.get(
                "execution_seconds",
                ai_result.get(
                    "execution_minutes",
                    0,
                ) * 60,
            )
        )

        human_impact = (
            self.human_impact_engine.calculate(
                confidence=confidence,
                execution_seconds=execution_seconds,
            )
        )

        # ==================================================
        # 7. BUSINESS IMPACT
        # ==================================================

        manual_cost = cost.get(
            "manual_cost",
            0.0,
        )

        total_ai_cost = (
            human_impact
            .get("cost", {})
            .get("total_ai_cost", 0.0)
        )

        net_savings = (
            manual_cost - total_ai_cost
        )

        roi_percentage = (
            (
                net_savings
                / total_ai_cost
            ) * 100
            if total_ai_cost > 0
            else 0.0
        )

        # ==================================================
        # 8. RESOURCE EFFICIENCY
        # ==================================================

        if manual_person_hours > 0:

            resource_efficiency = (
                1
                - (
                    ai_person_hours
                    / manual_person_hours
                )
            ) * 100

        else:

            resource_efficiency = 0.0

        # ==================================================
        # 9. FINAL RESPONSE
        # ==================================================

        return {

            # ----------------------------------------------
            # MANUAL BASELINE
            # ----------------------------------------------

            "manual": {

                "process_steps":
                    ManualBaseline.get_steps(),

                "total_hours":
                    round(
                        manual_hours,
                        2,
                    ),

                "total_person_hours":
                    round(
                        manual_person_hours,
                        2,
                    ),

                "resource_count":
                    len(
                        set(
                            step["role"]
                            for step
                            in ManualBaseline.STEPS
                        )
                    ),
            },

            # ----------------------------------------------
            # AI EXECUTION
            # ----------------------------------------------

            "ai": ai_result,

            # ----------------------------------------------
            # PRODUCTIVITY
            # ----------------------------------------------

            "productivity": productivity,

            # ----------------------------------------------
            # BASE COST
            # ----------------------------------------------

            "cost": cost,

            # ----------------------------------------------
            # HUMAN-IN-THE-LOOP
            # ----------------------------------------------

            "human_impact": human_impact,

            # ----------------------------------------------
            # OVERALL IMPACT
            # ----------------------------------------------

            "impact": {

                "time_saved_hours":
                    productivity.get(
                        "hours_saved",
                        0,
                    ),

                "cost_saved":
                    cost.get(
                        "cost_saved",
                        0,
                    ),

                "productivity_gain_percentage":
                    productivity.get(
                        "productivity_gain_percentage",
                        0,
                    ),

                "speed_multiplier":
                    productivity.get(
                        "speed_multiplier",
                        0,
                    ),

                "resource_efficiency_percentage":
                    round(
                        resource_efficiency,
                        2,
                    ),

                "ai_confidence":
                    round(
                        confidence,
                        4,
                    ),
            },

            # ----------------------------------------------
            # BUSINESS IMPACT
            # ----------------------------------------------

            "business_impact": {

                "manual_cost":
                    round(
                        manual_cost,
                        2,
                    ),

                "total_ai_cost":
                    round(
                        total_ai_cost,
                        2,
                    ),

                "net_savings":
                    round(
                        net_savings,
                        2,
                    ),

                "roi_percentage":
                    round(
                        roi_percentage,
                        2,
                    ),
            },
        }