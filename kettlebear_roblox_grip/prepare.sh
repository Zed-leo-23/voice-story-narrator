#!/usr/bin/env bash
# 렌더에 필요한 three.js r169 와 글꼴을 출력 폴더에 한 벌 준비합니다. (Clip B 와 같은 재료, 저장소에는 커밋하지 않음)
#   bash kettlebear_roblox_grip/prepare.sh /tmp/kettlebear
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="${1:?출력 폴더를 적어주세요}"
mkdir -p "$OUT/fonts" "$OUT/vendor/three/addons/environments"
if [ ! -s "$OUT/vendor/three/three.module.js" ]; then
  T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
  (cd "$T" && npm pack three@0.169.0 --silent >/dev/null && tar xzf three-0.169.0.tgz)
  cp "$T/package/build/three.module.js" "$OUT/vendor/three/"
  cp "$T/package/examples/jsm/environments/RoomEnvironment.js" "$OUT/vendor/three/addons/environments/"
fi
if [ ! -s "$OUT/fonts/BlackHanSans-Regular.ttf" ]; then
  git -C "$HERE" fetch -q origin claude/marvel-01-short
  git -C "$HERE" show FETCH_HEAD:animation/fonts/BlackHanSans-Regular.ttf > "$OUT/fonts/BlackHanSans-Regular.ttf"
fi
ln -sfn "$HERE/scene.html" "$OUT/scene.html"
echo "ready: $OUT"
