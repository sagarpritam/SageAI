import { NextRequest, NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function POST(req: NextRequest) {
  try {
    const body = await req.json().catch(() => ({}));
    const res = await fetch(`${BACKEND_URL}/api/behrend-fantechi/evaluate-virtual-cycle`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      status: 'BEHREND_FANTECHI_LOCKED',
      capability: '264',
      cone_id: 'bf-perfect-obstruction-theory',
      virtual_dimension: 0,
      barrier_energy_pev: 7075000000000.0,
      evaluations: 1,
      fallback: true,
    });
  }
}
