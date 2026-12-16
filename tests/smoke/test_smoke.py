import os

import httpx
import pytest

BASE_URL = os.getenv("SMOKE_BASE_URL")

pytestmark = pytest.mark.skipif(
    not BASE_URL,
    reason="SMOKE_BASE_URL is not configured",
)


@pytest.mark.parametrize(
    "endpoint",
    ["/health/live", "/health/ready", "/version"],
)
def test_deployed_endpoint(endpoint):
    response = httpx.get(
        f"{BASE_URL.rstrip('/')}{endpoint}",
        timeout=10,
    )

    assert response.status_code == 200
