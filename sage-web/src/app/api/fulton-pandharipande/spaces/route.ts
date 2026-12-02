import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/fulton-pandharipande/spaces`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '266',
      module: 'fulton_pandharipande_maps_shield',
      spaces: [{ id: 'fp-m-bar-0-n-p3', name: 'Kontsevich Moduli M_bar_{0,n}(P^3, d)', degree: 5, shield_energy_pev: 7225000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
