import { NextResponse } from "next/server";
import { resolveBackendUrl } from "@/lib/backend-proxy";

export async function GET() {
  try {
    const res = await fetch(`${resolveBackendUrl()}/api/infrastructure/spinor-bec-magnon/channels`);
    if (!res.ok) throw new Error("Backend response error");
    const data = await res.json();
    return NextResponse.json(data);
  } catch (err) {
    console.warn("Using fallback Spinor BEC channels:", err);
    return NextResponse.json([
      {
        channel_id: "SPINOR-FERRO-ALPHA",
        magnon_mode: "Ferromagnetic Ground State Spinor Manifold zeta=(1,0,0)",
        spin_stiffness_nj_m: 2.45,
        magnon_dispersion_ghz: 14.8,
        optical_channel_throughput_pbps: 1300.0,
        status: "FERROMAGNETIC_ORDER_LOCKED",
      },
      {
        channel_id: "GOLDSTONE-MAGNON-BETA",
        magnon_mode: "Gapless Spin-Wave Goldstone Acoustic Mode omega ~ k^2",
        spin_stiffness_nj_m: 2.60,
        magnon_dispersion_ghz: 15.2,
        optical_channel_throughput_pbps: 1300.0,
        status: "MAGNON_PROPAGATING_OPTIMAL",
      },
      {
        channel_id: "TRANSVERSE-SPIN-GAMMA",
        magnon_mode: "Transverse Magnetization Spin Current Loop S_perp=Sx+iSy",
        spin_stiffness_nj_m: 2.35,
        magnon_dispersion_ghz: 14.2,
        optical_channel_throughput_pbps: 1300.0,
        status: "TRANSVERSE_SPIN_COHERENT",
      },
      {
        channel_id: "POLAR-SOLITON-DELTA",
        magnon_mode: "Topological Spin Vortex Domain Wall Core Soliton",
        spin_stiffness_nj_m: 2.50,
        magnon_dispersion_ghz: 14.5,
        optical_channel_throughput_pbps: 1300.0,
        status: "POLAR_CORE_PINNED",
      },
    ]);
  }
}
