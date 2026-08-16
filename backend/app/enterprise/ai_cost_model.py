class AICostModel:

    def calculate(
        self,
        ai_usage: dict,
    ) -> dict:

        input_tokens = ai_usage.get(
            "input_tokens",
            0,
        )

        output_tokens = ai_usage.get(
            "output_tokens",
            0,
        )

        input_cost_per_1k = ai_usage.get(
            "input_cost_per_1k",
            0.20,
        )

        output_cost_per_1k = ai_usage.get(
            "output_cost_per_1k",
            0.80,
        )

        input_cost = (
            input_tokens / 1000
        ) * input_cost_per_1k

        output_cost = (
            output_tokens / 1000
        ) * output_cost_per_1k

        total_cost = (
            input_cost
            + output_cost
        )

        return {
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "input_cost": round(
                input_cost,
                4,
            ),
            "output_cost": round(
                output_cost,
                4,
            ),
            "total_ai_cost": round(
                total_cost,
                4,
            ),
        }