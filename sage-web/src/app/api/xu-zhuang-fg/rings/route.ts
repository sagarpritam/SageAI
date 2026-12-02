import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/xu-zhuang-fg/rings`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '291',
      module: 'xu_zhuang_finite_generation_barrier',
      rings: [{ id: 'xz-graded-ring-gr-v', name: 'Associated Graded Ring gr_v(R) Finite Generation', quasi_monomial: true, barrier_energy_pev: 9100000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
