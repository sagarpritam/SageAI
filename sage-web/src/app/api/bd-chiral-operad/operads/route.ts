import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/bd-chiral-operad/operads`, {
      cache: 'no-store',
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '255',
      module: 'beilinson_drinfeld_chiral_operad_barrier',
      operads: [
        {
          id: 'bd-ran-space-factorization',
          name: 'Ran Space Factorization Algebra',
          curve: 'Smooth Algebraic Curve X',
          operad_arity: 24,
          barrier_energy_pev: 6400000000000.0,
          status: 'ACTIVE',
        },
      ],
      total: 1,
      fallback: true,
    });
  }
}
