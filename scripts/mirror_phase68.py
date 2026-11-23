import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles"
dst_root = r"C:\Users\pc\Downloads\SageAI"

files_to_mirror = [
    # Ledgers
    os.path.join("artifacts", "infrastructure", "lurie_topos_ledger.json"),
    os.path.join("artifacts", "security", "kontsevich_formality_ledger.json"),
    os.path.join("artifacts", "finance", "wrt_tqft_ledger.json"),
    # Services
    os.path.join("app", "services", "infrastructure", "lurie_topos_spectral_bus.py"),
    os.path.join("app", "services", "security", "kontsevich_formality_sentinel.py"),
    os.path.join("app", "services", "finance", "wrt_tqft_quantum_dao.py"),
    # Routers
    os.path.join("app", "routers", "lurie_topos_routes.py"),
    os.path.join("app", "routers", "kontsevich_formality_routes.py"),
    os.path.join("app", "routers", "wrt_tqft_routes.py"),
    os.path.join("app", "main.py"),
    # Tests
    os.path.join("tests", "test_lurie_topos.py"),
    os.path.join("tests", "test_kontsevich_formality.py"),
    os.path.join("tests", "test_wrt_tqft.py"),
    # Frontend Routes
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "lurie-topos-spectral-bus", "telemetry", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "lurie-topos-spectral-bus", "channels", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "infrastructure", "lurie-topos-spectral-bus", "modulate-lurie", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "kontsevich-formality-sentinel", "posture", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "kontsevich-formality-sentinel", "sectors", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "security", "kontsevich-formality-sentinel", "clamp-kontsevich", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "wrt-tqft-quantum-dao", "summary", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "wrt-tqft-quantum-dao", "vaults", "route.ts"),
    os.path.join("sage-web", "src", "app", "api", "finance", "wrt-tqft-quantum-dao", "stake", "route.ts"),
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
