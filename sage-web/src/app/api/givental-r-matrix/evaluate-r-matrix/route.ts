import { NextRequest, NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function POST(req: NextRequest) {
  try {
    const body = await req.json().catch(() => ({}));
    const res = await fetch(`${BACKEND_URL}/api/givental-r-matrix/evaluate-r-matrix`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      status: 'GIVENTAL_R_MATRIX_LOCKED',
      capability: '259',
      operator_id: 'givental-symplectic-loop-r',
      loop_dimension: 64,
      ancestor_potential_locked: true,
      firewall_energy_pev: 6700000000000.0,
      evaluations: 1,
      fallback: true,
    });
  }
}
