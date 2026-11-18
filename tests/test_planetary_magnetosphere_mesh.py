import pytest
from app.services.infrastructure.planetary_magnetosphere_mesh import PlanetaryMagnetosphereService


@pytest.fixture
def magnetosphere_service(tmp_path):
    test_ledger = tmp_path / "test_magnetosphere_ledger.json"
    return PlanetaryMagnetosphereService(ledger_path=str(test_ledger))


def test_magnetosphere_telemetry_initialization(magnetosphere_service):
    tel = magnetosphere_service.get_telemetry()
    assert tel["mesh_id"] == "planetary-magnetosphere-mesh-01"
    assert tel["status"] == "GEO_MAGNETIC_INDUCTION_STABILIZED"
    assert tel["deflected_solar_wind_flux_pct"] >= 95.0
    assert tel["atmospheric_loss_rate_reduction_pct"] >= 95.0
    assert tel["active_superconducting_loop_nodes"] >= 12


def test_magnetosphere_coils_listing(magnetosphere_service):
    coils = magnetosphere_service.list_coils()
    assert isinstance(coils, list)


def test_modulate_magnetosphere_field(magnetosphere_service):
    res = magnetosphere_service.modulate_field(
        coil_id="mag-coil-equatorial-alpha-01",
        current_delta=2.5,
    )
    assert res["success"] is True
    assert res["status"] == "MAGNETOSPHERE_FIELD_STABILIZED"
    assert "MAG-MOD-" in res["receipt_id"]
    assert res["current_delta_megaamps"] == 2.5
    assert res["deflection_boundary_km"] > 10000.0
