import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/planetary-jetstream-kite/kites`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      wave: '86',
      module: 'planetary_tropospheric_jetstream_kite_supergrid',
      kites: [{ id: 'jetstream-polar-front-north', name: 'Northern Polar-Front Jetstream Kite Wing', altitude_km: 10.5, output_gw: 6.44, status: 'ONLINE' }],
      nominal_baseload_gw: 12.68,
      fallback: true,
    });
  }
}
