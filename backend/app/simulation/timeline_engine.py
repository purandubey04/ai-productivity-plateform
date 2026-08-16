from typing import Dict, Any, List


class TimelineEngine:

    def build_timeline(
        self,
        scenario: Dict[str, Any],
    ) -> List[Dict[str, Any]]:

        timeline = []

        for step in scenario["timeline"]:

            manual_minutes = step["manual_minutes"]
            ai_minutes = step["ai_minutes"]

            timeline.append(
                {
                    "step_id": step["step_id"],
                    "name": step["name"],

                    "manual": {
                        "minutes": manual_minutes,
                        "hours": round(
                            manual_minutes / 60,
                            2,
                        ),
                        "resources": step[
                            "manual_resources"
                        ],
                        "role": step[
                            "manual_role"
                        ],
                    },

                    "ai": {
                        "minutes": ai_minutes,
                        "hours": round(
                            ai_minutes / 60,
                            2,
                        ),
                        "resources": step[
                            "ai_resources"
                        ],
                        "role": step[
                            "ai_role"
                        ],
                    },

                    "time_saved_minutes": (
                        manual_minutes
                        - ai_minutes
                    ),

                    "time_reduction_percentage": round(
                        (
                            (
                                manual_minutes
                                - ai_minutes
                            )
                            / manual_minutes
                        )
                        * 100,
                        2,
                    ),
                }
            )

        return timeline