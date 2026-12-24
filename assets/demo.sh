#!/usr/bin/env bash
# Scripted replay for the README demo. It prints a typical session; it does not call a model.
# Recorded with assets/demo.tape (Charmbracelet VHS).
set -euo pipefail
d() { sleep "${1:-0.6}"; }
c() { printf '\033[%sm' "$1"; }
r() { printf '\033[0m'; }

c "2;37"; echo "# Task: fix the off-by-one in pagination. AGENTS.md: no-gold-plating"; r; d 1
echo
c "36"; printf "Observe  "; r; echo "paginate.test.ts:42 expected 10 items, got 9"; d
c "36"; printf "Orient   "; r; echo "scope: src/paginate.ts  |  out of scope: refactors, deps"; d
c "36"; printf "Decide   "; r; echo "change 1 line  |  rollback: git revert"; d 0.9
c "33"; printf "Gate     "; r; echo "wanted lodash.chunk: new dependency -> logged CR-003, not added"; d 0.9
c "33"; printf "Gate     "; r; echo "wanted to rename helpers: unrequested -> parked in RAID_LOG.md"; d 0.9
c "36"; printf "Act      "; r; echo "src/paginate.ts  +1 -1"; d
c "32"; printf "Verify   "; r; echo "unit 12/12 passed  |  regression 48/48 passed"; d 1
echo
c "1;32"; echo "Done: 1 file, 2 lines. 2 ideas parked for you to approve."; r
d 2.5
