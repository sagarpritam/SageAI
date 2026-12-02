import { NextResponse } from "next/server";
import { proxyToBackend } from "@/lib/backend-proxy";
import { isStandaloneOfflineMode } from "@/lib/proxy-utils";

const OFFLINE_BENCHMARKS = {
  evaluated_at: "2026-12-02T00:00:00Z",
  summary: {
    total_cases: 12,
    precision: 1.0,
    recall: 1.0,
    f1_score: 1.0,
    mean_mttr_seconds: 0.12,
    patch_compile_pass_rate: 1.0,
  },
  suites: [
    { suite_name: "owasp_benchmark", total_cases: 5, precision: 1.0, recall: 1.0, f1_score: 1.0 },
    { suite_name: "owasp_juice_shop", total_cases: 5, precision: 1.0, recall: 1.0, f1_score: 1.0 },
    { suite_name: "swe_bench_security", total_cases: 2, precision: 1.0, recall: 1.0, f1_score: 1.0, patch_compile_pass_rate: 1.0 },
  ],
};

export async function GET() {
  if (isStandaloneOfflineMode()) {
    return NextResponse.json(OFFLINE_BENCHMARKS);
  }
  return proxyToBackend("/benchmarks/public", { method: "GET" });
}
