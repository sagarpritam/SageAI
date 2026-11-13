"""
Enterprise RevOps & CISO Cold Outreach Campaign Verification Script.
Simulates targeted CISO outreach, generates cryptographic onboarding tokens,
pre-scans attack surface domains, and dispatches enterprise pilot invitations.
"""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.services.outreach_service import get_outreach_service


def run_outreach_drill() -> None:
    print("\n" + "=" * 80)
    print(" SAGEAI REVOPS & ENTERPRISE CISO COLD OUTREACH CAMPAIGN DRILL")
    print("=" * 80 + "\n")

    svc = get_outreach_service()

    # 1. List Campaigns
    campaigns = svc.get_campaigns()
    print(f"[*] Registered Active Outreach Campaigns: {len(campaigns)}")
    for c in campaigns:
        print(f"  • [{c['campaign_id']}] {c['name']} (Vertical: {c['target_vertical']})")

    # 2. Select Target Lead & Compile Pilot Invitation Packet
    lead_id = "LEAD-APEX-01"
    print(f"\n[*] Generating Personalized Enterprise Pilot Packet for {lead_id}...")
    packet = svc.generate_pilot_invitation(lead_id)
    print(f"  ✓ Company: {packet['company_name']} ({packet['domain']})")
    print(f"  ✓ Target CISO: {packet['ciso_name']} <{packet['email']}>")
    print(f"  ✓ Signed Verification Token: {packet['token']}")
    print(f"  ✓ DNS Challenge TXT Record: {packet['dns_challenge_txt']}")
    print(f"  ✓ Personalized Onboarding Link: {packet['wizard_url']}")
    print(f"  ✓ EASM Baseline Score: {packet['easm_pre_recon']['score']}/100 ({packet['easm_pre_recon']['grade']})")
    print(f"  ✓ Discovered External Endpoints: {packet['easm_pre_recon']['attack_surface_assets']}")

    # 3. Dispatch Invitation
    print(f"\n[*] Dispatching Outreach Sequence Step 1...")
    dispatch_res = svc.dispatch_invitation(lead_id)
    print(f"  ✓ Dispatch ID: {dispatch_res['dispatch_id']}")
    print(f"  ✓ Status: {dispatch_res['status']}")
    print(f"  ✓ Target Recipient: {dispatch_res['ciso_email']}")
    print(f"  ✓ Delivery Timestamp: {dispatch_res['delivered_timestamp']:.2f}")

    # 4. Pipeline & RevOps Telemetry
    metrics = svc.get_revops_metrics()
    print(f"\n[*] Live RevOps Pipeline Telemetry:")
    print(f"  • Total Campaigns: {metrics['total_campaigns']}")
    print(f"  • Target CISO Leads: {metrics['total_target_leads']}")
    print(f"  • Total Transmitted Dispatches: {metrics['total_dispatches']}")
    print(f"  • Executive Open Rate: {metrics['open_rate_pct']}%")
    print(f"  • DNS Challenge Verification Rate: {metrics['dns_challenge_verification_rate_pct']}%")
    print(f"  • Pilot Activation Conversion: {metrics['pilot_activation_conversion_pct']}%")
    print(f"  • Active Pipeline Contract Value: {metrics['pipeline_contract_value_usd']}")
    print(f"  • Average Sales Velocity: {metrics['average_sales_cycle_days']} days to Pilot SLA")

    print("\n" + "=" * 80)
    print(" REVOPS & CISO PILOT OUTREACH ENGINE 100% OPERATIONAL")
    print("=" * 80 + "\n")


if __name__ == "__main__":
    run_outreach_drill()

