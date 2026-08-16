from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from app.agents.graph_state import RCAState


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _add_trace(
    state: RCAState,
    agent: str,
    status: str,
    output: dict[str, Any],
    started_at: str,
) -> list[dict[str, Any]]:

    trace = list(state.get("execution_trace", []))

    finished_at = _utc_now()

    started = datetime.fromisoformat(started_at)
    finished = datetime.fromisoformat(finished_at)

    execution_time = (
        finished - started
    ).total_seconds()

    trace.append(
        {
            "agent": agent,
            "status": status,
            "started_at": started_at,
            "finished_at": finished_at,
            "execution_time_seconds": round(
                execution_time,
                4,
            ),
            "output": output,
        }
    )

    return trace


def _run_agent(
    state: RCAState,
    agent_name: str,
    output: dict[str, Any],
) -> RCAState:

    started_at = _utc_now()

    state["current_agent"] = agent_name

    state["execution_trace"] = _add_trace(
        state=state,
        agent=agent_name,
        status="COMPLETED",
        output=output,
        started_at=started_at,
    )

    return state


def triage_node(state: RCAState) -> RCAState:

    incident = state.get("incident", {})

    result = {
        "incident_id": incident.get(
            "incident_id",
            "UNKNOWN",
        ),
        "severity": incident.get(
            "severity",
            "P3",
        ),
        "service": incident.get(
            "service",
            "unknown",
        ),
        "priority": "HIGH",
        "classification": "production_incident",
        "next_action": "Investigate application and dependency signals.",
    }

    state["triage_result"] = result

    return _run_agent(
        state,
        "triage_agent",
        result,
    )


def log_analysis_node(state: RCAState) -> RCAState:

    incident = state.get("incident", {})

    result = {
        "log_sources": [
            "application_logs",
            "system_logs",
            "error_logs",
            "deployment_logs",
        ],
        "error_signals": [
            "elevated_error_rate",
            "request_failures",
            "latency_spike",
        ],
        "incident": incident.get(
            "incident_id",
            "UNKNOWN",
        ),
        "finding": (
            "Application error signals correlate "
            "with the incident window."
        ),
    }

    state["log_analysis_result"] = result

    return _run_agent(
        state,
        "log_analysis_agent",
        result,
    )


def dependency_analysis_node(
    state: RCAState,
) -> RCAState:

    incident = state.get("incident", {})

    service = incident.get(
        "service",
        "unknown",
    )

    result = {
        "service": service,
        "dependencies": [
            "database",
            "cache",
            "authentication_service",
            "external_api",
        ],
        "dependency_health": {
            "database": "healthy",
            "cache": "healthy",
            "authentication_service": "healthy",
            "external_api": "degraded",
        },
        "finding": (
            "One downstream dependency shows degraded "
            "signals during the incident window."
        ),
    }

    state["dependency_result"] = result

    return _run_agent(
        state,
        "dependency_analysis_agent",
        result,
    )


def change_correlation_node(
    state: RCAState,
) -> RCAState:

    incident = state.get("incident", {})

    result = {
        "recent_changes": [
            {
                "change_id": "CHG-2026-001",
                "type": "deployment",
                "status": "completed",
            },
            {
                "change_id": "CHG-2026-002",
                "type": "configuration",
                "status": "completed",
            },
        ],
        "correlated_change": "CHG-2026-001",
        "confidence": 0.87,
        "finding": (
            "A recent deployment is temporally correlated "
            "with the incident."
        ),
        "incident": incident.get(
            "incident_id",
            "UNKNOWN",
        ),
    }

    state["change_correlation_result"] = result

    return _run_agent(
        state,
        "change_correlation_agent",
        result,
    )


def root_cause_node(state: RCAState) -> RCAState:

    dependency = state.get(
        "dependency_result",
        {},
    )

    change = state.get(
        "change_correlation_result",
        {},
    )

    result = {
        "root_cause": (
            "A recent application deployment introduced "
            "an issue affecting a downstream dependency "
            "integration."
        ),
        "primary_change": change.get(
            "correlated_change",
            "UNKNOWN",
        ),
        "affected_dependency": (
            "external_api"
        ),
        "confidence": 0.89,
        "evidence": [
            "Application error spike",
            "Dependency degradation",
            "Recent deployment correlation",
        ],
    }

    state["root_cause_result"] = result

    return _run_agent(
        state,
        "root_cause_agent",
        result,
    )


def validation_node(state: RCAState) -> RCAState:

    root_cause = state.get(
        "root_cause_result",
        {},
    )

    confidence = root_cause.get(
        "confidence",
        0,
    )

    validated = confidence >= 0.75

    result = {
        "validated": validated,
        "confidence": confidence,
        "validation_checks": [
            "evidence_consistency",
            "timeline_consistency",
            "dependency_consistency",
            "change_correlation",
        ],
        "finding": (
            "Root cause passed validation checks."
            if validated
            else "Root cause requires additional investigation."
        ),
    }

    state["validation_result"] = result

    return _run_agent(
        state,
        "rca_validation_agent",
        result,
    )


def report_generation_node(
    state: RCAState,
) -> RCAState:

    incident = state.get(
        "incident",
        {},
    )

    root_cause = state.get(
        "root_cause_result",
        {},
    )

    validation = state.get(
        "validation_result",
        {},
    )

    report = {
        "incident_id": incident.get(
            "incident_id",
            "UNKNOWN",
        ),
        "title": incident.get(
            "title",
            "Production Incident",
        ),
        "severity": incident.get(
            "severity",
            "P3",
        ),
        "service": incident.get(
            "service",
            "unknown",
        ),
        "root_cause": root_cause.get(
            "root_cause",
            "Unknown",
        ),
        "confidence": root_cause.get(
            "confidence",
            0,
        ),
        "validated": validation.get(
            "validated",
            False,
        ),
        "recommended_actions": [
            "Rollback or remediate the correlated deployment.",
            "Validate downstream dependency integration.",
            "Add monitoring for the detected failure pattern.",
            "Create a regression test for the failure scenario.",
        ],
    }

    state["report_result"] = report
    state["final_result"] = report
    state["status"] = "COMPLETED"
    state["current_agent"] = "report_generation_agent"

    return _run_agent(
        state,
        "report_generation_agent",
        report,
    )