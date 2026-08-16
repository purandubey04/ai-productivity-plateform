from dataclasses import dataclass
from typing import Any


@dataclass
class LLMResponse:

    content: str

    provider: str

    model: str

    input_tokens: int = 0

    output_tokens: int = 0

    total_tokens: int = 0

    latency_seconds: float = 0.0

    estimated_cost: float = 0.0

    metadata: dict[str, Any] | None = None