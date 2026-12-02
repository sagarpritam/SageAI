import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/liu-xu-cubic/fourfolds`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '288',
      module: 'liu_xu_cubic_fourfold_barrier',
      fourfolds: [{ id: 'lx-cubic-fourfold-p5', name: 'Cubic Fourfold X_3 subset P^5 K-Moduli', git_quotient_matched: true, barrier_energy_pev: 8875000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
