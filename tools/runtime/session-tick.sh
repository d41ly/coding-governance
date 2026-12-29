#!/usr/bin/env bash
# session-tick.sh — the cadence tick a session's start runs, the host `session-start` (DEPL-dShippedRelease-3 S7).
#
#   bash <prefix>/runtime/session-tick.sh < <SessionStart hook payload>
#
# It reads the payload, starts one detached child and exits 0: a session never waits on a tick, and no tick's failure
# reaches one. The child writes to `<git-common-dir>/gov/session-tick.log` alone and holds no handle of the hook's. It takes
# `session_id` out of the payload by the check `session_binding.py bind` makes, sets GOV_TICK_HOST, by which `hosts.py ready
# session-start` answers for this process, GOV_SESSION_ID, which keys the period `every-session`, and
# CLAUDE_CODE_SESSION_ID, without which the driver writes no lease and no mail, then runs `cadence.py tick` and
# `kits_cut.py session`. With no such id it runs neither, since each would take a lease no session holds.
#
# THE PYTHON is `pyrun.sh`'s to find, in the child, so a node with none says so in the log and the session goes ahead.
# THE LOG starts over at the first tick past LOG_CAP bytes; two sessions that start together append to one file.
#
# Wired by `session-tick.fragment.json` (SessionStart, matcher startup|resume) beside it, behind the runtime kit's
# dispatcher, which runs an event's packs in the order of their fragments' paths. That name puts it after
# `session-binding.fragment.json`: a lease is written only for a session that has its binding.
#
# WHAT THIS DOES NOT CHECK: that the binding is written by the time the child asks for a lease, which the order of the two
# packs gives; what the tick did, which the log says; and that the child outlives a harness that ends the hook's own tree.
set -u
LOG_CAP=262144
HERE=${0//\\//}; [[ $HERE == */* ]] || HERE=./; HERE=${HERE%/*}
HERE="$(cd "$HERE" 2>/dev/null && pwd)" || { echo "session-tick: this hook's own directory does not resolve, so no tick ran" >&2; exit 0; }
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_COMMON_DIR GIT_PREFIX
payload=$(cat)
root=$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel 2>/dev/null) || root=""
common=$(git -C "$HERE" rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || common=""
if [ -z "$root" ] || [ -z "$common" ] || ! mkdir -p "$common/gov" 2>/dev/null; then
  echo "session-tick: no git repository holds this hook, so no tick ran" >&2
  exit 0
fi
log="$common/gov/session-tick.log"

run_session_tick() { # payload -> the tick, then the cut's session half; every line of it in the log
  local sid
  TZ=UTC printf 'session-tick — %(%Y-%m-%dT%H:%M:%SZ)T · %s\n' -1 "$root"
  cd "$root" || return 0
  sid=$(printf '%s' "$1" | bash "$HERE/pyrun.sh" kits_cut.py session-id) || { echo "session-tick — no tick: the payload names no session"; return 0; }
  sid=${sid%$'\r'}
  export GOV_TICK_HOST=session-start GOV_SESSION_ID="$sid" CLAUDE_CODE_SESSION_ID="$sid"
  bash "$HERE/pyrun.sh" cadence.py tick || echo "session-tick — cadence.py tick exited $?"
  bash "$HERE/pyrun.sh" kits_cut.py session || echo "session-tick — kits_cut.py session exited $?"
}

size=$({ wc -c <"$log"; } 2>/dev/null) || size=0
[ "$size" -le "$LOG_CAP" ] || : >"$log"
( run_session_tick "$payload" </dev/null >>"$log" 2>&1 & )
exit 0
