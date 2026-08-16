from typing import List, Dict, Any
from statistics import mean


class ProductivityAnalytics:

    def calculate_summary(
        self,
        records: List[Dict[str, Any]],
    ) -> Dict[str, Any]:

        if not records:
            return {
                "total_incidents": 0,
                "manual_hours": 0,
                "ai_hours": 0,
                "hours_saved": 0,
                "manual_cost": 0,
                "ai_cost": 0,
                "cost_saved": 0,
                "productivity_gain_percentage": 0,
                "ai_adoption_percentage": 0,
                "average_roi_percentage": 0,
            }

        total_incidents = len(records)

        manual_hours = sum(
            record.get("manual_hours", 0)
            for record in records
        )

        ai_hours = sum(
            record.get("ai_hours", 0)
            for record in records
        )

        manual_cost = sum(
            record.get("manual_cost", 0)
            for record in records
        )

        ai_cost = sum(
            record.get("ai_cost", 0)
            for record in records
        )

        ai_used_count = sum(
            1
            for record in records
            if record.get("ai_used", False)
        )

        hours_saved = (
            manual_hours - ai_hours
        )

        cost_saved = (
            manual_cost - ai_cost
        )

        productivity_gain = (
            (
                hours_saved
                / manual_hours
            ) * 100
            if manual_hours > 0
            else 0
        )

        ai_adoption = (
            (
                ai_used_count
                / total_incidents
            ) * 100
            if total_incidents > 0
            else 0
        )

        roi_values = [
            record.get("roi_percentage", 0)
            for record in records
            if record.get("roi_percentage") is not None
        ]

        average_roi = (
            mean(roi_values)
            if roi_values
            else 0
        )

        return {
            "total_incidents": total_incidents,

            "manual_hours": round(
                manual_hours,
                2,
            ),

            "ai_hours": round(
                ai_hours,
                2,
            ),

            "hours_saved": round(
                hours_saved,
                2,
            ),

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

            "productivity_gain_percentage":
                round(
                    productivity_gain,
                    2,
                ),

            "ai_adoption_percentage":
                round(
                    ai_adoption,
                    2,
                ),

            "average_roi_percentage":
                round(
                    average_roi,
                    2,
                ),
        }

    def calculate_by_category(
        self,
        records: List[Dict[str, Any]],
    ) -> Dict[str, Dict[str, Any]]:

        categories = {}

        for record in records:

            category = record.get(
                "incident_type",
                "Unknown",
            )

            if category not in categories:
                categories[category] = []

            categories[category].append(
                record
            )

        result = {}

        for category, category_records in categories.items():

            result[category] = (
                self.calculate_summary(
                    category_records
                )
            )

        return result

    def calculate_by_month(
        self,
        records: List[Dict[str, Any]],
    ) -> Dict[str, Dict[str, Any]]:

        monthly = {}

        for record in records:

            month = record.get(
                "month",
                "Unknown",
            )

            if month not in monthly:
                monthly[month] = []

            monthly[month].append(
                record
            )

        result = {}

        for month, month_records in monthly.items():

            result[month] = (
                self.calculate_summary(
                    month_records
                )
            )

        return result

    def calculate_resource_impact(
        self,
        records: List[Dict[str, Any]],
    ) -> Dict[str, Any]:

        manual_person_hours = sum(
            record.get(
                "manual_person_hours",
                0,
            )
            for record in records
        )

        ai_person_hours = sum(
            record.get(
                "ai_person_hours",
                0,
            )
            for record in records
        )

        resource_hours_saved = (
            manual_person_hours
            - ai_person_hours
        )

        resource_efficiency = (
            (
                resource_hours_saved
                / manual_person_hours
            ) * 100
            if manual_person_hours > 0
            else 0
        )

        return {
            "manual_person_hours":
                round(
                    manual_person_hours,
                    2,
                ),

            "ai_person_hours":
                round(
                    ai_person_hours,
                    2,
                ),

            "resource_hours_saved":
                round(
                    resource_hours_saved,
                    2,
                ),

            "resource_efficiency_percentage":
                round(
                    resource_efficiency,
                    2,
                ),
        }