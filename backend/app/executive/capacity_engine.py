class CapacityEngine:

    def calculate(
        self,
        manual_person_hours: float,
        ai_person_hours: float,
        productive_hours_per_month: float = 160,
    ) -> dict:

        hours_saved = (
            manual_person_hours
            - ai_person_hours
        )

        if manual_person_hours > 0:

            reduction_percentage = (
                hours_saved
                / manual_person_hours
            ) * 100

        else:

            reduction_percentage = 0

        fte_capacity_released = (
            hours_saved
            / productive_hours_per_month
        )

        return {
            "manual_person_hours": round(
                manual_person_hours,
                2,
            ),

            "ai_person_hours": round(
                ai_person_hours,
                2,
            ),

            "person_hours_saved": round(
                hours_saved,
                2,
            ),

            "effort_reduction_percentage": round(
                reduction_percentage,
                2,
            ),

            "productive_hours_per_fte": (
                productive_hours_per_month
            ),

            "fte_capacity_released": round(
                fte_capacity_released,
                2,
            ),
        }