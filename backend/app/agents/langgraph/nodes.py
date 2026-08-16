from __future__ import annotations

import json
import time
from datetime import datetime, timezone
from typing import Any

from app.agents.langgraph.llm_factory import get_llm
from app.agents.langgraph.state import RCAState


# ============================================================
# HELPERS
# ============================================================


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def add_trace(
    state: RCAState,
    agent: str,
    status: str,
    started_at: str,
    output: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:

    trace = list(
        state.get("execution_trace", [])
    )

    finished_at = utc_now()

    started = datetime.fromisoformat(
        started_at
    )

    finished = datetime.fromisoformat(
        finished_at
    )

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
            "output": output or {},
        }
    )

    return trace


def incident_context(
    state: RCAState,
) -> str:

    return f"""
Incident ID: {state.get("incident_id", "")}

Title:
{state.get("title", "")}

Description:
{state.get("description", "")}

Severity:
{state.get("severity", "")}

Service:
{state.get("service", "")}
""".strip()


def invoke_llm(
    system_prompt: str,
    user_prompt: str,
) -> str:

    llm = get_llm()

    response = llm.invoke(
        [
            (
                "system",
                system_prompt,
            ),
            (
                "human",
                user_prompt,
            ),
        ]
    )

    return response.content


def safe_json(
    content: str,
) -> dict[str, Any]:

    try:

        if isinstance(content, dict):
            return content

        text = content.strip()

        if text.startswith("```"):

            lines = text.splitlines()

            lines = [
                line
                for line in lines
                if not line.strip().startswith("```")
            ]

            text = "\n".join(lines)

        return json.loads(text)

    except Exception:

        return {
            "raw_output": content,
        }


# ============================================================
# TRIAGE AGENT
# ============================================================


def triage_node(
    state: RCAState,
) -> RCAState:

    agent = "triage_agent"
    started = utc_now()

    try:

        prompt = f"""
Analyze the following production incident.

{incident_context(state)}

Determine:

1. Incident classification
2. Business/technical impact
3. Urgency
4. Initial investigation direction
5. Suspected incident category

Return ONLY valid JSON:

{{
    "classification": "...",
    "impact": "...",
    "urgency": "...",
    "investigation_direction": "...",
    "suspected_category": "..."
}}
"""

        output = safe_json(
            invoke_llm(
                """
You are an enterprise production incident
triage specialist.
""",
                prompt,
            )
        )

        trace = add_trace(
            state,
            agent,
            "COMPLETED",
            started,
            output,
        )

        return {
            **state,
            "status": "RUNNING",
            "current_agent": agent,
            "triage_result": output,
            "execution_trace": trace,
        }

    except Exception as exc:

        trace = add_trace(
            state,
            agent,
            "FAILED",
            started,
            {
                "error": str(exc),
            },
        )

        return {
            **state,
            "status": "FAILED",
            "current_agent": agent,
            "error": str(exc),
            "execution_trace": trace,
        }


# ============================================================
# LOG ANALYSIS AGENT
# ============================================================


def log_analysis_node(
    state: RCAState,
) -> RCAState:

    agent = "log_analysis_agent"
    started = utc_now()

    try:

        prompt = f"""
Analyze the available synthetic production
log evidence for this incident.

{incident_context(state)}

Triage result:

{json.dumps(
    state.get("triage_result", {}),
    indent=2,
)}

We use synthetic enterprise log data.

Identify:

- suspicious log patterns
- error patterns
- likely failure signals
- important timestamps
- relevant components

Return ONLY valid JSON:

{{
    "key_signals": [],
    "error_patterns": [],
    "suspicious_components": [],
    "timeline": [],
    "summary": "..."
}}
"""

        output = safe_json(
            invoke_llm(
                """
You are a senior production log
analysis engineer.
""",
                prompt,
            )
        )

        trace = add_trace(
            state,
            agent,
            "COMPLETED",
            started,
            output,
        )

        return {
            **state,
            "status": "RUNNING",
            "current_agent": agent,
            "log_analysis_result": output,
            "execution_trace": trace,
        }

    except Exception as exc:

        trace = add_trace(
            state,
            agent,
            "FAILED",
            started,
            {
                "error": str(exc),
            },
        )

        return {
            **state,
            "status": "FAILED",
            "current_agent": agent,
            "error": str(exc),
            "execution_trace": trace,
        }


# ============================================================
# DEPENDENCY AGENT
# ============================================================


def dependency_node(
    state: RCAState,
) -> RCAState:

    agent = "dependency_agent"
    started = utc_now()

    try:

        prompt = f"""
Analyze service dependencies for this incident.

{incident_context(state)}

Based on the incident and log analysis,
identify potentially affected upstream
and downstream services.

Return ONLY valid JSON:

{{
    "upstream_services": [],
    "downstream_services": [],
    "dependency_risks": [],
    "summary": "..."
}}
"""

        output = safe_json(
            invoke_llm(
                """
You are an enterprise distributed systems
dependency analysis specialist.
""",
                prompt,
            )
        )

        trace = add_trace(
            state,
            agent,
            "COMPLETED",
            started,
            output,
        )

        return {
            **state,
            "status": "RUNNING",
            "current_agent": agent,
            "dependency_result": output,
            "execution_trace": trace,
        }

    except Exception as exc:

        trace = add_trace(
            state,
            agent,
            "FAILED",
            started,
            {
                "error": str(exc),
            },
        )

        return {
            **state,
            "status": "FAILED",
            "error": str(exc),
            "execution_trace": trace,
        }


# ============================================================
# CHANGE CORRELATION AGENT
# ============================================================


def change_node(
    state: RCAState,
) -> RCAState:

    agent = "change_correlation_agent"
    started = utc_now()

    try:

        prompt = f"""
Analyze possible deployment or configuration
changes associated with this incident.

{incident_context(state)}

Synthetic change-management information
may be used.

Determine whether a recent change could
explain the incident.

Return ONLY valid JSON:

{{
    "recent_changes": [],
    "correlated_changes": [],
    "correlation_strength": "...",
    "summary": "..."
}}
"""

        output = safe_json(
            invoke_llm(
                """
You are a production change correlation
specialist.
""",
                prompt,
            )
        )

        trace = add_trace(
            state,
            agent,
            "COMPLETED",
            started,
            output,
        )

        return {
            **state,
            "status": "RUNNING",
            "current_agent": agent,
            "change_result": output,
            "execution_trace": trace,
        }

    except Exception as exc:

        trace = add_trace(
            state,
            agent,
            "FAILED",
            started,
            {
                "error": str(exc),
            },
        )

        return {
            **state,
            "status": "FAILED",
            "error": str(exc),
            "execution_trace": trace,
        }


# ============================================================
# HISTORICAL AGENT
# ============================================================


def historical_node(
    state: RCAState,
) -> RCAState:

    agent = "historical_agent"
    started = utc_now()

    try:

        prompt = f"""
Search synthetic historical incident
patterns conceptually.

{incident_context(state)}

Determine:

- similar incidents
- recurring patterns
- previous root causes
- known resolutions

Return ONLY valid JSON:

{{
    "similar_incidents": [],
    "recurring_patterns": [],
    "previous_root_causes": [],
    "known_resolutions": [],
    "summary": "..."
}}
"""

        output = safe_json(
            invoke_llm(
                """
You are a production reliability engineer
specializing in historical incident analysis.
""",
                prompt,
            )
        )

        trace = add_trace(
            state,
            agent,
            "COMPLETED",
            started,
            output,
        )

        return {
            **state,
            "status": "RUNNING",
            "current_agent": agent,
            "historical_result": output,
            "execution_trace": trace,
        }

    except Exception as exc:

        trace = add_trace(
            state,
            agent,
            "FAILED",
            started,
            {
                "error": str(exc),
            },
        )

        return {
            **state,
            "status": "FAILED",
            "error": str(exc),
            "execution_trace": trace,
        }


# ============================================================
# PATTERN ANALYSIS
# ============================================================


def pattern_node(
    state: RCAState,
) -> RCAState:

    agent = "pattern_analysis_agent"
    started = utc_now()

    try:

        evidence = {
            "triage": state.get(
                "triage_result",
                {},
            ),
            "logs": state.get(
                "log_analysis_result",
                {},
            ),
            "dependencies": state.get(
                "dependency_result",
                {},
            ),
            "changes": state.get(
                "change_result",
                {},
            ),
            "historical": state.get(
                "historical_result",
                {},
            ),
        }

        prompt = f"""
Correlate all investigation evidence.

Incident:

{incident_context(state)}

Evidence:

{json.dumps(
    evidence,
    indent=2,
)}

Identify the strongest patterns and
candidate root causes.

Return ONLY valid JSON:

{{
    "patterns": [],
    "candidate_root_causes": [],
    "strongest_signal": "...",
    "summary": "..."
}}
"""

        output = safe_json(
            invoke_llm(
                """
You are a senior site reliability engineer
performing multi-source incident correlation.
""",
                prompt,
            )
        )

        trace = add_trace(
            state,
            agent,
            "COMPLETED",
            started,
            output,
        )

        return {
            **state,
            "status": "RUNNING",
            "current_agent": agent,
            "pattern_result": output,
            "execution_trace": trace,
        }

    except Exception as exc:

        trace = add_trace(
            state,
            agent,
            "FAILED",
            started,
            {
                "error": str(exc),
            },
        )

        return {
            **state,
            "status": "FAILED",
            "error": str(exc),
            "execution_trace": trace,
        }


# ============================================================
# RCA REASONING AGENT
# ============================================================


def reasoning_node(
    state: RCAState,
) -> RCAState:

    agent = "rca_reasoning_agent"
    started = utc_now()

    try:

        prompt = f"""
Determine the most likely root cause.

Incident:

{incident_context(state)}

Investigation evidence:

{json.dumps(
    {
        "triage": state.get(
            "triage_result",
            {},
        ),
        "logs": state.get(
            "log_analysis_result",
            {},
        ),
        "dependencies": state.get(
            "dependency_result",
            {},
        ),
        "changes": state.get(
            "change_result",
            {},
        ),
        "historical": state.get(
            "historical_result",
            {},
        ),
        "patterns": state.get(
            "pattern_result",
            {},
        ),
    },
    indent=2,
)}

Return ONLY valid JSON:

{{
    "root_cause": "...",
    "root_cause_category": "...",
    "confidence": 0.0,
    "evidence": [],
    "recommendations": []
}}
"""

        output = safe_json(
            invoke_llm(
                """
You are an expert enterprise RCA reasoning
agent.

Do not invent certainty.
Base the root cause on available evidence.
""",
                prompt,
            )
        )

        confidence = output.get(
            "confidence",
            0,
        )

        try:
            confidence = float(confidence)
        except (TypeError, ValueError):
            confidence = 0.0

        trace = add_trace(
            state,
            agent,
            "COMPLETED",
            started,
            output,
        )

        return {
            **state,
            "status": "RUNNING",
            "current_agent": agent,
            "root_cause": str(
                output.get(
                    "root_cause",
                    "",
                )
            ),
            "root_cause_category": str(
                output.get(
                    "root_cause_category",
                    "",
                )
            ),
            "confidence": confidence,
            "evidence": output.get(
                "evidence",
                [],
            ),
            "recommendations": output.get(
                "recommendations",
                [],
            ),
            "reasoning_result": output,
            "execution_trace": trace,
        }

    except Exception as exc:

        trace = add_trace(
            state,
            agent,
            "FAILED",
            started,
            {
                "error": str(exc),
            },
        )

        return {
            **state,
            "status": "FAILED",
            "error": str(exc),
            "execution_trace": trace,
        }


# ============================================================
# VALIDATION AGENT
# ============================================================


def validation_node(
    state: RCAState,
) -> RCAState:

    agent = "validation_agent"
    started = utc_now()

    try:

        prompt = f"""
Validate this proposed RCA.

Incident:

{incident_context(state)}

Proposed root cause:

{state.get("root_cause", "")}

Confidence:

{state.get("confidence", 0)}

Evidence:

{json.dumps(
    state.get(
        "evidence",
        [],
    ),
    indent=2,
)}

Determine whether the RCA is sufficiently
supported by the available evidence.

Return ONLY valid JSON:

{{
    "is_valid": true,
    "validation_status": "...",
    "confidence": 0.0,
    "missing_evidence": [],
    "summary": "..."
}}
"""

        output = safe_json(
            invoke_llm(
                """
You are an enterprise RCA validation
specialist.
""",
                prompt,
            )
        )

        trace = add_trace(
            state,
            agent,
            "COMPLETED",
            started,
            output,
        )

        return {
            **state,
            "status": "RUNNING",
            "current_agent": agent,
            "validation_result": output,
            "execution_trace": trace,
        }

    except Exception as exc:

        trace = add_trace(
            state,
            agent,
            "FAILED",
            started,
            {
                "error": str(exc),
            },
        )

        return {
            **state,
            "status": "FAILED",
            "error": str(exc),
            "execution_trace": trace,
        }


# ============================================================
# REPORT AGENT
# ============================================================


def report_node(
    state: RCAState,
) -> RCAState:

    agent = "report_agent"
    started = utc_now()

    try:

        prompt = f"""
Generate the final enterprise RCA report.

Incident:

{incident_context(state)}

Root Cause:

{state.get("root_cause", "")}

Category:

{state.get("root_cause_category", "")}

Confidence:

{state.get("confidence", 0)}

Evidence:

{json.dumps(
    state.get(
        "evidence",
        [],
    ),
    indent=2,
)}

Recommendations:

{json.dumps(
    state.get(
        "recommendations",
        [],
    ),
    indent=2,
)}

Validation:

{json.dumps(
    state.get(
        "validation_result",
        {},
    ),
    indent=2,
)}

Return ONLY valid JSON:

{{
    "executive_summary": "...",
    "root_cause": "...",
    "impact": "...",
    "evidence": [],
    "recommendations": [],
    "validation": "...",
    "next_steps": []
}}
"""

        output = safe_json(
            invoke_llm(
                """
You are an enterprise incident reporting
specialist.

Produce concise executive-quality RCA output.
""",
                prompt,
            )
        )

        trace = add_trace(
            state,
            agent,
            "COMPLETED",
            started,
            output,
        )

        return {
            **state,
            "status": "COMPLETED",
            "current_agent": agent,
            "report_result": output,
            "execution_trace": trace,
        }

    except Exception as exc:

        trace = add_trace(
            state,
            agent,
            "FAILED",
            started,
            {
                "error": str(exc),
            },
        )

        return {
            **state,
            "status": "FAILED",
            "error": str(exc),
            "execution_trace": trace,
        }