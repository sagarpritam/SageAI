import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles"
dest_root = r"C:\Users\pc\Downloads\SageAI"

files_to_mirror = [
    # Ledgers
    ("artifacts/infrastructure/laughlin_quasiparticle_ledger.json", "artifacts/infrastructure/laughlin_quasiparticle_ledger.json"),
    ("artifacts/security/goldstone_wilczek_ledger.json", "artifacts/security/goldstone_wilczek_ledger.json"),
    ("artifacts/finance/mock_modular_ledger.json", "artifacts/finance/mock_modular_ledger.json"),
    # Services
    ("app/services/infrastructure/laughlin_quasiparticle_bus.py", "app/services/infrastructure/laughlin_quasiparticle_bus.py"),
    ("app/services/security/goldstone_wilczek_sentinel.py", "app/services/security/goldstone_wilczek_sentinel.py"),
    ("app/services/finance/mock_modular_dao.py", "app/services/finance/mock_modular_dao.py"),
    # Routers & main
    ("app/routers/laughlin_quasiparticle_routes.py", "app/routers/laughlin_quasiparticle_routes.py"),
    ("app/routers/goldstone_wilczek_routes.py", "app/routers/goldstone_wilczek_routes.py"),
    ("app/routers/mock_modular_routes.py", "app/routers/mock_modular_routes.py"),
    ("app/main.py", "app/main.py"),
    # Tests
    ("tests/test_laughlin_quasiparticle.py", "tests/test_laughlin_quasiparticle.py"),
    ("tests/test_goldstone_wilczek.py", "tests/test_goldstone_wilczek.py"),
    ("tests/test_mock_modular.py", "tests/test_mock_modular.py"),
    # Sage-web Component & Playwright spec
    ("sage-web/src/components/GlobalScaleSyndicateStudio.tsx", "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"),
    ("sage-web/tests/global-scale-syndicate.spec.ts", "sage-web/tests/global-scale-syndicate.spec.ts"),
    # Next.js API Routes - Laughlin Quasiparticle Bus
    ("sage-web/src/app/api/infrastructure/laughlin-quasiparticle-bus/telemetry/route.ts", "sage-web/src/app/api/infrastructure/laughlin-quasiparticle-bus/telemetry/route.ts"),
    ("sage-web/src/app/api/infrastructure/laughlin-quasiparticle-bus/channels/route.ts", "sage-web/src/app/api/infrastructure/laughlin-quasiparticle-bus/channels/route.ts"),
    ("sage-web/src/app/api/infrastructure/laughlin-quasiparticle-bus/modulate-laughlin/route.ts", "sage-web/src/app/api/infrastructure/laughlin-quasiparticle-bus/modulate-laughlin/route.ts"),
    # Next.js API Routes - Goldstone-Wilczek Sentinel
    ("sage-web/src/app/api/security/goldstone-wilczek-sentinel/posture/route.ts", "sage-web/src/app/api/security/goldstone-wilczek-sentinel/posture/route.ts"),
    ("sage-web/src/app/api/security/goldstone-wilczek-sentinel/sectors/route.ts", "sage-web/src/app/api/security/goldstone-wilczek-sentinel/sectors/route.ts"),
    ("sage-web/src/app/api/security/goldstone-wilczek-sentinel/clamp-baryon/route.ts", "sage-web/src/app/api/security/goldstone-wilczek-sentinel/clamp-baryon/route.ts"),
    # Next.js API Routes - Mock Modular DAO
    ("sage-web/src/app/api/finance/mock-modular-dao/summary/route.ts", "sage-web/src/app/api/finance/mock-modular-dao/summary/route.ts"),
    ("sage-web/src/app/api/finance/mock-modular-dao/vaults/route.ts", "sage-web/src/app/api/finance/mock-modular-dao/vaults/route.ts"),
    ("sage-web/src/app/api/finance/mock-modular-dao/stake/route.ts", "sage-web/src/app/api/finance/mock-modular-dao/stake/route.ts"),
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
