import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/planetary-polar-wind/arrays`, {
      cache: 'no-store',
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      wave: '78',
      module: 'planetary_polar_wind_outflow_supergrid',
      arrays: [
        {
          id: 'polar-wind-north-cap',
          name: 'Arctic Polar Cap Ambipolar Outflow Collector',
          altitude_km: 4200,
          ion_flux_m2_s: 2800000000000.0,
          output_gw: 6.12,
          status: 'ONLINE',
        },
      ],
      nominal_baseload_gw: 12.04,
      fallback: true,
    });
  }
}
