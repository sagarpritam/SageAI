import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/planetary-noctilucent-ice/capacitors`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      wave: '87',
      module: 'planetary_mesospheric_noctilucent_ice_capacitor_supergrid',
      capacitors: [{ id: 'nlc-arctic-mesopause', name: 'Arctic Mesopause Charged Ice-Crystal Capacitor', altitude_km: 83.0, output_gw: 6.48, status: 'ONLINE' }],
      nominal_baseload_gw: 12.76,
      fallback: true,
    });
  }
}
