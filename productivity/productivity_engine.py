from productivity.comparison_engine import (
    compare_incident,
)

from productivity.time_metrics import (
    calculate_time_metrics,
)

from productivity.cost_metrics import (
    calculate_cost_metrics,
)

from productivity.resource_metrics import (
    calculate_resource_metrics,
    calculate_capacity_released,
)

from productivity.quality_metrics import (
    calculate_quality_metrics,
)

from productivity.roi_calculator import (
    calculate_annual_roi,
)


def calculate_productivity(
    manual_results,
    ai_results,
):

    ai_map = {
        item["incident_number"]: item
        for item in ai_results
    }

    incident_results = []

    for manual in manual_results:

        incident_number = (
            manual["incident_number"]
        )

        ai = ai_map.get(
            incident_number
        )

        if not ai:
            continue

        comparison = compare_incident(
            manual,
            ai,
        )

        time_metrics = (
            calculate_time_metrics(
                comparison["manual_time"],
                comparison["ai_time"],
            )
        )

        cost_metrics = (
            calculate_cost_metrics(
                comparison["manual_cost"],
                comparison["ai_cost"],
            )
        )

        resource_metrics = (
            calculate_resource_metrics(
                comparison[
                    "manual_headcount"
                ],
                comparison[
                    "ai_headcount"
                ],
            )
        )

        quality_metrics = (
            calculate_quality_metrics(
                manual,
                ai,
            )
        )

        capacity = (
            calculate_capacity_released(
                comparison[
                    "manual_time"
                ],
                comparison[
                    "ai_time"
                ],
                1,
            )
        )

        productivity_gain = (
            time_metrics[
                "time_saved_percent"
            ]
        )

        incident_results.append({

            "incident_number":
                incident_number,

            "time": time_metrics,

            "cost": cost_metrics,

            "resource":
                resource_metrics,

            "quality":
                quality_metrics,

            "manual_steps":
                comparison[
                    "manual_steps"
                ],

            "ai_steps":
                comparison[
                    "ai_steps"
                ],

            "capacity_released_hours":
                capacity,

            "productivity_gain_percent":
                round(
                    productivity_gain,
                    2,
                ),
        })

    if not incident_results:

        return {
            "incidents": [],
            "summary": {},
        }

    count = len(
        incident_results
    )

    avg_manual_time = (
        sum(
            item["time"][
                "manual_time_minutes"
            ]
            for item in incident_results
        )
        / count
    )

    avg_ai_time = (
        sum(
            item["time"][
                "ai_time_minutes"
            ]
            for item in incident_results
        )
        / count
    )

    avg_manual_cost = (
        sum(
            item["cost"][
                "manual_cost"
            ]
            for item in incident_results
        )
        / count
    )

    avg_ai_cost = (
        sum(
            item["cost"][
                "ai_cost"
            ]
            for item in incident_results
        )
        / count
    )

    total_capacity = sum(
        item[
            "capacity_released_hours"
        ]
        for item in incident_results
    )

    roi = calculate_annual_roi(
        avg_manual_cost,
        avg_ai_cost,
    )

    summary = {

        "incidents_analyzed":
            count,

        "average_manual_time_minutes":
            round(
                avg_manual_time,
                2,
            ),

        "average_ai_time_minutes":
            round(
                avg_ai_time,
                2,
            ),

        "average_time_saved_minutes":
            round(
                avg_manual_time
                - avg_ai_time,
                2,
            ),

        "average_time_saved_percent":
            round(
                (
                    (
                        avg_manual_time
                        - avg_ai_time
                    )
                    / avg_manual_time
                    * 100
                ),
                2,
            ),

        "average_manual_cost":
            round(
                avg_manual_cost,
                2,
            ),

        "average_ai_cost":
            round(
                avg_ai_cost,
                4,
            ),

        "average_cost_saved":
            round(
                avg_manual_cost
                - avg_ai_cost,
                2,
            ),

        "average_cost_saved_percent":
            round(
                (
                    (
                        avg_manual_cost
                        - avg_ai_cost
                    )
                    / avg_manual_cost
                    * 100
                ),
                2,
            ),

        "capacity_released_hours":
            round(
                total_capacity,
                2,
            ),

        "annual_roi":
            roi,
    }

    return {
        "incidents":
            incident_results,

        "summary":
            summary,
    }