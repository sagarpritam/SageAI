import pytest
from app.services.security.hfgw_cryptographic_perimeter import HfgwCryptographicService


@pytest.fixture
def hfgw_service(tmp_path):
    test_ledger = tmp_path / "test_hfgw_ledger.json"
    return HfgwCryptographicService(ledger_path=str(test_ledger))


def test_hfgw_posture_initialization(hfgw_service):
    posture = hfgw_service.get_posture()
    assert posture["network_id"] == "hfgw-spacetime-crypto-mesh-01"
    assert posture["status"] == "RELATIVISTIC_SPACETIME_BEACON_SYNCHRONIZED"
    assert posture["operating_frequency_ghz"] == 2.45
    assert posture["aggregate_beacon_entropy_gbps"] >= 50.0
    assert posture["electromagnetic_shielding_penetration_pct"] == 100.0


def test_hfgw_interferometers_listing(hfgw_service):
    interferometers = hfgw_service.list_interferometers()
    assert isinstance(interferometers, list)


def test_generate_spacetime_beacon(hfgw_service):
    res = hfgw_service.generate_spacetime_beacon(
        node_id="hfgw-node-geneva-cern-01",
        entropy_bits=4096,
    )
    assert res["success"] is True
    assert res["status"] == "SPACETIME_BEACON_EMITTED"
    assert res["node_id"] == "hfgw-node-geneva-cern-01"
    assert "HFGW-BCN-" in res["receipt_id"]
    assert res["beacon_entropy_bits"] == 4096
    assert res["spacetime_metric_hash"].startswith("0X")
