def calculate_resource_metrics(
    manual_headcount,
    ai_headcount,
):

    reduction = (
        manual_headcount
        - ai_headcount
    )

    percentage = (
        reduction
        / manual_headcount
        * 100
        if manual_headcount > 0
        else 0
    )

    return {
        "manual_headcount":
            manual_headcount,

        "ai_headcount":
            ai_headcount,

        "headcount_reduction":
            reduction,

        "headcount_reduction_percent":
            round(
                percentage,
                2,
            ),
    }


def calculate_capacity_released(
    manual_time_minutes,
    ai_time_minutes,
    incident_volume,
):

    time_saved = (
        manual_time_minutes
        - ai_time_minutes
    )

    total_hours = (
        time_saved
        * incident_volume
        / 60
    )

    return round(
        total_hours,
        2,
    )