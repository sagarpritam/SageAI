import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles"
dest_root = r"C:\Users\pc\Downloads\SageAI"

files_to_mirror = [
    # Ledgers
    ("artifacts/infrastructure/lsm_spinon_ledger.json", "artifacts/infrastructure/lsm_spinon_ledger.json"),
    ("artifacts/security/jackiw_rebbi_ledger.json", "artifacts/security/jackiw_rebbi_ledger.json"),
    ("artifacts/finance/sen_entropy_ledger.json", "artifacts/finance/sen_entropy_ledger.json"),
    # Services
    ("app/services/infrastructure/lsm_spinon_bus.py", "app/services/infrastructure/lsm_spinon_bus.py"),
    ("app/services/security/jackiw_rebbi_sentinel.py", "app/services/security/jackiw_rebbi_sentinel.py"),
    ("app/services/finance/sen_entropy_dao.py", "app/services/finance/sen_entropy_dao.py"),
    # Routers & main
    ("app/routers/lsm_spinon_routes.py", "app/routers/lsm_spinon_routes.py"),
    ("app/routers/jackiw_rebbi_routes.py", "app/routers/jackiw_rebbi_routes.py"),
    ("app/routers/sen_entropy_routes.py", "app/routers/sen_entropy_routes.py"),
    ("app/main.py", "app/main.py"),
    # Tests
    ("tests/test_lsm_spinon.py", "tests/test_lsm_spinon.py"),
    ("tests/test_jackiw_rebbi.py", "tests/test_jackiw_rebbi.py"),
    ("tests/test_sen_entropy.py", "tests/test_sen_entropy.py"),
    # Sage-web Component & Playwright spec
    ("sage-web/src/components/GlobalScaleSyndicateStudio.tsx", "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"),
    ("sage-web/tests/global-scale-syndicate.spec.ts", "sage-web/tests/global-scale-syndicate.spec.ts"),
    # Next.js API Routes - LSM Spinon Bus
    ("sage-web/src/app/api/infrastructure/lsm-spinon-bus/telemetry/route.ts", "sage-web/src/app/api/infrastructure/lsm-spinon-bus/telemetry/route.ts"),
    ("sage-web/src/app/api/infrastructure/lsm-spinon-bus/channels/route.ts", "sage-web/src/app/api/infrastructure/lsm-spinon-bus/channels/route.ts"),
    ("sage-web/src/app/api/infrastructure/lsm-spinon-bus/modulate-spinon/route.ts", "sage-web/src/app/api/infrastructure/lsm-spinon-bus/modulate-spinon/route.ts"),
    # Next.js API Routes - Jackiw-Rebbi Sentinel
    ("sage-web/src/app/api/security/jackiw-rebbi-sentinel/posture/route.ts", "sage-web/src/app/api/security/jackiw-rebbi-sentinel/posture/route.ts"),
    ("sage-web/src/app/api/security/jackiw-rebbi-sentinel/sectors/route.ts", "sage-web/src/app/api/security/jackiw-rebbi-sentinel/sectors/route.ts"),
    ("sage-web/src/app/api/security/jackiw-rebbi-sentinel/clamp-soliton/route.ts", "sage-web/src/app/api/security/jackiw-rebbi-sentinel/clamp-soliton/route.ts"),
    # Next.js API Routes - Sen Entropy DAO
    ("sage-web/src/app/api/finance/sen-entropy-dao/summary/route.ts", "sage-web/src/app/api/finance/sen-entropy-dao/summary/route.ts"),
    ("sage-web/src/app/api/finance/sen-entropy-dao/vaults/route.ts", "sage-web/src/app/api/finance/sen-entropy-dao/vaults/route.ts"),
    ("sage-web/src/app/api/finance/sen-entropy-dao/stake/route.ts", "sage-web/src/app/api/finance/sen-entropy-dao/stake/route.ts"),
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
