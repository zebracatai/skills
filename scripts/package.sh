#!/usr/bin/env bash
# One zip per skill, for a Claude.ai upload and the GitHub release:
#
#   scripts/package.sh            -> dist/<skill>.zip for every folder that holds a SKILL.md
#   scripts/package.sh <out-dir>  -> the same zips in <out-dir>
#
# Each zip holds the skill folder at its root (zebracat-video/SKILL.md, zebracat-video/references/...),
# which is the layout Claude.ai's skill upload expects. Uses python3's zipfile, so no zip binary is needed.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
out="${1:-$root/dist}"
mkdir -p "$out"
out="$(cd "$out" && pwd)"

count=0
cd "$root"
for skill_md in */SKILL.md; do
  skill="${skill_md%/SKILL.md}"
  rm -f "$out/$skill.zip"
  python3 -m zipfile -c "$out/$skill.zip" "$skill/"
  count=$((count + 1))
done

if [ "$count" -eq 0 ]; then
  echo "package.sh: no skill folders found under $root" >&2
  exit 1
fi
echo "package.sh: $count zips in $out"
