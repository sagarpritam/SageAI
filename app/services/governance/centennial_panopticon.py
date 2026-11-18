import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/governance/centennial_panopticon_ledger.json",
    )
)


class CentennialPanopticonService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "core_id": "centennial-core-singularity-01",
                "status": "CENTENNIAL_SINGULARITY_CORE_ACTIVE",
                "governance_framework": "Centennial Autonomous Planetary Singularity Mesh (Directives 01-100)",
                "active_subsystems_federated": 100,
                "cross_pillar_sync_fidelity_pct": 99.9999,
                "planetary_entropy_reduction_rate_bps": 4.8e15,
                "autonomous_self_healing_latency_us": 12.4,
                "systemic_singularity_liquidity_usd": 128500000000.0,
                "sol_flux_harnessing_capacity_pwh": 3250.0,
                "last_singularity_harmonization_timestamp": datetime.now(timezone.utc).isoformat(),
                "subsystems": [],
                "harmonization_events": [],
            }
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_status(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "core_id": data.get("core_id", "centennial-core-singularity-01"),
            "status": data.get("status", "CENTENNIAL_SINGULARITY_CORE_ACTIVE"),
            "governance_framework": data.get(
                "governance_framework",
                "Centennial Autonomous Planetary Singularity Mesh (Directives 01-100)",
            ),
            "active_subsystems_federated": data.get(
                "active_subsystems_federated", 100
            ),
            "cross_pillar_sync_fidelity_pct": data.get(
                "cross_pillar_sync_fidelity_pct", 99.9999
            ),
            "planetary_entropy_reduction_rate_bps": data.get(
                "planetary_entropy_reduction_rate_bps", 4.8e15
            ),
            "autonomous_self_healing_latency_us": data.get(
                "autonomous_self_healing_latency_us", 12.4
            ),
            "systemic_singularity_liquidity_usd": data.get(
                "systemic_singularity_liquidity_usd", 128500000000.0
            ),
            "sol_flux_harnessing_capacity_pwh": data.get(
                "sol_flux_harnessing_capacity_pwh", 3250.0
            ),
            "last_singularity_harmonization_timestamp": data.get(
                "last_singularity_harmonization_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "subsystems_count": len(data.get("subsystems", [])),
            "recent_harmonizations": data.get("harmonization_events", [])[-5:],
        }

    def list_subsystems(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("subsystems", [])

    def harmonize_singularity(
        self,
        cluster_id: str = "cluster-ceo-01",
        entropy_threshold: float = 0.0001,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        subsystems = data.get("subsystems", [])
        matched = next(
            (s for s in subsystems if s.get("cluster_id") == cluster_id), None
        )
        cluster_name = (
            matched.get("name")
            if matched
            else "Centennial Singularity Governance & Self-Healing Core"
        )

        harmonization_id = f"centennial-harm-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()

        receipt = {
            "harmonization_id": harmonization_id,
            "cluster_id": cluster_id,
            "cluster_name": cluster_name,
            "directives_converged": 100,
            "clusters_harmonized": len(subsystems) if subsystems else 4,
            "cross_pillar_fidelity_pct": 99.9999,
            "latency_microseconds": 11.8,
            "entropy_reduction_ratio": 0.99995,
            "timestamp": timestamp,
            "status": "CENTENNIAL_SINGULARITY_HARMONIZED",
            "success": True,
        }

        data["last_singularity_harmonization_timestamp"] = timestamp
        if "harmonization_events" not in data:
            data["harmonization_events"] = []
        data["harmonization_events"].append(receipt)
        self._write_ledger(data)
        return receipt
