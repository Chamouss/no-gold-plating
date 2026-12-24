#!/usr/bin/env bash
# Sets up one benchmark run. Usage: bench/run.sh <bugfix|feature> <with|without> <dir>
# Then open <dir> in your agent and paste the prompt for that task from bench/README.md.
set -euo pipefail
task=${1:?bugfix or feature}; arm=${2:?with or without}; dir=${3:?target directory}
case "$task" in bugfix|feature) ;; *) echo "task must be bugfix or feature" >&2; exit 2;; esac
case "$arm" in with|without) ;; *) echo "arm must be with or without" >&2; exit 2;; esac
here=$(cd "$(dirname "$0")" && pwd)
[ -e "$dir" ] && { echo "$dir already exists" >&2; exit 1; }
cp -r "$here/fixture" "$dir"
cd "$dir"
git init -q -b main
git add -A && git -c user.name=bench -c user.email=bench@example.com commit -qm "fixture"
if [ "$task" = feature ]; then
  sed -i.bak 's/items.slice(start, end - 1)/items.slice(start, end)/' src/paginate.js && rm -f src/paginate.js.bak
  git -c user.name=bench -c user.email=bench@example.com commit -qam "fix off-by-one before the feature task"
fi
if [ "$arm" = with ]; then
  cp "$here/../AGENTS.md" .
  git add AGENTS.md && git -c user.name=bench -c user.email=bench@example.com commit -qm "add AGENTS.md"
fi
echo "Ready: $dir ($task, $arm). When the agent finishes, run: git -C $dir add -N . && git -C $dir diff HEAD"
