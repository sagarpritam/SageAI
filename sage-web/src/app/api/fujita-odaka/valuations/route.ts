import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/fujita-odaka/valuations`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '278',
      module: 'fujita_odaka_delta_invariant_shield',
      valuations: [{ id: 'fo-delta-divisorial-val', name: 'Fujita-Odaka Valuative Delta(X) > 1', delta_score: 1.24, shield_energy_pev: 8125000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
