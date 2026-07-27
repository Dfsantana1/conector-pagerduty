"""Cliente PagerDuty REST API v2."""

from __future__ import annotations

from typing import Any

import httpx

from .config import Config, load_config
from .exceptions import AuthError, DataError, NetworkError
from .logging_utils import setup_logging

logger = setup_logging(__name__)


class Client:
    def __init__(self, config: Config | None = None) -> None:
        self.config = config or load_config()

    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Token token={self.config.api_token}",
            "Accept": "application/vnd.pagerduty+json;version=2",
            "Content-Type": "application/json",
            "From": self.config.from_email,
        }

    def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        url = self.config.api_base.rstrip("/") + path
        try:
            with httpx.Client(timeout=30.0) as client:
                resp = client.request(method, url, headers=self._headers(), **kwargs)
        except httpx.HTTPError as exc:
            raise NetworkError(str(exc)) from exc
        if resp.status_code in (401, 403):
            raise AuthError(f"HTTP {resp.status_code}: {resp.text[:300]}")
        if resp.status_code >= 400:
            raise DataError(f"HTTP {resp.status_code}: {resp.text[:500]}")
        if resp.status_code == 204 or not resp.content:
            return {}
        return resp.json()

    def ping(self) -> str:
        data = self._request("GET", "/users/me")
        user = data.get("user") or {}
        return f"pagerduty:{user.get('email') or user.get('id') or 'ok'}"

    def incident_create(
        self,
        title: str,
        service_id: str,
        urgency: str = "high",
        body: str | None = None,
    ) -> dict[str, Any]:
        payload = {
            "incident": {
                "type": "incident",
                "title": title,
                "service": {"id": service_id, "type": "service_reference"},
                "urgency": urgency,
            }
        }
        if body:
            payload["incident"]["body"] = {"type": "incident_body", "details": body}
        return self._request("POST", "/incidents", json=payload)

    def incident_acknowledge(self, incident_id: str) -> dict[str, Any]:
        return self._request(
            "PUT",
            f"/incidents/{incident_id}",
            json={"incident": {"type": "incident", "status": "acknowledged"}},
        )

    def incident_resolve(self, incident_id: str) -> dict[str, Any]:
        return self._request(
            "PUT",
            f"/incidents/{incident_id}",
            json={"incident": {"type": "incident", "status": "resolved"}},
        )

    def oncall_get(self, schedule_ids: list[str] | None = None) -> dict[str, Any]:
        params: dict[str, Any] = {}
        if schedule_ids:
            params["schedule_ids[]"] = schedule_ids
        return self._request("GET", "/oncalls", params=params)
\n
