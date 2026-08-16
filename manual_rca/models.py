from dataclasses import dataclass
from typing import List


@dataclass
class InvestigationStep:

    step_number: int

    step_name: str

    category: str

    duration_minutes: float

    resource_role: str

    tool: str

    finding: str

    successful: bool


@dataclass
class ManualRCAResult:

    incident_number: str

    root_cause: str

    total_time_minutes: float

    total_cost: float

    headcount: int

    investigation_steps: int

    successful_steps: int

    false_leads: int

    logs_inspected: int

    metrics_inspected: int

    hypotheses_tested: int

    technologies_used: int

    confidence: float

    steps: List[InvestigationStep]