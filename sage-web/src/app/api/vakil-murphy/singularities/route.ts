import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/vakil-murphy/singularities`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '268',
      module: 'vakil_murphy_law_firewall',
      singularities: [{ id: 'vakil-hilbert-scheme-p4', name: 'Hilbert Scheme Singularity Containment', codimension: 12, firewall_energy_pev: 7375000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
