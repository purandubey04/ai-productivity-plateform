from typing import List, Dict


class TechnologyModel:

    def calculate(
        self,
        technologies: List[Dict],
    ) -> Dict:

        total_cost = 0

        breakdown = []

        for technology in technologies:

            usage_hours = technology[
                "usage_hours"
            ]

            hourly_cost = technology[
                "hourly_cost"
            ]

            cost = (
                usage_hours
                * hourly_cost
            )

            total_cost += cost

            breakdown.append(
                {
                    "technology": technology[
                        "technology"
                    ],
                    "usage_hours": usage_hours,
                    "hourly_cost": hourly_cost,
                    "cost": round(
                        cost,
                        2,
                    ),
                }
            )

        return {
            "total_cost": round(
                total_cost,
                2,
            ),
            "breakdown": breakdown,
        }