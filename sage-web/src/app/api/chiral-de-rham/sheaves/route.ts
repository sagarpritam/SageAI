import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/chiral-de-rham/sheaves`, {
      cache: 'no-store',
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '254',
      module: 'chiral_de_rham_sheaf_shield',
      sheaves: [
        {
          id: 'cdr-calabi-yau-cy3',
          name: 'Chiral de Rham Complex Omega_ch(CY3)',
          manifold: 'Calabi-Yau 3-Fold Quintic',
          n2_superconformal_charge: 9.0,
          shield_energy_pev: 6325000000000.0,
          status: 'ACTIVE',
        },
      ],
      total: 1,
      fallback: true,
    });
  }
}
