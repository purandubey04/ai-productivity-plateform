from typing import Dict, Any


class SimulationEngine:

    def calculate(
        self,
        timeline,
    ) -> Dict[str, Any]:

        manual_minutes = sum(
            item["manual"]["minutes"]
            for item in timeline
        )

        ai_minutes = sum(
            item["ai"]["minutes"]
            for item in timeline
        )

        manual_resources = sum(
            item["manual"]["resources"]
            for item in timeline
        )

        ai_resources = sum(
            item["ai"]["resources"]
            for item in timeline
        )

        time_saved = (
            manual_minutes
            - ai_minutes
        )

        time_reduction = (
            time_saved
            / manual_minutes
            * 100
            if manual_minutes
            else 0
        )

        resource_reduction = (
            (
                manual_resources
                - ai_resources
            )
            / manual_resources
            * 100
            if manual_resources
            else 0
        )

        return {
            "manual": {
                "total_minutes": manual_minutes,
                "total_hours": round(
                    manual_minutes / 60,
                    2,
                ),
                "resource_effort": manual_resources,
            },

            "ai": {
                "total_minutes": ai_minutes,
                "total_hours": round(
                    ai_minutes / 60,
                    2,
                ),
                "resource_effort": ai_resources,
            },

            "impact": {
                "time_saved_minutes": time_saved,
                "time_saved_hours": round(
                    time_saved / 60,
                    2,
                ),
                "time_reduction_percentage": round(
                    time_reduction,
                    2,
                ),
                "resource_effort_reduction_percentage": round(
                    resource_reduction,
                    2,
                ),
            },
        }