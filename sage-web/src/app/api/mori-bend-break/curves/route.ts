import { NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export async function GET() {
  try {
    const res = await fetch(`${BACKEND_URL}/api/mori-bend-break/curves`, { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return NextResponse.json(await res.json());
  } catch (_err: unknown) {
    return NextResponse.json({
      capability: '272',
      module: 'mori_bend_and_break_shield',
      curves: [{ id: 'mori-bend-break-char-p', name: 'Mori Char-p Bend-and-Break Rational Curve', anticanonical_deg: 4, shield_energy_pev: 7675000000000.0, status: 'ACTIVE' }],
      total: 1,
      fallback: true,
    });
  }
}
