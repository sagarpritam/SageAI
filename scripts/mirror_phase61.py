import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles"
dest_root = r"C:\Users\pc\Downloads\SageAI"

files_to_mirror = [
    # Ledgers
    ("artifacts/infrastructure/moore_read_ledger.json", "artifacts/infrastructure/moore_read_ledger.json"),
    ("artifacts/security/tknn_chern_ledger.json", "artifacts/security/tknn_chern_ledger.json"),
    ("artifacts/finance/osv_topological_ledger.json", "artifacts/finance/osv_topological_ledger.json"),
    # Services
    ("app/services/infrastructure/moore_read_bus.py", "app/services/infrastructure/moore_read_bus.py"),
    ("app/services/security/tknn_chern_sentinel.py", "app/services/security/tknn_chern_sentinel.py"),
    ("app/services/finance/osv_topological_dao.py", "app/services/finance/osv_topological_dao.py"),
    # Routers & main
    ("app/routers/moore_read_routes.py", "app/routers/moore_read_routes.py"),
    ("app/routers/tknn_chern_routes.py", "app/routers/tknn_chern_routes.py"),
    ("app/routers/osv_topological_routes.py", "app/routers/osv_topological_routes.py"),
    ("app/main.py", "app/main.py"),
    # Tests
    ("tests/test_moore_read.py", "tests/test_moore_read.py"),
    ("tests/test_tknn_chern.py", "tests/test_tknn_chern.py"),
    ("tests/test_osv_topological.py", "tests/test_osv_topological.py"),
    # Sage-web Component & Playwright spec
    ("sage-web/src/components/GlobalScaleSyndicateStudio.tsx", "sage-web/src/components/GlobalScaleSyndicateStudio.tsx"),
    ("sage-web/tests/global-scale-syndicate.spec.ts", "sage-web/tests/global-scale-syndicate.spec.ts"),
    # Next.js API Routes - Moore-Read Pfaffian Bus
    ("sage-web/src/app/api/infrastructure/moore-read-pfaffian/telemetry/route.ts", "sage-web/src/app/api/infrastructure/moore-read-pfaffian/telemetry/route.ts"),
    ("sage-web/src/app/api/infrastructure/moore-read-pfaffian/channels/route.ts", "sage-web/src/app/api/infrastructure/moore-read-pfaffian/channels/route.ts"),
    ("sage-web/src/app/api/infrastructure/moore-read-pfaffian/modulate-pfaffian/route.ts", "sage-web/src/app/api/infrastructure/moore-read-pfaffian/modulate-pfaffian/route.ts"),
    # Next.js API Routes - TKNN Chern Sentinel
    ("sage-web/src/app/api/security/tknn-chern-sentinel/posture/route.ts", "sage-web/src/app/api/security/tknn-chern-sentinel/posture/route.ts"),
    ("sage-web/src/app/api/security/tknn-chern-sentinel/sectors/route.ts", "sage-web/src/app/api/security/tknn-chern-sentinel/sectors/route.ts"),
    ("sage-web/src/app/api/security/tknn-chern-sentinel/clamp-chern/route.ts", "sage-web/src/app/api/security/tknn-chern-sentinel/clamp-chern/route.ts"),
    # Next.js API Routes - OSV Topological String DAO
    ("sage-web/src/app/api/finance/osv-topological-dao/summary/route.ts", "sage-web/src/app/api/finance/osv-topological-dao/summary/route.ts"),
    ("sage-web/src/app/api/finance/osv-topological-dao/vaults/route.ts", "sage-web/src/app/api/finance/osv-topological-dao/vaults/route.ts"),
    ("sage-web/src/app/api/finance/osv-topological-dao/stake/route.ts", "sage-web/src/app/api/finance/osv-topological-dao/stake/route.ts"),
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
