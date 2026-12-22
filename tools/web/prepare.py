"""Write import settings for the browser build: smaller textures, everything else as on the desktop."""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
live = set()
for original in Path("assets").rglob("*.import"):
    if not (root / original).with_suffix("").exists():
        continue  # Left out by build.sh.
    text = original.read_text()
    # Godot fills these in again for the copy.
    text = re.sub(r"^(path[.\w]*|uid|dest_files|metadata)=(\{.*?^\}|.*?)$\n", "", text, flags=re.M | re.S)
    if 'importer="texture"' in text:
        # Stays in the graphics card's own format: WebP is smaller but takes seconds to unpack.
        if original.parts[1] == "textures":
            text = re.sub(r"^process/size_limit=.*$", "process/size_limit=1024", text, flags=re.M)
    target = root / original
    live.add(target)
    # Keep Godot's own filled-in version unless the settings behind it have changed.
    stamp = root / ".godot" / "web_settings" / original
    if target.exists() and stamp.exists() and stamp.read_text() == text:
        continue
    stamp.parent.mkdir(parents=True, exist_ok=True)
    stamp.write_text(text)
    target.write_text(text)
for old in (root / "assets").rglob("*.import"):
    if old not in live:
        old.unlink()
