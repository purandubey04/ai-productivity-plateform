class AIMeasurement:

    def calculate(self, execution_trace):

        total_execution_seconds = sum(
            item.get(
                "execution_time_seconds",
                0,
            )
            for item in execution_trace
        )

        total_execution_minutes = (
            total_execution_seconds / 60
        )

        return {
            "agent_count": len(
                execution_trace
            ),

            "execution_seconds": round(
                total_execution_seconds,
                4,
            ),

            "execution_minutes": round(
                total_execution_minutes,
                4,
            ),

            "agents": [
                {
                    "agent": item["agent"],
                    "execution_seconds":
                        item.get(
                            "execution_time_seconds",
                            0,
                        ),
                    "status":
                        item.get(
                            "status"
                        ),
                }
                for item in execution_trace
            ],
        }