import shutil
import os

source_base = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles\sage-web"
dest_base = r"C:\Users\pc\Downloads\SageAI\sage-web"

files_to_mirror = [
    r"src\app\api\security\muon-tomography\posture\route.ts",
    r"src\app\api\security\muon-tomography\detectors\route.ts",
    r"src\app\api\security\muon-tomography\scan-mantle\route.ts",
    r"src\app\api\infrastructure\oneill-cylinder\telemetry\route.ts",
    r"src\app\api\infrastructure\oneill-cylinder\habitats\route.ts",
    r"src\app\api\infrastructure\oneill-cylinder\cycle-atmosphere\route.ts",
    r"src\app\api\finance\interplanetary-bond\summary\route.ts",
    r"src\app\api\finance\interplanetary-bond\tranches\route.ts",
    r"src\app\api\finance\interplanetary-bond\issue-cds\route.ts",
    r"src\components\GlobalScaleSyndicateStudio.tsx",
    r"tests\global-scale-syndicate.spec.ts",
]

for rel_path in files_to_mirror:
    src = os.path.join(source_base, rel_path)
    dst = os.path.join(dest_base, rel_path)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    print(f"Mirrored {rel_path} -> OK")

print("All Phase XXXI web assets successfully mirrored to Downloads/SageAI/sage-web!")
