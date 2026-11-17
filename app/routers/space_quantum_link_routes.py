from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.infrastructure.space_quantum_link_mesh import space_quantum_link_mesh

router = APIRouter(prefix="/api/infrastructure/space-quantum-link", tags=["Space Quantum Optical Link"])

class AlignLaserRequest(BaseModel):
    station_id: Optional[str] = "gs-atacama-03"
    target_satellite: Optional[str] = "Sage-LEO-Quantum-01"

@router.get("/telemetry")
def get_mesh_telemetry():
    return space_quantum_link_mesh.get_mesh_telemetry()

@router.get("/ground-stations")
def get_ground_stations():
    return space_quantum_link_mesh.get_ground_stations()

@router.post("/align-laser")
def align_optical_laser(payload: AlignLaserRequest):
    return space_quantum_link_mesh.align_optical_laser(
        station_id=payload.station_id or "gs-atacama-03",
        target_satellite=payload.target_satellite or "Sage-LEO-Quantum-01"
    )
