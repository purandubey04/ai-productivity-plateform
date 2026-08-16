from __future__ import annotations

from langgraph.graph import END, START, StateGraph

from app.agents.graph_state import RCAState
from app.agents.rca_nodes import (
    change_correlation_node,
    dependency_analysis_node,
    log_analysis_node,
    report_generation_node,
    root_cause_node,
    triage_node,
    validation_node,
)


def build_rca_graph():

    graph = StateGraph(RCAState)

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
        dependency_analysis_node,
    )

    graph.add_node(
        "change_correlation",
        change_correlation_node,
    )

    graph.add_node(
        "root_cause",
        root_cause_node,
    )

    graph.add_node(
        "validation",
        validation_node,
    )

    graph.add_node(
        "report_generation",
        report_generation_node,
    )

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
        "root_cause",
    )

    graph.add_edge(
        "root_cause",
        "validation",
    )

    graph.add_edge(
        "validation",
        "report_generation",
    )

    graph.add_edge(
        "report_generation",
        END,
    )

    return graph.compile()


rca_graph = build_rca_graph()