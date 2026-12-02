import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/kawamata-klt/pairs`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '271',
      module: 'kawamata_log_discrepancy_firewall',
      pairs: [{ id: 'kawamata-klt-pair', name: 'Kawamata Log Terminal (klt) Pair (X, Delta)', mld_bound: 0.25, firewall_energy_pev: 7600000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
