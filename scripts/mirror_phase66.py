import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles"
dest_root = r"C:\Users\pc\Downloads\SageAI"

files_to_mirror = [
    # Ledgers
    ("artifacts/infrastructure/voevodsky_slice_ledger.json", "artifacts/infrastructure/voevodsky_slice_ledger.json"),
    ("artifacts/security/connes_spectral_ledger.json", "artifacts/security/connes_spectral_ledger.json"),
    ("artifacts/finance/geometric_langlands_ledger.json", "artifacts/finance/geometric_langlands_ledger.json"),
    # Services
    ("app/services/infrastructure/voevodsky_slice_bus.py", "app/services/infrastructure/voevodsky_slice_bus.py"),
    ("app/services/security/connes_spectral_sentinel.py", "app/services/security/connes_spectral_sentinel.py"),
    ("app/services/finance/geometric_langlands_dao.py", "app/services/finance/geometric_langlands_dao.py"),
    # Routers & main
    ("app/routers/voevodsky_slice_routes.py", "app/routers/voevodsky_slice_routes.py"),
    ("app/routers/connes_spectral_routes.py", "app/routers/connes_spectral_routes.py"),
    ("app/routers/geometric_langlands_routes.py", "app/routers/geometric_langlands_routes.py"),
    ("app/main.py", "app/main.py"),
    # Tests
    ("tests/test_voevodsky_slice.py", "tests/test_voevodsky_slice.py"),
    ("tests/test_connes_spectral.py", "tests/test_connes_spectral.py"),
    ("tests/test_geometric_langlands.py", "tests/test_geometric_langlands.py"),
    # Sage-web Component & Playwright spec
    ("sage-web/src/components/GlobalScaleSyndicateStudio.tsx", "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"),
    ("sage-web/tests/global-scale-syndicate.spec.ts", "sage-web/tests/global-scale-syndicate.spec.ts"),
    # Next.js API Routes - Voevodsky Slice Bus
    ("sage-web/src/app/api/infrastructure/voevodsky-slice-bus/telemetry/route.ts", "sage-web/src/app/api/infrastructure/voevodsky-slice-bus/telemetry/route.ts"),
    ("sage-web/src/app/api/infrastructure/voevodsky-slice-bus/channels/route.ts", "sage-web/src/app/api/infrastructure/voevodsky-slice-bus/channels/route.ts"),
    ("sage-web/src/app/api/infrastructure/voevodsky-slice-bus/modulate-slice/route.ts", "sage-web/src/app/api/infrastructure/voevodsky-slice-bus/modulate-slice/route.ts"),
    # Next.js API Routes - Connes Spectral Sentinel
    ("sage-web/src/app/api/security/connes-spectral-sentinel/posture/route.ts", "sage-web/src/app/api/security/connes-spectral-sentinel/posture/route.ts"),
    ("sage-web/src/app/api/security/connes-spectral-sentinel/sectors/route.ts", "sage-web/src/app/api/security/connes-spectral-sentinel/sectors/route.ts"),
    ("sage-web/src/app/api/security/connes-spectral-sentinel/clamp-connes/route.ts", "sage-web/src/app/api/security/connes-spectral-sentinel/clamp-connes/route.ts"),
    # Next.js API Routes - Geometric Langlands DAO
    ("sage-web/src/app/api/finance/geometric-langlands-dao/summary/route.ts", "sage-web/src/app/api/finance/geometric-langlands-dao/summary/route.ts"),
    ("sage-web/src/app/api/finance/geometric-langlands-dao/vaults/route.ts", "sage-web/src/app/api/finance/geometric-langlands-dao/vaults/route.ts"),
    ("sage-web/src/app/api/finance/geometric-langlands-dao/stake/route.ts", "sage-web/src/app/api/finance/geometric-langlands-dao/stake/route.ts"),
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
