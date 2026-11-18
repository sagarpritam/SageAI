import shutil
import os

source_base = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles\sage-web"
dest_base = r"C:\Users\pc\Downloads\SageAI\sage-web"

files_to_mirror = [
    r"src\app\api\infrastructure\matrioshka-brain\telemetry\route.ts",
    r"src\app\api\infrastructure\matrioshka-brain\shells\route.ts",
    r"src\app\api\infrastructure\matrioshka-brain\dispatch-compute\route.ts",
    r"src\app\api\security\galactic-qkd\posture\route.ts",
    r"src\app\api\security\galactic-qkd\constellations\route.ts",
    r"src\app\api\security\galactic-qkd\distribute-keys\route.ts",
    r"src\app\api\finance\interstellar-entropy-dao\summary\route.ts",
    r"src\app\api\finance\interstellar-entropy-dao\vaults\route.ts",
    r"src\app\api\finance\interstellar-entropy-dao\retire-offset\route.ts",
    r"src\components\GlobalScaleSyndicateStudio.tsx",
    r"tests\global-scale-syndicate.spec.ts",
]

for rel_path in files_to_mirror:
    src = os.path.join(source_base, rel_path)
    dst = os.path.join(dest_base, rel_path)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    print(f"Mirrored {rel_path} -> OK")

print("All Phase XXXVI web assets successfully mirrored to Downloads/SageAI/sage-web!")
