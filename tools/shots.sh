#!/bin/zsh
# Render stills in two parallel processes: tools/shots.sh OUT_DIR level:x,y,z:yaw:pitch[:flags] ...
cd "${0:h}/.."; out=$1; shift; mkdir -p $out; rm -f $out/*_<->.png(N) $out/*.log(N)
# Stop early on script errors rather than opening a window that can never finish.
for f in level actor levels materials; do
  godot --headless --path . --check-only --script res://scripts/$f.gd 2>&1 | grep "Parse Error" && { echo "in $f.gd"; exit 1; }
done
a=(); b=()
for s in "$@"; do case ${s%%:*} in (street|office) a+=$s;; (*) b+=$s;; esac; done
[ $#a -gt 0 ] && godot --path . --disable-vsync --always-on-top res://tests/shot.tscn -- $out $a > $out/a.log 2>&1 &
[ $#b -gt 0 ] && godot --path . --disable-vsync --always-on-top res://tests/shot.tscn -- $out $b > $out/b.log 2>&1 &
wait
cat $out/*.log | grep -E "ERROR|SCRIPT" | grep -v leaked | sort | uniq -c | head -20
