import hashlib
import json
import os
import time
from typing import Any, Dict, List, Optional

LEDGER_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))),
    "artifacts",
    "finance",
    "mna_vdr_cleanroom_ledger.json",
)


class MnaVdrCleanroomService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        self._initialize_ledger()

    def _initialize_ledger(self) -> None:
        if not os.path.exists(self.ledger_path):
            initial_data = {
                "overview": {
                    "target_valuation_range": "$180M - $250M",
                    "implied_ev_arr_multiple": "16.5x - 22.9x",
                    "current_arr_usd": 10920000,
                    "gross_margin_pct": 81.4,
                    "net_revenue_retention_pct": 142,
                    "nda_acquirers_active": 4,
                    "cleanroom_session_status": "ACTIVE_EPHEMERAL_WATERMARKED",
                    "ip_merkle_root": "0x8f7a9411bc43f11e99824c084e72a44d1830e9d1bf7726a45b3f2081c7e239b2",
                    "patent_portfolio_count": 8,
                    "defense_score": "TIER_1_ENTERPRISE_MOAT",
                },
                "acquirers": [
                    {
                        "id": "ACQ-CISCO-CORP-DEV",
                        "acquirer_name": "Cisco Systems Corporate Development",
                        "tier": "Strategic Tier-1",
                        "nda_status": "FULLY_EXECUTED_MUTUAL",
                        "cleanroom_clearance": "LEVEL_4_FULL_ALGO_AUDIT",
                        "last_access": "2026-11-17T17:40:00Z",
                        "diligence_focus": "eBPF Kernel Mesh & Anycast BGP Guard",
                        "watermark_id": "WM-CSCO-9912",
                    },
                    {
                        "id": "ACQ-PANW-MNA",
                        "acquirer_name": "Palo Alto Networks Strategy & Ventures",
                        "tier": "Strategic Tier-1",
                        "nda_status": "FULLY_EXECUTED_MUTUAL",
                        "cleanroom_clearance": "LEVEL_4_FULL_ALGO_AUDIT",
                        "last_access": "2026-11-17T18:05:00Z",
                        "diligence_focus": "Autonomous Post-Quantum & Edge WAF",
                        "watermark_id": "WM-PANW-8402",
                    },
                    {
                        "id": "ACQ-CRWD-VENTURES",
                        "acquirer_name": "CrowdStrike Corporate Development",
                        "tier": "Strategic Tier-1",
                        "nda_status": "FULLY_EXECUTED_MUTUAL",
                        "cleanroom_clearance": "LEVEL_3_TECHNICAL_EVAL",
                        "last_access": "2026-11-17T16:15:00Z",
                        "diligence_focus": "Global CTI Panopticon & HoneyNet",
                        "watermark_id": "WM-CRWD-6619",
                    },
                    {
                        "id": "ACQ-MSFT-SECURITY",
                        "acquirer_name": "Microsoft Security & Enterprise M&A",
                        "tier": "Strategic Tier-1",
                        "nda_status": "STAGE_2_MANAGEMENT_REVIEW",
                        "cleanroom_clearance": "LEVEL_3_TECHNICAL_EVAL",
                        "last_access": "2026-11-17T15:20:00Z",
                        "diligence_focus": "Sovereign HSM Quorum & Cloud Run FinOps",
                        "watermark_id": "WM-MSFT-4029",
                    },
                ],
                "sealed_disclosures": [],
            }
            with open(self.ledger_path, "w", encoding="utf-8") as f:
                json.dump(initial_data, f, indent=2)

    def _read_ledger(self) -> Dict[str, Any]:
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_overview(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return data.get("overview", {})

    def get_acquirers(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("acquirers", [])

    def seal_cleanroom_disclosure(
        self,
        acquirer_id: str,
        access_level: str = "LEVEL_4_FULL_ALGO_AUDIT",
        validity_hours: int = 48,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        acquirer = next((a for a in data.get("acquirers", []) if a["id"] == acquirer_id), None)
        if not acquirer:
            acquirer = data.get("acquirers", [])[0] if data.get("acquirers") else {}

        disclosure_id = f"MNA-VDR-{int(time.time())}"
        raw = f"{disclosure_id}:{acquirer.get('id', acquirer_id)}:{access_level}:{validity_hours}:{time.time()}"
        merkle_proof = hashlib.sha256(raw.encode("utf-8")).hexdigest()

        receipt = {
            "disclosure_id": disclosure_id,
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "acquirer_id": acquirer.get("id", acquirer_id),
            "acquirer_name": acquirer.get("acquirer_name", "Tier-1 Strategic Acquirer"),
            "access_level": access_level,
            "validity_hours": validity_hours,
            "ephemeral_watermark_hash": f"WM-{merkle_proof[:12].upper()}",
            "merkle_asset_tree_root": data.get("overview", {}).get("ip_merkle_root", f"0x{merkle_proof}"),
            "cleanroom_status": "SEALED_EPHEMERAL_TOKEN_ISSUED",
            "audit_compliance_seal": f"SEAL-MNA-{merkle_proof[:16].upper()}",
        }

        # Update acquirer last access
        if acquirer:
            acquirer["last_access"] = receipt["timestamp"]
            acquirer["cleanroom_clearance"] = access_level

        data.setdefault("sealed_disclosures", []).append(receipt)
        self._write_ledger(data)
        return receipt
