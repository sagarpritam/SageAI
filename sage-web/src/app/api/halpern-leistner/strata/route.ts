import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/halpern-leistner/strata`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '292',
      module: 'halpern_leistner_theta_stratification_firewall',
      strata: [{ id: 'hl-theta-stratification', name: 'Halpern-Leistner Theta-Stratification', kempf_ness_depth: 8, firewall_energy_pev: 9175000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
