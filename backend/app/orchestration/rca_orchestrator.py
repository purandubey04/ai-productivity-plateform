from app.agents.triage_agent import TriageAgent
from app.agents.evidence_agent import EvidenceAgent
from app.agents.log_analysis_agent import LogAnalysisAgent
from app.agents.similarity_agent import SimilarityAgent
from app.agents.rca_agent import RCAAgent
from app.agents.validation_agent import ValidationAgent
from app.agents.report_agent import ReportAgent


class RCAOrchestrator:
    """
    Enterprise RCA workflow orchestrator.

    Responsible for executing the RCA agent chain
    in a deterministic sequence and generating a
    normalized execution response for the API/UI.
    """

    MANUAL_WORKFLOW = [
        {
            "step": 1,
            "name": "Incident Triage",
            "description": (
                "Incident classification, severity assessment "
                "and priority determination."
            ),
        },
        {
            "step": 2,
            "name": "Evidence Collection",
            "description": (
                "Collection of logs, metrics, deployment "
                "history and configuration evidence."
            ),
        },
        {
            "step": 3,
            "name": "Log Analysis",
            "description": (
                "Manual analysis of application and infrastructure "
                "logs to identify abnormal patterns."
            ),
        },
        {
            "step": 4,
            "name": "Historical RCA Analysis",
            "description": (
                "Comparison with historical incidents and "
                "previously observed root causes."
            ),
        },
        {
            "step": 5,
            "name": "Root Cause Analysis",
            "description": (
                "Determine probable root cause and contributing factors."
            ),
        },
        {
            "step": 6,
            "name": "RCA Validation",
            "description": (
                "Validate the proposed root cause against "
                "available evidence."
            ),
        },
        {
            "step": 7,
            "name": "RCA Reporting",
            "description": (
                "Prepare the final RCA report, recommendation "
                "and resolution status."
            ),
        },
    ]

    def __init__(self):

        self.agents = [
            TriageAgent(),
            EvidenceAgent(),
            LogAnalysisAgent(),
            SimilarityAgent(),
            RCAAgent(),
            ValidationAgent(),
            ReportAgent(),
        ]

    def run(self, incident: dict) -> dict:
        """
        Execute complete RCA workflow.
        """

        context = {
            "incident": incident
        }

        execution_trace = []

        for sequence, agent in enumerate(
            self.agents,
            start=1,
        ):

            result = agent.run(context)

            result["execution_sequence"] = sequence

            execution_trace.append(result)

            if result["status"] == "FAILED":
                break

            context[agent.name] = result["output"]

        successful_agents = sum(
            1
            for item in execution_trace
            if item["status"] == "SUCCESS"
        )

        failed_agents = sum(
            1
            for item in execution_trace
            if item["status"] == "FAILED"
        )

        completed = (
            len(execution_trace)
            == len(self.agents)
            and failed_agents == 0
        )

        final_result = context.get(
            "report_agent",
            {},
        )

        ai_workflow = []

        for item in execution_trace:

            ai_workflow.append(
                {
                    "sequence": item[
                        "execution_sequence"
                    ],
                    "agent": item["agent"],
                    "status": item["status"],
                    "execution_time_seconds": item[
                        "execution_time_seconds"
                    ],
                    "started_at": item["started_at"],
                    "finished_at": item["finished_at"],
                }
            )

        return {
            "incident": incident,

            "status": (
                "COMPLETED"
                if completed
                else "FAILED"
            ),

            "workflow": {
                "total_agents": len(
                    self.agents
                ),
                "executed_agents": len(
                    execution_trace
                ),
                "completed_agents": successful_agents,
                "failed_agents": failed_agents,
            },

            "manual_workflow": (
                self.MANUAL_WORKFLOW
            ),

            "ai_workflow": ai_workflow,

            "execution_trace": execution_trace,

            "final_result": final_result,
        }