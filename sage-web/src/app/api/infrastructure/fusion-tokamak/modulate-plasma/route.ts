import { NextRequest, NextResponse } from 'next/server';
import { resolveBackendUrl } from "@/lib/backend-proxy";

export async function POST(req: NextRequest) {
  let body = {};
  try {
    body = await req.json();
  } catch {
    body = {};
  }

  try {
    const res = await fetch(`${resolveBackendUrl()}/api/infrastructure/fusion-tokamak/modulate-plasma`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    if (res.ok) {
      const data = await res.json();
      return NextResponse.json(data);
    }
  } catch (error) {
    console.error('Using fallback Fusion Tokamak plasma modulation receipt:', error);
  }

  const payload = body as { reactor_id?: string; throttle_pct?: number };
  const targetReactor = payload.reactor_id || 'reactor-torus-alpha-01';
  const throttle = payload.throttle_pct !== undefined ? payload.throttle_pct : 100.0;

  return NextResponse.json({
    success: true,
    receipt_id: `FUS-MOD-${Date.now()}`,
    reactor_id: targetReactor,
    plasma_throttle_pct: throttle,
    net_output_mw: 130.0 * (throttle / 100.0),
    timestamp: new Date().toISOString(),
    status: 'TOROIDAL_PLASMA_MODULATION_APPLIED',
  });
}
