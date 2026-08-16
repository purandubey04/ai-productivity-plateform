from __future__ import annotations

from typing import Any, TypedDict


class RCAState(TypedDict, total=False):
    """
    Shared state for the complete RCA LangGraph workflow.

    Every LangGraph node reads from and writes to this state.
    """

    # ============================================================
    # INCIDENT
    # ============================================================

    incident_id: str
    title: str
    description: str
    severity: str
    service: str

    # ============================================================
    # EXECUTION
    # ============================================================

    status: str
    current_agent: str

    execution_trace: list[dict[str, Any]]

    # ============================================================
    # AGENT OUTPUTS
    # ============================================================

    triage_result: dict[str, Any]
    log_analysis_result: dict[str, Any]
    dependency_result: dict[str, Any]
    change_result: dict[str, Any]
    historical_result: dict[str, Any]
    pattern_result: dict[str, Any]
    reasoning_result: dict[str, Any]
    validation_result: dict[str, Any]
    report_result: dict[str, Any]

    # ============================================================
    # FINAL RCA
    # ============================================================

    root_cause: str
    root_cause_category: str
    confidence: float

    evidence: list[str]
    recommendations: list[str]

    # ============================================================
    # ERROR
    # ============================================================

    error: str | None