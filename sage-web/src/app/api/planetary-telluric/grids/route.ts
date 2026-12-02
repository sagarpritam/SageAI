import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/planetary-telluric/grids`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      wave: '80',
      module: 'planetary_magnetotelluric_telluric_current_supergrid',
      grids: [{ id: 'telluric-shield-craton-north', name: 'Laurentian Shield Telluric Induction Grid', conductivity_s_m: 0.14, output_gw: 6.2, status: 'ONLINE' }],
      nominal_baseload_gw: 12.2,
      fallback: true,
    });
  }
}
