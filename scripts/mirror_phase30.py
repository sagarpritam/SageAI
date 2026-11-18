import shutil
import os

source_base = r"C:\Users\pc\.gemini\antigravity\worktrees\SageAI\startup_project_team_roles\sage-web"
dest_base = r"C:\Users\pc\Downloads\SageAI\sage-web"

files_to_mirror = [
    r"src\app\api\security\casimir-vacuum-entropy\posture\route.ts",
    r"src\app\api\security\casimir-vacuum-entropy\cavities\route.ts",
    r"src\app\api\security\casimir-vacuum-entropy\sample-entropy\route.ts",
    r"src\app\api\infrastructure\planetary-magnetosphere\telemetry\route.ts",
    r"src\app\api\infrastructure\planetary-magnetosphere\coils\route.ts",
    r"src\app\api\infrastructure\planetary-magnetosphere\modulate-field\route.ts",
    r"src\app\api\finance\sovereign-fusion-fuel\summary\route.ts",
    r"src\app\api\finance\sovereign-fusion-fuel\vaults\route.ts",
    r"src\app\api\finance\sovereign-fusion-fuel\settle-forward\route.ts",
    r"src\components\GlobalScaleSyndicateStudio.tsx",
    r"tests\global-scale-syndicate.spec.ts",
]

for rel_path in files_to_mirror:
    src = os.path.join(source_base, rel_path)
    dst = os.path.join(dest_base, rel_path)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    print(f"Mirrored {rel_path} -> OK")

print("All Phase XXX web assets successfully mirrored to Downloads/SageAI/sage-web!")
