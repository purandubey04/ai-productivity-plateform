class ReworkCalculator:

    def calculate(
        self,
        confidence: float,
        decision: str,
    ):

        if decision == "AUTO_APPROVED":

            return {
                "rework_required": False,
                "rework_minutes": 0,
                "rework_probability": 0.02,
            }

        if decision == "HUMAN_REVIEW":

            return {
                "rework_required": True,
                "rework_minutes": 15,
                "rework_probability": 0.15,
            }

        return {
            "rework_required": True,
            "rework_minutes": 30,
            "rework_probability": 0.35,
        }