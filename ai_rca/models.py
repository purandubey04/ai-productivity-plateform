from dataclasses import dataclass
from typing import List


@dataclass
class AgentResult:

    agent_name: str

    finding: str

    evidence: List[str]

    confidence: float

    duration_seconds: float

    tokens_used: int

    successful: bool


@dataclass
class AIRCAResult:

    incident_number: str

    root_cause: str

    confidence: float

    total_time_seconds: float

    total_cost: float

    tokens_used: int

    agents_used: int

    evidence_count: int

    false_leads: int

    agent_results: List[AgentResult]