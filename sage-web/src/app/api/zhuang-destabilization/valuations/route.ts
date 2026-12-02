import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/zhuang-destabilization/valuations`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '290',
      module: 'zhuang_optimal_destabilization_shield',
      valuations: [{ id: 'zhuang-equivariant-delta', name: 'Zhuang Equivariant Delta_G(X) Criterion', equivariant_bound: 1.18, shield_energy_pev: 9025000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
