import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/planetary-plasmasheet/nodes`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      wave: '90',
      module: 'planetary_magnetospheric_plasmasheet_reconnection_supergrid',
      nodes: [{ id: 'plasmasheet-x-line-dawn', name: 'Dawn-Sector Plasmasheet X-Line Reconnection Node', distance_re: 18.0, output_gw: 6.6, status: 'ONLINE' }],
      nominal_baseload_gw: 13.0,
      fallback: true,
    });
  }
}
