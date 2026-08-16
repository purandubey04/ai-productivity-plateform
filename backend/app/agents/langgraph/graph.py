from __future__ import annotations

from langgraph.graph import (
    END,
    START,
    StateGraph,
)

from app.agents.langgraph.nodes import (
    change_node,
    dependency_node,
    historical_node,
    log_analysis_node,
    pattern_node,
    reasoning_node,
    report_node,
    triage_node,
    validation_node,
)

from app.agents.langgraph.state import RCAState


# ============================================================
# GRAPH
# ============================================================


def build_rca_graph():

    graph = StateGraph(
        RCAState
    )

    # ========================================================
    # NODES
    # ========================================================

    graph.add_node(
        "triage",
        triage_node,
    )

    graph.add_node(
        "log_analysis",
        log_analysis_node,
    )

    graph.add_node(
        "dependency_analysis",
        dependency_node,
    )

    graph.add_node(
        "change_correlation",
        change_node,
    )

    graph.add_node(
        "historical_analysis",
        historical_node,
    )

    graph.add_node(
        "pattern_analysis",
        pattern_node,
    )

    graph.add_node(
        "reasoning",
        reasoning_node,
    )

    graph.add_node(
        "validation",
        validation_node,
    )

    graph.add_node(
        "report",
        report_node,
    )

    # ========================================================
    # EDGES
    # ========================================================

    graph.add_edge(
        START,
        "triage",
    )

    graph.add_edge(
        "triage",
        "log_analysis",
    )

    graph.add_edge(
        "log_analysis",
        "dependency_analysis",
    )

    graph.add_edge(
        "dependency_analysis",
        "change_correlation",
    )

    graph.add_edge(
        "change_correlation",
        "historical_analysis",
    )

    graph.add_edge(
        "historical_analysis",
        "pattern_analysis",
    )

    graph.add_edge(
        "pattern_analysis",
        "reasoning",
    )

    graph.add_edge(
        "reasoning",
        "validation",
    )

    graph.add_edge(
        "validation",
        "report",
    )

    graph.add_edge(
        "report",
        END,
    )

    return graph.compile()


# ============================================================
# COMPILED GRAPH
# ============================================================


rca_graph = build_rca_graph()