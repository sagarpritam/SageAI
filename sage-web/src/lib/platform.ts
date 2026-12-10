export const PLATFORM_VERSION = "14.0.0";
export const PLATFORM_DEFAULT_SCOPE = "core-supported";
export const PLATFORM_CORE_WORKFLOW =
  "Verify Asset -> Scoped Scan -> Triage Evidence -> Advisory AutoFix -> Export Report";

// Legacy full-matrix metadata (applies ONLY when experimental/labs flags are opted in).
export const PLATFORM_MILESTONE =
  "Verified Defensive AppSec Workflow (Experimental Frontier Labs disabled by default)";
export const PLATFORM_WAVES_RANGE = "Experimental Opt-In (Waves 1-104)";
export const PLATFORM_CAPABILITIES_COUNT = 338;
export const PLATFORM_DASHBOARD_MODULES_COUNT = 431;
export const PLATFORM_FASTAPI_ROUTES_COUNT = 1547;
export const PLATFORM_NEXT_API_ROUTES_COUNT = 1974;

export const SITE_URL = (
  process.env.NEXT_PUBLIC_APP_URL || "https://sageai-security-platform.vercel.app"
).replace(/\/+$/, "");
