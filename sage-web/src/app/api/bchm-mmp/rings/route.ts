import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/bchm-mmp/rings`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '270',
      module: 'bchm_finite_generation_barrier',
      rings: [{ id: 'bchm-canonical-ring-r-x', name: 'BCHM Finitely Generated Canonical Ring R(X, K_X)', generators: 32, barrier_energy_pev: 7525000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
