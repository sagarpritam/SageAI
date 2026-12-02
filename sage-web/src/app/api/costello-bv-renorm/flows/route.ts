import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/costello-bv-renorm/flows`, {
      cache: 'no-store',
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '256',
      module: 'costello_renormalization_bv_firewall',
      flows: [
        {
          id: 'costello-bv-ym-4d',
          name: '4D Yang-Mills Effective BV Action',
          cutoff_scale_l: 1e-18,
          quantum_master_eq_residual: 0.0,
          firewall_energy_pev: 6475000000000.0,
          status: 'ACTIVE',
        },
      ],
      total: 1,
      fallback: true,
    });
  }
}
