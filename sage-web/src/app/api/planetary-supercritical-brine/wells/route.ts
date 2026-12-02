import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/planetary-supercritical-brine/wells`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      wave: '85',
      module: 'planetary_geothermal_supercritical_brine_supergrid',
      wells: [{ id: 'sc-brine-reykjanes-deep', name: 'Reykjanes Magma-Proximal Supercritical Well', temp_c: 485.0, output_gw: 6.4, status: 'ONLINE' }],
      nominal_baseload_gw: 12.6,
      fallback: true,
    });
  }
}
