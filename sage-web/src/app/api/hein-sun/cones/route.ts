import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/hein-sun/cones`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '287',
      module: 'hein_sun_tangent_cone_shield',
      cones: [{ id: 'hs-two-step-tangent', name: 'Hein-Sun Two-Step Degeneration W -> C', cone_uniqueness: true, shield_energy_pev: 8800000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
