import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/teleman-cohft/cohfts`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '258',
      module: 'teleman_cohft_reconstruction_barrier',
      cohfts: [
        {
          id: 'teleman-semisimple-quantum-k',
          name: 'Semisimple Frobenius Manifold CohFT',
          genus_bound: 12,
          r_matrix_calibrated: true,
          barrier_energy_pev: 6625000000000.0,
          status: 'ACTIVE',
        },
      ],
      total: 1,
      fallback: true,
    });
  }
}
