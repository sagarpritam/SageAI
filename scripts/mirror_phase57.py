import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles"
dst_root = r"C:\Users\pc\Downloads\SageAI"

files_to_copy = [
    # Artifacts
    os.path.join("artifacts", "infrastructure", "topological_defect_ledger.json"),
    os.path.join("artifacts", "security", "chiral_abj_ledger.json"),
    os.path.join("artifacts", "finance", "swampland_cobordism_ledger.json"),
    # Backend Services
    os.path.join("app", "services", "infrastructure", "topological_defect_bus.py"),
    os.path.join("app", "services", "security", "chiral_abj_sentinel.py"),
    os.path.join("app", "services", "finance", "swampland_cobordism_dao.py"),
    # Routers & Main
    os.path.join("app", "routers", "topological_defect_routes.py"),
    os.path.join("app", "routers", "chiral_abj_routes.py"),
    os.path.join("app", "routers", "swampland_cobordism_routes.py"),
    os.path.join("app", "main.py"),
    # Pytest Unit Tests
    os.path.join("tests", "test_topological_defect.py"),
    os.path.join("tests", "test_chiral_abj.py"),
    os.path.join("tests", "test_swampland_cobordism.py"),
    # Studio & Spec
    os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx"),
    os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts"),
    # Next.js API Routes
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "topological-defect", "telemetry", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "topological-defect", "channels", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "topological-defect", "quench-flux", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "chiral-abj-sentinel", "posture", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "chiral-abj-sentinel", "sectors", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "chiral-abj-sentinel", "clamp-anomaly", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "swampland-cobordism-dao", "summary", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "swampland-cobordism-dao", "vaults", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "swampland-cobordism-dao", "stake", "route.ts"),
]

for rel_path in files_to_copy:
    src_file = os.path.join(src_root, rel_path)
    dst_file = os.path.join(dst_root, rel_path)
    os.makedirs(os.path.dirname(dst_file), exist_ok=True)
    shutil.copy2(src_file, dst_file)
    print(f"Copied: {rel_path}")

print(f"Total files mirrored: {len(files_to_copy)}")
