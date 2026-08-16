def calculate_total_cost(
    resources,
):

    total_cost = sum(
        resource["cost"]
        for resource in resources.values()
    )

    return round(
        total_cost,
        2,
    )


def calculate_total_hours(
    resources,
):

    total_hours = sum(
        resource["hours"]
        for resource in resources.values()
    )

    return round(
        total_hours,
        2,
    )