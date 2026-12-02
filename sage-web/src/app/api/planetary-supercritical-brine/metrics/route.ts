import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/planetary-supercritical-brine/metrics`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      wave: '85',
      status: 'SUPERCRITICAL_BRINE_SUPERGRID_ACTIVE',
      wells_count: 2,
      nominal_baseload_gw: 12.6,
      dispatches: 0,
      fallback: true,
    });
  }
}
