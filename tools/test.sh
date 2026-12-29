#!/bin/zsh
# Full test suite, independent parts, six at a time.
cd "${0:h}/.."
godot --headless --path . --import 2>&1 | grep -E "SCRIPT ERROR|Parse Error" -A1 && exit 1
for f in tests/run.gd scripts/*.gd scripts/puzzles/*.gd scripts/cases/*.gd; do echo $f; done | xargs -P 6 -I{} sh -c 'godot --headless --path . --check-only --script res://{} 2>&1 | grep "Parse Error" | sed "s|^|{}: |"' | grep . && exit 1
out=$(printf '%s\n' "play" "play2" "resume" "resume2" "play3" "resume3" "controls" "saves" "logic" "reach office" "reach street" "reach theatre" "reach backstage" "reach rooftop" "reach sleeper" "reach dining" "reach van" "reach trackside" "reach cab" "reach cottage" "reach shore" "reach tower" "reach lamproom" "reach cave" |
  xargs -P 6 -I{} sh -c 'godot --headless --path . res://tests/run.tscn -- {} 2>&1 | grep -E "RESULT|FAIL|square|hint:|SCRIPT ERROR|ERROR|res://" | grep -v leaked' )
echo "$out" | head -${1:-80}
[ $(echo "$out" | grep -c "RESULT.*, 0 failed") -eq 24 ] && ! echo "$out" | grep -q "SCRIPT ERROR" && echo "ALL PASSED" || { echo "FAILURES"; exit 1; }
