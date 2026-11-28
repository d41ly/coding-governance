#!/usr/bin/env bash
# A launcher's registration as an owner, canonical copy (TOOL-aTetheredBrood-5).
#
# USAGE: `<prefix>/lib/` ships nothing, so a launcher cannot source this file. Each one carries the
# block between the markers below INLINE, byte-identical, and the parity table in
# `resolve-python.test.sh` beside this file reds a copy that drifts. A probe sources this file whole.

# >>> launcher_owner_sh — canonical copy: launcher-owner.sh in gov's lib dir (byte-identical; gated)
# A LAUNCHER DECLARES ITSELF AN OWNER (TOOL-aTetheredBrood-5 S1): `write_launcher_owner` calls the
# process-monitor kit's `tether.py register`, which appends `<kind>:<pid>:<start>` to the inherited chain
# and prints it whole, and exports the answer as PROCMON_OWNERS, which every child inherits. The pid is
# the Windows one on Git Bash. It FAILS OPEN: a refusal, an answer of another shape or a hang leaves the
# environment as it was, prints one line and returns 0. It reads that one line of the answer, no more.
# WHAT IT DOES NOT CHECK: that the start it was told is this process's, or that a watcher was started.
write_launcher_owner() { # kind, python, tether.py, [--detached] -> 0 always; PROCMON_OWNERS exported when registered
  local out pid=$$ w="" el="[a-z][a-z-]*:[0-9]+:[0-9]+"
  local -a b=()
  { read -r w </proc/$$/winpid; } 2>/dev/null && [ -n "$w" ] && pid=$w
  type -P timeout >/dev/null && b=(timeout 30)
  out=$(${b[@]+"${b[@]}"} "$2" "$3" register --root "$PWD" --launcher "$1" --pid "$pid" "${@:4}" </dev/null 2>/dev/null) || out=""
  out=${out%$'\r'}
  if [[ $out =~ ^$el(\;$el)*$ && $out == *"$1:$pid:"* ]]; then export PROCMON_OWNERS=$out
  else echo "process-monitor: this $1 is not registered as an owner, so what it leaves behind is not cleaned up for it" >&2
  fi
  return 0
}
# <<< launcher_owner_sh
