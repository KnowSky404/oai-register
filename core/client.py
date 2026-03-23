from __future__ import annotations

from typing import Any

import requests
from requests import Response, Session
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from config.settings import get_settings
from core.logger import LOGGER


class ApiClient:
    def __init__(
        self,
        *,
        base_url: str | None = None,
        token: str | None = None,
        session: Session | None = None,
    ) -> None:
        settings = get_settings()
        self.base_url = (base_url or settings.base_url).rstrip("/")
        self.timeout = settings.timeout
        self.verify_ssl = settings.verify_ssl
        self.session = session or requests.Session()

        retries = Retry(
            total=settings.retry_total,
            backoff_factor=0.5,
            status_forcelist=(429, 500, 502, 503, 504),
            allowed_methods=("DELETE", "GET", "PATCH", "POST", "PUT"),
        )
        adapter = HTTPAdapter(max_retries=retries)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
        self.session.headers.update(settings.default_headers)

        if token:
            self.session.headers["Authorization"] = f"Bearer {token}"

    def _build_url(self, path: str) -> str:
        if not path:
            return self.base_url
        return f"{self.base_url}/{path.lstrip('/')}"

    def request(self, method: str, path: str, **kwargs: Any) -> Response:
        url = self._build_url(path)
        kwargs.setdefault("timeout", self.timeout)
        kwargs.setdefault("verify", self.verify_ssl)
        response = self.session.request(method=method.upper(), url=url, **kwargs)
        LOGGER.info(
            "%s %s -> %s (%.3fs)",
            method.upper(),
            url,
            response.status_code,
            response.elapsed.total_seconds(),
        )
        return response

    def json_request(self, method: str, path: str, **kwargs: Any) -> dict[str, Any]:
        response = self.request(method, path, **kwargs)
        return response.json()

    def close(self) -> None:
        self.session.close()

