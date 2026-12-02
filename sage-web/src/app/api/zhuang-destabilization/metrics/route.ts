import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/zhuang-destabilization/metrics`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '290',
      status: 'ZHUANG_DESTABILIZATION_ACTIVE',
      valuations_count: 2,
      evaluations: 0,
      nominal_shield_pev: 9025000000000.0,
      fallback: true,
    });
  }
}
