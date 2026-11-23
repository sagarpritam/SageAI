import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles"
dest_root = r"C:\Users\pc\Downloads\SageAI"

files_to_mirror = [
    # Ledgers
    ("artifacts/infrastructure/fukaya_category_ledger.json", "artifacts/infrastructure/fukaya_category_ledger.json"),
    ("artifacts/security/khovanov_homology_ledger.json", "artifacts/security/khovanov_homology_ledger.json"),
    ("artifacts/finance/donaldson_thomas_ledger.json", "artifacts/finance/donaldson_thomas_ledger.json"),
    # Services
    ("app/services/infrastructure/fukaya_category_bus.py", "app/services/infrastructure/fukaya_category_bus.py"),
    ("app/services/security/khovanov_homology_sentinel.py", "app/services/security/khovanov_homology_sentinel.py"),
    ("app/services/finance/donaldson_thomas_dao.py", "app/services/finance/donaldson_thomas_dao.py"),
    # Routers & main
    ("app/routers/fukaya_category_routes.py", "app/routers/fukaya_category_routes.py"),
    ("app/routers/khovanov_homology_routes.py", "app/routers/khovanov_homology_routes.py"),
    ("app/routers/donaldson_thomas_routes.py", "app/routers/donaldson_thomas_routes.py"),
    ("app/main.py", "app/main.py"),
    # Tests
    ("tests/test_fukaya_category.py", "tests/test_fukaya_category.py"),
    ("tests/test_khovanov_homology.py", "tests/test_khovanov_homology.py"),
    ("tests/test_donaldson_thomas.py", "tests/test_donaldson_thomas.py"),
    # Sage-web Component & Playwright spec
    ("sage-web/src/components/GlobalScaleSyndicateStudio.tsx", "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"),
    ("sage-web/tests/global-scale-syndicate.spec.ts", "sage-web/tests/global-scale-syndicate.spec.ts"),
    # Next.js API Routes - Fukaya Category Bus
    ("sage-web/src/app/api/infrastructure/fukaya-category-bus/telemetry/route.ts", "sage-web/src/app/api/infrastructure/fukaya-category-bus/telemetry/route.ts"),
    ("sage-web/src/app/api/infrastructure/fukaya-category-bus/channels/route.ts", "sage-web/src/app/api/infrastructure/fukaya-category-bus/channels/route.ts"),
    ("sage-web/src/app/api/infrastructure/fukaya-category-bus/modulate-fukaya/route.ts", "sage-web/src/app/api/infrastructure/fukaya-category-bus/modulate-fukaya/route.ts"),
    # Next.js API Routes - Khovanov Homology Sentinel
    ("sage-web/src/app/api/security/khovanov-homology-sentinel/posture/route.ts", "sage-web/src/app/api/security/khovanov-homology-sentinel/posture/route.ts"),
    ("sage-web/src/app/api/security/khovanov-homology-sentinel/sectors/route.ts", "sage-web/src/app/api/security/khovanov-homology-sentinel/sectors/route.ts"),
    ("sage-web/src/app/api/security/khovanov-homology-sentinel/clamp-khovanov/route.ts", "sage-web/src/app/api/security/khovanov-homology-sentinel/clamp-khovanov/route.ts"),
    # Next.js API Routes - Donaldson-Thomas DAO
    ("sage-web/src/app/api/finance/donaldson-thomas-dao/summary/route.ts", "sage-web/src/app/api/finance/donaldson-thomas-dao/summary/route.ts"),
    ("sage-web/src/app/api/finance/donaldson-thomas-dao/vaults/route.ts", "sage-web/src/app/api/finance/donaldson-thomas-dao/vaults/route.ts"),
    ("sage-web/src/app/api/finance/donaldson-thomas-dao/stake/route.ts", "sage-web/src/app/api/finance/donaldson-thomas-dao/stake/route.ts"),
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
