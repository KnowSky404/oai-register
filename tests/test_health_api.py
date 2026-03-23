from __future__ import annotations

import pytest


@pytest.mark.smoke
def test_health_api(api_client) -> None:
    response = api_client.request("GET", "/health")
    payload = response.json()

    assert response.status_code == 200, "Health API should return HTTP 200"
    assert payload["code"] == 0, "Health API business code should be 0"
    assert payload["data"]["status"] == "ok", "Health API should expose an ok status"
    assert response.elapsed.total_seconds() < 1, "Health API should respond within 1 second"

