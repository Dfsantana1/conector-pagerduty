"""Cliente scaffold de PagerDuty — implementar contra la API real."""

from __future__ import annotations

from .config import Config, load_config
from .exceptions import ConnectorError
from .logging_utils import setup_logging

logger = setup_logging(__name__)


class Client:
    """Fachada pública que el agente debe importar.

    Métodos previstos (incident.create, incident.acknowledge, incident.resolve, oncall.get):
    implementa cada uno contra la API del proveedor.
    """

    def __init__(self, config: Config | None = None) -> None:
        self.config = config or load_config()

    def ping(self) -> str:
        """Health check mínimo: valida que la config cargó.

        Sustituye por una llamada real (list models / whoami / sys status).
        """
        # Touch required keys so misconfiguration fails early.
        for key in ['API_TOKEN', 'FROM_EMAIL']:
            self.config.require(key)
        return "config-ok:pagerduty"

    # --- stubs de operaciones (implementar) ---
    def incident_create(self, *args, **kwargs):
        raise ConnectorError("No implementado aún: incident.create")
    def incident_acknowledge(self, *args, **kwargs):
        raise ConnectorError("No implementado aún: incident.acknowledge")
    def incident_resolve(self, *args, **kwargs):
        raise ConnectorError("No implementado aún: incident.resolve")
    def oncall_get(self, *args, **kwargs):
        raise ConnectorError("No implementado aún: oncall.get")
