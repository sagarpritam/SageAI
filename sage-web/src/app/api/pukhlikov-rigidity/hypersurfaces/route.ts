import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/pukhlikov-rigidity/hypersurfaces`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '276',
      module: 'pukhlikov_superrigidity_barrier',
      hypersurfaces: [{ id: 'pukhlikov-fano-v-n-pn', name: 'Fano Hypersurface V_n subset P^n (n >= 4)', dimension: 5, barrier_energy_pev: 7975000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
