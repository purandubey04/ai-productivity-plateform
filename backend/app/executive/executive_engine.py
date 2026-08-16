class ExecutiveEngine:

    def calculate(
        self,
        simulation: dict,
        enterprise_cost: dict,
        monthly_incidents: int,
    ) -> dict:

        simulation_summary = simulation[
            "summary"
        ]

        comparison = enterprise_cost[
            "comparison"
        ]

        manual_hours = simulation_summary[
            "manual"
        ]["total_hours"]

        ai_hours = simulation_summary[
            "ai"
        ]["total_hours"]

        hours_saved = (
            manual_hours
            - ai_hours
        )

        if manual_hours > 0:

            productivity_gain = (
                hours_saved
                / manual_hours
            ) * 100

        else:

            productivity_gain = 0

        speed_multiplier = (
            manual_hours / ai_hours
            if ai_hours > 0
            else 0
        )

        manual_cost = comparison[
            "manual"
        ]["total_cost"]

        ai_cost = comparison[
            "ai"
        ]["total_cost"]

        cost_saved = (
            manual_cost
            - ai_cost
        )

        return {
            "incident": simulation[
                "incident"
            ],

            "productivity": {
                "manual_hours": round(
                    manual_hours,
                    2,
                ),

                "ai_hours": round(
                    ai_hours,
                    2,
                ),

                "hours_saved": round(
                    hours_saved,
                    2,
                ),

                "productivity_gain_percentage": round(
                    productivity_gain,
                    2,
                ),

                "speed_multiplier": round(
                    speed_multiplier,
                    2,
                ),
            },

            "cost": {
                "manual_cost": manual_cost,
                "ai_cost": ai_cost,
                "cost_saved": round(
                    cost_saved,
                    2,
                ),

                "cost_reduction_percentage":
                    comparison[
                        "impact"
                    ][
                        "cost_reduction_percentage"
                    ],
            },

            "monthly_projection": {
                "incidents": monthly_incidents,

                "manual_cost": round(
                    manual_cost
                    * monthly_incidents,
                    2,
                ),

                "ai_cost": round(
                    ai_cost
                    * monthly_incidents,
                    2,
                ),

                "monthly_savings": round(
                    cost_saved
                    * monthly_incidents,
                    2,
                ),

                "annual_savings": round(
                    cost_saved
                    * monthly_incidents
                    * 12,
                    2,
                ),
            },
        }