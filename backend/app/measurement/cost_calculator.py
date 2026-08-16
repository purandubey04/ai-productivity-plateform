class CostCalculator:

    def calculate(
        self,
        manual_person_hours,
        ai_person_hours,
        hourly_rate=35.0,
        ai_hourly_cost=5.0,
    ):

        manual_cost = (
            manual_person_hours
            * hourly_rate
        )

        ai_cost = (
            ai_person_hours
            * ai_hourly_cost
        )

        cost_saved = (
            manual_cost - ai_cost
        )

        if manual_cost > 0:

            cost_reduction = (
                cost_saved
                / manual_cost
            ) * 100

        else:

            cost_reduction = 0

        return {
            "manual_cost": round(
                manual_cost,
                2,
            ),

            "ai_cost": round(
                ai_cost,
                2,
            ),

            "cost_saved": round(
                cost_saved,
                2,
            ),

            "cost_reduction_percentage":
                round(
                    cost_reduction,
                    2,
                ),

            "hourly_human_rate":
                hourly_rate,

            "ai_hourly_cost":
                ai_hourly_cost,
        }