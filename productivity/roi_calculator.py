from productivity.config import (
    AI_IMPLEMENTATION_COST,
    AI_MONTHLY_PLATFORM_COST,
    ANNUAL_INCIDENT_VOLUME,
)


def calculate_annual_roi(
    average_manual_cost,
    average_ai_cost,
):

    annual_manual_cost = (
        average_manual_cost
        * ANNUAL_INCIDENT_VOLUME
    )

    annual_ai_operational_cost = (
        average_ai_cost
        * ANNUAL_INCIDENT_VOLUME
    )

    annual_platform_cost = (
        AI_MONTHLY_PLATFORM_COST
        * 12
    )

    total_ai_cost = (
        annual_ai_operational_cost
        + annual_platform_cost
        + AI_IMPLEMENTATION_COST
    )

    annual_savings = (
        annual_manual_cost
        - total_ai_cost
    )

    roi = (
        annual_savings
        / total_ai_cost
        * 100
        if total_ai_cost > 0
        else 0
    )

    return {
        "annual_manual_cost":
            round(
                annual_manual_cost,
                2,
            ),

        "annual_ai_operational_cost":
            round(
                annual_ai_operational_cost,
                2,
            ),

        "annual_platform_cost":
            round(
                annual_platform_cost,
                2,
            ),

        "implementation_cost":
            AI_IMPLEMENTATION_COST,

        "total_ai_cost":
            round(
                total_ai_cost,
                2,
            ),

        "annual_savings":
            round(
                annual_savings,
                2,
            ),

        "roi_percent":
            round(
                roi,
                2,
            ),
    }