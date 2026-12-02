import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/blum-liu-xu/stacks`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '279',
      module: 'blum_liu_xu_moduli_barrier',
      stacks: [{ id: 'blx-k-moduli-proper', name: 'Proper K-Moduli Space M^K_{n,v}', cm_ample: true, barrier_energy_pev: 8200000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
