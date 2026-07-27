"""Carga de configuración desde variables de entorno `RUVIC_PAGERDUTY_*`."""

from __future__ import annotations

import os
from dataclasses import dataclass


ENV_PREFIX = "RUVIC_PAGERDUTY_"
_REQUIRED = ['API_TOKEN', 'FROM_EMAIL']


@dataclass(frozen=True)
class Config:
    """Configuración del conector (todos los valores llegan como string)."""

    values: dict[str, str]

    def get(self, key: str, default: str | None = None) -> str | None:
        return self.values.get(key.upper(), default)

    def require(self, key: str) -> str:
        val = self.get(key)
        if val is None or not str(val).strip():
            raise ValueError(f"Falta la variable de entorno {ENV_PREFIX}{key.upper()}")
        return val


def load_config() -> Config:
    """Lee `{ENV_PREFIX}*` y valida campos obligatorios del manifest."""
    values: dict[str, str] = {}
    for env_name, env_val in os.environ.items():
        if env_name.startswith(ENV_PREFIX) and env_val is not None:
            values[env_name[len(ENV_PREFIX) :]] = env_val

    missing = [f"{ENV_PREFIX}{k}" for k in _REQUIRED if not values.get(k, "").strip()]
    if missing:
        raise ValueError(
            "Configuración incompleta. Faltan: " + ", ".join(missing)
        )
    return Config(values=values)
