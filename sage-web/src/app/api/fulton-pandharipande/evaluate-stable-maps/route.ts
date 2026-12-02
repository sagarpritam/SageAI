import { NextRequest, NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function POST(req: NextRequest) {
  try {
    const body = await req.json().catch(() => ({}));
    const res = await fetch(`${BACKEND_URL}/api/fulton-pandharipande/evaluate-stable-maps`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      status: 'FULTON_PANDHARIPANDE_LOCKED',
      capability: '266',
      space_id: 'fp-m-bar-0-n-p3',
      degree: 5,
      shield_energy_pev: 7225000000000.0,
      evaluations: 1,
      fallback: true,
    });
  }
}
