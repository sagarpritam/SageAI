import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/bbj-variational/potentials`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '283',
      module: 'berman_boucksom_jonsson_firewall',
      potentials: [{ id: 'bbj-berkovich-na-mabuchi', name: 'Berkovich Non-Archimedean Mabuchi Functional', entropy_bound: 0.78, firewall_energy_pev: 8500000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
