import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/planetary-iar/resonators`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      wave: '79',
      module: 'planetary_ionospheric_alfven_resonator_supergrid',
      resonators: [
        {
          id: 'iar-f2-cavity-north',
          name: 'Northern F2-Layer Alfven Resonator Cavity',
          frequency_hz: 2.45,
          output_gw: 6.16,
          status: 'ONLINE',
        },
      ],
      nominal_baseload_gw: 12.12,
      fallback: true,
    });
  }
}
