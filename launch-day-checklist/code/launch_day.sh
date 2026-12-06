#!/bin/sh
# Launch-day gate: run after the production deploy. Prints the rollback commit and verifies the live site.
# usage: code/launch_day.sh <base-url-or-dir> [extra paths...]
# env (optional): LAUNCH_REPO=path/to/site/repo  -> prints the current and previous commit for the rollback note
set -eu
BASE="$1"; shift || true
HERE="$(cd "$(dirname "$0")" && pwd)"
if [ -n "${LAUNCH_REPO:-}" ] && [ -d "$LAUNCH_REPO/.git" ]; then
  echo "deploy commit:   $(git -C "$LAUNCH_REPO" rev-parse --short HEAD)"
  echo "rollback commit: $(git -C "$LAUNCH_REPO" rev-parse --short HEAD~1)  (record this in the launch note)"
fi
TWIN=""
case "$BASE" in http*) TWIN="--markdown-twin";; esac
python3 "$HERE/../_shared/tools/verify_launch.py" "$BASE" --paths / "$@" --expect-type /llms.txt=text/plain $TWIN
