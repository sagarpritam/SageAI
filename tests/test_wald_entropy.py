from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_wald_entropy_posture_and_sectors():
    res = client.get("/api/security/wald-entropy-sentinel/posture")
    assert res.status_code == 200
    data = res.json()
    assert data["sentinel_id"] == "WALD-NOETHER-SENTINEL-01"
    assert data["higher_derivative_gravity"] == "GAUSS_BONNET_LOVELOCK_EXTENDED"
    assert data["sidechannel_leakage_rejection_db"] <= -134.0

    res_sec = client.get("/api/security/wald-entropy-sentinel/sectors")
    assert res_sec.status_code == 200
    sectors = res_sec.json()
    assert len(sectors) >= 4

def test_wald_entropy_audit_noether_charge():
    res = client.post("/api/security/wald-entropy-sentinel/audit-noether-charge", json={
        "sector_id": "WALD-NOETHER-2FORM-CORE",
        "bifurcation_radius_m": 1.0
    })
    assert res.status_code == 200
    data = res.json()
    assert "WALD-AUDIT-" in data["audit_id"]
    assert data["status"] == "NOETHER_CHARGE_SURFACE_AUDITED_SEALED"
