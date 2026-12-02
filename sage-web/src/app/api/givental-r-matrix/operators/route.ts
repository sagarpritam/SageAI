import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/givental-r-matrix/operators`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '259',
      module: 'givental_quantization_r_matrix_firewall',
      operators: [
        {
          id: 'givental-symplectic-loop-r',
          name: 'Givental Symplectic Loop-Space R-Matrix',
          loop_dimension: 64,
          ancestor_potential_locked: true,
          firewall_energy_pev: 6700000000000.0,
          status: 'ACTIVE',
        },
      ],
      total: 1,
      fallback: true,
    });
  }
}
