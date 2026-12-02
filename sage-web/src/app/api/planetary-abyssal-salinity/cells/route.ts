import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/planetary-abyssal-salinity/cells`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      wave: '84',
      module: 'planetary_thermohaline_abyssal_salinity_supergrid',
      cells: [{ id: 'abyssal-nadw-osmotic', name: 'North Atlantic Deep Water Osmotic Gradient Cell', depth_m: 4200, output_gw: 6.36, status: 'ONLINE' }],
      nominal_baseload_gw: 12.52,
      fallback: true,
    });
  }
}
