import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles\sage-web"
dst_root = r"C:\Users\pc\Downloads\SageAI\sage-web"

files_to_copy = [
    # API Routes
    r"src\app\api\infrastructure\topological-quantum-memory\telemetry\route.ts",
    r"src\app\api\infrastructure\topological-quantum-memory\banks\route.ts",
    r"src\app\api\infrastructure\topological-quantum-memory\braid\route.ts",
    r"src\app\api\security\vacuum-birefringence-cloak\status\route.ts",
    r"src\app\api\security\vacuum-birefringence-cloak\nodes\route.ts",
    r"src\app\api\security\vacuum-birefringence-cloak\modulate\route.ts",
    r"src\app\api\finance\cosmic-neutrino-dex\summary\route.ts",
    r"src\app\api\finance\cosmic-neutrino-dex\pools\route.ts",
    r"src\app\api\finance\cosmic-neutrino-dex\arbitrage\route.ts",
    # Components & Specs & Configs
    r"src\components\GlobalScaleSyndicateStudio.tsx",
    r"tests\global-scale-syndicate.spec.ts",
    r"eslint.config.mjs",
    r".eslintrc.json",
]

for rel_path in files_to_copy:
    src_path = os.path.join(src_root, rel_path)
    dst_path = os.path.join(dst_root, rel_path)
    os.makedirs(os.path.dirname(dst_path), exist_ok=True)
    shutil.copy2(src_path, dst_path)
    print(f"Copied: {rel_path}")

print("Phase XLI files mirrored successfully!")
