import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/dubrovin-frobenius/manifolds`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '260',
      module: 'dubrovin_frobenius_manifold_shield',
      manifolds: [{ id: 'dubrovin-wdvv-an', name: 'A_n Hurwitz-Frobenius Manifold', rank: 16, wdvv_associative: true, shield_energy_pev: 6775000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
