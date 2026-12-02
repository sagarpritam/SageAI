import { NextResponse } from "next/server";

const BACKEND =
  process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

export async function GET() {
  try {
    const res = await fetch(`${BACKEND}/api/iskovskikh-manin/metrics`, { cache: "no-store" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch {
    return NextResponse.json({
      capability: "275",
      status: "ISKOVSKIKH_MANIN_ACTIVE",
      quartics_count: 2,
      total_quartics: 3,
      non_rational_quartics: 3,
      evaluations: 0,
      nominal_shield_pev: 7900000000000.0,
      fallback: true,
    });
  }
}
