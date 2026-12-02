import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/chen-donaldson-sun/ke-metrics`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '281',
      module: 'chen_donaldson_sun_kahler_shield',
      ke_metrics: [{ id: 'cds-ytd-conjecture-ke', name: 'Yau-Tian-Donaldson Kahler-Einstein Metric', cone_angle: 1.0, shield_energy_pev: 8350000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
