from dataclasses import dataclass


@dataclass
class ProductivityMetrics:

    incident_number: str

    manual_time_minutes: float

    ai_time_minutes: float

    time_saved_minutes: float

    time_saved_percent: float

    manual_cost: float

    ai_cost: float

    cost_saved: float

    cost_saved_percent: float

    manual_headcount: int

    ai_headcount: int

    headcount_reduction_percent: float

    manual_steps: int

    ai_steps: int

    step_reduction_percent: float

    manual_false_leads: int

    ai_false_leads: int

    manual_confidence: float

    ai_confidence: float

    confidence_improvement: float

    productivity_gain_percent: float