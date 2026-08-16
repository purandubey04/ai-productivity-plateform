from __future__ import annotations

from typing import Any, TypedDict


class RCAState(TypedDict, total=False):
    incident: dict[str, Any]

    provider: str

    status: str

    current_agent: str

    triage_result: dict[str, Any]
    log_analysis_result: dict[str, Any]
    dependency_result: dict[str, Any]
    change_correlation_result: dict[str, Any]
    root_cause_result: dict[str, Any]
    validation_result: dict[str, Any]
    report_result: dict[str, Any]

    execution_trace: list[dict[str, Any]]

    final_result: dict[str, Any]

    error: str