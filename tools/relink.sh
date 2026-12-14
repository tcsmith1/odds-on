#!/usr/bin/env bash
# Make the hard-coded paths work: /home/claude -> ./workspace, and restore /tmp files the scripts read.
set -e
HERE="$(cd "$(dirname "$0")/.." && pwd)"
if [ -e /home/claude ] && [ ! -L /home/claude ]; then
  echo "/home/claude already exists and is not a symlink. Move it, or search-replace /home/claude in the scripts."; exit 1
fi
sudo ln -sfn "$HERE/workspace" /home/claude
cp -n "$HERE"/tmp_used/*.py "$HERE"/tmp_used/*.json "$HERE"/tmp_used/*.sh /tmp/ 2>/dev/null || true
[ -d "$HERE/tmp_used/fws" ] && cp -rn "$HERE/tmp_used/fws" /tmp/
echo "Linked /home/claude -> $HERE/workspace and restored /tmp helper files."
