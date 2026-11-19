import shutil
from pathlib import Path

SRC_ROOT = Path("sage-web")
DST_ROOT = Path(r"C:\Users\pc\Downloads\SageAI\sage-web")

items_to_copy = [
    ("src/app/api/infrastructure/quantum-foam-fabric", True),
    ("src/app/api/security/tachyon-anti-entropy-shield", True),
    ("src/app/api/finance/universal-expansion-clearinghouse", True),
    ("src/components/GlobalScaleSyndicateStudio.tsx", False),
    ("tests/global-scale-syndicate.spec.ts", False),
]

for rel_path, is_dir in items_to_copy:
    src = SRC_ROOT / rel_path
    dst = DST_ROOT / rel_path
    if is_dir:
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
        print(f"Copied directory: {src} -> {dst}")
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        print(f"Copied file: {src} -> {dst}")

print("Phase XL Mirroring complete!")
