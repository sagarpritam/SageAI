import { NextRequest, NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function POST(req: NextRequest) {
  try {
    const body = await req.json().catch(() => ({}));
    const res = await fetch(`${BACKEND_URL}/api/planetary-inner-core-rot/harvest-superrotation-power`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      status: 'INNER_CORE_ROT_POWER_DISPATCHED',
      wave: '82',
      nominal_baseload_gw: 12.36,
      dispatched_gw: 12.854,
      grid_stability_pct: 99.999,
      dispatches: 1,
      fallback: true,
    });
  }
}
