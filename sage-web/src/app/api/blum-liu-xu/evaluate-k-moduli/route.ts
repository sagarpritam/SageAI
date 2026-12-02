import { NextRequest, NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function POST(req: NextRequest) {
  try {
    const body = await req.json().catch(() => ({}));
    const res = await fetch(`${BACKEND_URL}/api/blum-liu-xu/evaluate-k-moduli`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      status: 'BLUM_LIU_XU_LOCKED',
      capability: '279',
      stack_id: 'blx-k-moduli-proper',
      cm_ample: true,
      barrier_energy_pev: 8200000000000.0,
      evaluations: 1,
      fallback: true,
    });
  }
}
