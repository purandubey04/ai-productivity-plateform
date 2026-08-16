def calculate_cost_metrics(
    manual_cost,
    ai_cost,
):

    saved = (
        manual_cost - ai_cost
    )

    percentage = (
        saved
        / manual_cost
        * 100
        if manual_cost > 0
        else 0
    )

    return {
        "manual_cost": round(
            manual_cost,
            2,
        ),

        "ai_cost": round(
            ai_cost,
            4,
        ),

        "cost_saved": round(
            saved,
            2,
        ),

        "cost_saved_percent": round(
            percentage,
            2,
        ),
    }