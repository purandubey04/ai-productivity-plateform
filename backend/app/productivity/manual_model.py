from typing import Dict, Any


class ManualProcessModel:

    def calculate(self, config: Dict[str, Any]) -> Dict[str, Any]:

        resources = config["resources"]
        steps = config["steps"]

        total_step_hours = sum(
            step["hours"]
            for step in steps
        )

        total_people = sum(
            resource["count"]
            for resource in resources
        )

        resource_cost_per_hour = sum(
            resource["count"] * resource["hourly_cost"]
            for resource in resources
        )

        total_cost = (
            total_step_hours
            * resource_cost_per_hour
        )

        return {
            "process": "manual",
            "total_hours": round(
                total_step_hours,
                2,
            ),
            "total_people": total_people,
            "resource_cost_per_hour": round(
                resource_cost_per_hour,
                2,
            ),
            "total_cost": round(
                total_cost,
                2,
            ),
            "steps": steps,
        }