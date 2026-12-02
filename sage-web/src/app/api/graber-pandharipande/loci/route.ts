import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/graber-pandharipande/loci`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '265',
      module: 'graber_pandharipande_localization_firewall',
      loci: [{ id: 'gp-torus-fixed-locus', name: 'Torus-Equivariant Virtual Localization', torus_rank: 4, firewall_energy_pev: 7150000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
