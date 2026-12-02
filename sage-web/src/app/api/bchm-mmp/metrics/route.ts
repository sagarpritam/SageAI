import { NextResponse } from "next/server";

const BACKEND =
  process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

export async function GET() {
  try {
    const res = await fetch(`${BACKEND}/api/bchm-mmp/metrics`, { cache: "no-store" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch {
    return NextResponse.json({
      capability: "270",
      status: "BCHM_FINITE_GEN_ACTIVE",
      rings_count: 2,
      total_runs: 3,
      terminated_runs: 3,
      evaluations: 0,
      nominal_barrier_pev: 7525000000000.0,
      fallback: true,
    });
  }
}
