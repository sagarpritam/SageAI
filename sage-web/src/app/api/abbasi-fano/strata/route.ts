import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/abbasi-fano/strata`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '289',
      module: 'abbasi_fano_birational_firewall',
      strata: [{ id: 'akx-fano-k-poly', name: 'K-Polystable Fano Variety Stratum', reductive_aut: true, firewall_energy_pev: 8950000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
