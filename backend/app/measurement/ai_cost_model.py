class AICostModel:

    def calculate(
        self,
        execution_seconds: float,
        human_minutes: float,
        rework_minutes: float,
        ai_compute_rate: float = 0.05,
        human_hourly_rate: float = 35.0,
    ):

        ai_execution_hours = (
            execution_seconds / 3600
        )

        ai_compute_cost = (
            ai_execution_hours
            * ai_compute_rate
        )

        human_review_hours = (
            human_minutes / 60
        )

        rework_hours = (
            rework_minutes / 60
        )

        human_review_cost = (
            human_review_hours
            * human_hourly_rate
        )

        rework_cost = (
            rework_hours
            * human_hourly_rate
        )

        total_ai_cost = (
            ai_compute_cost
            + human_review_cost
            + rework_cost
        )

        return {
            "ai_compute_cost":
                round(
                    ai_compute_cost,
                    4,
                ),

            "human_review_cost":
                round(
                    human_review_cost,
                    2,
                ),

            "rework_cost":
                round(
                    rework_cost,
                    2,
                ),

            "total_ai_cost":
                round(
                    total_ai_cost,
                    2,
                ),
        }