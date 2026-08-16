def calculate_quality(
    steps,
    ground_truth,
):

    root_cause_found = any(
        step.category
        == "confirmation"
        for step in steps
    )

    total_steps = len(steps)

    successful_steps = sum(
        1
        for step in steps
        if step.successful
    )

    false_leads = sum(
        1
        for step in steps
        if not step.successful
    )

    process_score = (
        successful_steps
        / total_steps
        if total_steps
        else 0
    )

    confidence = min(
        0.70
        + process_score * 0.25,
        0.99,
    )

    return {
        "root_cause_found": (
            root_cause_found
        ),

        "successful_steps": (
            successful_steps
        ),

        "false_leads": (
            false_leads
        ),

        "process_score": round(
            process_score,
            3,
        ),

        "confidence": round(
            confidence,
            3,
        ),
    }