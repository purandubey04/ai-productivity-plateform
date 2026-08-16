from functools import lru_cache

from langchain_core.language_models import (
    BaseChatModel,
)

from langchain_anthropic import (
    ChatAnthropic,
)

from langchain_openai import (
    ChatOpenAI,
)

from langchain_google_genai import (
    ChatGoogleGenerativeAI,
)

from app.config.settings import (
    get_settings,
)


class LLMConfigurationError(
    RuntimeError
):
    """Raised when LLM configuration is invalid."""


SUPPORTED_PROVIDERS = {
    "anthropic",
    "openai",
    "gemini",
    "vertex",
}


@lru_cache(maxsize=1)
def get_llm() -> BaseChatModel:
    """
    Return the configured LangChain chat model.

    Supported providers:

        anthropic
        openai
        gemini
        vertex

    Default:

        anthropic
    """

    settings = get_settings()

    provider = (
        settings.llm_provider
        or "anthropic"
    ).strip().lower()

    if provider not in SUPPORTED_PROVIDERS:

        raise LLMConfigurationError(
            "Unsupported LLM_PROVIDER='"
            f"{provider}'. "
            "Supported providers are: "
            "anthropic, openai, gemini, vertex."
        )

    # ============================================================
    # ANTHROPIC
    # ============================================================

    if provider == "anthropic":

        if not settings.anthropic_api_key:

            raise LLMConfigurationError(
                "ANTHROPIC_API_KEY is not configured."
            )

        return ChatAnthropic(
            model=settings.anthropic_model,
            api_key=settings.anthropic_api_key,
            temperature=0,
        )

    # ============================================================
    # OPENAI
    # ============================================================

    if provider == "openai":

        if not settings.openai_api_key:

            raise LLMConfigurationError(
                "OPENAI_API_KEY is not configured."
            )

        return ChatOpenAI(
            model=settings.openai_model,
            api_key=settings.openai_api_key,
            temperature=0,
        )

    # ============================================================
    # GOOGLE GEMINI
    # ============================================================

    if provider == "gemini":

        if not settings.google_api_key:

            raise LLMConfigurationError(
                "GOOGLE_API_KEY is not configured."
            )

        return ChatGoogleGenerativeAI(
            model=settings.google_genai_model,
            google_api_key=settings.google_api_key,
            temperature=0,
        )

    # ============================================================
    # GOOGLE VERTEX AI
    # ============================================================

    if provider == "vertex":

        if not settings.google_cloud_project:

            raise LLMConfigurationError(
                "GOOGLE_CLOUD_PROJECT is not configured "
                "for Vertex AI."
            )

        return ChatGoogleGenerativeAI(
            model=settings.vertex_model,
            project=settings.google_cloud_project,
            location=settings.google_cloud_location,
            vertexai=True,
            temperature=0,
        )

    raise LLMConfigurationError(
        f"Unable to initialize provider: {provider}"
    )

def get_llm_provider_name() -> str:
    """
    Return the currently configured provider.
    """

    settings = get_settings()

    return (
        settings.llm_provider
        or "anthropic"
    ).strip().lower()

def get_llm_model_name() -> str:
    """
    Return the configured model name.
    """

    settings = get_settings()

    provider = (
        settings.llm_provider
        or "anthropic"
    ).strip().lower()

    if provider == "anthropic":
        return settings.anthropic_model

    if provider == "openai":
        return settings.openai_model

    if provider == "gemini":
        return settings.google_genai_model

    if provider == "vertex":
        return settings.vertex_model

    return "unknown"