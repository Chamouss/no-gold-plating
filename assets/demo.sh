#!/usr/bin/env bash
# Scripted replay for the README demo. It prints a typical session; it does not call a model.
# Mirrors assets/demo.svg. Record it with assets/demo.tape (Charmbracelet VHS).
set -euo pipefail
d() { sleep "${1:-0.8}"; }
step() { printf '\033[1;%sm%-8s\033[0m%s' "$1" "$2" "$3"; [ -n "${4:-}" ] && printf '\033[2m%s\033[0m' "$4"; echo; }

printf '\033[2m$ \033[0mclaude "fix the off-by-one in pagination"\n'; d 1
echo
step 36 Observe "paginate.test.ts:42  expected 10 items, got 9"; d
step 36 Orient  "scope: src/paginate.ts  " "out of scope: refactors, deps"; d
step 36 Decide  "change 1 line  " "rollback: git revert"; d
step 33 Gate    "wants lodash.chunk  " "new dependency: logged CR-003"; d
step 33 Gate    "wants to rename helpers  " "unrequested: parked in RAID_LOG.md"; d
step 36 Act     "src/paginate.ts  +1 -1"; d
step 32 Verify  "unit 12/12 passed  regression 48/48 passed"; d 1
echo
step 32 Done    "1 file, 1 line. 2 ideas parked for you to approve."
d 2.5
