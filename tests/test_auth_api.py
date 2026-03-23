from __future__ import annotations

import pytest

from oai_register_api_tests.data_loader import load_json


LOGIN_CASES = load_json("tests/data/login_cases.json")


@pytest.mark.regression
@pytest.mark.parametrize("case_data", LOGIN_CASES, ids=[case["name"] for case in LOGIN_CASES])
def test_login_api(api_client, case_data) -> None:
    response = api_client.request("POST", "/api/login", json=case_data["payload"])
    payload = response.json()

    assert response.status_code == case_data["expected_status"], (
        "Login API HTTP status should match the expected scenario result"
    )
    assert payload["code"] == case_data["expected_code"], (
        "Login API business code should match the expected scenario result"
    )
    assert payload["message"] == case_data["expected_message"], (
        "Login API message should remain stable for automated assertions"
    )
