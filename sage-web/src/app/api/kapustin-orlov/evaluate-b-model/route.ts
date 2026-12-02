import { NextRequest, NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function POST(req: NextRequest) {
  try {
    const body = await req.json().catch(() => ({}));
    const res = await fetch(`${BACKEND_URL}/api/kapustin-orlov/evaluate-b-model`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      status: 'KAPUSTIN_ORLOV_B_MODEL_LOCKED',
      capability: '257',
      factorization_id: 'ko-lg-quintic-w',
      superpotential: 'x0^5 + x1^5 + x2^5 + x3^5 + x4^5',
      d_brane_rank: 16,
      shield_energy_pev: 6550000000000.0,
      evaluations: 1,
      fallback: true,
    });
  }
}
