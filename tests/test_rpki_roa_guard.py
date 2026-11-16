"""
Tests for Global Edge RPKI ROA BGP Route Hijack Guard Module.
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.infrastructure.rpki_roa_guard import rpki_roa_guard_engine


@pytest.fixture
def client():
    return TestClient(app)


def test_rpki_roa_engine_list_and_metrics():
    announcements = rpki_roa_guard_engine.list_announcements()
    assert len(announcements) == 6
    origins = [a["origin_asn"] for a in announcements]
    assert "AS398242" in origins
    assert "AS48044" in origins

    metrics = rpki_roa_guard_engine.get_metrics()
    assert metrics["total_prefixes_monitored"] == 6
    assert metrics["rpki_cache_sync_status"] == "SYNCHRONIZED_RTR_V1"
    assert metrics["bgp_spoof_drop_rate_pct"] == 100.0


def test_rpki_roa_engine_blackhole():
    res = rpki_roa_guard_engine.blackhole_hijack("ROA-ANN-ROGUE-01")
    assert res["status"] == "SUCCESS"
    receipt = res["receipt"]
    assert receipt["announcement_id"] == "ROA-ANN-ROGUE-01"
    assert receipt["ebpf_action"] == "XDP_DROP_LINE_RATE"
    assert receipt["bgp_community_injected"] == "65535:666"


def test_rpki_roa_api_endpoints(client):
    ann_resp = client.get("/api/infrastructure/rpki-roa/announcements")
    assert ann_resp.status_code == 200
    announcements = ann_resp.json()
    assert len(announcements) == 6

    met_resp = client.get("/api/infrastructure/rpki-roa/metrics")
    assert met_resp.status_code == 200
    metrics = met_resp.json()
    assert metrics["bgp_spoof_drop_rate_pct"] == 100.0

    blackhole_resp = client.post("/api/infrastructure/rpki-roa/blackhole", json={"announcement_id": "ROA-ANN-ROGUE-01"})
    assert blackhole_resp.status_code == 200
    data = blackhole_resp.json()
    assert data["status"] == "SUCCESS"
    assert data["receipt"]["bgp_community_injected"] == "65535:666"
