#!/bin/bash
# Build the browser version into build/web. Works from a copy, so the desktop project is never altered.
# Usage: tools/web/build.sh [--tests]   (--tests includes tests/ so they can run inside a browser)
set -euo pipefail
cd "$(dirname "$0")/../.."
godot=${GODOT:-godot}
src=build/web_src
out=build/web
tests=(--exclude /tests)
[ "${1:-}" = "--tests" ] && { tests=(); out=build/web_tests; src=build/web_tests_src; }

mkdir -p "$src" "$out"
touch build/.gdignore
# The excluded textures are not used by any material. Checksums leave unchanged files alone, so Godot only re-imports what changed.
rsync -rlc --delete --exclude .git --exclude .github --exclude .godot --exclude /build --exclude /docs --exclude /tools \
  --exclude '/assets/textures/carpet_*' --exclude '/assets/textures/corrugated_*' --exclude /assets/textures/jacquard_albedo.jpg \
  --exclude '*.import' --exclude /export_presets.cfg ${tests[@]+"${tests[@]}"} ./ "$src/"
python3 tools/web/prepare.py "$src"
[ "${1:-}" = "--tests" ] && sed -i.bak 's|res://scenes/main.tscn|res://tests/run.tscn|' "$src/project.godot"
cp tools/web/export_presets.cfg "$src/"
mkdir -p "$src/web"
touch "$src/web/.gdignore"
cp tools/web/shell.html "$src/web/"

log=$(mktemp)
"$godot" --headless --path "$src" --import >"$log" 2>&1 || { cat "$log"; exit 1; }
"$godot" --headless --path "$src" --export-release Web "$PWD/$out/index.html" >>"$log" 2>&1 || { cat "$log"; exit 1; }
if grep -E "SCRIPT ERROR|SHADER ERROR|Parse Error|Export.*failed" -A3 "$log"; then exit 1; fi
cp tools/web/cover.jpg assets/fonts/Limelight-Regular.ttf "$out/"
[ -s "$out/index.wasm" ] && [ -s "$out/index.pck" ] || { cat "$log"; echo "Export produced no game"; exit 1; }
gzip -6 -n -f "$out/index.pck"
version=$(cksum <"$out/index.pck.gz" | cut -d' ' -f1)
size=$(wc -c <"$out/index.pck.gz" | tr -d ' ')
sed -i.bak "s/@PACK_VERSION@/$version/; s/@PACK_SIZE@/$size/" "$out/index.html"
rm "$out/index.html.bak"
if [ "${1:-}" = "--tests" ]; then # One page per part of the suite, results in the console.
  for part in play play2 play3 resume resume2 resume3 controls saves logic fps; do
    sed "s|\"args\":\[\]|\"args\":[\"--\",\"$part\"]|" "$out/index.html" >"$out/$part.html"
  done
fi
du -h "$out"/index.{pck.gz,wasm}
