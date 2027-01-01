"""Shared fixtures.

Tests that use the ``client`` fixture hit the live CFL API, so they need
network access.
"""

import httpx
import pytest

from cfl import CFLClient

SEASON = 2026
SEASON_ID = 75  # 2026


def pytest_collection_modifyitems(items):
    """Tag every test that talks to the live API as ``network``."""
    for item in items:
        if "client" in item.fixturenames:
            item.add_marker("network")


def stub_client(expected_url: str, payload) -> CFLClient:
    """An offline client: answers ``payload`` at ``expected_url``, a 404 elsewhere."""

    def handler(request: httpx.Request) -> httpx.Response:
        if str(request.url) == expected_url:
            return httpx.Response(200, json=payload)
        return httpx.Response(404, json={"message": f"unexpected {request.url}"})

    cfl = CFLClient()
    cfl.client = httpx.Client(transport=httpx.MockTransport(handler))
    return cfl


@pytest.fixture(scope="session")
def client():
    with CFLClient() as cfl:
        yield cfl
