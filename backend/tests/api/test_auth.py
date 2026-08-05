import pytest
from httpx import AsyncClient, ASGITransport
from backend.api.main import app

@pytest.mark.asyncio
async def test_unauthenticated_state_mutating_endpoints_return_401():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="https://testserver") as client:
        res1 = await client.post("/api/simulate-anomaly", json={"train_number": "12301"})
        assert res1.status_code == 401

        res2 = await client.post("/api/reset-simulation")
        assert res2.status_code == 401

        res3 = await client.post("/api/dept-tasks/task123/resolve")
        assert res3.status_code == 401

        res4 = await client.post("/api/incidents/inc123/approve")
        assert res4.status_code == 401
