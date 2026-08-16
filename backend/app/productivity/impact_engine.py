from typing import Dict, Any


class ProductivityImpactEngine:

    def calculate(
        self,
        manual: Dict[str, Any],
        ai: Dict[str, Any],
    ) -> Dict[str, Any]:

        manual_hours = manual["total_hours"]
        ai_hours = ai["total_hours"]

        manual_cost = manual["total_cost"]
        ai_cost = ai["total_cost"]

        manual_people = manual["total_people"]
        ai_people = ai["total_people"]

        time_saved = manual_hours - ai_hours

        if manual_hours > 0:
            time_reduction = (
                time_saved / manual_hours
            ) * 100
        else:
            time_reduction = 0

        cost_saved = manual_cost - ai_cost

        if manual_cost > 0:
            cost_reduction = (
                cost_saved / manual_cost
            ) * 100
        else:
            cost_reduction = 0

        if manual_people > 0:
            headcount_reduction = (
                (manual_people - ai_people)
                / manual_people
            ) * 100
        else:
            headcount_reduction = 0

        productivity_gain = time_reduction

        return {
            "time": {
                "manual_hours": round(
                    manual_hours,
                    2,
                ),
                "ai_hours": round(
                    ai_hours,
                    2,
                ),
                "hours_saved": round(
                    time_saved,
                    2,
                ),
                "reduction_percentage": round(
                    time_reduction,
                    2,
                ),
            },

            "cost": {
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
                "reduction_percentage": round(
                    cost_reduction,
                    2,
                ),
            },

            "resources": {
                "manual_people": manual_people,
                "ai_people": ai_people,
                "people_reduced": (
                    manual_people - ai_people
                ),
                "reduction_percentage": round(
                    headcount_reduction,
                    2,
                ),
            },

            "productivity": {
                "productivity_gain_percentage": round(
                    productivity_gain,
                    2,
                ),
            },
        }