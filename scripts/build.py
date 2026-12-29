"""Package src/ into study-panel.ankiaddon: python scripts/build.py"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "src", ROOT / "study-panel.ankiaddon"
SKIP = {"__pycache__", "user_files", "meta.json"}

with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as addon:
    for path in sorted(SRC.rglob("*")):
        if path.is_file() and not SKIP & set(path.relative_to(SRC).parts):
            addon.write(path, path.relative_to(SRC).as_posix())
print(f"Built {OUT.name}")
