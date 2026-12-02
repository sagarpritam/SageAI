import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/campana-rc/metrics`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '273',
      status: 'CAMPANA_RC_ACTIVE',
      varieties_count: 2,
      evaluations: 0,
      nominal_barrier_pev: 7750000000000.0,
      fallback: true,
    });
  }
}
