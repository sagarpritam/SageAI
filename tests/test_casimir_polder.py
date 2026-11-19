from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_casimir_polder_posture_and_sectors():
    res = client.get("/api/security/casimir-polder-sentinel/posture")
    assert res.status_code == 200
    data = res.json()
    assert data["sentinel_id"] == "CASIMIR-POLDER-SENTINEL-01"
    assert data["dispersion_force_theory"] == "NON_RETARDED_CASIMIR_POLDER_LIFSHITZ"
    assert data["sidechannel_leakage_rejection_db"] <= -137.0

    res_sec = client.get("/api/security/casimir-polder-sentinel/sectors")
    assert res_sec.status_code == 200
    sectors = res_sec.json()
    assert len(sectors) >= 4

def test_casimir_polder_audit_dispersion_force():
    res = client.post("/api/security/casimir-polder-sentinel/audit-dispersion-force", json={
        "sector_id": "CASIMIR-POLDER-POTENTIAL-CORE",
        "probe_separation_nm": 1.2
    })
    assert res.status_code == 200
    data = res.json()
    assert "CP-AUDIT-" in data["audit_id"]
    assert data["status"] == "DISPERSION_FORCE_FIELD_AUDITED_SEALED"
