import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.finance.interstellar_entropy_dao import InterstellarEntropyDAOService

client = TestClient(app)


def test_entropy_dao_service():
    service = InterstellarEntropyDAOService()
    summary = service.get_summary()
    assert summary["dao_system_id"] == "entropy-dao-basel7-01"
    assert summary["underwritten_offset_collateral_usd"] >= 300000000000.0
    assert summary["neutralized_thermal_waste_petawatts"] >= 10000.0

    vaults = service.list_vaults()
    assert len(vaults) >= 4

    receipt = service.retire_entropy_offset(vault_id="vault-orion-cloud-01", entropy_petajoules=12000.0)
    assert receipt["success"] is True
    assert receipt["status"] == "ENTROPY_OFFSET_RETIRED_SEALED"
    assert receipt["entropy_retired_petajoules"] == 12000.0


def test_entropy_dao_api_endpoints():
    res_sum = client.get("/api/finance/interstellar-entropy-dao/summary")
    assert res_sum.status_code == 200
    assert res_sum.json()["dao_system_id"] == "entropy-dao-basel7-01"

    res_vlt = client.get("/api/finance/interstellar-entropy-dao/vaults")
    assert res_vlt.status_code == 200
    assert len(res_vlt.json()) >= 4

    res_ret = client.post(
        "/api/finance/interstellar-entropy-dao/retire-offset",
        json={"vault_id": "vault-orion-cloud-01", "entropy_petajoules": 12000.0},
    )
    assert res_ret.status_code == 200
    data_ret = res_ret.json()
    assert data_ret["success"] is True
    assert data_ret["status"] == "ENTROPY_OFFSET_RETIRED_SEALED"
