import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/paul-tian-cm/discriminants`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '285',
      module: 'paul_tian_cm_stability_barrier',
      discriminants: [{ id: 'pt-cm-hyperdiscriminant', name: 'Paul-Tian CM Hyperdiscriminant Stability', cm_weight: 2.4, barrier_energy_pev: 8650000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
