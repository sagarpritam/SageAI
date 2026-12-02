import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/chiral-de-rham/metrics`, {
      cache: 'no-store',
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '254',
      status: 'CHIRAL_DE_RHAM_ACTIVE',
      sheaves_count: 3,
      evaluations: 0,
      nominal_shield_pev: 6325000000000.0,
      fallback: true,
    });
  }
}
