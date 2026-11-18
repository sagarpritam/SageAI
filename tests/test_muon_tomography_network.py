import pytest
from app.services.security.muon_tomography_network import MuonTomographyService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "test_muon_ledger.json"
    return MuonTomographyService(ledger_path=str(ledger))


def test_muon_tomography_posture(service):
    posture = service.get_posture()
    assert posture["network_id"] == "muon-tomography-network-01"
    assert posture["status"] == "INELASTIC_MUON_SCATTERING_ACTIVE"
    assert posture["muon_beam_energy_gev"] >= 1000.0
    assert posture["spatial_resolution_femtometers"] < 1.0


def test_muon_tomography_detectors_list(service):
    detectors = service.list_detectors()
    assert isinstance(detectors, list)


def test_muon_tomography_scan_mantle(service):
    receipt = service.scan_mantle(
        detector_id="detector-cerro-tololo-01",
        depth_km=42.0,
    )
    assert receipt["success"] is True
    assert receipt["status"] == "MUON_MANTLE_SCANNED"
    assert receipt["target_depth_km"] == 42.0
    assert receipt["density_anomaly_sigma"] > 0
    assert "scan_id" in receipt
