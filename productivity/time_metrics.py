def calculate_time_metrics(
    manual_time,
    ai_time,
):

    saved = (
        manual_time - ai_time
    )

    percentage = (
        saved
        / manual_time
        * 100
        if manual_time > 0
        else 0
    )

    return {
        "manual_time_minutes": round(
            manual_time,
            2,
        ),

        "ai_time_minutes": round(
            ai_time,
            2,
        ),

        "time_saved_minutes": round(
            saved,
            2,
        ),

        "time_saved_percent": round(
            percentage,
            2,
        ),
    }