import shutil
import os

source_base = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles\sage-web"
dest_base = r"C:\Users\pc\Downloads\SageAI\sage-web"

files_to_mirror = [
    r"src\app\api\security\hfgw-cryptographic-perimeter\posture\route.ts",
    r"src\app\api\security\hfgw-cryptographic-perimeter\interferometers\route.ts",
    r"src\app\api\security\hfgw-cryptographic-perimeter\generate-spacetime-beacon\route.ts",
    r"src\app\api\infrastructure\hypersonic-waverider\telemetry\route.ts",
    r"src\app\api\infrastructure\hypersonic-waverider\corridors\route.ts",
    r"src\app\api\infrastructure\hypersonic-waverider\dispatch-flight\route.ts",
    r"src\app\api\finance\sovereign-lunar-ice\summary\route.ts",
    r"src\app\api\finance\sovereign-lunar-ice\reserves\route.ts",
    r"src\app\api\finance\sovereign-lunar-ice\settle-hydration-forward\route.ts",
    r"src\components\GlobalScaleSyndicateStudio.tsx",
    r"tests\global-scale-syndicate.spec.ts",
]

for rel_path in files_to_mirror:
    src = os.path.join(source_base, rel_path)
    dst = os.path.join(dest_base, rel_path)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    print(f"Mirrored {rel_path} -> OK")

print("All Phase XXVIII web assets successfully mirrored to Downloads/SageAI/sage-web!")
