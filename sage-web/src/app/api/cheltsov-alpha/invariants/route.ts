import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/cheltsov-alpha/invariants`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '277',
      module: 'cheltsov_alpha_invariant_firewall',
      invariants: [{ id: 'cheltsov-tian-alpha-3fold', name: 'Tian Alpha-Invariant > n/(n+1) K-Stability', alpha_value: 0.81, firewall_energy_pev: 8050000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
