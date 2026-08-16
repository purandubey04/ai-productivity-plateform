from datetime import datetime, timedelta


def build_timeline(
    incident,
    steps,
):

    start_time = datetime.fromisoformat(
        incident["started_at"]
    )

    timeline = []

    current_time = start_time

    for step in steps:

        step_start = current_time

        step_end = (
            current_time
            + timedelta(
                minutes=step.duration_minutes
            )
        )

        timeline.append(
            {
                "step_number": step.step_number,

                "step_name": step.step_name,

                "started_at": (
                    step_start.isoformat()
                ),

                "completed_at": (
                    step_end.isoformat()
                ),

                "duration_minutes": (
                    step.duration_minutes
                ),

                "resource_role": (
                    step.resource_role
                ),

                "tool": step.tool,
            }
        )

        current_time = step_end

    return timeline