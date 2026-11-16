"""
FastAPI Router for Capability 163: Sub-Kelvin Cryogenic Quantum-Classical Gate Interface & Josephson Flux Qubit Firewall.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.cryogenic_flux_qubit.cryogenic_flux_qubit import (
    get_cryogenic_flux_qubit_firewall,
)

router = APIRouter(
    prefix="/api/cryogenic-flux-qubit",
    tags=["Capability 163: Cryogenic Flux Qubit Firewall"],
)


class ClampPhaseSlipRequest(BaseModel):
    qubit_id: str = Field(..., description="ID of the cryogenic flux qubit enclave")
    magnetic_flux_bias_phi0: float = Field(0.5, ge=0.0, le=1.0, description="External magnetic flux bias in units of Phi_0")
    microwave_attenuation_db: float = Field(60.0, ge=10.0, le=120.0, description="Cryogenic line attenuation in dB")
    pump_frequency_ghz: float = Field(6.45, ge=1.0, le=20.0, description="Readout resonator pump frequency in GHz")
    superconducting_gain: float = Field(1.0, ge=0.1, le=10.0, description="Superconducting loop amplification gain")


@router.get("/qubits")
async def list_qubits():
    """List registered cryogenic flux qubit enclaves."""
    svc = get_cryogenic_flux_qubit_firewall()
    return {"qubits": svc.get_qubits()}


@router.post("/clamp-phase-slip")
async def clamp_phase_slip_route(request: ClampPhaseSlipRequest):
    """Activate quantum phase slip clamp across superconducting Josephson loops."""
    svc = get_cryogenic_flux_qubit_firewall()
    try:
        return svc.clamp_phase_slip(
            qubit_id=request.qubit_id,
            magnetic_flux_bias_phi0=request.magnetic_flux_bias_phi0,
            microwave_attenuation_db=request.microwave_attenuation_db,
            pump_frequency_ghz=request.pump_frequency_ghz,
            superconducting_gain=request.superconducting_gain,
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/metrics")
async def get_cryogenic_metrics():
    """Return aggregate telemetry on cryogenic flux qubit firewalls."""
    svc = get_cryogenic_flux_qubit_firewall()
    return svc.get_metrics()

