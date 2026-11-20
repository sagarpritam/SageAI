import pytest
from app.services.infrastructure.grover_oracle_accelerator import grover_oracle_accelerator

def test_grover_oracle_telemetry():
    telemetry = grover_oracle_accelerator.get_telemetry()
    assert telemetry["accelerator_id"] == "GROVER-ORACLE-ACCELERATOR-01"
    assert telemetry["database_scale_petabytes"] == 5000.0
    assert telemetry["optical_bus_throughput_pbps"] >= 4200.0
    assert telemetry["active_oracle_channels"] >= 4

def test_grover_oracle_accelerate_indexing():
    receipt = grover_oracle_accelerator.accelerate_indexing(
        channel_id="GROVER-ORACLE-ALPHA",
        target_queries=1000000
    )
    assert receipt["acceleration_id"].startswith("GROVER-ACCEL-")
    assert receipt["channel_id"] == "GROVER-ORACLE-ALPHA"
    assert receipt["oracle_iterations"] == 14.2
    assert receipt["status"] == "GROVER_INDEXING_ACCELERATED"
