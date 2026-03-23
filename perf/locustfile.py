from __future__ import annotations

import os

from locust import HttpUser, between, task


class ApiTestUser(HttpUser):
    wait_time = between(1, 2)
    host = os.getenv("LOCUST_HOST", "http://127.0.0.1:18080")

    @task(3)
    def health(self) -> None:
        with self.client.get("/health", name="GET /health", catch_response=True) as response:
            if response.status_code != 200:
                response.failure(f"unexpected status: {response.status_code}")
                return

            if response.json().get("code") != 0:
                response.failure("unexpected business code")
                return

            response.success()

    @task(1)
    def login(self) -> None:
        payload = {"username": "test01", "password": "123456"}
        with self.client.post("/api/login", json=payload, name="POST /api/login", catch_response=True) as response:
            if response.status_code != 200:
                response.failure(f"unexpected status: {response.status_code}")
                return

            if response.json().get("code") != 0:
                response.failure("unexpected business code")
                return

            response.success()

