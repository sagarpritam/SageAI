import pytest
from app.services.security.antimatter_graser_defense_mesh import AntimatterGraserService


@pytest.fixture
def graser_service(tmp_path):
    test_ledger = tmp_path / "test_graser_ledger.json"
    return AntimatterGraserService(ledger_path=str(test_ledger))


def test_graser_posture_initialization(graser_service):
    posture = graser_service.get_posture()
    assert posture["defense_mesh_id"] == "graser-directed-energy-mesh-01"
    assert posture["status"] == "GAMMA_RAY_LASER_PERIMETER_ARMED"
    assert posture["photon_energy_kev"] == 511.0
    assert posture["pulse_peak_power_terawatts"] >= 100.0
    assert posture["effective_range_km"] >= 10000.0


def test_graser_emitters_listing(graser_service):
    emitters = graser_service.list_emitters()
    assert isinstance(emitters, list)


def test_fire_graser_pulse(graser_service):
    res = graser_service.fire_pulse(
        emitter_id="graser-emitter-maunakea-01",
        target_azimuth=142.5,
        target_elevation=68.2,
    )
    assert res["success"] is True
    assert res["status"] == "COHERENT_GRASER_PULSE_FIRED"
    assert "GRASER-PLS-" in res["receipt_id"]
    assert res["photon_energy_kev"] == 511.0
    assert res["coherent_511kev_megajoules"] > 0
    assert res["target_ablation_status"] == "HYPERSONIC_TARGET_VAPORIZED"
