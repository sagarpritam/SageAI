import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles"
dest_root = r"C:\Users\pc\Downloads\SageAI"

files_to_mirror = [
    # Ledgers
    ("artifacts/infrastructure/haag_kastler_ledger.json", "artifacts/infrastructure/haag_kastler_ledger.json"),
    ("artifacts/security/seiberg_witten_ledger.json", "artifacts/security/seiberg_witten_ledger.json"),
    ("artifacts/finance/nekrasov_instanton_ledger.json", "artifacts/finance/nekrasov_instanton_ledger.json"),
    # Services
    ("app/services/infrastructure/haag_kastler_bus.py", "app/services/infrastructure/haag_kastler_bus.py"),
    ("app/services/security/seiberg_witten_sentinel.py", "app/services/security/seiberg_witten_sentinel.py"),
    ("app/services/finance/nekrasov_instanton_dao.py", "app/services/finance/nekrasov_instanton_dao.py"),
    # Routers & main
    ("app/routers/haag_kastler_routes.py", "app/routers/haag_kastler_routes.py"),
    ("app/routers/seiberg_witten_routes.py", "app/routers/seiberg_witten_routes.py"),
    ("app/routers/nekrasov_instanton_routes.py", "app/routers/nekrasov_instanton_routes.py"),
    ("app/main.py", "app/main.py"),
    # Tests
    ("tests/test_haag_kastler.py", "tests/test_haag_kastler.py"),
    ("tests/test_seiberg_witten.py", "tests/test_seiberg_witten.py"),
    ("tests/test_nekrasov_instanton.py", "tests/test_nekrasov_instanton.py"),
    # Sage-web Component & Playwright spec
    ("sage-web/src/components/GlobalScaleSyndicateStudio.tsx", "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"),
    ("sage-web/tests/global-scale-syndicate.spec.ts", "sage-web/tests/global-scale-syndicate.spec.ts"),
    # Next.js API Routes - Haag-Kastler Net Bus
    ("sage-web/src/app/api/infrastructure/haag-kastler-bus/telemetry/route.ts", "sage-web/src/app/api/infrastructure/haag-kastler-bus/telemetry/route.ts"),
    ("sage-web/src/app/api/infrastructure/haag-kastler-bus/channels/route.ts", "sage-web/src/app/api/infrastructure/haag-kastler-bus/channels/route.ts"),
    ("sage-web/src/app/api/infrastructure/haag-kastler-bus/modulate-haag/route.ts", "sage-web/src/app/api/infrastructure/haag-kastler-bus/modulate-haag/route.ts"),
    # Next.js API Routes - Seiberg-Witten Sentinel
    ("sage-web/src/app/api/security/seiberg-witten-sentinel/posture/route.ts", "sage-web/src/app/api/security/seiberg-witten-sentinel/posture/route.ts"),
    ("sage-web/src/app/api/security/seiberg-witten-sentinel/sectors/route.ts", "sage-web/src/app/api/security/seiberg-witten-sentinel/sectors/route.ts"),
    ("sage-web/src/app/api/security/seiberg-witten-sentinel/clamp-monopole/route.ts", "sage-web/src/app/api/security/seiberg-witten-sentinel/clamp-monopole/route.ts"),
    # Next.js API Routes - Nekrasov Instanton DAO
    ("sage-web/src/app/api/finance/nekrasov-instanton-dao/summary/route.ts", "sage-web/src/app/api/finance/nekrasov-instanton-dao/summary/route.ts"),
    ("sage-web/src/app/api/finance/nekrasov-instanton-dao/vaults/route.ts", "sage-web/src/app/api/finance/nekrasov-instanton-dao/vaults/route.ts"),
    ("sage-web/src/app/api/finance/nekrasov-instanton-dao/stake/route.ts", "sage-web/src/app/api/finance/nekrasov-instanton-dao/stake/route.ts"),
]

mirrored = 0
for rel_src, rel_dst in files_to_mirror:
    s = os.path.join(src_root, rel_src)
    d = os.path.join(dest_root, rel_dst)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    shutil.copy2(s, d)
    mirrored += 1
    print(f"Mirrored: {rel_src} -> {rel_dst}")

print(f"Total files mirrored: {mirrored}")
