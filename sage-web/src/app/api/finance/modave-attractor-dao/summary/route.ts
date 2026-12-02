import { NextResponse } from "next/server";
import { resolveBackendUrl } from "@/lib/backend-proxy";

export async function GET() {
  try {
    const res = await fetch(`${resolveBackendUrl()}/api/finance/modave-attractor-dao/summary`);
    if (!res.ok) throw new Error("Backend response error");
    const data = await res.json();
    return NextResponse.json(data);
  } catch (err: unknown) {
    console.warn("Using fallback Modave Attractor DAO summary:", err);
    return NextResponse.json({
      dao_id: "MODAVE-ATTRACTOR-DAO-01",
      attractor_formula: "NABLA_I_ABS_Z_SQ_EQ_0_HORIZON_MODULI_STABILIZATION",
      supergravity_regime: "N_EQ_2_D_EQ_4_CALABI_YAU_SPECIAL_GEOMETRY",
      total_staked_attractor_capital_quadrillion_usd: 1300.0,
      projected_annualized_yield_percent: 50.0,
      status: "MODAVE_ATTRACTOR_DAO_ACTIVE",
      active_attractor_vaults: 4,
    });
  }
}
