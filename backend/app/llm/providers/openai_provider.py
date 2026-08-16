import time

from openai import OpenAI

from app.config.settings import get_settings
from app.llm.base import BaseLLMProvider
from app.llm.models import LLMResponse


class OpenAIProvider(BaseLLMProvider):

    def __init__(
        self,
        model: str | None = None,
    ):

        settings = get_settings()

        if not settings.openai_api_key:
            raise ValueError(
                "OPENAI_API_KEY is not configured."
            )

        self.model = (
            model
            or settings.openai_model
        )

        self.client = OpenAI(
            api_key=settings.openai_api_key
        )

    def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.0,
        max_tokens: int = 2000,
    ) -> LLMResponse:

        instructions = (
            system_prompt
            or ""
        )

        start_time = time.perf_counter()

        response = self.client.responses.create(
            model=self.model,
            instructions=instructions,
            input=prompt,
            max_output_tokens=max_tokens,
        )

        latency = (
            time.perf_counter()
            - start_time
        )

        usage = getattr(
            response,
            "usage",
            None,
        )

        input_tokens = (
            getattr(
                usage,
                "input_tokens",
                0,
            )
            if usage
            else 0
        )

        output_tokens = (
            getattr(
                usage,
                "output_tokens",
                0,
            )
            if usage
            else 0
        )

        return LLMResponse(
            content=response.output_text,
            provider="openai",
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
                "api": "responses",
            },
        )