import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/campana-rc/varieties`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '273',
      module: 'campana_rational_connected_barrier',
      varieties: [{ id: 'campana-kmm-rc-fibration', name: 'MRC (Maximally Rationally Connected) Quotient', rc_dimension: 5, barrier_energy_pev: 7750000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
