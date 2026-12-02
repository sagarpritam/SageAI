import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/tian-mabuchi/functionals`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '282',
      module: 'tian_mabuchi_k_energy_barrier',
      functionals: [{ id: 'tm-mabuchi-k-energy', name: 'Mabuchi K-Energy Properness', coercive_slope: 0.92, barrier_energy_pev: 8425000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
