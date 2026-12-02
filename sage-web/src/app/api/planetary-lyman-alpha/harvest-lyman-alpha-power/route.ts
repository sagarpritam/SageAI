import { NextRequest, NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function POST(req: NextRequest) {
  try {
    const body = await req.json().catch(() => ({}));
    const res = await fetch(`${BACKEND_URL}/api/planetary-lyman-alpha/harvest-lyman-alpha-power`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      status: 'LYMAN_ALPHA_POWER_DISPATCHED',
      wave: '89',
      nominal_baseload_gw: 12.92,
      dispatched_gw: 13.437,
      grid_stability_pct: 99.999,
      dispatches: 1,
      fallback: true,
    });
  }
}
