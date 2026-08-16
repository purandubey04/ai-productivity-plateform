class EnterpriseCostEngine:

    def calculate(
        self,
        manual_labor: dict,
        manual_technology: dict,
        ai_labor: dict,
        ai_technology: dict,
        ai_cost: dict,
    ) -> dict:

        manual_total = (
            manual_labor["total_cost"]
            + manual_technology["total_cost"]
        )

        ai_total = (
            ai_labor["total_cost"]
            + ai_technology["total_cost"]
            + ai_cost["total_ai_cost"]
        )

        cost_saved = (
            manual_total
            - ai_total
        )

        if manual_total > 0:

            cost_reduction = (
                cost_saved
                / manual_total
            ) * 100

        else:

            cost_reduction = 0

        return {
            "manual": {
                "labor_cost": manual_labor[
                    "total_cost"
                ],
                "technology_cost": manual_technology[
                    "total_cost"
                ],
                "total_cost": round(
                    manual_total,
                    2,
                ),
            },

            "ai": {
                "labor_cost": ai_labor[
                    "total_cost"
                ],
                "technology_cost": ai_technology[
                    "total_cost"
                ],
                "ai_inference_cost": ai_cost[
                    "total_ai_cost"
                ],
                "total_cost": round(
                    ai_total,
                    2,
                ),
            },

            "impact": {
                "cost_saved": round(
                    cost_saved,
                    2,
                ),
                "cost_reduction_percentage": round(
                    cost_reduction,
                    2,
                ),
            },
        }