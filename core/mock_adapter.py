from __future__ import annotations

import json
from datetime import timedelta
from http import HTTPStatus

import requests
from requests import Response, Session
from requests.adapters import BaseAdapter

from core.mock_api import handle_mock_request


class MockApiAdapter(BaseAdapter):
    def send(self, request, stream=False, timeout=None, verify=True, cert=None, proxies=None) -> Response:
        status_code, payload = handle_mock_request(
            request.method or "GET",
            request.url or "/",
            request.headers,
            request.body,
        )

        response = Response()
        response.status_code = status_code
        response.url = request.url
        response.request = request
        response.encoding = "utf-8"
        response.elapsed = timedelta()
        response.reason = HTTPStatus(status_code).phrase
        response.headers["Content-Type"] = "application/json; charset=utf-8"
        response._content = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        return response

    def close(self) -> None:
        return None


def build_mock_session() -> Session:
    session = requests.Session()
    adapter = MockApiAdapter()
    session.mount("mock://", adapter)
    return session

