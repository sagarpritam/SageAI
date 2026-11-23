import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles"
dest_root = r"C:\Users\pc\Downloads\SageAI"

files_to_mirror = [
    # Ledgers
    ("artifacts/infrastructure/morava_k_theory_ledger.json", "artifacts/infrastructure/morava_k_theory_ledger.json"),
    ("artifacts/security/aps_eta_ledger.json", "artifacts/security/aps_eta_ledger.json"),
    ("artifacts/finance/grothendieck_serre_ledger.json", "artifacts/finance/grothendieck_serre_ledger.json"),
    # Services
    ("app/services/infrastructure/morava_k_theory_bus.py", "app/services/infrastructure/morava_k_theory_bus.py"),
    ("app/services/security/aps_eta_sentinel.py", "app/services/security/aps_eta_sentinel.py"),
    ("app/services/finance/grothendieck_serre_dao.py", "app/services/finance/grothendieck_serre_dao.py"),
    # Routers & main
    ("app/routers/morava_k_theory_routes.py", "app/routers/morava_k_theory_routes.py"),
    ("app/routers/aps_eta_routes.py", "app/routers/aps_eta_routes.py"),
    ("app/routers/grothendieck_serre_routes.py", "app/routers/grothendieck_serre_routes.py"),
    ("app/main.py", "app/main.py"),
    # Tests
    ("tests/test_morava_k_theory.py", "tests/test_morava_k_theory.py"),
    ("tests/test_aps_eta.py", "tests/test_aps_eta.py"),
    ("tests/test_grothendieck_serre.py", "tests/test_grothendieck_serre.py"),
    # Sage-web Component & Playwright spec
    ("sage-web/src/components/GlobalScaleSyndicateStudio.tsx", "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"),
    ("sage-web/tests/global-scale-syndicate.spec.ts", "sage-web/tests/global-scale-syndicate.spec.ts"),
    # Next.js API Routes - Morava K-Theory Bus
    ("sage-web/src/app/api/infrastructure/morava-k-theory-bus/telemetry/route.ts", "sage-web/src/app/api/infrastructure/morava-k-theory-bus/telemetry/route.ts"),
    ("sage-web/src/app/api/infrastructure/morava-k-theory-bus/channels/route.ts", "sage-web/src/app/api/infrastructure/morava-k-theory-bus/channels/route.ts"),
    ("sage-web/src/app/api/infrastructure/morava-k-theory-bus/modulate-morava/route.ts", "sage-web/src/app/api/infrastructure/morava-k-theory-bus/modulate-morava/route.ts"),
    # Next.js API Routes - APS Eta Sentinel
    ("sage-web/src/app/api/security/aps-eta-sentinel/posture/route.ts", "sage-web/src/app/api/security/aps-eta-sentinel/posture/route.ts"),
    ("sage-web/src/app/api/security/aps-eta-sentinel/sectors/route.ts", "sage-web/src/app/api/security/aps-eta-sentinel/sectors/route.ts"),
    ("sage-web/src/app/api/security/aps-eta-sentinel/clamp-aps/route.ts", "sage-web/src/app/api/security/aps-eta-sentinel/clamp-aps/route.ts"),
    # Next.js API Routes - Grothendieck-Serre DAO
    ("sage-web/src/app/api/finance/grothendieck-serre-dao/summary/route.ts", "sage-web/src/app/api/finance/grothendieck-serre-dao/summary/route.ts"),
    ("sage-web/src/app/api/finance/grothendieck-serre-dao/vaults/route.ts", "sage-web/src/app/api/finance/grothendieck-serre-dao/vaults/route.ts"),
    ("sage-web/src/app/api/finance/grothendieck-serre-dao/stake/route.ts", "sage-web/src/app/api/finance/grothendieck-serre-dao/stake/route.ts"),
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
