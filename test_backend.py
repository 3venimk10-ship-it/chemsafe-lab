"""
Integration and API endpoint tests for ChemSafe-Sense FastAPI backend.
"""

import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from backend.app import app
from backend.database import init_db, async_session, IncidentModel, NodeModel
from sqlalchemy import select

@pytest_asyncio.fixture(autouse=True)
async def prepare_database():
    await init_db()

@pytest.mark.asyncio
async def test_health_endpoint():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        resp = await client.get("/api/health")
        assert resp.status_code == 200
        data = resp.json()
        assert data["status"] == "HEALTHY"
        assert "system" in data

@pytest.mark.asyncio
async def test_list_nodes():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        resp = await client.get("/api/nodes")
        assert resp.status_code == 200
        nodes = resp.json()
        assert len(nodes) >= 3
        node_ids = [n["id"] for n in nodes]
        assert "NODE-BENCH-01" in node_ids
        assert "NODE-BENCH-02" in node_ids

@pytest.mark.asyncio
async def test_list_containers():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        resp = await client.get("/api/containers")
        assert resp.status_code == 200
        containers = resp.json()
        assert len(containers) >= 3
        chems = [c["chemical_code"] for c in containers]
        assert "CHEM-H2SO4" in chems

@pytest.mark.asyncio
async def test_telemetry_ingestion_and_incident_generation():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        # Ingest a severe chemical spill payload
        spill_payload = {
            "node_id": "NODE-BENCH-01",
            "leak_analog_raw": 850,
            "leak_resistance_ohms": 2100.0,
            "leak_detected": True,
            "optical_leak_detected": True,
            "ultrasonic_distance_mm": 120.0,
            "container_level_pct": 70.0,
            "tilt_pitch_deg": 0.0,
            "tilt_roll_deg": 0.0,
            "container_tilted": false if "false" in locals() else False,
            "temperature_c": 24.5,
            "humidity_pct": 46.0,
            "voc_index": 55.0,
            "buzzer_active": True,
            "alarm_mode": "CRITICAL"
        }
        
        resp = await client.post("/api/telemetry/ingest", json=spill_payload)
        assert resp.status_code == 200
        result = resp.json()
        assert result["status"] == "PROCESSED"
        
        # Verify an Incident was registered in the database
        inc_resp = await client.get("/api/incidents")
        assert inc_resp.status_code == 200
        incidents = inc_resp.json()
        assert len(incidents) >= 1
        
        top_inc = incidents[0]
        assert top_inc["node_id"] == "NODE-BENCH-01"
        assert top_inc["severity"] == "CRITICAL"
        assert top_inc["status"] in ["ACTIVE", "ACKNOWLEDGED"]
        assert "Sulfuric Acid" in top_inc["chemical_name"]
        assert "Sodium Bicarbonate" in top_inc["neutralization_protocol"]

        # Test Acknowledgment
        ack_resp = await client.post(
            f"/api/incidents/{top_inc['id']}/acknowledge",
            json={"responder_name": "Safety Officer John", "notes": "Heading to Lab 104"}
        )
        assert ack_resp.status_code == 200
        assert ack_resp.json()["state"] == "ACKNOWLEDGED"

        # Test Resolution
        res_resp = await client.post(
            f"/api/incidents/{top_inc['id']}/resolve",
            json={"responder_name": "Safety Officer John", "notes": "Spill neutralized with bicarbonate and dried"}
        )
        assert res_resp.status_code == 200
        assert res_resp.json()["state"] == "RESOLVED"
