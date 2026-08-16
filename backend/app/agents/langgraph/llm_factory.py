from __future__ import annotations

from typing import Any

from langchain_core.language_models.chat_models import BaseChatModel

from app.config.settings import get_settings


def get_llm() -> BaseChatModel:
    """
    Create the configured LLM.

    Supported providers:

        anthropic
        openai
        vertex

    Anthropic is the default provider.
    """

    settings = get_settings()

    provider = (
        settings.default_llm_provider
        or "anthropic"
    ).strip().lower()

    # ============================================================
    # ANTHROPIC
    # ============================================================

    if provider == "anthropic":

        if not settings.anthropic_api_key:
            raise RuntimeError(
                "ANTHROPIC_API_KEY is not configured."
            )

        from langchain_anthropic import ChatAnthropic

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
            raise RuntimeError(
                "OPENAI_API_KEY is not configured."
            )

        from langchain_openai import ChatOpenAI

        return ChatOpenAI(
            model=settings.openai_model,
            api_key=settings.openai_api_key,
            temperature=0,
        )

    # ============================================================
    # GOOGLE VERTEX AI
    # ============================================================

    if provider in {
        "vertex",
        "vertex_ai",
        "gemini",
        "google",
    }:

        if not settings.google_cloud_project:
            raise RuntimeError(
                "GOOGLE_CLOUD_PROJECT is not configured."
            )

        from langchain_google_vertexai import (
            ChatVertexAI,
        )

        return ChatVertexAI(
            model=settings.vertex_model,
            project=settings.google_cloud_project,
            location=settings.google_cloud_location,
            temperature=0,
        )

    # ============================================================
    # INVALID PROVIDER
    # ============================================================

    raise RuntimeError(
        "Unsupported LLM provider: "
        f"{provider}. "
        "Supported providers are: "
        "anthropic, openai, vertex."
    )