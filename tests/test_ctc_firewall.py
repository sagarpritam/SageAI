import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.security.ctc_firewall import CTCFirewallService

client = TestClient(app)


def test_ctc_firewall_service():
    service = CTCFirewallService()
    posture = service.get_firewall_posture()
    assert posture["firewall_id"] == "CTC-FIREWALL-HAWKING-01"
    assert posture["chronology_protection_index_pct"] >= 99.99
    assert posture["causality_violation_quench_rate_pct"] >= 99.99

    nodes = service.get_horizon_nodes()
    assert len(nodes) >= 4

    receipt = service.collapse_cauchy_instability(
        horizon_id="CTC-HORIZON-TIPLER",
        violation_vector="Retrocausal Closed Geodesic Incursion",
        backreaction_joules=7.4e35,
    )
    assert receipt["event_id"].startswith("CTC-INT-")
    assert receipt["status"] == "CAUCHY_HORIZON_COLLAPSED_SECURE"
    assert receipt["backreaction_joules"] == 7.4e35


def test_ctc_firewall_api_endpoints():
    res_stat = client.get("/api/security/ctc-firewall/status")
    assert res_stat.status_code == 200
    assert res_stat.json()["firewall_id"] == "CTC-FIREWALL-HAWKING-01"

    res_hor = client.get("/api/security/ctc-firewall/horizons")
    assert res_hor.status_code == 200
    assert len(res_hor.json()) >= 4

    res_col = client.post(
        "/api/security/ctc-firewall/collapse",
        json={
            "horizon_id": "CTC-HORIZON-TIPLER",
            "violation_vector": "Retrocausal Closed Geodesic Incursion",
            "backreaction_joules": 5.0e35,
        },
    )
    assert res_col.status_code == 200
    data = res_col.json()
    assert data["event_id"].startswith("CTC-INT-")
    assert data["status"] == "CAUCHY_HORIZON_COLLAPSED_SECURE"
