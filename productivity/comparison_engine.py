def compare_incident(
    manual,
    ai,
):

    manual_time = (
        manual["total_time_minutes"]
    )

    ai_time = (
        ai["total_time_minutes"]
    )

    manual_cost = (
        manual["total_cost"]
    )

    ai_cost = (
        ai["total_cost"]
    )

    manual_headcount = (
        manual["headcount"]
    )

    # AI architecture uses multiple agents,
    # but business-facing human headcount is 1.
    ai_headcount = 1

    manual_steps = (
        manual["investigation_steps"]
    )

    ai_steps = (
        ai["agents_used"]
    )

    return {
        "manual_time": manual_time,

        "ai_time": ai_time,

        "manual_cost": manual_cost,

        "ai_cost": ai_cost,

        "manual_headcount":
            manual_headcount,

        "ai_headcount":
            ai_headcount,

        "manual_steps":
            manual_steps,

        "ai_steps":
            ai_steps,

        "manual_false_leads":
            manual["false_leads"],

        "ai_false_leads":
            ai["false_leads"],

        "manual_confidence":
            manual["confidence"],

        "ai_confidence":
            ai["confidence"],
    }