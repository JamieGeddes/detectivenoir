#!/bin/sh
# Rebuild .glb models from their Blender scripts, up to four at a time: tools/build_models.sh [name ...]
cd "$(dirname "$0")/blender" || exit 1
export B=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}
[ $# -eq 0 ] && set -- office street theatre backstage rooftop items characters sleeper dining van trackside cab passengers cottage shore tower lamproom cave islanders
printf '%s\n' "$@" | xargs -P 4 -I{} sh -c '"$B" -b --factory-startup --python-exit-code 1 -P "{}.py" 2>&1 | grep -E "EXPORTED|Error|File |line " || { echo "FAILED {}"; exit 1; }'
