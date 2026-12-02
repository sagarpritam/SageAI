import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/behrend-fantechi/cones`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '264',
      module: 'behrend_fantechi_virtual_cycle_barrier',
      cones: [{ id: 'bf-perfect-obstruction-theory', name: 'Perfect Obstruction Theory E^bullet -> L_X', virtual_dimension: 0, barrier_energy_pev: 7075000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
