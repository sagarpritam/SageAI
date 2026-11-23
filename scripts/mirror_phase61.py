import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles"
dst_root = r"C:\Users\pc\Downloads\SageAI"

files_to_mirror = [
    # Ledgers
    os.path.join("artifacts", "infrastructure", "derived_morita_ledger.json"),
    os.path.join("artifacts", "security", "aps_boundary_ledger.json"),
    os.path.join("artifacts", "finance", "drinfeld_center_ledger.json"),
    # Services
    os.path.join("app", "services", "infrastructure", "derived_morita_bus.py"),
    os.path.join("app", "services", "security", "aps_boundary_sentinel.py"),
    os.path.join("app", "services", "finance", "drinfeld_center_dao.py"),
    # Routers
    os.path.join("app", "routers", "derived_morita_routes.py"),
    os.path.join("app", "routers", "aps_boundary_routes.py"),
    os.path.join("app", "routers", "drinfeld_center_routes.py"),
    os.path.join("app", "main.py"),
    # Tests
    os.path.join("tests", "test_derived_morita.py"),
    os.path.join("tests", "test_aps_boundary.py"),
    os.path.join("tests", "test_drinfeld_center.py"),
    # Frontend Routes
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "derived-morita-bus", "telemetry", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "derived-morita-bus", "channels", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "derived-morita-bus", "modulate-morita", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "aps-boundary-sentinel", "posture", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "aps-boundary-sentinel", "sectors", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "aps-boundary-sentinel", "clamp-boundary", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "drinfeld-center-dao", "summary", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "drinfeld-center-dao", "vaults", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "drinfeld-center-dao", "stake", "route.ts"),
    # Studio & Playwright spec
    os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx"),
    os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts"),
]

mirrored_count = 0
for rel_path in files_to_mirror:
    src_file = os.path.join(src_root, rel_path)
    dst_file = os.path.join(dst_root, rel_path)
    if os.path.exists(src_file):
        os.makedirs(os.path.dirname(dst_file), exist_ok=True)
        shutil.copy2(src_file, dst_file)
        mirrored_count += 1
        print(f"Mirrored: {rel_path}")
    else:
        print(f"WARNING: File not found: {src_file}")

print(f"\nTotal files mirrored: {mirrored_count}/{len(files_to_mirror)}")
