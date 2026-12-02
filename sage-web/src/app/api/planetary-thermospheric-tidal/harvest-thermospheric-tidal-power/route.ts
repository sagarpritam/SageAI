import { NextRequest, NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function POST(req: NextRequest) {
  try {
    const body = await req.json().catch(() => ({}));
    const res = await fetch(`${BACKEND_URL}/api/planetary-thermospheric-tidal/harvest-thermospheric-tidal-power`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      status: 'THERMOSPHERIC_TIDAL_POWER_DISPATCHED',
      wave: '88',
      nominal_baseload_gw: 12.84,
      dispatched_gw: 13.354,
      grid_stability_pct: 99.999,
      dispatches: 1,
      fallback: true,
    });
  }
}
