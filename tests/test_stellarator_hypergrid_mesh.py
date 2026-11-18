import pytest
from app.services.infrastructure.stellarator_hypergrid_mesh import StellaratorHypergridService


@pytest.fixture
def stellarator_service():
    return StellaratorHypergridService()


def test_get_telemetry(stellarator_service):
    tel = stellarator_service.get_telemetry()
    assert tel["reactor_id"] == "stellarator-quasi-isodynamic-01"
    assert tel["status"] == "DISRUPTION_FREE_STEADY_STATE_ACTIVE"
    assert tel["peak_magnetic_field_tesla"] >= 15.0
    assert tel["net_electrical_output_mw"] >= 500.0
    assert tel["tritium_blanket_required"] is False
    assert tel["datacenter_pue"] < 1.05


def test_list_coils(stellarator_service):
    coils = stellarator_service.list_coils()
    assert isinstance(coils, list)
    assert len(coils) >= 4
    coil_ids = [c["coil_id"] for c in coils]
    assert "coil-modular-twist-alpha" in coil_ids
    assert "coil-tf-trim-beta" in coil_ids


def test_modulate_stellarator(stellarator_service):
    res = stellarator_service.modulate_stellarator("coil-modular-twist-alpha", shear_correction_pct=2.4)
    assert res["success"] is True
    assert res["receipt_id"].startswith("STEL-MOD-")
    assert res["coil_id"] == "coil-modular-twist-alpha"
    assert res["shear_correction_pct"] == 2.4
    assert res["status"] == "STELLARATOR_ISODYNAMIC_OPTIMIZED"
