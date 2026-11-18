import pytest
from app.services.infrastructure.hypersonic_waverider_logistics import HypersonicWaveriderService


@pytest.fixture
def waverider_service(tmp_path):
    test_ledger = tmp_path / "test_waverider_ledger.json"
    return HypersonicWaveriderService(ledger_path=str(test_ledger))


def test_waverider_telemetry_initialization(waverider_service):
    tel = waverider_service.get_telemetry()
    assert tel["hypergrid_id"] == "hypersonic-waverider-grid-01"
    assert tel["status"] == "SUB_ORBITAL_CORRIDORS_CLEAR"
    assert tel["cruising_speed_mach"] >= 14.0
    assert tel["service_ceiling_altitude_km"] >= 40.0
    assert tel["successful_orbital_reentry_rate_pct"] == 100.0


def test_waverider_corridors_listing(waverider_service):
    corridors = waverider_service.list_corridors()
    assert isinstance(corridors, list)


def test_dispatch_flight(waverider_service):
    res = waverider_service.dispatch_flight(
        corridor_id="waverider-corridor-tokyo-frankfurt-01",
        payload_tons=15.0,
    )
    assert res["success"] is True
    assert res["status"] == "HYPERSONIC_PAYLOAD_DISPATCHED"
    assert "WAVERIDER-DSP-" in res["receipt_id"]
    assert res["mach_velocity"] >= 14.0
    assert res["payload_tons"] == 15.0
