from typing import List, Dict


class LaborCostModel:

    def calculate(
        self,
        activities: List[Dict],
    ) -> Dict:

        total_person_hours = 0
        total_cost = 0

        breakdown = []

        for activity in activities:

            hours = activity["hours"]
            people = activity["people"]
            hourly_rate = activity["hourly_rate"]

            person_hours = hours * people

            cost = (
                person_hours
                * hourly_rate
            )

            total_person_hours += person_hours
            total_cost += cost

            breakdown.append(
                {
                    "activity": activity["activity"],
                    "role": activity["role"],
                    "people": people,
                    "hours": hours,
                    "person_hours": round(
                        person_hours,
                        2,
                    ),
                    "hourly_rate": hourly_rate,
                    "cost": round(
                        cost,
                        2,
                    ),
                }
            )

        return {
            "total_person_hours": round(
                total_person_hours,
                2,
            ),
            "total_cost": round(
                total_cost,
                2,
            ),
            "breakdown": breakdown,
        }