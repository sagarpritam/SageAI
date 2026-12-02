import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/planetary-thermospheric-tidal/dynamos`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      wave: '88',
      module: 'planetary_thermospheric_tidal_dynamo_supergrid',
      dynamos: [{ id: 'thermo-tidal-diurnal-e-layer', name: 'Diurnal E-Layer Thermospheric Tidal Dynamo', altitude_km: 115.0, output_gw: 6.52, status: 'ONLINE' }],
      nominal_baseload_gw: 12.84,
      fallback: true,
    });
  }
}
