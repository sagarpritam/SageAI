import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles"
dst_root = r"C:\Users\pc\Downloads\SageAI"

files_to_copy = [
    # Artifacts
    os.path.join("artifacts", "infrastructure", "bec_superfluid_ledger.json"),
    os.path.join("artifacts", "security", "fqhe_anyonic_ledger.json"),
    os.path.join("artifacts", "finance", "holo_screening_ledger.json"),
    # Backend Services
    os.path.join("app", "services", "infrastructure", "bec_superfluid_bus.py"),
    os.path.join("app", "services", "security", "fqhe_anyonic_sentinel.py"),
    os.path.join("app", "services", "finance", "holo_screening_dao.py"),
    # Routers & Main
    os.path.join("app", "routers", "bec_superfluid_routes.py"),
    os.path.join("app", "routers", "fqhe_anyonic_routes.py"),
    os.path.join("app", "routers", "holo_screening_routes.py"),
    os.path.join("app", "main.py"),
    # Pytest Unit Tests
    os.path.join("tests", "test_bec_superfluid.py"),
    os.path.join("tests", "test_fqhe_anyonic.py"),
    os.path.join("tests", "test_holo_screening.py"),
    # Studio & Spec
    os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx"),
    os.path.join("sage-web", "tests", "global-scale-syndicate.spec.ts"),
    # Next.js API Routes
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "bec-superfluid", "telemetry", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "bec-superfluid", "channels", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "bec-superfluid", "modulate-flow", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "fqhe-anyonic-sentinel", "posture", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "fqhe-anyonic-sentinel", "sectors", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "fqhe-anyonic-sentinel", "audit-anyonic-braid", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "holo-screening-dao", "summary", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "holo-screening-dao", "vaults", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "holo-screening-dao", "stake", "route.ts"),
]

for rel_path in files_to_copy:
    src_file = os.path.join(src_root, rel_path)
    dst_file = os.path.join(dst_root, rel_path)
    os.makedirs(os.path.dirname(dst_file), exist_ok=True)
    shutil.copy2(src_file, dst_file)
    print(f"Copied: {rel_path}")

print(f"Total files mirrored: {len(files_to_copy)}")
