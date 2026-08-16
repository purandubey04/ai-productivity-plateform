from ai_rca.config import AI_COST


def calculate_ai_cost(
    input_tokens,
    output_tokens,
):

    cost = (
        input_tokens
        * AI_COST["input_token_cost"]
    )

    cost += (
        output_tokens
        * AI_COST["output_token_cost"]
    )

    return round(
        cost,
        6,
    )


def calculate_resource_cost(
    total_seconds,
    hourly_rate,
):

    hours = (
        total_seconds / 3600
    )

    return round(
        hours * hourly_rate,
        4,
    )