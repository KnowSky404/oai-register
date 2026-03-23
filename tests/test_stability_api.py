from __future__ import annotations

import os
from statistics import mean
from time import perf_counter

import pytest


@pytest.mark.stability
def test_health_api_stability(api_client) -> None:
    iterations = int(os.getenv("STABILITY_ITERATIONS", "10"))
    max_average_latency_ms = float(os.getenv("STABILITY_MAX_AVG_MS", "300"))
    latencies_ms: list[float] = []
    failures: list[str] = []

    for attempt in range(1, iterations + 1):
        started_at = perf_counter()
        response = api_client.request("GET", "/health")
        elapsed_ms = (perf_counter() - started_at) * 1000
        latencies_ms.append(elapsed_ms)

        if response.status_code != 200:
            failures.append(f"attempt={attempt}, status_code={response.status_code}")

    assert not failures, f"Health API should remain stable across repeated checks: {failures}"
    assert mean(latencies_ms) <= max_average_latency_ms, (
        "Average response latency should stay within the configured threshold"
    )

