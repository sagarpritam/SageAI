import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/planetary-inner-core-rot/rotors`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      wave: '82',
      module: 'planetary_inner_core_differential_superrotation_supergrid',
      rotors: [{ id: 'icb-superrotation-east', name: 'Inner Core Boundary Eastward Superrotation Harvester', depth_km: 5150, output_gw: 6.28, status: 'ONLINE' }],
      nominal_baseload_gw: 12.36,
      fallback: true,
    });
  }
}
