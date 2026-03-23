from __future__ import annotations

import argparse
import json
from collections.abc import Mapping
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from .logger import LOGGER


SUCCESS_LOGIN = {
    "code": 0,
    "message": "success",
    "data": {"token": "demo-token", "user_id": 1},
}
PROFILE_DATA = {
    "code": 0,
    "message": "success",
    "data": {"id": 1, "name": "Tom", "roles": ["tester"]},
}


def handle_mock_request(
    method: str,
    path: str,
    headers: Mapping[str, str] | None = None,
    body: bytes | str | None = None,
) -> tuple[int, dict[str, object]]:
    normalized_path = urlparse(path).path
    normalized_headers = {key.lower(): value for key, value in dict(headers or {}).items()}
    payload: dict[str, object] = {}

    if body:
        raw_body = body.decode("utf-8") if isinstance(body, bytes) else body
        try:
            payload = json.loads(raw_body)
        except json.JSONDecodeError:
            payload = {}

    if method == "GET" and normalized_path == "/health":
        return 200, {"code": 0, "message": "success", "data": {"status": "ok"}}

    if method == "GET" and normalized_path == "/api/user/profile":
        if "authorization" not in normalized_headers:
            return 401, {"code": 401, "message": "missing authorization header"}
        return 200, PROFILE_DATA

    if method == "POST" and normalized_path == "/api/login":
        if payload.get("username") == "test01" and payload.get("password") == "123456":
            return 200, SUCCESS_LOGIN
        return 401, {"code": 1001, "message": "invalid credentials", "data": {}}

    return 404, {"code": 404, "message": "not found"}


class DemoRequestHandler(BaseHTTPRequestHandler):
    server_version = "ApiTestMock/1.0"

    def _read_body(self) -> bytes:
        content_length = int(self.headers.get("Content-Length", "0"))
        return self.rfile.read(content_length) if content_length else b""

    def _write_json(self, status_code: int, payload: dict[str, object]) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        status_code, payload = handle_mock_request("GET", self.path, self.headers)
        self._write_json(status_code, payload)

    def do_POST(self) -> None:
        status_code, payload = handle_mock_request(
            "POST",
            self.path,
            self.headers,
            self._read_body(),
        )
        self._write_json(status_code, payload)

    def log_message(self, format: str, *args: object) -> None:
        LOGGER.info("mock-server | " + format, *args)


def run_demo_server(host: str = "127.0.0.1", port: int = 18080) -> None:
    server = ThreadingHTTPServer((host, port), DemoRequestHandler)
    LOGGER.info("mock API server started at http://%s:%s", host, port)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        LOGGER.info("mock API server stopped by user")
    finally:
        server.shutdown()
        server.server_close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the demo mock API server.")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host")
    parser.add_argument("--port", default=18080, type=int, help="Bind port")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_demo_server(host=args.host, port=args.port)


if __name__ == "__main__":
    main()

