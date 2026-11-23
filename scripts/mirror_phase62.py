import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles"
dest_root = r"C:\Users\pc\Downloads\SageAI"

files_to_mirror = [
    # Ledgers
    ("artifacts/infrastructure/kitaev_honeycomb_ledger.json", "artifacts/infrastructure/kitaev_honeycomb_ledger.json"),
    ("artifacts/security/axion_wilczek_ledger.json", "artifacts/security/axion_wilczek_ledger.json"),
    ("artifacts/finance/vafa_witten_ledger.json", "artifacts/finance/vafa_witten_ledger.json"),
    # Services
    ("app/services/infrastructure/kitaev_honeycomb_bus.py", "app/services/infrastructure/kitaev_honeycomb_bus.py"),
    ("app/services/security/axion_wilczek_sentinel.py", "app/services/security/axion_wilczek_sentinel.py"),
    ("app/services/finance/vafa_witten_dao.py", "app/services/finance/vafa_witten_dao.py"),
    # Routers & main
    ("app/routers/kitaev_honeycomb_routes.py", "app/routers/kitaev_honeycomb_routes.py"),
    ("app/routers/axion_wilczek_routes.py", "app/routers/axion_wilczek_routes.py"),
    ("app/routers/vafa_witten_routes.py", "app/routers/vafa_witten_routes.py"),
    ("app/main.py", "app/main.py"),
    # Tests
    ("tests/test_kitaev_honeycomb.py", "tests/test_kitaev_honeycomb.py"),
    ("tests/test_axion_wilczek.py", "tests/test_axion_wilczek.py"),
    ("tests/test_vafa_witten.py", "tests/test_vafa_witten.py"),
    # Sage-web Component & Playwright spec
    ("sage-web/src/components/GlobalScaleSyndicateStudio.tsx", "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"),
    ("sage-web/tests/global-scale-syndicate.spec.ts", "sage-web/tests/global-scale-syndicate.spec.ts"),
    # Next.js API Routes - Kitaev Honeycomb Bus
    ("sage-web/src/app/api/infrastructure/kitaev-honeycomb-bus/telemetry/route.ts", "sage-web/src/app/api/infrastructure/kitaev-honeycomb-bus/telemetry/route.ts"),
    ("sage-web/src/app/api/infrastructure/kitaev-honeycomb-bus/channels/route.ts", "sage-web/src/app/api/infrastructure/kitaev-honeycomb-bus/channels/route.ts"),
    ("sage-web/src/app/api/infrastructure/kitaev-honeycomb-bus/modulate-kitaev/route.ts", "sage-web/src/app/api/infrastructure/kitaev-honeycomb-bus/modulate-kitaev/route.ts"),
    # Next.js API Routes - Axion Wilczek Sentinel
    ("sage-web/src/app/api/security/axion-wilczek-sentinel/posture/route.ts", "sage-web/src/app/api/security/axion-wilczek-sentinel/posture/route.ts"),
    ("sage-web/src/app/api/security/axion-wilczek-sentinel/sectors/route.ts", "sage-web/src/app/api/security/axion-wilczek-sentinel/sectors/route.ts"),
    ("sage-web/src/app/api/security/axion-wilczek-sentinel/clamp-axion/route.ts", "sage-web/src/app/api/security/axion-wilczek-sentinel/clamp-axion/route.ts"),
    # Next.js API Routes - Vafa-Witten DAO
    ("sage-web/src/app/api/finance/vafa-witten-dao/summary/route.ts", "sage-web/src/app/api/finance/vafa-witten-dao/summary/route.ts"),
    ("sage-web/src/app/api/finance/vafa-witten-dao/vaults/route.ts", "sage-web/src/app/api/finance/vafa-witten-dao/vaults/route.ts"),
    ("sage-web/src/app/api/finance/vafa-witten-dao/stake/route.ts", "sage-web/src/app/api/finance/vafa-witten-dao/stake/route.ts"),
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
