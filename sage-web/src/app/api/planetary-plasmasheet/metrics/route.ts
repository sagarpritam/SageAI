import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/planetary-plasmasheet/metrics`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      wave: '90',
      status: 'PLASMASHEET_SUPERGRID_ACTIVE',
      nodes_count: 2,
      nominal_baseload_gw: 13.0,
      dispatches: 0,
      fallback: true,
    });
  }
}
