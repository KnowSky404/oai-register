from __future__ import annotations

import pytest


@pytest.mark.regression
def test_profile_requires_authorization(api_client) -> None:
    response = api_client.request("GET", "/api/user/profile")
    payload = response.json()

    assert response.status_code == 401, "Profile API should reject anonymous access"
    assert payload["code"] == 401, "Profile API should expose a stable unauthorized business code"


@pytest.mark.smoke
def test_profile_success(auth_client) -> None:
    response = auth_client.request("GET", "/api/user/profile")
    payload = response.json()

    assert response.status_code == 200, "Profile API should return HTTP 200 for authorized access"
    assert payload["code"] == 0, "Profile API business code should be 0 for success"
    assert payload["data"]["name"] == "Tom", "Profile API should return the expected sample user"

