import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/planetary-lyman-alpha/collectors`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      wave: '89',
      module: 'planetary_exospheric_lyman_alpha_supergrid',
      collectors: [{ id: 'lyman-alpha-geocorona-sunlit', name: 'Sunlit Geocorona 121.6 nm Lyman-Alpha Collector', altitude_km: 12000.0, output_gw: 6.56, status: 'ONLINE' }],
      nominal_baseload_gw: 12.92,
      fallback: true,
    });
  }
}
