import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/fulton-pandharipande/metrics`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '266',
      status: 'FULTON_PANDHARIPANDE_ACTIVE',
      spaces_count: 2,
      evaluations: 0,
      nominal_shield_pev: 7225000000000.0,
      fallback: true,
    });
  }
}
