import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles"
dest_root = r"C:\Users\pc\Downloads\SageAI"

files_to_mirror = [
    # Ledgers
    ("artifacts/infrastructure/spinor_bec_ledger.json", "artifacts/infrastructure/spinor_bec_ledger.json"),
    ("artifacts/security/witten_dyon_ledger.json", "artifacts/security/witten_dyon_ledger.json"),
    ("artifacts/finance/modave_attractor_ledger.json", "artifacts/finance/modave_attractor_ledger.json"),
    # Services
    ("app/services/infrastructure/spinor_bec_bus.py", "app/services/infrastructure/spinor_bec_bus.py"),
    ("app/services/security/witten_dyon_sentinel.py", "app/services/security/witten_dyon_sentinel.py"),
    ("app/services/finance/modave_attractor_dao.py", "app/services/finance/modave_attractor_dao.py"),
    # Routers & main
    ("app/routers/spinor_bec_routes.py", "app/routers/spinor_bec_routes.py"),
    ("app/routers/witten_dyon_routes.py", "app/routers/witten_dyon_routes.py"),
    ("app/routers/modave_attractor_routes.py", "app/routers/modave_attractor_routes.py"),
    ("app/main.py", "app/main.py"),
    # Tests
    ("tests/test_spinor_bec.py", "tests/test_spinor_bec.py"),
    ("tests/test_witten_dyon.py", "tests/test_witten_dyon.py"),
    ("tests/test_modave_attractor.py", "tests/test_modave_attractor.py"),
    # Sage-web Component & Playwright spec
    ("sage-web/src/components/GlobalScaleSyndicateStudio.tsx", "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"),
    ("sage-web/tests/global-scale-syndicate.spec.ts", "sage-web/tests/global-scale-syndicate.spec.ts"),
    # Next.js API Routes - Spinor BEC
    ("sage-web/src/app/api/infrastructure/spinor-bec-magnon/telemetry/route.ts", "sage-web/src/app/api/infrastructure/spinor-bec-magnon/telemetry/route.ts"),
    ("sage-web/src/app/api/infrastructure/spinor-bec-magnon/channels/route.ts", "sage-web/src/app/api/infrastructure/spinor-bec-magnon/channels/route.ts"),
    ("sage-web/src/app/api/infrastructure/spinor-bec-magnon/modulate-magnon/route.ts", "sage-web/src/app/api/infrastructure/spinor-bec-magnon/modulate-magnon/route.ts"),
    # Next.js API Routes - Witten Dyon
    ("sage-web/src/app/api/security/witten-dyon-sentinel/posture/route.ts", "sage-web/src/app/api/security/witten-dyon-sentinel/posture/route.ts"),
    ("sage-web/src/app/api/security/witten-dyon-sentinel/sectors/route.ts", "sage-web/src/app/api/security/witten-dyon-sentinel/sectors/route.ts"),
    ("sage-web/src/app/api/security/witten-dyon-sentinel/clamp-dyon/route.ts", "sage-web/src/app/api/security/witten-dyon-sentinel/clamp-dyon/route.ts"),
    # Next.js API Routes - Modave Attractor
    ("sage-web/src/app/api/finance/modave-attractor-dao/summary/route.ts", "sage-web/src/app/api/finance/modave-attractor-dao/summary/route.ts"),
    ("sage-web/src/app/api/finance/modave-attractor-dao/vaults/route.ts", "sage-web/src/app/api/finance/modave-attractor-dao/vaults/route.ts"),
    ("sage-web/src/app/api/finance/modave-attractor-dao/stake/route.ts", "sage-web/src/app/api/finance/modave-attractor-dao/stake/route.ts"),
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
