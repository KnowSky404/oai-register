from __future__ import annotations

import pytest

from oai_register_api_tests import ApiClient
from oai_register_api_tests.mock_adapter import build_mock_session


@pytest.fixture
def api_client() -> ApiClient:
    client = ApiClient(base_url="mock://api", session=build_mock_session())
    try:
        yield client
    finally:
        client.close()


@pytest.fixture
def auth_client() -> ApiClient:
    client = ApiClient(base_url="mock://api", token="demo-token", session=build_mock_session())
    try:
        yield client
    finally:
        client.close()
