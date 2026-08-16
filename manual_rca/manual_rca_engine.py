from manual_rca.cost_calculator import (
    calculate_total_cost,
    calculate_total_hours,
)

from manual_rca.investigation import (
    generate_investigation_steps,
)

from manual_rca.quality_calculator import (
    calculate_quality,
)

from manual_rca.resource_calculator import (
    calculate_resources,
)

from manual_rca.timeline import (
    build_timeline,
)


def run_manual_rca(
    incident,
    ground_truth,
):

    steps = generate_investigation_steps(
        incident,
        ground_truth,
    )

    resources = calculate_resources(
        steps
    )

    total_cost = calculate_total_cost(
        resources
    )

    total_hours = calculate_total_hours(
        resources
    )

    quality = calculate_quality(
        steps,
        ground_truth,
    )

    timeline = build_timeline(
        incident,
        steps,
    )

    return {
        "incident_number": incident[
            "incident_number"
        ],

        "root_cause": ground_truth[
            "root_cause"
        ],

        "total_time_minutes": round(
            total_hours * 60,
            2,
        ),

        "total_hours": total_hours,

        "total_cost": total_cost,

        "headcount": len(resources),

        "investigation_steps": len(
            steps
        ),

        "successful_steps": quality[
            "successful_steps"
        ],

        "false_leads": quality[
            "false_leads"
        ],

        "confidence": quality[
            "confidence"
        ],

        "resources": resources,

        "timeline": timeline,

        "steps": [
            step.__dict__
            for step in steps
        ],
    }