import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/okounkov-pandharipande/correspondences`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '261',
      module: 'okounkov_pandharipande_gw_barrier',
      correspondences: [{ id: 'op-gw-hurwitz-p1', name: 'GW/Hurwitz Correspondence on P^1', virasoro_level: 24, barrier_energy_pev: 6850000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
