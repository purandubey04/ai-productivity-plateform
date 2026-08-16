import time

from google import genai
from google.genai import types

from app.config.settings import get_settings
from app.llm.base import BaseLLMProvider
from app.llm.models import LLMResponse


class VertexAIProvider(BaseLLMProvider):

    def __init__(
        self,
        model: str | None = None,
    ):

        settings = get_settings()

        if not settings.google_cloud_project:

            raise ValueError(
                "GOOGLE_CLOUD_PROJECT is not configured."
            )

        self.model = (
            model
            or settings.vertex_model
        )

        self.client = genai.Client(
            vertexai=True,
            project=settings.google_cloud_project,
            location=settings.google_cloud_location,
        )

    def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
        temperature: float = 0.0,
        max_tokens: int = 2000,
    ) -> LLMResponse:

        start_time = time.perf_counter()

        contents = prompt

        config = types.GenerateContentConfig(
            temperature=temperature,
            max_output_tokens=max_tokens,
            system_instruction=(
                system_prompt
                if system_prompt
                else None
            ),
        )

        response = (
            self.client.models.generate_content(
                model=self.model,
                contents=contents,
                config=config,
            )
        )

        latency = (
            time.perf_counter()
            - start_time
        )

        usage = getattr(
            response,
            "usage_metadata",
            None,
        )

        input_tokens = (
            getattr(
                usage,
                "prompt_token_count",
                0,
            )
            if usage
            else 0
        )

        output_tokens = (
            getattr(
                usage,
                "candidates_token_count",
                0,
            )
            if usage
            else 0
        )

        return LLMResponse(
            content=response.text or "",
            provider="vertex_ai",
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
                "api": "google-genai",
                "vertex_project":
                    get_settings()
                    .google_cloud_project,
            },
        )