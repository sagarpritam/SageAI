import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles"
dst_root = r"C:\Users\pc\Downloads\SageAI"

files_to_copy = [
    # Artifacts
    os.path.join("artifacts", "infrastructure", "anyon_topological_ledger.json"),
    os.path.join("artifacts", "security", "majorana_parity_ledger.json"),
    os.path.join("artifacts", "finance", "ryu_takayanagi_ledger.json"),
    # Backend Services
    os.path.join("app", "services", "infrastructure", "anyon_topological_bus.py"),
    os.path.join("app", "services", "security", "majorana_parity_sentinel.py"),
    os.path.join("app", "services", "finance", "ryu_takayanagi_dao.py"),
    # Routers & Main
    os.path.join("app", "routers", "anyon_topological_routes.py"),
    os.path.join("app", "routers", "majorana_parity_routes.py"),
    os.path.join("app", "routers", "ryu_takayanagi_dao_routes.py"),
    os.path.join("app", "main.py"),
    # Pytest Unit Tests
    os.path.join("tests", "test_anyon_topological.py"),
    os.path.join("tests", "test_majorana_parity.py"),
    os.path.join("tests", "test_ryu_takayanagi_dao.py"),
    # Studio & Spec
    os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx"),
    os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts"),
    # Next.js API Routes
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "anyon-topological", "telemetry", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "anyon-topological", "channels", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "anyon-topological", "braid-fusion", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "majorana-parity-sentinel", "posture", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "majorana-parity-sentinel", "sectors", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "majorana-parity-sentinel", "verify-parity", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "ryu-takayanagi-dao", "summary", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "ryu-takayanagi-dao", "vaults", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "ryu-takayanagi-dao", "stake", "route.ts"),
]

for rel_path in files_to_copy:
    src_file = os.path.join(src_root, rel_path)
    dst_file = os.path.join(dst_root, rel_path)
    os.makedirs(os.path.dirname(dst_file), exist_ok=True)
    shutil.copy2(src_file, dst_file)
    print(f"Copied: {rel_path}")

print(f"Total files mirrored: {len(files_to_copy)}")
