import time

from anthropic import Anthropic

from app.config.settings import get_settings
from app.llm.base import BaseLLMProvider
from app.llm.models import LLMResponse


class AnthropicProvider(BaseLLMProvider):

    def __init__(
        self,
        model: str | None = None,
    ):

        settings = get_settings()

        if not settings.anthropic_api_key:
            raise ValueError(
                "ANTHROPIC_API_KEY is not configured."
            )

        self.model = (
            model
            or settings.anthropic_model
        )

        self.client = Anthropic(
            api_key=settings.anthropic_api_key
        )

    def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.0,
        max_tokens: int = 2000,
    ) -> LLMResponse:

        start_time = time.perf_counter()

        response = self.client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            temperature=temperature,
            system=system_prompt or "",
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        latency = (
            time.perf_counter()
            - start_time
        )

        input_tokens = getattr(
            response.usage,
            "input_tokens",
            0,
        )

        output_tokens = getattr(
            response.usage,
            "output_tokens",
            0,
        )

        content = ""

        for block in response.content:

            if getattr(
                block,
                "type",
                None,
            ) == "text":

                content += block.text

        return LLMResponse(
            content=content,
            provider="anthropic",
            model=self.model,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=(
                input_tokens
                + output_tokens
            ),
            latency_seconds=round(
                latency,
                4,
            ),
            metadata={
                "api": "messages",
            },
        )