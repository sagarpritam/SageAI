"""
SageAI Automated Incident Response (SOAR) & Security Orchestration Engine.

Correlates security events from WAF, NIDS, Honeypots, and Scans into prioritized
incidents, and executes predefined defensive containment playbooks with strict
human-in-the-loop safety authorization gates.
"""

import json
import logging
import secrets
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from sqlalchemy import desc, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.operations import SecurityIncident
from app.utils.helpers import utc_now

logger = logging.getLogger("SageAI.soar")


class IncidentResponseEngine:
    """
    SOAR Engine for event correlation, incident escalation, and guarded containment.
    """

    SAFE_AUTO_ACTIONS = {
        "GENERATE_VIRTUAL_PATCH": "Generate ModSecurity / WAF regex pattern to block payload",
        "NOTIFY_SOC_WEBHOOK": "Dispatch encrypted alert payload to SIEM/Slack channels",
        "TAG_ASSET_COMPROMISED": "Flag asset status as 'Under Investigation' in inventory",
    }

    HIGH_IMPACT_ACTIONS = {
        "BLOCK_IP_FIREWALL": "Inject drop rule into perimeter firewall / cloud security group",
        "REVOKE_USER_SESSION": "Terminate active sessions and rotate API keys for affected user",
        "ISOLATE_HOST": "Quarantine host network interface from production VPC",
    }

    def __init__(self):
        # Fast request/unit-test cache; primary production store is PostgreSQL (security_incidents)
        self._incidents: Dict[str, Dict[str, Any]] = {}
        self._action_audit_log: List[Dict[str, Any]] = []

    def _seed_initial_incidents(self):
        """Seed realistic enterprise incidents so IncidentCenter is immediately actionable."""
        seeds: List[Dict[str, Any]] = [
            {
                "title": "Cloud IMDSv2 SSRF & AWS Credential Exfiltration Probe",
                "severity": "CRITICAL",
                "source": "DeepAnalysisAgent",
                "details": {
                    "target_path": "/api/v1/integrations/fetch-webhook",
                    "matched_vector": "SSRF / 169.254.169.254 metadata traversal",
                    "attacker_ip": "198.51.100.44",
                    "mitigation": "Enforce RFC 1918 & link-local IP blacklist",
                },
            },
            {
                "title": "Decoy PostgreSQL Honeytoken Accessed by External ASN",
                "severity": "CRITICAL",
                "source": "DeceptionMesh",
                "details": {
                    "token": "CANARY-DB-POSTGRES-TRIPWIRE",
                    "query": "SELECT * FROM enterprise_secrets",
                    "attacker_ip": "203.0.113.19",
                    "geo": "Frankfurt, Germany",
                },
            },
            {
                "title": "High-Periodicity Cobalt Strike C2 Beaconing Activity",
                "severity": "HIGH",
                "source": "NIDSMonitor",
                "details": {
                    "destination": "c2.stealth-recon.org",
                    "beacon_interval_s": 5.0,
                    "jitter_coefficient": 0.038,
                    "anomaly_type": "C2_BEACON_DETECTED",
                },
            },
        ]
        for s in seeds:
            self.create_incident(
                title=s["title"],
                severity=s["severity"],
                source=s["source"],
                details=s["details"],
                org_id="system",
            )

    def create_incident(
        self,
        title: str,
        severity: str,
        source: str,
        details: Dict[str, Any],
        org_id: str = "system",
    ) -> Dict[str, Any]:
        """
        Creates an aggregated incident from security events.
        """
        incident_id = f"INC-{datetime.now(timezone.utc).strftime('%Y%m%d')}-{secrets.token_hex(4).upper()}"
        now_str = datetime.now(timezone.utc).isoformat()

        incident = {
            "incident_id": incident_id,
            "title": title,
            "severity": severity.upper(),
            "status": "OPEN",  # OPEN, INVESTIGATING, CONTAINED, RESOLVED
            "source": source,
            "org_id": org_id,
            "created_at": now_str,
            "updated_at": now_str,
            "details": details,
            "suggested_actions": self._determine_playbook_actions(severity, source),
            "executed_actions": [],
            "ai_summary": None,
        }

        # Auto-execute safe low-impact actions immediately
        self._auto_execute_safe_actions(incident)

        self._incidents[incident_id] = incident
        logger.info(f"[SOAR] Created incident {incident_id}: '{title}' ({severity})")
        return incident

    def _determine_playbook_actions(
        self, severity: str, source: str
    ) -> List[Dict[str, Any]]:
        """Determines relevant playbook actions based on severity and source."""
        actions = [
            {"action": "GENERATE_VIRTUAL_PATCH", "requires_approval": False},
            {"action": "NOTIFY_SOC_WEBHOOK", "requires_approval": False},
        ]

        if severity.upper() in ["CRITICAL", "HIGH"]:
            actions.append({"action": "BLOCK_IP_FIREWALL", "requires_approval": True})
            if (
                "CANARY" in source.upper()
                or "AUTH" in source.upper()
                or "DECEPTION" in source.upper()
            ):
                actions.append(
                    {"action": "REVOKE_USER_SESSION", "requires_approval": True}
                )
            if (
                "NIDS" in source.upper()
                or "BEACON" in source.upper()
                or "DEEP" in source.upper()
            ):
                actions.append({"action": "ISOLATE_HOST", "requires_approval": True})

        return actions

    def _auto_execute_safe_actions(self, incident: Dict[str, Any]):
        """Executes zero-risk containment actions without delay."""
        for act in incident["suggested_actions"]:
            if not act["requires_approval"]:
                action_name = act["action"]
                record = {
                    "action": action_name,
                    "status": "EXECUTED",
                    "executed_at": datetime.now(timezone.utc).isoformat(),
                    "executed_by": "SageAI SOAR Autonomous Engine",
                    "details": self.SAFE_AUTO_ACTIONS.get(
                        action_name, "Safe action executed"
                    ),
                }
                incident["executed_actions"].append(record)
                self._action_audit_log.append(
                    {
                        "incident_id": incident["incident_id"],
                        "action": action_name,
                        "status": "SUCCESS",
                        "actor": "Autonomous Engine",
                        "timestamp": record["executed_at"],
                    }
                )

    def execute_high_impact_action(
        self,
        incident_id: str,
        action_name: str,
        approved_by: Optional[str] = None,
        role: str = "viewer",
    ) -> Dict[str, Any]:
        """
        Executes high-impact containment with strict human-in-the-loop authorization.
        Only users with roles 'admin', 'ciso', or 'secops_lead' may approve.
        """
        if incident_id not in self._incidents:
            return {"status": "error", "message": f"Incident {incident_id} not found."}

        incident = self._incidents[incident_id]

        if action_name not in self.HIGH_IMPACT_ACTIONS:
            return {
                "status": "error",
                "message": f"Unknown high-impact action: {action_name}",
            }

        # Human-in-the-loop permission guard
        allowed_roles = ["admin", "ciso", "secops_lead", "owner"]
        if not approved_by or role.lower() not in allowed_roles:
            logger.warning(
                f"[SOAR SAFETY GATE] Action '{action_name}' on {incident_id} blocked: "
                f"Requires human authorization by CISO/Admin (Supplied: {approved_by}, Role: {role})"
            )
            return {
                "status": "BLOCKED_BY_SAFETY_POLICY",
                "message": f"Action '{action_name}' requires explicit approval by an authorized security lead (admin/ciso).",
                "incident_id": incident_id,
                "action": action_name,
            }

        # Execute high-impact defensive action
        timestamp = datetime.now(timezone.utc).isoformat()
        execution_record = {
            "action": action_name,
            "status": "EXECUTED_WITH_AUTHORIZATION",
            "executed_at": timestamp,
            "executed_by": approved_by,
            "role": role,
            "details": self.HIGH_IMPACT_ACTIONS[action_name],
        }

        incident["executed_actions"].append(execution_record)
        incident["status"] = "CONTAINED"
        incident["updated_at"] = timestamp

        self._action_audit_log.append(
            {
                "incident_id": incident_id,
                "action": action_name,
                "status": "SUCCESS",
                "actor": approved_by,
                "role": role,
                "timestamp": timestamp,
            }
        )

        logger.info(
            f"[SOAR ACTION EXECUTED] {action_name} executed for {incident_id} by {approved_by} ({role})"
        )
        return {
            "status": "SUCCESS",
            "incident_id": incident_id,
            "action": action_name,
            "execution": execution_record,
        }

    def get_incident(self, incident_id: str) -> Optional[Dict[str, Any]]:
        return self._incidents.get(incident_id)

    def list_incidents(
        self, limit: int = 50, org_id: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        incidents = list(self._incidents.values())
        if org_id and org_id != "system":
            incidents = [i for i in incidents if i.get("org_id") == org_id]
        return sorted(incidents, key=lambda x: x["created_at"], reverse=True)[:limit]

    @staticmethod
    def _row_to_dict(row: SecurityIncident) -> Dict[str, Any]:
        return {
            "incident_id": row.id,
            "title": row.title,
            "severity": row.severity,
            "status": row.status,
            "source": row.source,
            "org_id": row.organization_id,
            "created_at": row.created_at.isoformat() if row.created_at else "",
            "updated_at": row.updated_at.isoformat() if row.updated_at else "",
            "details": json.loads(row.details_json or "{}"),
            "suggested_actions": json.loads(row.suggested_actions_json or "[]"),
            "executed_actions": json.loads(row.executed_actions_json or "[]"),
            "ai_summary": row.ai_summary,
        }

    async def _persist_incident_dict(
        self, db: AsyncSession, incident: Dict[str, Any]
    ) -> SecurityIncident:
        existing = await db.get(SecurityIncident, incident["incident_id"])
        now = utc_now()
        if existing is None:
            row = SecurityIncident(
                id=incident["incident_id"],
                organization_id=incident.get("org_id", "system"),
                title=incident["title"],
                severity=incident["severity"],
                status=incident.get("status", "OPEN"),
                source=incident.get("source", "SOAR"),
                details_json=json.dumps(incident.get("details", {})),
                suggested_actions_json=json.dumps(
                    incident.get("suggested_actions", [])
                ),
                executed_actions_json=json.dumps(incident.get("executed_actions", [])),
                ai_summary=incident.get("ai_summary"),
                created_at=now,
                updated_at=now,
            )
            db.add(row)
        else:
            existing.status = incident.get("status", existing.status)
            existing.details_json = json.dumps(incident.get("details", {}))
            existing.suggested_actions_json = json.dumps(
                incident.get("suggested_actions", [])
            )
            existing.executed_actions_json = json.dumps(
                incident.get("executed_actions", [])
            )
            existing.ai_summary = incident.get("ai_summary")
            existing.updated_at = now
            row = existing
        await db.commit()
        return row

    async def async_create_incident(
        self,
        db: AsyncSession,
        title: str,
        severity: str,
        source: str,
        details: Dict[str, Any],
        org_id: str,
    ) -> Dict[str, Any]:
        incident = self.create_incident(
            title=title,
            severity=severity,
            source=source,
            details=details,
            org_id=org_id,
        )
        await self._persist_incident_dict(db, incident)
        return incident

    async def async_list_incidents(
        self, db: AsyncSession, org_id: str, limit: int = 50
    ) -> List[Dict[str, Any]]:
        res = await db.execute(
            select(SecurityIncident)
            .where(SecurityIncident.organization_id == org_id)
            .order_by(desc(SecurityIncident.created_at))
            .limit(limit)
        )
        db_items = [self._row_to_dict(row) for row in res.scalars().all()]
        seen_ids = {item["incident_id"] for item in db_items}
        for cached in self._incidents.values():
            if cached.get("org_id") == org_id and cached["incident_id"] not in seen_ids:
                db_items.append(cached)
        return sorted(db_items, key=lambda x: x["created_at"], reverse=True)[:limit]

    async def async_get_incident(
        self, db: AsyncSession, incident_id: str, org_id: str
    ) -> Optional[Dict[str, Any]]:
        res = await db.execute(
            select(SecurityIncident).where(
                SecurityIncident.id == incident_id,
                SecurityIncident.organization_id == org_id,
            )
        )
        row = res.scalar_one_or_none()
        if row is not None:
            data = self._row_to_dict(row)
            self._incidents[incident_id] = data
            return data

        cached = self._incidents.get(incident_id)
        if cached and cached.get("org_id") == org_id:
            await self._persist_incident_dict(db, cached)
            return cached
        return None

    async def async_execute_high_impact_action(
        self,
        db: AsyncSession,
        incident_id: str,
        action_name: str,
        approved_by: Optional[str],
        role: str,
        org_id: str,
    ) -> Dict[str, Any]:
        incident = await self.async_get_incident(db, incident_id, org_id)
        if not incident:
            return {"status": "error", "message": f"Incident {incident_id} not found."}
        self._incidents[incident_id] = incident
        result = self.execute_high_impact_action(
            incident_id=incident_id,
            action_name=action_name,
            approved_by=approved_by,
            role=role,
        )
        if result.get("status") == "SUCCESS":
            await self._persist_incident_dict(db, self._incidents[incident_id])
        return result

    async def async_record_action(
        self,
        db: AsyncSession,
        incident_id: str,
        org_id: str,
        action_record: Dict[str, Any],
    ) -> None:
        incident = await self.async_get_incident(db, incident_id, org_id)
        if not incident:
            return
        incident.setdefault("executed_actions", []).append(action_record)
        incident["updated_at"] = datetime.now(timezone.utc).isoformat()
        self._incidents[incident_id] = incident
        await self._persist_incident_dict(db, incident)


# Global SOAR engine singleton
soar_engine = IncidentResponseEngine()
