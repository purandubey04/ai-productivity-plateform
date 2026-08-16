from typing import List, Dict, Any


class TrendEngine:

    def calculate_productivity_trend(
        self,
        monthly_data: Dict[str, Dict[str, Any]],
    ) -> List[Dict[str, Any]]:

        result = []

        for month, data in monthly_data.items():

            result.append(
                {
                    "month": month,

                    "productivity_gain_percentage":
                        data.get(
                            "productivity_gain_percentage",
                            0,
                        ),

                    "hours_saved":
                        data.get(
                            "hours_saved",
                            0,
                        ),

                    "cost_saved":
                        data.get(
                            "cost_saved",
                            0,
                        ),

                    "ai_adoption_percentage":
                        data.get(
                            "ai_adoption_percentage",
                            0,
                        ),
                }
            )

        return result

    def calculate_adoption_trend(
        self,
        monthly_data: Dict[str, Dict[str, Any]],
    ) -> List[Dict[str, Any]]:

        result = []

        for month, data in monthly_data.items():

            result.append(
                {
                    "month": month,

                    "ai_adoption_percentage":
                        data.get(
                            "ai_adoption_percentage",
                            0,
                        ),

                    "total_incidents":
                        data.get(
                            "total_incidents",
                            0,
                        ),
                }
            )

        return result

    def calculate_cost_trend(
        self,
        monthly_data: Dict[str, Dict[str, Any]],
    ) -> List[Dict[str, Any]]:

        result = []

        for month, data in monthly_data.items():

            result.append(
                {
                    "month": month,

                    "manual_cost":
                        data.get(
                            "manual_cost",
                            0,
                        ),

                    "ai_cost":
                        data.get(
                            "ai_cost",
                            0,
                        ),

                    "cost_saved":
                        data.get(
                            "cost_saved",
                            0,
                        ),
                }
            )

        return result