import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/planetary-cmb-coupling/couplers`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      wave: '81',
      module: 'planetary_geodynamo_core_mantle_coupling_supergrid',
      couplers: [{ id: 'cmb-d-double-prime-pacific', name: 'Pacific LLSVP Core-Mantle Boundary Coupler', depth_km: 2891, output_gw: 6.24, status: 'ONLINE' }],
      nominal_baseload_gw: 12.28,
      fallback: true,
    });
  }
}
