from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_kerr_cft_posture_and_sectors():
    res = client.get("/api/security/kerr-cft-sentinel/posture")
    assert res.status_code == 200
    data = res.json()
    assert data["sentinel_id"] == "KERR-CFT-SENTINEL-01"
    assert data["spacetime_geometry"] == "NEAR_HORIZON_EXTREMAL_KERR_NHEK"
    assert data["sidechannel_leakage_rejection_db"] <= -130.0

    res_sec = client.get("/api/security/kerr-cft-sentinel/sectors")
    assert res_sec.status_code == 200
    sectors = res_sec.json()
    assert len(sectors) >= 4

def test_kerr_cft_verify_dual_stress_tensor():
    res = client.post("/api/security/kerr-cft-sentinel/verify-dual-stress-tensor", json={
        "sector_id": "NHEK-ERGOREGION-STABILIZER",
        "angular_momentum_quantum_m": 2
    })
    assert res.status_code == 200
    data = res.json()
    assert "KERR-CFT-VERIF-" in data["verification_id"]
    assert data["status"] == "CFT_DUAL_STRESS_TENSOR_SEALED"
