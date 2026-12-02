import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/donaldson-futaki/configs`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '280',
      module: 'donaldson_futaki_invariant_firewall',
      configs: [{ id: 'df-test-config-positive', name: 'Donaldson-Futaki DF(X, L) > 0', df_invariant: 0.42, firewall_energy_pev: 8275000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
