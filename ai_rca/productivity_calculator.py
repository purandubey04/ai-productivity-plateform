def calculate_productivity_impact(
    manual,
    ai,
):

    manual_time = (
        manual["total_time_minutes"]
    )

    ai_time = (
        ai["total_time_seconds"]
        / 60
    )

    time_saved = (
        manual_time - ai_time
    )

    time_reduction = (
        time_saved
        / manual_time
        * 100
        if manual_time
        else 0
    )

    cost_saved = (
        manual["total_cost"]
        - ai["total_cost"]
    )

    cost_reduction = (
        cost_saved
        / manual["total_cost"]
        * 100
        if manual["total_cost"]
        else 0
    )

    return {

        "manual_time_minutes":
            round(manual_time, 2),

        "ai_time_minutes":
            round(ai_time, 2),

        "time_saved_minutes":
            round(time_saved, 2),

        "time_reduction_percent":
            round(time_reduction, 2),

        "manual_cost":
            round(
                manual["total_cost"],
                2,
            ),

        "ai_cost":
            round(
                ai["total_cost"],
                4,
            ),

        "cost_saved":
            round(
                cost_saved,
                2,
            ),

        "cost_reduction_percent":
            round(
                cost_reduction,
                2,
            ),
    }