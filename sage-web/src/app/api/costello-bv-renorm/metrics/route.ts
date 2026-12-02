import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/costello-bv-renorm/metrics`, {
      cache: 'no-store',
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '256',
      status: 'COSTELLO_BV_RENORM_ACTIVE',
      flows_count: 3,
      evaluations: 0,
      nominal_firewall_pev: 6475000000000.0,
      fallback: true,
    });
  }
}
