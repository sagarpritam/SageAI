import shutil
import os

source_base = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles\sage-web"
dest_base = r"C:\Users\pc\Downloads\SageAI\sage-web"

files_to_mirror = [
    r"src\app\api\infrastructure\shkadov-thruster\telemetry\route.ts",
    r"src\app\api\infrastructure\shkadov-thruster\mirrors\route.ts",
    r"src\app\api\infrastructure\shkadov-thruster\modulate-thrust\route.ts",
    r"src\app\api\finance\intergalactic-reserve\summary\route.ts",
    r"src\app\api\finance\intergalactic-reserve\pools\route.ts",
    r"src\app\api\finance\intergalactic-reserve\clear-settlement\route.ts",
    r"src\app\api\security\wormhole-transit\posture\route.ts",
    r"src\app\api\security\wormhole-transit\gates\route.ts",
    r"src\app\api\security\wormhole-transit\stabilize-throat\route.ts",
    r"src\components\GlobalScaleSyndicateStudio.tsx",
    r"tests\global-scale-syndicate.spec.ts",
]

for rel_path in files_to_mirror:
    src = os.path.join(source_base, rel_path)
    dst = os.path.join(dest_base, rel_path)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    print(f"Mirrored {rel_path} -> OK")

print("All Phase XXXV web assets successfully mirrored to Downloads/SageAI/sage-web!")
