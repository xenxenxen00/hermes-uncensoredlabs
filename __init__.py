"""UncensoredLabs model-provider plugin for Hermes Agent.

Registers UncensoredLabs (https://uncensoredlabs.dev) as a provider over its
OpenAI-compatible Chat Completions endpoint. Credential resolution, the
``/model`` picker, ``hermes doctor``, and ``--provider uncensoredlabs`` wire up
through Hermes' provider registry without modifying core files.

Live model IDs are fetched from ``GET https://uncensoredlabs.dev/v1/models``;
``fallback_models`` is used only when the live catalog is unreachable.
"""

from __future__ import annotations

import dataclasses
import logging
from typing import Any

from providers import register_provider
from providers.base import ProviderProfile

logger = logging.getLogger(__name__)

PROVIDER_ID = "uncensoredlabs"
API_KEY_ENV = "UNCENSOREDLABS_API_KEY"
BASE_URL_ENV = "UNCENSOREDLABS_BASE_URL"
BASE_URL = "https://uncensoredlabs.dev/v1"
VERSION = "0.1.0"


def _supported_kwargs(cls: type, kwargs: dict[str, Any]) -> dict[str, Any]:
    """Drop profile fields the installed Hermes build does not define."""
    try:
        known = {field.name for field in dataclasses.fields(cls)}
    except TypeError:  # pragma: no cover - non-dataclass profile base
        return dict(kwargs)
    dropped = sorted(set(kwargs) - known)
    if dropped:
        logger.debug(
            "uncensoredlabs: this Hermes build has no profile field(s) %s, skipping",
            ", ".join(dropped),
        )
    return {key: value for key, value in kwargs.items() if key in known}


PROFILE_FIELDS: dict[str, Any] = {
    "name": PROVIDER_ID,
    "aliases": ("uncensored-labs",),
    "display_name": "UncensoredLabs",
    "description": "UncensoredLabs: privacy-first OpenAI-compatible API for standard and abliterated frontier models",
    "signup_url": "https://uncensoredlabs.dev/dashboard/keys",
    "env_vars": (API_KEY_ENV, BASE_URL_ENV),
    "base_url": BASE_URL,
    "hostname": "uncensoredlabs.dev",
    "hostnames": ("uncensoredlabs.dev",),
    "auth_type": "api_key",
    "api_mode": "chat_completions",
    "supports_vision": True,
    "default_aux_model": "deepseek-v4.1-flash-fast",
    # Shown only when GET /v1/models is unreachable; all IDs verified in
    # https://uncensoredlabs.dev/v1/models on 2026-12-03.
    "fallback_models": (
        "deepseek-v4.1-flash-fast",
        "deepseek-v4.1-flash-1017-abliterated",
        "deepseek-v4.1-flash-abliterated-fast",
        "minimax-m3.1-flash",
        "kimi-k3.1-pro",
        "kimi-k3.1-pro-abliterated",
        "glm-5.3-abliterated",
        "glm-5.3-flash-abliterated",
    ),
}

uncensoredlabs = ProviderProfile(**_supported_kwargs(ProviderProfile, PROFILE_FIELDS))

register_provider(uncensoredlabs)
