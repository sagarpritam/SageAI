import os
import shutil

src_root = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles\sage-web"
dst_root = r"C:\Users\pc\Downloads\SageAI\sage-web"

files_to_copy = [
    # API Routes
    r"src\app\api\infrastructure\holographic-rg-flow\telemetry\route.ts",
    r"src\app\api\infrastructure\holographic-rg-flow\slices\route.ts",
    r"src\app\api\infrastructure\holographic-rg-flow\stabilize\route.ts",
    r"src\app\api\security\quantum-anomalous-hall\posture\route.ts",
    r"src\app\api\security\quantum-anomalous-hall\channels\route.ts",
    r"src\app\api\security\quantum-anomalous-hall\commutate\route.ts",
    r"src\app\api\finance\pbh-evaporation-clearinghouse\summary\route.ts",
    r"src\app\api\finance\pbh-evaporation-clearinghouse\tranches\route.ts",
    r"src\app\api\finance\pbh-evaporation-clearinghouse\hedge\route.ts",
    # Components & Specs & Configs
    r"src\components\GlobalScaleSyndicateStudio.tsx",
    r"tests\global-scale-syndicate.spec.ts",
]

for rel_path in files_to_copy:
    src_path = os.path.join(src_root, rel_path)
    dst_path = os.path.join(dst_root, rel_path)
    os.makedirs(os.path.dirname(dst_path), exist_ok=True)
    shutil.copy2(src_path, dst_path)
    print(f"Copied: {rel_path}")

print("Phase XLII files mirrored successfully!")
