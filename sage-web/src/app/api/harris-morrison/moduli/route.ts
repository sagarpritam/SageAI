import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/harris-morrison/moduli`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '267',
      module: 'harris_morrison_moduli_barrier',
      moduli: [{ id: 'hm-mg-general-type', name: 'Deligne-Mumford M_bar_g (g >= 24)', genus: 24, barrier_energy_pev: 7300000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
