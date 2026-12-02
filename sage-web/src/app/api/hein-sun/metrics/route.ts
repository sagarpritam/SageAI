import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/hein-sun/metrics`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '287',
      status: 'HEIN_SUN_TANGENT_ACTIVE',
      cones_count: 2,
      evaluations: 0,
      nominal_shield_pev: 8800000000000.0,
      fallback: true,
    });
  }
}
