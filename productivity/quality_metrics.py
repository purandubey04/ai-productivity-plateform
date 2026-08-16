def calculate_quality_metrics(
    manual,
    ai,
):

    confidence_improvement = (
        ai["confidence"]
        - manual["confidence"]
    )

    return {
        "manual_false_leads":
            manual["false_leads"],

        "ai_false_leads":
            ai["false_leads"],

        "false_leads_reduced":
            manual["false_leads"]
            - ai["false_leads"],

        "manual_confidence":
            manual["confidence"],

        "ai_confidence":
            ai["confidence"],

        "confidence_improvement":
            round(
                confidence_improvement,
                3,
            ),
    }