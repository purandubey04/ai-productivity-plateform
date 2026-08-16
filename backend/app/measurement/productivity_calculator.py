class ProductivityCalculator:

    def calculate(
        self,
        manual_hours,
        ai_hours,
    ):

        hours_saved = (
            manual_hours - ai_hours
        )

        if manual_hours > 0:

            productivity_gain = (
                hours_saved
                / manual_hours
            ) * 100

        else:

            productivity_gain = 0

        if ai_hours > 0:

            speed_multiplier = (
                manual_hours / ai_hours
            )

        else:

            speed_multiplier = 0

        return {
            "manual_hours": round(
                manual_hours,
                2,
            ),

            "ai_hours": round(
                ai_hours,
                4,
            ),

            "hours_saved": round(
                hours_saved,
                2,
            ),

            "productivity_gain_percentage":
                round(
                    productivity_gain,
                    2,
                ),

            "speed_multiplier":
                round(
                    speed_multiplier,
                    2,
                ),
        }