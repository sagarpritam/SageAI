import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/maulik-nekovar/vertices`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '262',
      module: 'maulik_nekovar_dt_pt_firewall',
      vertices: [{ id: 'mnop-dt-pt-calabi-yau', name: 'MNOP DT/PT Topological Vertex', partition_legs: 3, firewall_energy_pev: 6925000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
