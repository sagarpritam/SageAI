import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/kollar-mori/contractions`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '269',
      module: 'kollar_mori_birational_shield',
      contractions: [{ id: 'km-mmp-extremal-ray', name: 'Cone Theorem Extremal Ray Contraction', nef_threshold: 1.0, shield_energy_pev: 7450000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
