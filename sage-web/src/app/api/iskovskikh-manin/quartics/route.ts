import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/iskovskikh-manin/quartics`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '275',
      module: 'iskovskikh_manin_birational_rigidity_shield',
      quartics: [{ id: 'im-quartic-threefold-p4', name: 'Smooth Quartic Threefold V_4 subset P^4', multiplicity_bound: 4, shield_energy_pev: 7900000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
