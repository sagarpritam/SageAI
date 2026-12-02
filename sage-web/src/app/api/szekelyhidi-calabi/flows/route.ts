import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/szekelyhidi-calabi/flows`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '284',
      module: 'szekelyhidi_calabi_flow_shield',
      flows: [{ id: 'sc-calabi-flow-cscK', name: 'Calabi Flow to cscK Metric', scalar_curvature: 1.0, shield_energy_pev: 8575000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
