import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.governance.centennial_panopticon import CentennialPanopticonService

client = TestClient(app)


def test_centennial_panopticon_service():
    service = CentennialPanopticonService()
    status = service.get_status()
    assert status["core_id"] == "centennial-core-singularity-01"
    assert status["active_subsystems_federated"] == 100
    assert status["cross_pillar_sync_fidelity_pct"] >= 99.9

    subsystems = service.list_subsystems()
    assert len(subsystems) >= 4

    receipt = service.harmonize_singularity(cluster_id="cluster-ceo-01", entropy_threshold=0.0001)
    assert receipt["success"] is True
    assert receipt["status"] == "CENTENNIAL_SINGULARITY_HARMONIZED"
    assert receipt["directives_converged"] == 100


def test_centennial_panopticon_api_endpoints():
    res_status = client.get("/api/governance/centennial-panopticon/status")
    assert res_status.status_code == 200
    data_status = res_status.json()
    assert data_status["core_id"] == "centennial-core-singularity-01"

    res_subs = client.get("/api/governance/centennial-panopticon/subsystems")
    assert res_subs.status_code == 200
    data_subs = res_subs.json()
    assert len(data_subs) >= 4

    res_harm = client.post(
        "/api/governance/centennial-panopticon/harmonize-singularity",
        json={"cluster_id": "cluster-ceo-01", "entropy_threshold": 0.0001},
    )
    assert res_harm.status_code == 200
    data_harm = res_harm.json()
    assert data_harm["success"] is True
    assert data_harm["status"] == "CENTENNIAL_SINGULARITY_HARMONIZED"
