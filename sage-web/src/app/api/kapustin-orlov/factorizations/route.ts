import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/kapustin-orlov/factorizations`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '257',
      module: 'kapustin_orlov_b_model_shield',
      factorizations: [
        {
          id: 'ko-lg-quintic-w',
          name: 'Landau-Ginzburg Matrix Factorization W(x)',
          superpotential: 'x0^5 + x1^5 + x2^5 + x3^5 + x4^5',
          d_brane_rank: 16,
          shield_energy_pev: 6550000000000.0,
          status: 'ACTIVE',
        },
      ],
      total: 1,
      fallback: true,
    });
  }
}
