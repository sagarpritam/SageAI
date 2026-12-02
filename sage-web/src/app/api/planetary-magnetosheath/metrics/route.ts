import { NextResponse } from "next/server";

const BACKEND = process.env.BACKEND_URL || process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

export async function GET() {
  const res = await fetch(`${BACKEND}/api/planetary-magnetosheath/metrics`, { cache: "no-store" });
  return NextResponse.json(await res.json(), { status: res.status });
}
