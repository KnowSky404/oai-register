from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")


def _as_bool(value: str, *, default: bool = False) -> bool:
    normalized = value.strip().lower() if value else ""
    if normalized in {"1", "true", "yes", "on"}:
        return True
    if normalized in {"0", "false", "no", "off"}:
        return False
    return default


@dataclass(slots=True)
class Settings:
    env: str
    base_url: str
    timeout: float
    retry_total: int
    verify_ssl: bool
    api_token: str | None

    @property
    def default_headers(self) -> dict[str, str]:
        headers = {"Content-Type": "application/json"}
        if self.api_token:
            headers["Authorization"] = f"Bearer {self.api_token}"
        return headers


def get_settings() -> Settings:
    return Settings(
        env=os.getenv("ENV", "test"),
        base_url=os.getenv("BASE_URL", "http://127.0.0.1:18080").rstrip("/"),
        timeout=float(os.getenv("TIMEOUT", "10")),
        retry_total=int(os.getenv("RETRY_TOTAL", "2")),
        verify_ssl=_as_bool(os.getenv("VERIFY_SSL", "false")),
        api_token=os.getenv("API_TOKEN") or None,
    )


settings = get_settings()

