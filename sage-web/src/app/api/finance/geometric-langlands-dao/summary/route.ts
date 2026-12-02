import { NextResponse } from "next/server";
import { resolveBackendUrl } from "@/lib/backend-proxy";

export async function GET() {
  try {
    const res = await fetch(`${resolveBackendUrl()}/api/finance/geometric-langlands-dao/summary`, {
      headers: { "Content-Type": "application/json" },
      cache: "no-store",
    });
    if (res.ok) {
      return NextResponse.json(await res.json());
    }
  } catch (err: unknown) {
    console.warn("Using fallback Geometric Langlands DAO summary:", err);
  }

  return NextResponse.json({
    dao_id: "LANGLANDS-AUTOMORPHIC-DAO-01",
    dao_name: "Geometric Langlands Automorphic Hecke Eigensheaf DAO",
    status: "ARBITRAGE_ACTIVE",
    total_staked_langlands_capital_quadrillion_usd: 1700.0,
    projected_annualized_yield_percent: 66.0,
    hecke_eigensheaf_convergence_percent: 99.99999,
    active_langlands_vaults: 4,
    timestamp: new Date().toISOString(),
  });
}
