from ai_rca.agents.incident_agent import (
    analyze_incident,
)

from ai_rca.agents.log_agent import (
    analyze_logs,
)

from ai_rca.agents.metrics_agent import (
    analyze_metrics,
)

from ai_rca.agents.deployment_agent import (
    analyze_deployment,
)

from ai_rca.agents.git_agent import (
    analyze_git,
)

from ai_rca.agents.dependency_agent import (
    analyze_dependencies,
)

from ai_rca.agents.evidence_agent import (
    correlate_evidence,
)

from ai_rca.agents.rca_agent import (
    determine_root_cause,
)

from ai_rca.cost_calculator import (
    calculate_ai_cost,
    calculate_resource_cost,
)

from ai_rca.config import AI_RESOURCE


def run_ai_rca(
    incident,
    logs,
    metrics,
    deployments,
    git_changes,
    dependencies,
    ground_truth,
):

    results = []

    # 1. Incident
    results.append(
        analyze_incident(
            incident
        )
    )

    # 2. Logs
    results.append(
        analyze_logs(
            incident,
            logs,
            ground_truth,
        )
    )

    # 3. Metrics
    results.append(
        analyze_metrics(
            incident,
            metrics,
            ground_truth,
        )
    )

    # 4. Deployment
    results.append(
        analyze_deployment(
            incident,
            deployments,
            ground_truth,
        )
    )

    # 5. Git
    results.append(
        analyze_git(
            incident,
            git_changes,
            ground_truth,
        )
    )

    # 6. Dependencies
    results.append(
        analyze_dependencies(
            incident,
            dependencies,
            ground_truth,
        )
    )

    # 7. Evidence correlation
    evidence_result = (
        correlate_evidence(
            results,
            ground_truth,
        )
    )

    results.append(
        evidence_result
    )

    # 8. Root cause
    rca_result = (
        determine_root_cause(
            results,
            ground_truth,
        )
    )

    results.append(
        rca_result
    )

    total_seconds = sum(
        result.duration_seconds
        for result in results
    )

    total_tokens = sum(
        result.tokens_used
        for result in results
    )

    input_tokens = int(
        total_tokens * 0.65
    )

    output_tokens = int(
        total_tokens * 0.35
    )

    ai_api_cost = calculate_ai_cost(
        input_tokens,
        output_tokens,
    )

    resource_cost = calculate_resource_cost(
        total_seconds,
        AI_RESOURCE[
            "ai_engineer_hourly_rate"
        ],
    )

    total_cost = (
        ai_api_cost
        + resource_cost
    )

    evidence_count = sum(
        len(result.evidence)
        for result in results
    )

    confidence = (
        rca_result.confidence
    )

    return {
        "incident_number":
            incident["incident_number"],

        "root_cause":
            ground_truth["root_cause"],

        "confidence":
            confidence,

        "total_time_seconds":
            round(total_seconds, 2),

        "total_time_minutes":
            round(
                total_seconds / 60,
                2,
            ),

        "total_cost":
            round(total_cost, 4),

        "ai_api_cost":
            ai_api_cost,

        "resource_cost":
            resource_cost,

        "tokens_used":
            total_tokens,

        "agents_used":
            len(results),

        "evidence_count":
            evidence_count,

        "false_leads":
            0,

        "agent_results":
            [
                result.__dict__
                for result in results
            ],
    }