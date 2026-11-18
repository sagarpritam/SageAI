import shutil
import os

source_base = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles\sage-web"
dest_base = r"C:\Users\pc\Downloads\SageAI\sage-web"

files_to_mirror = [
    r"src\app\api\infrastructure\galactic-hypergrid\telemetry\route.ts",
    r"src\app\api\infrastructure\galactic-hypergrid\nodes\route.ts",
    r"src\app\api\infrastructure\galactic-hypergrid\modulate-power\route.ts",
    r"src\app\api\security\tachyonic-causal-perimeter\status\route.ts",
    r"src\app\api\security\tachyonic-causal-perimeter\detectors\route.ts",
    r"src\app\api\security\tachyonic-causal-perimeter\suppress-anomaly\route.ts",
    r"src\app\api\finance\trans-galactic-wealth-fund\summary\route.ts",
    r"src\app\api\finance\trans-galactic-wealth-fund\tranches\route.ts",
    r"src\app\api\finance\trans-galactic-wealth-fund\rebalance\route.ts",
    r"src\components\GlobalScaleSyndicateStudio.tsx",
    r"tests\global-scale-syndicate.spec.ts",
]

for rel_path in files_to_mirror:
    src = os.path.join(source_base, rel_path)
    dst = os.path.join(dest_base, rel_path)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    print(f"Mirrored {rel_path} -> OK")

print("All Phase XXXVII web assets successfully mirrored to Downloads/SageAI/sage-web!")
