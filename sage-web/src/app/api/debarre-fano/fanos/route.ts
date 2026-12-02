import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/debarre-fano/fanos`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '274',
      module: 'debarre_fano_index_firewall',
      fanos: [{ id: 'debarre-fano-index-n', name: 'Kobayashi-Ochiai Fano Index Bound', fano_index: 4, firewall_energy_pev: 7825000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
