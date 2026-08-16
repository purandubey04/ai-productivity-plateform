class ROIEngine:

    def calculate(
        self,
        manual_cost: float,
        ai_cost: float,
        monthly_incidents: int,
    ) -> dict:

        monthly_manual_cost = (
            manual_cost
            * monthly_incidents
        )

        monthly_ai_cost = (
            ai_cost
            * monthly_incidents
        )

        monthly_savings = (
            monthly_manual_cost
            - monthly_ai_cost
        )

        annual_savings = (
            monthly_savings * 12
        )

        if monthly_ai_cost > 0:
            roi_percentage = (
                monthly_savings
                / monthly_ai_cost
            ) * 100
        else:
            roi_percentage = 0

        return {
            "monthly_incidents": monthly_incidents,

            "monthly_manual_cost": round(
                monthly_manual_cost,
                2,
            ),

            "monthly_ai_cost": round(
                monthly_ai_cost,
                2,
            ),

            "monthly_savings": round(
                monthly_savings,
                2,
            ),

            "annual_savings": round(
                annual_savings,
                2,
            ),

            "roi_percentage": round(
                roi_percentage,
                2,
            ),
        }