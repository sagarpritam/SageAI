import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/li-xu-volume/cones`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '286',
      module: 'li_xu_normalized_volume_firewall',
      cones: [{ id: 'lx-normalized-volume-klt', name: 'Chi Li Normalized Volume vol_hat(v)', normalized_vol: 16.0, firewall_energy_pev: 8725000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
