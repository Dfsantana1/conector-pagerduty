"""Carga de configuración desde variables de entorno `RUVIC_PAGERDUTY_*`."""

from __future__ import annotations

import os
from dataclasses import dataclass


ENV_PREFIX = "RUVIC_PAGERDUTY_"


def _require(name: str) -> str:
    val = (os.environ.get(name) or "").strip()
    if not val:
        raise ValueError(f"Falta la variable de entorno {name}")
    return val


@dataclass(frozen=True)
class Config:
    api_token: str
    from_email: str
    api_base: str

    def require(self, key: str) -> str:
        """Compat: obtiene un campo por nombre UPPER o lower."""
        attr = key.lower()
        if not hasattr(self, attr):
            raise ValueError(f"Campo desconocido: {key}")
        val = getattr(self, attr)
        if val is None or not str(val).strip():
            raise ValueError(f"Falta la variable de entorno {ENV_PREFIX}{key.upper()}")
        return str(val)


def load_config() -> Config:
    """Lee `{ENV_PREFIX}*` y valida campos obligatorios del manifest."""
    return Config(
        api_token=_require("RUVIC_PAGERDUTY_API_TOKEN"),
        from_email=_require("RUVIC_PAGERDUTY_FROM_EMAIL"),
        api_base=(os.environ.get("RUVIC_PAGERDUTY_API_BASE", "https://api.pagerduty.com").strip() or "https://api.pagerduty.com"),
    )
\n
