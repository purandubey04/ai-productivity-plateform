from app.config.settings import get_settings

from app.llm.base import BaseLLMProvider

from app.llm.providers.anthropic_provider import (
    AnthropicProvider,
)

from app.llm.providers.openai_provider import (
    OpenAIProvider,
)

from app.llm.providers.vertex_provider import (
    VertexAIProvider,
)


class LLMProviderFactory:
    """
    Creates the explicitly configured LLM provider.

    Supported providers:
        anthropic
        openai
        vertex

    There is intentionally NO silent fallback.
    """

    SUPPORTED_PROVIDERS = {
        "anthropic",
        "openai",
        "vertex",
    }

    @staticmethod
    def create(
        provider: str | None = None,
        model: str | None = None,
    ) -> BaseLLMProvider:

        settings = get_settings()

        provider_name = (
            provider
            if provider is not None
            else settings.default_llm_provider
        )

        provider_name = (
            provider_name
            .lower()
            .strip()
        )

        if provider_name not in (
            LLMProviderFactory.SUPPORTED_PROVIDERS
        ):
            raise ValueError(
                "Unsupported LLM provider: "
                f"{provider_name}. "
                "Supported providers are: "
                "anthropic, openai, vertex."
            )

        # ========================================================
        # ANTHROPIC
        # ========================================================

        if provider_name == "anthropic":

            return AnthropicProvider(
                model=model,
            )

        # ========================================================
        # OPENAI
        # ========================================================

        if provider_name == "openai":

            return OpenAIProvider(
                model=model,
            )

        # ========================================================
        # VERTEX AI
        # ========================================================

        if provider_name == "vertex":

            return VertexAIProvider(
                model=model,
            )

        raise RuntimeError(
            "LLM provider resolution failed."
        )