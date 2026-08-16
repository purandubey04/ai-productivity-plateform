def calculate_cost_savings(
    manual_cost: float,
    ai_cost: float,
) -> dict:

    savings = manual_cost - ai_cost

    if manual_cost > 0:
        savings_percentage = (
            savings / manual_cost
        ) * 100
    else:
        savings_percentage = 0

    return {
        "manual_cost": round(
            manual_cost,
            2,
        ),
        "ai_cost": round(
            ai_cost,
            2,
        ),
        "cost_saved": round(
            savings,
            2,
        ),
        "cost_reduction_percentage": round(
            savings_percentage,
            2,
        ),
    }