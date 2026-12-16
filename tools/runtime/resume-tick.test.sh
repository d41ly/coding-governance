#!/usr/bin/env bash
# Runnable check for resume-tick.sh — the OS-scheduled out-of-process resumer: one arm per decision
# of its table, every one over a scratch git repo with a STUB `claude` first on PATH.
# Run: bash <prefix>/runtime/resume-tick.test.sh   (exit 0 = all pass)
#
# WITHHELD FROM THE BAR AND FROM ADOPTERS, like every suite in this kit (kit.toml `project-owned`):
# its subject is the tick's decision table, which moves only when this file's sibling moves.
# `run-unattended-gates.sh` enumerates it through its budget row; the main loop runs it at
# VERIFYING. A build pass never runs it whole — the pass observes each arm by running the tick over
# the arm's fixture directly from this file's sourced prologue (spec TOOL-aWokenSentinel-5 §6).
#
# WHAT THIS FILE DOES NOT CHECK, stated up front because a structural check reads as a semantic one
# to everybody who did not write it: it never runs the real `claude` — the stub answers `auth status`
# from STUB_LOGGED_IN and sleeps on `-p` — so whether the CLI accepts `--max-turns`, resumes the
# session, or honours the CONTINUE payload is measured nowhere here (spec §4 records the CLI
# measurement). It does not prove the tick is REGISTERED on any node (the adopter's --check and
# the driver's --preflight report that), and the POSIX arms of the kill and the detach are UNVERIFIED: no registered
# node is POSIX, and this suite runs where it runs. No arm grades the tick's own wall clock, because
# under a pool that clock measures the node: detachment is graded by a child alive after its parent
# returned (TOOL-aGraftedHelix-40).
#
# EVERY ARM DRIVES ITS OWN TREE. The tick keys on a worktree list, a conf, a run-state record and
# the tree's clocks, so every fixture is a scratch `git init` under a SHORT path — the scratchpad's
# is long enough to break a clone on Windows — carrying exactly those and never the real tree. The
# tick, the library and the driver are COPIED to a scratch kit dir, so the dead-probe arm can shadow
# the driver beside the tick without touching the kit under test.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
# >>> derive_self_rel — canonical copy: kit-rel.sh in gov's lib dir (byte-identical; gated)
derive_self_rel() {
  local _dsr_p _dsr_rel=""
  _dsr_p=$(cd "$1" 2>/dev/null && pwd) || return 1
  while [ ! -e "$_dsr_p/.git" ]; do
    [ "$(dirname "$_dsr_p")" = "$_dsr_p" ] && return 1
    _dsr_rel="$(basename "$_dsr_p")${_dsr_rel:+/$_dsr_rel}"
    _dsr_p=$(dirname "$_dsr_p")
  done
  printf '%s\n' "$_dsr_rel"
}
# <<< derive_self_rel
KIT_REL=$(derive_self_rel "$HERE") || { echo "resume-tick.test: not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
case "$KIT_REL" in */*) PFX="${KIT_REL%/*}/" ;; *) PFX="" ;; esac
# RESUME_TICK_TEST_TMP is the pass's seam: a unit pass runs one arm at a time from a sourced copy of
# this prologue and must put its scratch under the session scratchpad, not /tmp.
# RESUME_TICK_TEST_GITTMP is every fixture's: a `git init` wants a SHORT path on Windows.
TMP="${RESUME_TICK_TEST_TMP:-$(mktemp -d)}"
# POSIX-SPELLED, whatever the caller passed: the stub dir goes on PATH, and a `C:/…` element there
# splits at the drive colon into two directories that exist nowhere, so the REAL `claude` wins —
# measured on node `a` the first time this suite ran, on a scratchpad spelled by its drive letter.
TMP=$(cd "$TMP" && pwd)
GITTMP="${RESUME_TICK_TEST_GITTMP:-$TMP}"
pass=0; fail=0
print_ok()   { echo "ok   $1"; pass=$((pass+1)); }
print_bad()  { echo "FAIL $1"; fail=$((fail+1)); }
check_same() { if [ "$2" = "$3" ]; then print_ok "$1"; else print_bad "$1: expected [$3], got [$2]"; fi; }
check_hit()  { if grep -qF -- "$2" <<<"$1"; then print_ok "$3"; else print_bad "$3: missing [$2] in [$(printf '%s' "$1" | head -c 300)]"; fi; }
check_miss() { if grep -qF -- "$2" <<<"$1"; then print_bad "$3: unexpected [$2]"; else print_ok "$3"; fi; }
# build_tick_without_conf_block <tick> <out> -> the BLOCK copy: `CONF=` through `. "$CONF"` removed,
# both read_bound_key calls kept. The range is anchored on the block's first and last lines, so the
# shellcheck comment between them goes with it and the calls below the end anchor stay; the three
# assertions are the copy's SHAPE, run on every copy, so an anchor that moves reds here naming
# which count moved instead of silently changing what both arms stage (TOOL-aWokenSentinel-24).
build_tick_without_conf_block() {
  sed '/^CONF=/,/^\. "\$CONF"$/d' "$1" > "$2"
  check_same "BLOCK copy keeps both read_bound_key calls" "$(grep -c '^read_bound_key ' "$2")" "2"
  check_same "BLOCK copy holds no CONF= line" "$(grep -c '^CONF=' "$2")" "0"
  check_same "BLOCK copy holds no source line" "$(grep -c '^\. "\$CONF"$' "$2")" "0"
}

# THE KIT COPY: the tick, the library it sources and the driver it calls, inside a scratch repository
# that also holds a copy of the runtime and policy kits, found beside this kit by their anchors: the
# resume argv is the runtime kit's `build_act_launch` (TOOL-dWellOiledMachine-6 S11), and the tick
# finds that kit through `resolve_kit_dir` from its own directory and git's top level. With the kit
# found, the journal prune's `journal —` line rides stdout too, so a line count counts the tick's
# `resume-tick: ` decision lines.
# SINCE TOOL-dWellOiledMachine-28 S4 the tick is the runtime kit's and the driver stays the unattended kit's: the
# tick asks `driver.sh --dir` beside it for the driver's directory, so the copy holds the two kits side by side,
# the driver's named as `driver.sh --dir` names it in this install (DRV_HERE), never by a literal segment.
DRV_HERE=$(bash "$HERE/driver.sh" --dir </dev/null) && DRV_HERE=$(cd "$DRV_HERE" && pwd) \
  || { echo "resume-tick.test: driver.sh --dir found no unattended kit beside $HERE"; exit 2; }
KIT_TOP="$TMP/kit"; KIT="$KIT_TOP/${HERE##*/}"; UKIT="$KIT_TOP/${DRV_HERE##*/}"; mkdir -p "$KIT" "$UKIT"
git init -q "$KIT_TOP" || { echo "resume-tick.test: git init failed under $KIT_TOP"; exit 2; }
cp "$HERE/resume-tick.sh" "$HERE/driver.sh" "$KIT/"
cp "$DRV_HERE/lib-unattended.sh" "$DRV_HERE/unattended.sh" "$UKIT/"
for _k in "$HERE"/../*/; do
  { [ -f "$_k/launch.py" ] || [ -f "$_k/policy.py" ]; } && cp -r "${_k%/}" "$KIT_TOP/"
done
TICK="$KIT/resume-tick.sh"
# build_kit_pair <root> -> PAIR_RT and PAIR_UD, the two kits' directories of a scratch copy, named as this install
# names them, with `driver.sh` in PAIR_RT: an arm copies its tick into PAIR_RT and its driver into PAIR_UD, which
# is where `driver.sh --dir` beside the tick probes, `<root>/<unattended kit>/` beside it.
build_kit_pair() {
  PAIR_RT="$1/${HERE##*/}"; PAIR_UD="$1/${DRV_HERE##*/}"; mkdir -p "$PAIR_RT" "$PAIR_UD"
  cp "$HERE/driver.sh" "$PAIR_RT/"
}
# THE HEALTH LOG is the journal's `health` producer (TOOL-dWellOiledMachine-34 S8), so its lines are read
# through the copied runtime kit's read verb and never by TAB position (§8 F6), with the python the tick's
# own inline resolver answers: `read_health_lines <repo> [args]` prints the matching lines,
# `read_health_detail` each one's detail. No kit or no python prints nothing, which every arm reds on.
RT_JOURNAL=$(ls "$KIT_TOP"/*/journal.py 2>/dev/null | head -n 1)
RT_PY=$(bash -c "$(awk '/^# >>> resolve_python/{f=1} f{print} /^# <<< resolve_python/{exit}' "$TICK")"$'\n''resolve_python' 2>/dev/null) || RT_PY=""
read_health_lines() {
  local r=$1; shift
  { [ -n "$RT_PY" ] && [ -n "$RT_JOURNAL" ]; } || return 0
  (cd "$r" && "$RT_PY" "$RT_JOURNAL" read --producer health "$@" 2>/dev/null) | tr -d '\r'
}
read_health_detail() { awk -F'\t' '{ for (i = 1; i <= NF; i++) if (index($i, "detail=") == 1) print substr($i, 8) }'; }
# The library is sourced HERE too, for `check_pid_alive` and `read_host_name`: the arms that grade a
# launched pid's aliveness and a foreign host read them through the kit's own probe rather than a
# second spelling of `tasklist` / `kill -0` / `COMPUTERNAME`. It defines functions and nothing else.
# shellcheck disable=SC1091
. "$UKIT/lib-unattended.sh"
SID="11111111-2222-3333-4444-555555555555"
# THE TRANSCRIPT ROOT is pointed at an empty scratch directory for the whole suite, so the box's
# real transcripts are never one of `--liveness`'s signals and `HOME` is untouched.
mkdir -p "$TMP/cfg-empty"; export CLAUDE_CONFIG_DIR="$TMP/cfg-empty"

# THE STUB `claude`, first on PATH: writes its argv and its own pid to STUB_LOG, answers
# `auth status` with `{"loggedIn": true}` or `false` from STUB_LOGGED_IN, and on `-p` starts a
# `sleep` for STUB_HOLD_S in the background, logs `sleeper <pid>`, waits on it, then writes `done`.
# The log path is BAKED into the stub, because the launcher carries PATH and nothing else the arm
# exported. `(( $$ ))` is the stub's own pid: the arms that must wait for a launched stub to end kill
# it and its sleeper by the pids it logged, so a green run leaves no sleeper behind.
STUB_LOG="$TMP/stub.log"
# STUB_HOLD_S — the hold of every child a stub leaves running, PINNED at 300 s on node a 2026-10-06:
# over four times the worst whole-tick wall measured under load, 68 s. The child is the detachment
# signal and must not end before the arm reads it. It bounds only the failing path, where a tick
# that waits on its child returns after it; on the passing path the stubs are killed.
STUB_HOLD_S=300
build_stub() {
  mkdir -p "$TMP/stub"
  {
    printf '#!/bin/sh\n'
    printf 'printf "pid %%s argv %%s\\n" "$$" "$*" >> %q\n' "$STUB_LOG"
    printf 'case "$1" in\n'
    printf '  auth) if [ "${STUB_LOGGED_IN:-true}" = false ]; then printf "{\\n  \\"loggedIn\\": false\\n}\\n"; else printf "{\\n  \\"loggedIn\\": true\\n}\\n"; fi ;;\n'
    printf '  -p) printf "bgwait %%s\\n" "${CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS-unset}" >> %q; sleep %s & s=$!; printf "sleeper %%s\\n" "$s" >> %q; wait "$s"; printf "done\\n" >> %q ;;\n' "$STUB_LOG" "$STUB_HOLD_S" "$STUB_LOG" "$STUB_LOG"
    printf 'esac\nexit 0\n'
  } > "$TMP/stub/claude"
  chmod +x "$TMP/stub/claude"
}
build_stub
export PATH="$TMP/stub:$PATH"
# THE STUB MUST WIN BEFORE ANY ARM RUNS: a suite whose `claude` resolves to the real CLI would
# resume a real session from a fixture record, so this is a refusal and not an assertion.
case "$(command -v claude)" in
  "$TMP/stub/claude") ;;
  *) echo "resume-tick.test: REFUSED — claude resolves to $(command -v claude), not the stub under $TMP/stub, so an arm could reach the real CLI"; exit 2 ;;
esac

# remove_stubs — every stub `-p` still sleeping and every sleeper it started, by the pids it logged,
# then the log. Called by every fixture build, not only at exit: a stub launched by one arm writes
# `done` STUB_HOLD_S later, into the log a later arm is asserting empty. The sleeper is killed by its
# own pid, because killing the stub shell leaves its `sleep` running with parent 1.
remove_stubs() {
  local p
  [ -f "$STUB_LOG" ] && for p in $(sed -n -e 's/^pid \([0-9]*\) argv -p .*/\1/p' -e 's/^sleeper \([0-9]*\)$/\1/p' "$STUB_LOG"); do kill "$p" 2>/dev/null; done
  rm -f "$STUB_LOG"
  return 0
}
# remove_leftovers — the stubs, the arm's own sleeper, then the scratch.
remove_leftovers() {
  remove_stubs
  [ -n "${SLEEP_PID:-}" ] && kill "$SLEEP_PID" 2>/dev/null
  rm -rf "$TMP"
  [ "$GITTMP" = "$TMP" ] || rm -rf "$GITTMP/rt-fx" "$GITTMP/rt-sib"
  return 0
}
trap remove_leftovers EXIT

# build_fixture <pid-fact> [session-fact] -> FX, a scratch repo: the driver suite's mkconf shape
# plus RESUME_STALE_BOUND="1" and NEITHER resume knob (the NOTE arm wants the default announced),
# a tRun build README, a RUN.md at BUILDING carrying the session and the pid, ONE commit dated an
# hour ago so a clean tree reads STALE against the one-second bound and a "line newer than the
# last move" is any line dated now. Null global and system git config, the kit's seed idiom. The
# record names `run-branch: refs/heads/main`, the branch the fixture's HEAD has checked out, so this
# worktree holds it; a record naming no branch is the tick's NO RUN BRANCH skip, and every record
# an arm writes by hand names the branch its worktree is on (TOOL-dDerivedDocket-62).
# CONF_EXTRA, when set, is appended to the conf BEFORE the commit: a declared knob rides the
# hour-old commit, because a conf edited after it is a write dated now and the tree reads LIVE.
CONF_EXTRA=""
build_fixture() {
  FX="$GITTMP/rt-fx"; rm -rf "$FX"; mkdir -p "$FX/memory/builds/tRun"
  ( cd "$FX" && git init -q -b main . && git config user.email t@t.test && git config user.name t \
      && git config core.autocrlf false ) || { echo "FAIL fixture: git init failed under $FX"; exit 2; }
  # RE-SPELLED BY GIT: the tick prints worktree paths as `git worktree list` spells them, and on
  # Windows that is the long name of a directory this file may have reached by its 8.3 short one.
  FX=$(unset GIT_DIR GIT_WORK_TREE;  cd "$FX" && git rev-parse --show-toplevel )
  cat > "$FX/.unattended.conf" <<'EOF'
MEMORY_ROOT=memory
UNITS_REGION_CUTOFF="2026-08-19"
LANDER="echo land"
BYPASS_BAN="--no-verify"
GATE_CMD="true"
GATE_BOUND="3600"
UNIT_STALL_BOUND="1800"
RESUME_STALE_BOUND="1"
WIRING_CHECK="true"
KEEPALIVE_CREATE="CronCreate"
KEEPALIVE_DELETE="CronDelete"
PHASES_EXTRA=""
DOD_EXTRA=""
EOF
  [ -z "$CONF_EXTRA" ] || printf '%s\n' "$CONF_EXTRA" >> "$FX/.unattended.conf"
  printf -- '---\nslug: tRun\nnode: a\nopened: 2026-08-01\nstreams: architecture\nroster: ARCH\nids: ARCH-tRun-1\n---\n\n# tRun\n' > "$FX/memory/builds/tRun/README.md"
  printf '# tRun — run state\n\n<!-- run:generated -->\n<!-- /run:generated -->\n\n## Run facts\nwitness: abc\nphase: BUILDING\nsession: %s\npid: %s\nrun-branch: refs/heads/main\n\n## Parked\n' "${2:-$SID}" "$1" > "$FX/memory/builds/tRun/RUN.md"
  ( cd "$FX" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add -A \
      && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null GIT_COMMITTER_DATE="$(( $(date -u +%s) - 3600 )) +0000" \
         git commit -q -m fixture ) || { echo "FAIL fixture: the commit did not land in $FX"; exit 2; }
  remove_stubs
  FX_GITDIR=$( cd "$FX" && git rev-parse --absolute-git-dir )
  SIDECAR="$FX_GITDIR/unattended"
}
# add_sibling_worktree [branch] -> SIB, a linked worktree of FX on a new branch, `wave` unless named,
# added AFTER the fixture's commits so its copy of the record is the one they froze, re-spelled by
# git as the tick prints it. Nothing in it is written after the add: its copy is graded on its own
# clocks by any tick that ignores the run's branch, and that is the reading the arms stage RED.
add_sibling_worktree() {
  SIB="$GITTMP/rt-sib"; rm -rf "$SIB"
  ( cd "$FX" && git worktree add -q -b "${1:-wave}" "$SIB" ) >/dev/null 2>&1 || { print_bad "fixture: git worktree add failed under $SIB"; return 1; }
  SIB=$(unset GIT_DIR GIT_WORK_TREE;  cd "$SIB" && git rev-parse --show-toplevel )
}
# run_tick_over <tick> [args] — OUT, ERR and RC are what the tick did.
run_tick_over() {
  local t="$1"; shift
  OUT=$(bash "$t" --repo "$FX" "$@" 2>"$TMP/err"); RC=$?; ERR=$(cat "$TMP/err")
}
# THE THREE POLLS BELOW EXIT ON THEIR FACT, so their bounds are HANG BOUNDS of 120 s that the pass
# path never reaches (TOOL-aSparedSpawn-15 S6). They were 10 s, 5 s and 5 s, sized for a quiet host,
# and a spawn on a loaded node `a` costs 632 to 818 ms, so a poll whose every turn spawns ran out of
# turns before the fact it waited for arrived. Only the red path pays the bound, and each one names
# it on stderr when it is hit.
RT_HANG=120
# read_stub_log — the log once the launched stub has started its sleeper, polled up to the hang
# bound because the launch is detached and the child starts after the tick returned; the `sleeper`
# line is written after the `argv` line, so both are in. Empty when it never came.
read_stub_log() {
  local end=$(( EPOCHSECONDS + RT_HANG ))
  until [ -s "$STUB_LOG" ] && grep -q '^sleeper ' "$STUB_LOG"; do
    [ "$EPOCHSECONDS" -lt "$end" ] || { echo "read_stub_log: the stub never wrote its sleeper line within the ${RT_HANG} s hang bound" >&2; break; }
    sleep 0.5
  done
  cat "$STUB_LOG" 2>/dev/null || true
}
# measure_note_files <stderr> — how many `Declare one in <path> to change it` lines name a file that
# exists. The NOTE-path liveness read (TOOL-aWokenSentinel-13): an empty path, the specced defect's
# own signature, counts for nothing, and so does a NOTE that never printed.
measure_note_files() {
  local n=0 p pathf
  # A SCRATCH FILE. Landing the substitution in a variable first was the earlier shape here, and
  # its comment claimed that satisfied the shell-hygiene leg -- it satisfied only the NARROW
  # predicate. TOOL-cMendedVintage-12 widened the leg to follow one assignment, because a loop fed
  # by a here-string over a variable assigned from a command substitution is the same defect one
  # hop away, and this site is what that widening found on arrival.
  pathf=$(mktemp) || { echo "resume-tick.test: cannot create a scratch file for the NOTE-path read" >&2; return 1; }
  printf '%s\n' "$1" | sed -n 's/.*Declare one in \(.*\) to change it.*/\1/p' >"$pathf"
  while IFS= read -r p; do [ -n "$p" ] && [ -f "$p" ] && n=$((n+1)); done <"$pathf"
  rm -f "$pathf"
  printf '%s' "$n"
}
# seed_log <n> <utc> [slug] [sidecar] — n attempt lines in the sidecar, all stamped <utc>; tRun in
# the fixture's own sidecar unless an arm names another tree's.
seed_log() {
  local i s="${3:-tRun}" d="${4:-$SIDECAR}"; mkdir -p "$d"
  for i in $(seq 1 "$1"); do printf '%s attempt %s session %s pid 999999999 pid-alive no out %s/resume.%s.%s.out\n' "$2" "$i" "$SID" "$d" "$s" "$i"; done >> "$d/resume.$s.log"
}
# derive_winpid <bash-pid> — the pid the tick's kill would take for a backgrounded `sleep`: under
# MSYS its WINDOWS pid (ps's WINPID column, polled until the forked child has exec'd into `sleep`),
# the bash pid elsewhere; empty when it never came, which every arm refuses to probe with.
derive_winpid() {
  local w="" end=$(( EPOCHSECONDS + RT_HANG ))
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*)
      while :; do
        w=$(ps -p "$1" | awk -v p="$1" 'NR>1 && $1==p && $NF ~ /sleep/ {print $4}'); [ -n "$w" ] && break
        [ "$EPOCHSECONDS" -lt "$end" ] || { echo "derive_winpid: $1 never showed an exec'd sleep within the ${RT_HANG} s hang bound" >&2; break; }
        sleep 0.5
      done ;;
    *) w=$1 ;;
  esac
  printf '%s' "$w"
}
# read_task_gone <winpid> — the count of `No tasks are running` lines `tasklist` prints for that pid,
# polled until it reads 1 or the hang bound passes (TOOL-aGraftedHelix-34 S6). `taskkill //F`
# returns while the process may still be terminating, and an eight-wide pool widens that window: the
# AC4 and AC13 arms read `tasklist` at once and redded there while green alone and in order. A tick
# that never killed still reads 0, after the bound, so the arms keep their failing case; a landed
# kill reads 1 at the first poll that sees it.
read_task_gone() {
  local c=0 end=$(( EPOCHSECONDS + RT_HANG ))
  while :; do
    c=$(tasklist //FI "PID eq $1" 2>/dev/null | grep -c 'No tasks are running')
    [ "$c" = 1 ] && break
    [ "$EPOCHSECONDS" -lt "$end" ] || { echo "read_task_gone: $1 was still listed at the ${RT_HANG} s hang bound" >&2; break; }
    sleep 0.2
  done
  printf '%s' "$c"
}
NOW_UTC=$(date -u +%Y-%m-%dT%H:%M:%SZ)
OLD_UTC=$(date -u -d "@$(( $(date -u +%s) - 7200 ))" +%Y-%m-%dT%H:%M:%SZ)
UTC_RE='^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z '

# ---- AC8: a root that is not a git repository is REFUSED naming the dir, exit 2; the kit dir is
# ---- derived from $0 and the tick spells no path outside its own directory.
mkdir -p "$TMP/notrepo"
OUT=$(bash "$TICK" --repo "$TMP/notrepo" 2>&1); RC=$?
check_same "AC8 a non-repo root exits 2" "$RC" "2"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fail:-0}" = 0 ] && echo "PASS (${pass:-1} assertions)" || echo "FAIL (${pass:-1} assertions)"; [ "${fail:-0}" = 0 ] && exit 0; exit 1; fi
check_hit "$OUT" "REFUSED — $TMP/notrepo is not a git repository, so there is no worktree list to walk" "AC8 the refusal names the dir"
check_same "AC8 the kit dir is derived from \$0" "$(grep -c 'dirname "$0"' "$HERE/resume-tick.sh")" "1"
check_same "AC8 the tick spells no kit path by literal" "$(grep -cE ''"${PFX}"'(unattended|lib|memory-tree|run-gates)' "$HERE/resume-tick.sh")" "0"
# ...and a root with no conf is refused too, before any walk.
build_fixture 999999999; rm -f "$FX/.unattended.conf"
OUT=$(bash "$TICK" --repo "$FX" 2>&1); RC=$?
check_same "AC8 a root with no conf exits 2" "$RC" "2"
check_hit "$OUT" "carries no .unattended.conf, so the tick has no bounds to read" "AC8 the no-conf refusal"

# ---- AC7: --dry-run prints the decision it WOULD act on with ` (dry-run)` appended and does
# ---- nothing — no launch, no kill, no sidecar line, no launcher, no login probe; an empty walk is
# ---- an announced nothing at exit 0.
build_fixture 999999999
run_tick_over "$TICK" --dry-run
check_same "AC7 dry-run exits 0" "$RC" "0"
check_hit "$OUT" "resume-tick: tRun · $FX · resumed · attempt 1 · out $SIDECAR/resume.tRun." "AC7 dry-run prints the resumed decision"
check_same "AC7 the decision line ends (dry-run)" "$(printf '%s\n' "$OUT" | grep -c ' (dry-run)$')" "1"
check_same "AC7 dry-run invokes nothing" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
check_same "AC7 dry-run writes no sidecar line" "$([ -s "$SIDECAR/resume.tRun.log" ] && echo written || echo none)" "none"
check_same "AC7 dry-run writes no launcher" "$(ls "$SIDECAR"/resume.tRun.*.sh 2>/dev/null | grep -c '')" "0"
build_fixture 999999999 absent
run_tick_over "$TICK"
check_same "AC7 an empty walk exits 0" "$RC" "0"
check_same "AC7 an empty walk is announced" "$OUT" "resume-tick: no bound run in 1 worktree(s)"
# ...AC5's pass half: the two NOTEs name the root conf's path, a file that exists, once each.
check_same "AC5 the NOTE for RESUME_ATTEMPTS prints once" "$(printf '%s\n' "$ERR" | grep -c 'declares no RESUME_ATTEMPTS')" "1"
check_same "AC5 the NOTE for RESUME_TURNS prints once" "$(printf '%s\n' "$ERR" | grep -c 'declares no RESUME_TURNS')" "1"
check_same "AC5 both NOTEs name a file that exists" "$(measure_note_files "$ERR")" "2"

# ---- AC2: a logged-out CLI is an ANNOUNCED skip at exit 0 — the stub saw `auth status` and no
# ---- `-p`, and no sidecar line was written; a LIVE record probes neither login nor the stub.
build_fixture 999999999
STUB_LOGGED_IN=false run_tick_over "$TICK"
check_same "AC2 logged-out exits 0" "$RC" "0"
check_hit "$OUT" "resume-tick: tRun · $FX · SKIP — the CLI is not logged in on this node; nothing can resume tRun" "AC2 the logged-out skip is announced"
check_same "AC2 the stub saw auth status" "$(grep -c 'argv auth status' "$STUB_LOG")" "1"
check_same "AC2 the stub saw no -p" "$(grep -c 'argv -p' "$STUB_LOG")" "0"
check_same "AC2 no sidecar line" "$([ -s "$SIDECAR/resume.tRun.log" ] && echo written || echo none)" "none"
# The gate log is dated five minutes AHEAD: against the fixture's one-second bound a file touched
# `now` is stale by the time the driver reads it two seconds later, and the arm was green or red on
# the clock's mercy — measured both ways on node `a`.
mkdir -p "$FX_GITDIR/gate-logs" && touch -d '+5 minutes' "$FX_GITDIR/gate-logs/leg.log"; rm -f "$STUB_LOG"
run_tick_over "$TICK"
check_same "AC2 a LIVE record exits 0" "$RC" "0"
check_hit "$OUT" "resume-tick: tRun · $FX · beat · unattended: beat — tRun · skipped: RUN_CLAIMS is off" "AC2 a LIVE record takes the beat row, which names the switch it is off by"
check_same "AC2 a LIVE record consults neither login nor the stub" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
# ...and the login probe's bound is a bound on the CLOCK, not on the verdict
# (`memory/gotchas/bounded-through-a-pipe-is-unbounded`): a stub whose `auth status` leaves a
# sleeper behind holding its stdout answers logged-out, and the tick returns while the sleeper still
# runs rather than when it ends. The arm asserts the orphan is ALIVE once the tick has returned,
# because the message half of this class is always right and a clock under a pool measures the node.
# The orphan sleeps STUB_HOLD_S and writes its pid beside the stub; the arm kills it by that pid.
# RED against a tick reading the answer through `$( )`: the tick returns after the orphan ended.
mkdir -p "$TMP/stub2"
printf '#!/bin/sh\nsleep %s &\nprintf "%%s\\n" "$!" > %q\nprintf "{\\n  \\"loggedIn\\": false\\n}\\n"\nexit 0\n' "$STUB_HOLD_S" "$TMP/stub2/orphan.pid" > "$TMP/stub2/claude"; chmod +x "$TMP/stub2/claude"
build_fixture 999999999
PATH="$TMP/stub2:$PATH" run_tick_over "$TICK"
check_hit "$OUT" "SKIP — the CLI is not logged in on this node" "AC2 a sleeper behind the CLI still yields the logged-out skip"
ORPHAN=$(cat "$TMP/stub2/orphan.pid" 2>/dev/null); ORPHAN_W=""
[ -z "$ORPHAN" ] || ORPHAN_W=$(derive_winpid "$ORPHAN")
if [ -n "$ORPHAN_W" ]; then
  check_same "AC2 the CLI's orphan is still running when the tick has returned, so the tick did not wait on it" "$(check_pid_alive "$ORPHAN_W")" "yes"
else
  print_bad "AC2 fixture: no pid derives from the orphan's pid file [$ORPHAN], which the process table no longer lists or the stub never wrote, so the arm would probe an empty value and prove nothing"
fi
[ -z "$ORPHAN" ] || kill "$ORPHAN" 2>/dev/null

# ---- AC1: the STALE fixture with a dead recorded pid is RESUMED: one line ending in the .out path,
# ---- the stub's sleeper alive once the tick has returned (the launch is DETACHED), the argv
# ---- carrying the session, the flag, the turns and the payload's first instruction, the sidecar
# ---- line stamped and counted, the launcher beside it. The bound is 1800 s here, not the suite's
# ---- 1: the hour-old commit still reads STALE, and the in-flight read-back below needs the launch
# ---- line INSIDE the bound when the second tick runs seconds later (round 2, defect D).
CONF_EXTRA='RESUME_STALE_BOUND="1800"' build_fixture 999999999
run_tick_over "$TICK"
check_same "AC1 exits 0" "$RC" "0"
check_same "AC1 one decision line" "$(printf '%s\n' "$OUT" | grep -c '^resume-tick: ')" "1"
check_hit "$OUT" "resume-tick: tRun · $FX · resumed · attempt 1 · out $SIDECAR/resume.tRun." "AC1 the resumed decision line"
LOG=$(read_stub_log)
# The sleeper is the detachment signal: a tick that waited on its launch returns after the hold, when
# the sleeper has ended. Read by its Windows pid under MSYS, the probe pair the U12 and AC13 arms use.
SLEEPER=$(printf '%s\n' "$LOG" | sed -n 's/^sleeper \([0-9][0-9]*\)$/\1/p' | head -n 1); SLEEPER_W=""
[ -z "$SLEEPER" ] || SLEEPER_W=$(derive_winpid "$SLEEPER")
if [ -n "$SLEEPER_W" ]; then
  check_same "AC1 the stub's sleeper is alive when the tick has returned, so the launch is detached" "$(check_pid_alive "$SLEEPER_W")" "yes"
else
  print_bad "AC1 fixture: no pid derives from the stub log's sleeper line [$SLEEPER], which the process table no longer lists or the log never carried, so the detachment arm would probe an empty value and prove nothing"
fi
# TOOL-dWellOiledMachine-6 S11: the argv is `build_act_launch`'s, so it carries the session through
# `--resume`, the one `--settings` grant, and neither a permission-skipping flag nor `--session-id`.
check_hit "$LOG" " --resume $SID --max-turns 40" "AC1 the stub was launched with the session and the turns, in build_act_launch's argv"
check_hit "$LOG" " --settings " "AC1 ...under the one --settings grant"
check_miss "$LOG" "--dangerously-skip-permissions" "AC1 ...and no permission-skipping flag"
check_miss "$LOG" "--session-id" "AC1 ...and no --session-id beside --resume"
check_miss "$LOG" "done" "AC1 the stub is still running when the tick has returned"
check_hit "$LOG" "--keepalive-id" "AC1 the payload carries its first instruction"
check_hit "$LOG" "/unattended.sh --resume tRun --keepalive-id" "AC1 the payload names the driver beside the tick — absolute here, because the scratch kit is outside the fixture root"
# TOOL-aSparedHolder-1: the resumed CLI sees the background-wait ceiling OFF. `-p` stops a background
# agent or Workflow ten minutes after its last turn (measured 2026-10-11 on node a, CLI 2.1.292: a
# 5 s ceiling stopped a background agent, 0 waited and took the follow-up turn), and every resumed
# aFrugalTurnstile session died that way. The stub logs the value it inherited, so this grades the
# environment the CLI gets, not the launcher's text. And the payload reaps the idle-wakes the dead
# session's store carried in, where nine piled up across nine resumes on 2026-10-10.
check_same "AC1 the resumed CLI inherits the background-wait ceiling 0" "$(printf '%s\n' "$LOG" | sed -n 's/^bgwait //p' | head -n 1)" "0"
check_hit "$LOG" "delete every idle-wake job your scheduler lists" "AC1 the payload reaps the idle-wakes a resumed session carries"
check_same "AC1 the stub saw auth status first" "$(head -n 1 "$STUB_LOG" | grep -c 'argv auth status')" "1"
check_same "AC1 one sidecar line" "$(grep -c '' "$SIDECAR/resume.tRun.log")" "1"
check_same "AC1 the sidecar line starts with a UTC stamp" "$(grep -cE "$UTC_RE" "$SIDECAR/resume.tRun.log")" "1"
check_hit "$(cat "$SIDECAR/resume.tRun.log")" " attempt 1 session $SID pid 999999999 pid-alive no out $SIDECAR/resume.tRun." "AC1 the sidecar line's fields"
check_same "AC1 the launcher exists beside the log" "$(ls "$SIDECAR"/resume.tRun.*.sh 2>/dev/null | grep -c '')" "1"
check_same "AC1 the launcher records the argv" "$(grep -c -- "--resume $SID --max-turns 40" "$SIDECAR"/resume.tRun.*.sh)" "1"
# TOOL-aGraftedHelix-8: the relaunch IS the self-heal, so the fixture's health log (I3, under its git
# common dir) holds ONE run-resumed line naming the slug, the attempt, the session and the kill —
# `none`, because the recorded pid is dead and nothing was killed.
check_same "AGH8 the relaunch appended one run-resumed line" \
  "$(read_health_lines "$FX" --key source=resume-tick --class run-resumed | read_health_detail)" "tRun attempt 1 session $SID killed none"
OUT_PATH=$(sed -n 's/.* out //p' "$SIDECAR/resume.tRun.log" | head -n 1); OUT_PATH=${OUT_PATH%% launched *}
check_same "AC1 the .out the line names is the one the launcher writes" "$(grep -c -- ">$OUT_PATH" "$SIDECAR"/resume.tRun.*.sh)" "1"
# ...AC13, the LAUNCHED PID (closing review id 3): the line ends `launched <pid> <utc> <image>` —
# the pid, the stamp taken once the launch returned, the image holding it (round 2, defect A) —
# and that pid is alive under all three: the launcher shell, whose child is the stub still
# sleeping. So a second STALE tick with the tree unmoved is the announced IN-FLIGHT skip, one line,
# no second launch, no second attempt line. RED against a tick copy with the in-flight branch
# removed: attempt 2 launches, two lines.
LAUNCHED=$(sed -n 's/.* launched //p' "$SIDECAR/resume.tRun.log" | head -n 1)
check_same "AC13 the launched field is the pid, a UTC stamp and an image" "$(printf '%s' "$LAUNCHED" | grep -cE '^[0-9]+ [0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z [^ ]')" "1"
LAUNCHED=${LAUNCHED%% *}
check_same "AC13 the attempt line carries the launched pid" "$(printf '%s' "$LAUNCHED" | grep -cE '^[0-9]+$')" "1"
check_same "AC13 the launched pid is alive after the tick returned" "$(check_pid_alive "$LAUNCHED")" "yes"
run_tick_over "$TICK"
check_same "AC13 a second STALE tick exits 0" "$RC" "0"
check_hit "$OUT" "resume-tick: tRun · $FX · skip · IN-FLIGHT · launched $LAUNCHED alive since " "AC13 the second tick reads the launch as in flight"
check_same "AC13 the second tick launched nothing" "$(grep -c 'argv -p' "$STUB_LOG")" "1"
check_same "AC13 the second tick wrote no attempt line" "$(grep -c '' "$SIDECAR/resume.tRun.log")" "1"
check_same "AGH8 the in-flight skip appended no health line" "$(read_health_lines "$FX" | grep -c '')" "1"

# ---- AC3: the cap is CONSECUTIVE, not lifetime. Six lines newer than the last move (the hour-old
# ---- commit) exhaust it and invoke nothing; six lines OLDER than it launch attempt 7, because a
# ---- move resets the count; five newer lines launch attempt 6.
build_fixture 999999999; seed_log 6 "$NOW_UTC"
run_tick_over "$TICK"
check_same "AC3 exhausted exits 0" "$RC" "0"
check_hit "$OUT" "resume-tick: tRun · $FX · skip · ATTEMPTS EXHAUSTED · last $NOW_UTC · out $SIDECAR/resume.tRun.6.out" "AC3 six newer lines exhaust the cap naming the last"
check_same "AC3 exhausted invokes nothing" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
check_same "AC3 exhausted writes no line" "$(grep -c '' "$SIDECAR/resume.tRun.log")" "6"
build_fixture 999999999; seed_log 6 "$OLD_UTC"
run_tick_over "$TICK"
check_hit "$OUT" "· resumed · attempt 7 · out " "AC3 six lines older than the last move launch attempt 7"
check_same "AC3 the seventh line landed" "$(grep -c ' attempt 7 ' "$SIDECAR/resume.tRun.log")" "1"
build_fixture 999999999; seed_log 5 "$NOW_UTC"
run_tick_over "$TICK"
check_hit "$OUT" "· resumed · attempt 6 · out " "AC3 five newer lines launch attempt 6"

# ---- AC4 (TOOL-aSparedHolder-1): a LIVE recorded pid the tick did NOT launch is REPORTED, never
# ---- killed. On 2026-10-10 the tick killed aFrugalTurnstile's interactive session, alive and waiting
# ---- on a Workflow whose agent sat in one Bash call for two hours, and relaunched it headless. The
# ---- sleep outlives the tick, the stub saw nothing (no login probe, no -p), no attempt line is
# ---- written, and the health log holds one stale-live-pid line naming the pid. RED against the
# ---- tick before this unit: the sleep is gone and attempt 1 launches.
sleep 300 & SLEEP_PID=$!
WPID=$(derive_winpid "$SLEEP_PID")
if [ -n "$WPID" ]; then
  build_fixture "$WPID"
  run_tick_over "$TICK"
  check_same "AC4 a live unlaunched pid exits 0" "$RC" "0"
  check_hit "$OUT" "resume-tick: tRun · $FX · skip · STALE OVER A LIVE PID · pid $WPID is alive and this tick did not launch it, so nothing is killed or launched" "AC4 a live pid the tick did not launch is reported by name"
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*) check_same "AC4 the sleep is still listed by tasklist" "$(tasklist //FI "PID eq $WPID" 2>/dev/null | grep -c 'sleep.exe')" "1" ;;
    *) check_same "AC4 the sleep is still alive" "$(kill -0 "$SLEEP_PID" 2>/dev/null && echo alive || echo gone)" "alive" ;;
  esac
  check_same "AC4 the report invokes nothing" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
  check_same "AC4 the report writes no attempt line" "$([ -e "$SIDECAR/resume.tRun.log" ] && echo written || echo none)" "none"
  check_same "AC4 the report appends one stale-live-pid health line naming the pid" \
    "$(read_health_lines "$FX" --key source=resume-tick --class stale-live-pid | read_health_detail | cut -d' ' -f1-3)" "tRun pid $WPID"
  run_tick_over "$TICK" --dry-run
  check_hit "$OUT" "STALE OVER A LIVE PID · pid $WPID is alive and this tick did not launch it, so nothing is killed or launched (dry-run)" "AC4 dry-run names the report"
  check_same "AC4 dry-run appends no health line" "$(read_health_lines "$FX" --class stale-live-pid | grep -c '')" "1"
else
  print_bad "AC4 fixture: no pid for the background sleep, so the report arm would probe an empty value and prove nothing"
fi
kill "$SLEEP_PID" 2>/dev/null; wait "$SLEEP_PID" 2>/dev/null; SLEEP_PID=""

# ---- U12 (TOOL-aWokenSentinel-12 AC1): a LOGGED-OUT node KILLS NOTHING. The login probe precedes
# ---- the kill, so a STALE run whose LAUNCHED pid is alive and hung on a logged-out CLI is the
# ---- announced skip: the sleep is still listed afterwards, the stub saw `auth status` and no `-p`,
# ---- and no attempt line was added. Seeded on the launched pid since TOOL-aSparedHolder-1, because
# ---- a live RECORDED pid the tick did not launch is never a kill target at all (AC4). RED against a
# ---- tick copy with the two calls swapped — the sleep is gone, which is a killed session with no
# ---- resumer (`memory/gotchas/destructive-step-before-its-precondition`).
sleep 300 & SLEEP_PID=$!
WPID=$(derive_winpid "$SLEEP_PID")
if [ -n "$WPID" ]; then
  build_fixture 999999999; seed_log 1 "$OLD_UTC"
  sed -i "\$ s/\$/ launched $WPID/" "$SIDECAR/resume.tRun.log"
  STUB_LOGGED_IN=false run_tick_over "$TICK"
  check_same "U12 logged-out with a live launched pid exits 0" "$RC" "0"
  check_hit "$OUT" "resume-tick: tRun · $FX · SKIP — the CLI is not logged in on this node; nothing can resume tRun" "U12 the logged-out skip is announced"
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*) check_same "U12 the sleep is still listed by tasklist" "$(tasklist //FI "PID eq $WPID" 2>/dev/null | grep -c 'sleep.exe')" "1" ;;
    *) check_same "U12 the sleep is still alive" "$(kill -0 "$SLEEP_PID" 2>/dev/null && echo alive || echo gone)" "alive" ;;
  esac
  check_same "U12 the stub saw auth status" "$(grep -c 'argv auth status' "$STUB_LOG")" "1"
  check_same "U12 the stub saw no -p" "$(grep -c 'argv -p' "$STUB_LOG")" "0"
  check_same "U12 no attempt line was added" "$(grep -c '' "$SIDECAR/resume.tRun.log")" "1"
else
  print_bad "U12 fixture: no pid for the background sleep, so the logged-out arm would probe an empty value and prove nothing"
fi
kill "$SLEEP_PID" 2>/dev/null; wait "$SLEEP_PID" 2>/dev/null; SLEEP_PID=""

# ---- AC13, the HUNG half (closing review id 3): the newest attempt line is OLDER than the run's
# ---- last move and its launched pid is alive — a resumed session that ran, moved the tree, then
# ---- hung — so the tick kills that pid's tree beside the recorded pid's and launches attempt 2.
# ---- RED against a tick copy without the launched-pid kill: the sleep survives.
sleep 300 & SLEEP_PID=$!
WPID=$(derive_winpid "$SLEEP_PID")
if [ -n "$WPID" ]; then
  build_fixture 999999999; seed_log 1 "$OLD_UTC"
  sed -i "\$ s/\$/ launched $WPID/" "$SIDECAR/resume.tRun.log"
  run_tick_over "$TICK"
  check_hit "$OUT" "· resumed · attempt 2 · out " "AC13 a hung launched session is relaunched"
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*) check_same "AC13 the hung launched pid is gone from tasklist" "$(read_task_gone "$WPID")" "1" ;;
    *) check_same "AC13 the hung launched pid is gone" "$(kill -0 "$SLEEP_PID" 2>/dev/null && echo alive || echo gone)" "gone" ;;
  esac
else
  print_bad "AC13 fixture: no pid for the background sleep, so the hung-launcher arm would probe an empty value and prove nothing"
fi
kill "$SLEEP_PID" 2>/dev/null; wait "$SLEEP_PID" 2>/dev/null; SLEEP_PID=""

# ---- AC13, the launched pid's IMAGE and START (round 2, defect A): the attempt line carries
# ---- `launched <pid> <utc> <image>` and the next tick probes all three, so a number some other
# ---- process now holds is not the launch. Seeded with the suite's own sleep under `claude.exe`:
# ---- older than the last move, the sleep SURVIVES and attempt 2 launches; newer than the last
# ---- move, it must not read IN-FLIGHT. Then under the sleep's own image but a stamp older than
# ---- its start — the same-image recycle — the sleep survives too. RED against a tick copy probing
# ---- the launched pid by number: the sleep is gone, then IN-FLIGHT.
sleep 300 & SLEEP_PID=$!
WPID=$(derive_winpid "$SLEEP_PID")
if [ -n "$WPID" ]; then
  build_fixture 999999999; seed_log 1 "$OLD_UTC"
  sed -i "\$ s/\$/ launched $WPID $OLD_UTC claude.exe/" "$SIDECAR/resume.tRun.log"
  run_tick_over "$TICK"
  check_hit "$OUT" "· resumed · attempt 2 · out " "AC13 a launched number under a foreign image is relaunched"
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*) check_same "AC13 a launched number under a foreign image is not killed" "$(tasklist //FI "PID eq $WPID" 2>/dev/null | grep -c 'sleep.exe')" "1" ;;
    *) check_same "AC13 a launched number under a foreign image is not killed" "$(kill -0 "$SLEEP_PID" 2>/dev/null && echo alive || echo gone)" "alive" ;;
  esac
  # ...the sleep must still be alive here, or the next seed reads `no` for the wrong reason.
  check_same "AC13 fixture: the sleep is alive before the newer seed" "$(check_pid_alive "$WPID")" "yes"
  build_fixture 999999999; seed_log 1 "$NOW_UTC"
  sed -i "\$ s/\$/ launched $WPID $NOW_UTC claude.exe/" "$SIDECAR/resume.tRun.log"
  run_tick_over "$TICK"
  check_miss "$OUT" "IN-FLIGHT" "AC13 a newer line under a foreign image does not read IN-FLIGHT"
  check_hit "$OUT" "· resumed · attempt 2 · out " "AC13 a newer line under a foreign image is relaunched"
  build_fixture 999999999; seed_log 1 "$OLD_UTC"
  sed -i "\$ s/\$/ launched $WPID $OLD_UTC $(read_pid_image "$WPID")/" "$SIDECAR/resume.tRun.log"
  run_tick_over "$TICK"
  check_hit "$OUT" "· resumed · attempt 2 · out " "AC13 a same-image number started after its launch stamp is relaunched"
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*) check_same "AC13 a same-image number started after its launch stamp is not killed" "$(tasklist //FI "PID eq $WPID" 2>/dev/null | grep -c 'sleep.exe')" "1" ;;
    *) check_same "AC13 a same-image number started after its launch stamp is not killed" "$(kill -0 "$SLEEP_PID" 2>/dev/null && echo alive || echo gone)" "alive" ;;
  esac
else
  print_bad "AC13 fixture: no pid for the background sleep, so the launched-image arm would probe an empty value and prove nothing"
fi
kill "$SLEEP_PID" 2>/dev/null; wait "$SLEEP_PID" 2>/dev/null; SLEEP_PID=""
# ...and the CLASS, not the instance: this defect was the second call of one function with half its
# contract, so no kit file may call `check_pid_alive` with the pid alone. The suites are excluded —
# their own pid-only assertions above are deliberate. Read 2 at the tip before the fold.
check_same "AC13 no kit call site probes a pid without its image and stamp" "$(grep -cE 'check_pid_alive "\$[A-Za-z_]+"( *\)|$)' "$HERE/resume-tick.sh" "$DRV_HERE/unattended.sh" "$DRV_HERE/lib-unattended.sh" | awk -F: '{s+=$2} END{print s+0}')" "0"

# ---- AC13, the in-flight BOUND (round 2, defect D): a launched line newer than the last move with
# ---- a live launcher is the skip only while the line is inside `--liveness`'s `stale-bound`; past
# ---- it the resumer is HUNG before its first turn, takes the kill row and counts against the cap —
# ---- attempt 2 launches and the sleep is gone. Bound 1800 s over the hour-old commit: a line
# ---- stamped now is inside it, one stamped 45 minutes back is newer than the commit and past it.
# ---- The `launched` stamp is taken AFTER the sleep starts, so its start-time compare reads it as
# ---- the launch. RED against a tick copy with no bound: the second seed reads IN-FLIGHT forever.
sleep 300 & SLEEP_PID=$!
WPID=$(derive_winpid "$SLEEP_PID")
LAUNCH_UTC=$(date -u +%Y-%m-%dT%H:%M:%SZ)
MID_UTC=$(date -u -d "@$(( $(date -u +%s) - 2700 ))" +%Y-%m-%dT%H:%M:%SZ)
if [ -n "$WPID" ]; then
  CONF_EXTRA='RESUME_STALE_BOUND="1800"' build_fixture 999999999; seed_log 1 "$LAUNCH_UTC"
  sed -i "\$ s/\$/ launched $WPID $LAUNCH_UTC $(read_pid_image "$WPID")/" "$SIDECAR/resume.tRun.log"
  run_tick_over "$TICK"
  check_hit "$OUT" "resume-tick: tRun · $FX · skip · IN-FLIGHT · launched $WPID alive since $LAUNCH_UTC" "AC13 a launched line inside the bound with a live launcher is the skip"
  check_same "AC13 the in-flight skip invokes nothing" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
  CONF_EXTRA='RESUME_STALE_BOUND="1800"' build_fixture 999999999; seed_log 1 "$MID_UTC"
  sed -i "\$ s/\$/ launched $WPID $LAUNCH_UTC $(read_pid_image "$WPID")/" "$SIDECAR/resume.tRun.log"
  run_tick_over "$TICK"
  check_hit "$OUT" "· resumed · attempt 2 · out " "AC13 a launched line past the bound is hung and relaunched"
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*) check_same "AC13 the launcher hung past the bound is gone from tasklist" "$(read_task_gone "$WPID")" "1" ;;
    *) check_same "AC13 the launcher hung past the bound is gone" "$(kill -0 "$SLEEP_PID" 2>/dev/null && echo alive || echo gone)" "gone" ;;
  esac
else
  print_bad "AC13 fixture: no pid for the background sleep, so the in-flight-bound arm would probe an empty value and prove nothing"
fi
kill "$SLEEP_PID" 2>/dev/null; wait "$SLEEP_PID" 2>/dev/null; SLEEP_PID=""

# ---- AC17 (round 2, defect C): a launch that FAILS is announced as one. `cygpath` stubbed to name a
# ---- bash that does not exist makes `Start-Process` fail, and the pid file then holds an error text
# ---- rather than a number: no `launched` token on the attempt line, `launch failed: <first line>`
# ---- instead of `resumed`, and the line still counts toward the cap. MSYS only — the POSIX detach
# ---- always has a `$!` — and the arm says so where it cannot run. RED against a tick copy sieving
# ---- every digit of the pid file: `launched 12` and `resumed`.
case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*)
    mkdir -p "$TMP/stubcp"; printf '#!/bin/sh\necho /nonexistent/bash.exe\n' > "$TMP/stubcp/cygpath"; chmod +x "$TMP/stubcp/cygpath"
    build_fixture 999999999
    PATH="$TMP/stubcp:$PATH" run_tick_over "$TICK"
    check_same "AC17 a failed launch exits 0" "$RC" "0"
    check_hit "$OUT" "resume-tick: tRun · $FX · launch failed: Start-Process : This command cannot be run due to the error: The system cannot find the file specified." "AC17 a failed launch is announced with the launcher's first line"
    check_miss "$OUT" "resumed" "AC17 a failed launch is not reported as resumed"
    check_same "AC17 the attempt line carries no launched token" "$(grep -c ' launched ' "$SIDECAR/resume.tRun.log")" "0"
    check_same "AC17 the attempt line still counts" "$(grep -c ' attempt 1 session ' "$SIDECAR/resume.tRun.log")" "1"
    check_same "AC17 the stub was not launched" "$(grep -c 'argv -p' "$STUB_LOG")" "0"
    # TOOL-aGraftedHelix-8: a relaunch that failed is ONE resume-failed line, never a run-resumed one.
    check_same "AGH8 the failed launch appended one resume-failed line and no run-resumed one" \
      "$(read_health_lines "$FX" --key source=resume-tick | awk -F'\t' '{ c = d = ""; for (i = 1; i <= NF; i++) { if (index($i, "class=") == 1) c = substr($i, 7); if (index($i, "detail=") == 1) d = substr($i, 8) } print c "|" substr(d, 1, 15) }' | tr '\n' ';')" "resume-failed|tRun attempt 1 ;"
    rm -rf "$TMP/stubcp" ;;
  *) echo "skip AC17 · the POSIX detach records \$! and cannot fail the way Start-Process does; the arm runs under MSYS only" ;;
esac

# ---- AC14 (closing review id 1, the BLOCKER): an UNTRACKED RUN.md carrying a live session id in
# ---- a tree older than the bound is announced and SKIPPED — no liveness probe, no attempt line,
# ---- no launcher, nothing invoked — and `git add` of the same file makes the same tick launch.
# ---- The lease is read from the INDEX blob, so the working copy's bytes decide nothing: with the
# ---- tracked record's session rewritten on disk to a second id, the launch still names the index's.
# ---- RED against a tick copy globbing the filesystem: the untracked drop launches.
build_fixture 999999999 absent
mkdir -p "$FX/memory/builds/tDrop"
printf -- '---\nslug: tDrop\nnode: a\nopened: 2026-08-01\nstreams: architecture\nroster: ARCH\nids: ARCH-tDrop-1\n---\n\n# tDrop\n' > "$FX/memory/builds/tDrop/README.md"
printf '# tDrop — run state\n\n<!-- run:generated -->\n<!-- /run:generated -->\n\n## Run facts\nwitness: abc\nphase: BUILDING\nsession: %s\npid: 999999999\nrun-branch: refs/heads/main\n\n## Parked\n' "$SID" > "$FX/memory/builds/tDrop/RUN.md"
touch -d '-1 hour' "$FX/memory/builds/tDrop/README.md" "$FX/memory/builds/tDrop/RUN.md"
run_tick_over "$TICK"
check_same "AC14 an untracked record exits 0" "$RC" "0"
check_hit "$OUT" "resume-tick: tDrop · $FX · skip · RUN.md is not tracked, and the tick launches only on a lease the index holds" "AC14 the untracked record is announced and skipped"
check_same "AC14 the untracked record invokes nothing" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
check_same "AC14 the untracked record writes no attempt line and no launcher" "$([ -s "$SIDECAR/resume.tDrop.log" ] && echo written || echo none) · $(ls "$SIDECAR"/resume.tDrop.*.sh 2>/dev/null | grep -c '')" "none · 0"
check_same "AC14 one line, the skip, and no bound-run line for the tracked absent record" "$(printf '%s\n' "$OUT" | grep -c '^resume-tick: ')" "1"
( cd "$FX" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add memory/builds/tDrop )
run_tick_over "$TICK"
check_hit "$OUT" "resume-tick: tDrop · $FX · resumed · attempt 1 · out " "AC14 the same record staged is launched by the same tick"
check_same "AC14 the staged record's line landed" "$(grep -c ' attempt 1 session ' "$SIDECAR/resume.tDrop.log")" "1"
# ...the working copy may not DRIFT from the index blob either (round 2, defect B): the verdict and
# the kill target are `--liveness`'s reads of the file ON DISK, so a tracked record whose working
# copy differs from its index blob is announced and skipped before the probe — no launcher, no
# attempt line, nothing invoked. RED against a tick copy without the `diff --quiet` gate: attempt 1
# launches on the index's id.
build_fixture 999999999
sed -i "s/^session: .*/session: 99999999-aaaa-bbbb-cccc-dddddddddddd/" "$FX/memory/builds/tRun/RUN.md"
touch -d '-1 hour' "$FX/memory/builds/tRun/RUN.md"
run_tick_over "$TICK"
check_same "AC14 a drifted working copy exits 0" "$RC" "0"
check_hit "$OUT" "resume-tick: tRun · $FX · skip · RUN.md differs from the index, and the tick acts only on the lease the index holds" "AC14 a tracked record whose working copy drifted from the index is announced and skipped"
check_same "AC14 the drifted record invokes nothing" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
check_same "AC14 the drifted record writes no attempt line and no launcher" "$([ -s "$SIDECAR/resume.tRun.log" ] && echo written || echo none) · $(ls "$SIDECAR"/resume.tRun.*.sh 2>/dev/null | grep -c '')" "none · 0"
check_same "AC14 the working copy's id reached no launcher" "$(grep -l -- '99999999-aaaa' "$SIDECAR"/resume.tRun.*.sh 2>/dev/null | grep -c '')" "0"
# ...and a working copy that AIMS the kill — `pid:` rewritten on disk to the suite's own sleep under
# `pid-image: absent`, the index still naming a dead number — kills nothing and prints the same skip.
sleep 300 & SLEEP_PID=$!
WPID=$(derive_winpid "$SLEEP_PID")
if [ -n "$WPID" ]; then
  build_fixture 999999999
  sed -i "s/^pid: .*/pid: $WPID\npid-image: absent/" "$FX/memory/builds/tRun/RUN.md"
  touch -d '-1 hour' "$FX/memory/builds/tRun/RUN.md"
  run_tick_over "$TICK"
  check_hit "$OUT" "resume-tick: tRun · $FX · skip · RUN.md differs from the index, and the tick acts only on the lease the index holds" "AC14 a working copy aiming the kill at a live pid is skipped"
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*) check_same "AC14 the pid the working copy aimed at is still listed by tasklist" "$(tasklist //FI "PID eq $WPID" 2>/dev/null | grep -c 'sleep.exe')" "1" ;;
    *) check_same "AC14 the pid the working copy aimed at is still alive" "$(kill -0 "$SLEEP_PID" 2>/dev/null && echo alive || echo gone)" "alive" ;;
  esac
  check_same "AC14 the aimed kill invokes nothing" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
else
  print_bad "AC14 fixture: no pid for the background sleep, so the aimed-kill arm would probe an empty value and prove nothing"
fi
kill "$SLEEP_PID" 2>/dev/null; wait "$SLEEP_PID" 2>/dev/null; SLEEP_PID=""

# ---- AC15 (closing review id 2): a lease whose `host:` names ANOTHER node is skipped by name — no
# ---- probe, no kill, no launch — with a live recorded pid still listed afterwards; the tick's own
# ---- node's name, `read_host_name`, is the one it recognises. RED against a tick copy without the
# ---- host row: the sleep is gone and attempt 1 launches.
sleep 300 & SLEEP_PID=$!
WPID=$(derive_winpid "$SLEEP_PID")
if [ -n "$WPID" ]; then
  build_fixture "$WPID"
  sed -i "s/^pid: .*/pid: $WPID\nhost: some-other-node/" "$FX/memory/builds/tRun/RUN.md"
  touch -d '-1 hour' "$FX/memory/builds/tRun/RUN.md"
  ( cd "$FX" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add -A \
      && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null GIT_COMMITTER_DATE="$(( $(date -u +%s) - 3600 )) +0000" git commit -q -m host )
  run_tick_over "$TICK"
  check_same "AC15 a foreign host exits 0" "$RC" "0"
  check_hit "$OUT" "resume-tick: tRun · $FX · skip · leased on some-other-node, not this node $(read_host_name)" "AC15 the foreign lease is skipped naming both nodes"
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*) check_same "AC15 the foreign lease's pid is still listed by tasklist" "$(tasklist //FI "PID eq $WPID" 2>/dev/null | grep -c 'sleep.exe')" "1" ;;
    *) check_same "AC15 the foreign lease's pid is still alive" "$(kill -0 "$SLEEP_PID" 2>/dev/null && echo alive || echo gone)" "alive" ;;
  esac
  check_same "AC15 a foreign lease invokes nothing" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
  check_same "AC15 a foreign lease writes no attempt line" "$([ -e "$SIDECAR/resume.tRun.log" ] && echo written || echo none)" "none"
  # ...and this node's own name, recorded as the lease writer records it, is walked as before.
  sed -i "s/^host: .*/host: $(read_host_name)/" "$FX/memory/builds/tRun/RUN.md"
  touch -d '-1 hour' "$FX/memory/builds/tRun/RUN.md"
  ( cd "$FX" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add -A \
      && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null GIT_COMMITTER_DATE="$(( $(date -u +%s) - 3600 )) +0000" git commit -q -m host2 )
  run_tick_over "$TICK" --dry-run
  check_hit "$OUT" "resume-tick: tRun · $FX · skip · STALE OVER A LIVE PID · pid $WPID" "AC15 this node's own name is walked, to the live-pid report"
else
  print_bad "AC15 fixture: no pid for the background sleep, so the foreign-host arm would probe an empty value and prove nothing"
fi
kill "$SLEEP_PID" 2>/dev/null; wait "$SLEEP_PID" 2>/dev/null; SLEEP_PID=""

# ---- AC16 (closing review id 5): FINISHED-UNSTAMPED with `stale: yes` ACTS. A record at LANDING
# ---- whose witness is an ancestor of the default branch, session set, HEAD older than the bound —
# ---- a session that died between the lander's push and --landed — gets an attempt line and a
# ---- launcher, where the tip before this fold skipped it as `verdict FINISHED-UNSTAMPED` forever.
# ---- `GOV_DEFAULT_BRANCH` names the branch for the driver, since the fixture has no remote.
build_fixture 999999999
FIRST=$( cd "$FX" && git rev-parse HEAD )
sed -i "s/^phase: .*/phase: LANDING/; s/^witness: .*/witness: $FIRST/" "$FX/memory/builds/tRun/RUN.md"
touch -d '-1 hour' "$FX/memory/builds/tRun/RUN.md"
( cd "$FX" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add -A \
    && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null GIT_COMMITTER_DATE="$(( $(date -u +%s) - 3600 )) +0000" git commit -q -m landing )
GOV_DEFAULT_BRANCH=main run_tick_over "$TICK"
check_same "AC16 a dead LANDING run exits 0" "$RC" "0"
check_same "AC16 the driver reads it FINISHED-UNSTAMPED" "$( cd "$FX" && GOV_DEFAULT_BRANCH=main bash "$UKIT/unattended.sh" --liveness tRun 2>/dev/null | sed -n 's/^verdict: //p')" "FINISHED-UNSTAMPED"
check_hit "$OUT" "resume-tick: tRun · $FX · resumed · attempt 1 · out " "AC16 a dead LANDING run with its work on main is resumed"
check_same "AC16 the attempt line landed" "$(grep -c ' attempt 1 session ' "$SIDECAR/resume.tRun.log")" "1"
check_same "AC16 the launcher exists" "$(ls "$SIDECAR"/resume.tRun.*.sh 2>/dev/null | grep -c '')" "1"
# ...and a LANDING record whose HEAD moved within the bound is still `skip · verdict FINISHED-UNSTAMPED`.
mkdir -p "$FX_GITDIR/gate-logs" && touch -d '+5 minutes' "$FX_GITDIR/gate-logs/leg.log"; remove_stubs
GOV_DEFAULT_BRANCH=main run_tick_over "$TICK"
check_hit "$OUT" "resume-tick: tRun · $FX · skip · verdict FINISHED-UNSTAMPED" "AC16 a live FINISHED-UNSTAMPED record is still skipped"

# ---- TOOL-dDerivedDocket-61 AC7: a HELD record with a stale clock is SKIPPED BY NAME — since
# ---- TOOL-dWellOiledMachine-28 S6 the HELD row is the tick's restart, and a record with no `resume-owed`
# ---- owes none it can read — with no attempt line and no launcher; the driver reads it HELD, never the
# ---- STALE this tick acts on. The same record at BUILDING is AC1's resumed row.
build_fixture 999999999
sed -i "s/^phase: .*/phase: HELD/" "$FX/memory/builds/tRun/RUN.md"
( cd "$FX" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add -A \
    && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null GIT_COMMITTER_DATE="$(( $(date -u +%s) - 3600 )) +0000" git commit -q -m held )
check_same "U61 the driver reads the stale HELD record HELD" "$( cd "$FX" && bash "$UKIT/unattended.sh" --liveness tRun 2>/dev/null | sed -n 's/^verdict: //p')" "HELD"
run_tick_over "$TICK" --dry-run
check_hit  "$OUT" "resume-tick: tRun · $FX · skip · HELD · resume-owed unreadable (dry-run)" "U61 the dry run names the HELD skip"
run_tick_over "$TICK"
check_same "U61 a HELD run exits 0" "$RC" "0"
check_hit  "$OUT" "resume-tick: tRun · $FX · skip · HELD · resume-owed unreadable" "U61 HELD is skipped by name"
check_miss "$OUT" "resumed ·" "U61 a HELD run is never resumed"
check_same "U61 no attempt line and no launcher" "$([ -s "$SIDECAR/resume.tRun.log" ] && echo log || echo nolog) · $(ls "$SIDECAR"/resume.tRun.*.sh 2>/dev/null | grep -c '')" "nolog · 0"

# ---- TOOL-dWellOiledMachine-28 AC7: THE HELD RESTART. build_held <resume-owed> -> FX at HELD with a held-at and
# ---- the given resume-owed, committed an hour ago. held-past owes a restart whose fire instant has passed, held-
# ---- future one still ahead, held-owner none. RED against a tick whose `run_held_restart` call is the old skip
# ---- line: no `restart ·` row prints and the stub records no launch.
RT_HELDAT="2026-01-01T00:00:00Z"
build_held() {
  build_fixture 999999999
  sed -i "s/^phase: .*/phase: HELD/; s/^witness: abc$/witness: abc\nheld-at: $RT_HELDAT\nresume-owed: $1/" "$FX/memory/builds/tRun/RUN.md"
  ( cd "$FX" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add -A \
      && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null GIT_COMMITTER_DATE="$(( $(date -u +%s) - 3600 )) +0000" git commit -q -m held )
}
build_held "unattended-resume-tRun · fire $RT_HELDAT"
check_same "U28 AC7 the driver reads the held-past record HELD" "$( cd "$FX" && bash "$UKIT/unattended.sh" --liveness tRun 2>/dev/null | sed -n 's/^verdict: //p')" "HELD"
RT_PROMPT=$(cd "$FX" && bash "$UKIT/unattended.sh" --restart-prompt tRun 2>/dev/null)
check_same "U28 AC7 --restart-prompt prints three lines, the second naming the record's held-at" "$(printf '%s\n' "$RT_PROMPT" | grep -c '') $(printf '%s\n' "$RT_PROMPT" | grep -c -- "--scheduled $RT_HELDAT")" "3 1"
run_tick_over "$TICK" --dry-run
check_hit  "$OUT" "resume-tick: tRun · $FX · restart · HELD · fire $RT_HELDAT passed · attempt 1 · out " "U28 AC7 the dry run names the restart row"
check_hit  "$OUT" "(dry-run)" "U28 AC7 ...marked dry-run"
check_same "U28 AC7 the dry run launches nothing and writes no line" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing) $([ -s "$SIDECAR/resume.tRun.log" ] && echo written || echo none)" "nothing none"
run_tick_over "$TICK"
check_same "U28 AC7 the restart tick exits 0" "$RC" "0"
check_hit  "$OUT" "resume-tick: tRun · $FX · restart · HELD · fire $RT_HELDAT passed · attempt 1 · out " "U28 AC7 the tick prints the restart row"
LOG=$(read_stub_log)
check_same "U28 AC7 the stub records one launch" "$(grep -c ' argv -p ' <<<"$LOG")" "1"
check_hit  "$LOG" "Resume the unattended run for build tRun." "U28 AC7 the launch's prompt is --restart-prompt's first line"
check_hit  "$LOG" "--scheduled $RT_HELDAT --keepalive-id" "U28 AC7 ...and its second, the record's held-at"
check_same "U28 AC6 the restart carries one --settings and no --permission-mode" "$(grep -o -- '--settings' <<<"$LOG" | grep -c '') $(grep -c -- '--permission-mode' <<<"$LOG")" "1 0"
check_same "U28 AC7 one attempt line names the hold and its launch" "$(grep -c " held $RT_HELDAT attempt 1 out .* launched [0-9]" "$SIDECAR/resume.tRun.log" 2>/dev/null)" "1"
remove_stubs
run_tick_over "$TICK"
check_hit  "$OUT" "resume-tick: tRun · $FX · skip · HELD · restart launched " "U28 AC7 a second tick over the same held-at is the one-shot skip"
check_same "U28 AC7 ...and launches nothing" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
build_held "unattended-resume-tRun · fire 2099-01-01T00:00:00Z"
run_tick_over "$TICK"
check_hit  "$OUT" "resume-tick: tRun · $FX · skip · HELD · fire 2099-01-01T00:00:00Z" "U28 AC7 held-future is skipped naming its fire instant"
check_same "U28 AC7 held-future launches nothing" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
build_held "none · owner"
run_tick_over "$TICK"
check_hit  "$OUT" "resume-tick: tRun · $FX · skip · HELD · no restart owed (owner)" "U28 AC7 held-owner owes no restart"
check_same "U28 AC7 held-owner launches nothing" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
# ---- TOOL-dWellOiledMachine-28 AC3 and AC5: `driver.sh --dir` names the copy's driver directory, and the forwarder
# ---- at the driver kit's path runs this tick, its stdout byte-identical. RED against a forwarder that runs nothing
# ---- (an empty stdout) and a `driver.sh` whose resolution is removed (no directory, exit 2).
check_same "U28 AC3 driver.sh --dir names the driver directory beside the copy" "$(cd "$(bash "$KIT/driver.sh" --dir)" && pwd)" "$(cd "$UKIT" && pwd)"
check_same "U28 AC3 driver.sh with no argument refuses, exit 2" "$(bash "$KIT/driver.sh" >/dev/null 2>&1; echo $?)" "2"
cp "$DRV_HERE/resume-tick.sh" "$UKIT/resume-tick.sh"
check_same "U28 AC5 the forwarder is one command beyond its header" "$(grep -c '^TICK_DIR=$(resolve_tick_dir) && exec ' "$UKIT/resume-tick.sh") $(grep -c 'run_held_restart\|derive_attempts' "$UKIT/resume-tick.sh")" "1 0"
build_held "unattended-resume-tRun · fire 2099-01-01T00:00:00Z"
RT_NEW=$(bash "$TICK" --repo "$FX" --dry-run 2>/dev/null); RT_OLD=$(bash "$UKIT/resume-tick.sh" --repo "$FX" --dry-run 2>/dev/null)
check_same "U28 AC5 the old path's stdout equals the tick's" "$RT_OLD" "$RT_NEW"
check_hit  "$RT_OLD" "skip · HELD · fire 2099-01-01T00:00:00Z" "U28 AC5 ...and is the tick's decision, not an empty pair"

# ---- TOOL-dDerivedDocket-61 AC10: an OBSERVED in-place landing, read in a LINKED worktree other than
# ---- the one that landed it, is TERMINAL there however stale its clock, so the tick skips it by
# ---- verdict and relaunches nothing. The line sits in the COMMON dir's landed log, where the in-place
# ---- `--landed` of any worktree writes it. Without it the same worktree reads FINISHED-UNSTAMPED with
# ---- `stale: yes`, which the tick acts on (AC16).
build_fixture 999999999
FIRST=$( cd "$FX" && git rev-parse HEAD )
sed -i "s/^phase: .*/phase: LANDING/; s/^witness: .*/witness: $FIRST/" "$FX/memory/builds/tRun/RUN.md"
( cd "$FX" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add -A \
    && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null GIT_COMMITTER_DATE="$(( $(date -u +%s) - 3600 )) +0000" git commit -q -m landing )
LC61=$( cd "$FX" && git rev-parse HEAD ); W61="$GITTMP/rt-w61"; rm -rf "$W61"
( cd "$FX" && git worktree add -q --detach "$W61" "$LC61" ) >/dev/null 2>&1
W61=$(unset GIT_DIR GIT_WORK_TREE;  cd "$W61" && git rev-parse --show-toplevel )
mkdir -p "$FX_GITDIR/unattended"
printf '2026-09-27T00:00:00Z landed %s on refs/heads/main at %s\n' "$LC61" "$LC61" > "$FX_GITDIR/unattended/landed.tRun.log"
check_same "U61 the driver reads the observed landing TERMINAL in W2" "$( cd "$W61" && GOV_DEFAULT_BRANCH=main bash "$UKIT/unattended.sh" --liveness tRun 2>/dev/null | sed -n 's/^verdict: //p')" "TERMINAL"
GOV_DEFAULT_BRANCH=main run_tick_over "$TICK"
check_hit  "$OUT" "resume-tick: tRun · $W61 · skip · verdict TERMINAL" "U61 the observed landing is skipped in a worktree that did not land it"
check_miss "$OUT" "resumed ·" "U61 no worktree relaunches an observed landing"
rm -f "$FX_GITDIR/unattended/landed.tRun.log"; remove_stubs
GOV_DEFAULT_BRANCH=main run_tick_over "$TICK" --dry-run
# RETARGETED ONTO THE RUN'S BRANCH by TOOL-dDerivedDocket-62, one for one: W2 is detached, so its
# copy now reads ELSEWHERE whatever the log says, and the worktree whose relaunch the log line
# alone prevents is the one on the run's branch.
check_hit  "$OUT" "resume-tick: tRun · $FX · resumed · attempt 1" "U61 without the log line the run's own worktree would be resumed"
( cd "$FX" && git worktree remove --force "$W61" ) >/dev/null 2>&1; rm -rf "$W61"

# ---- TOOL-dDerivedDocket-62: ONE WORKTREE ANSWERS FOR A SLUG. A sibling worktree added on `wave`
# ---- after the record commit carries a copy of it graded on that worktree's own clocks, and only
# ---- the worktree on the run's branch acts: the sibling is skipped ELSEWHERE, naming the branch,
# ---- whether the run reads LIVE or STALE. RED against a driver copy whose verdict chain drops the
# ---- ELSEWHERE row: the sibling's stale copy is resumed beside, or instead of, the run's own.
build_fixture 999999999; add_sibling_worktree
mkdir -p "$FX_GITDIR/gate-logs" && touch -d '+5 minutes' "$FX_GITDIR/gate-logs/leg.log"
run_tick_over "$TICK" --dry-run
check_hit  "$OUT" "resume-tick: tRun · $FX · beat · --beat tRun would run (dry-run)" "U62 the run's own worktree reads LIVE"
check_hit  "$OUT" "resume-tick: tRun · $SIB · skip · ELSEWHERE · the run's branch is refs/heads/main, and this worktree is not on it, so nothing is killed or launched from this copy (dry-run)" "U62 the sibling copy is skipped ELSEWHERE, naming the run's branch"
check_miss "$OUT" "resumed ·" "U62 no copy of a live run is resumed"
rm -f "$FX_GITDIR/gate-logs/leg.log"
run_tick_over "$TICK" --dry-run
check_same "U62 a stale run is resumed exactly once" "$(printf '%s\n' "$OUT" | grep -c 'resumed · attempt 1')" "1"
check_hit  "$OUT" "resume-tick: tRun · $FX · resumed · attempt 1" "U62 ...from the run's own worktree"
check_hit  "$OUT" "resume-tick: tRun · $SIB · skip · ELSEWHERE" "U62 ...and never from the sibling copy"
( cd "$FX" && git worktree remove --force "$SIB" ) >/dev/null 2>&1; rm -rf "$SIB"
# ...B1's first case: the run worktree moved its record to HELD, and the sibling still carries the
# stale BUILDING copy whose recorded pid is a live `sleep`. No --dry-run: the tick kills nothing,
# launches nothing, and the sleep outlives it. RED against the same driver copy: the sleep is killed
# and the stub launched from the sibling's copy.
sleep 300 & SLEEP_PID=$!
WPID=$(derive_winpid "$SLEEP_PID")
if [ -n "$WPID" ]; then
  build_fixture "$WPID"; add_sibling_worktree
  sed -i "s/^phase: .*/phase: HELD/" "$FX/memory/builds/tRun/RUN.md"
  ( cd "$FX" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add -A \
      && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null GIT_COMMITTER_DATE="$(( $(date -u +%s) - 3600 )) +0000" git commit -q -m held )
  run_tick_over "$TICK"
  check_hit  "$OUT" "resume-tick: tRun · $FX · skip · HELD" "U62 the run's own HELD copy is skipped HELD"
  check_hit  "$OUT" "resume-tick: tRun · $SIB · skip · ELSEWHERE" "U62 the sibling's stale BUILDING copy is skipped ELSEWHERE"
  check_same "U62 the sibling's copy invokes nothing" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*) check_same "U62 the holder's pid is still listed by tasklist" "$(tasklist //FI "PID eq $WPID" 2>/dev/null | grep -c 'sleep.exe')" "1" ;;
    *) check_same "U62 the holder's pid is still alive" "$(kill -0 "$SLEEP_PID" 2>/dev/null && echo alive || echo gone)" "alive" ;;
  esac
  ( cd "$FX" && git worktree remove --force "$SIB" ) >/dev/null 2>&1; rm -rf "$SIB"
else
  print_bad "U62 fixture: no pid for the background sleep, so the HELD-beside-a-stale-copy arm would probe an empty value and prove nothing"
fi
kill "$SLEEP_PID" 2>/dev/null; wait "$SLEEP_PID" 2>/dev/null; SLEEP_PID=""
# ...a record naming NEITHER branch fact: no one worktree can be shown to hold it, so no copy of it
# is acted on, in either worktree. RED against a tick copy without the NO RUN BRANCH row: both
# stale copies are resumed.
build_fixture 999999999
sed -i '/^run-branch: /d' "$FX/memory/builds/tRun/RUN.md"
( cd "$FX" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add -A \
    && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null GIT_COMMITTER_DATE="$(( $(date -u +%s) - 3600 )) +0000" git commit -q -m nobranch )
add_sibling_worktree
run_tick_over "$TICK" --dry-run
check_hit  "$OUT" "resume-tick: tRun · $FX · skip · NO RUN BRANCH · the record names neither run-branch nor branch-ref, so no one worktree holds it and no copy of it is acted on (dry-run)" "U62 a record naming no branch is skipped by name"
check_same "U62 ...in both worktrees" "$(printf '%s\n' "$OUT" | grep -c 'skip · NO RUN BRANCH')" "2"
check_miss "$OUT" "resumed ·" "U62 ...and neither copy is resumed"
( cd "$FX" && git worktree remove --force "$SIB" ) >/dev/null 2>&1; rm -rf "$SIB"
# ...and the one acting verdict other than STALE: an unobserved in-place LANDING aged past the bound,
# the sibling added after it. The run's own worktree reads FINISHED-UNSTAMPED and is resumed once;
# the sibling reads ELSEWHERE. RED against a driver copy placing ELSEWHERE after FINISHED-UNSTAMPED:
# both copies read FINISHED-UNSTAMPED and the tick decides two resumes.
build_fixture 999999999
FIRST=$( cd "$FX" && git rev-parse HEAD )
sed -i "s/^phase: .*/phase: LANDING/; s/^witness: .*/witness: $FIRST/" "$FX/memory/builds/tRun/RUN.md"
( cd "$FX" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add -A \
    && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null GIT_COMMITTER_DATE="$(( $(date -u +%s) - 3600 )) +0000" git commit -q -m landing )
add_sibling_worktree
check_same "U62 the sibling copy of an unobserved landing reads ELSEWHERE" "$( cd "$SIB" && GOV_DEFAULT_BRANCH=main bash "$UKIT/unattended.sh" --liveness tRun 2>/dev/null | sed -n 's/^verdict: //p')" "ELSEWHERE"
check_same "U62 ...and the run's own copy FINISHED-UNSTAMPED" "$( cd "$FX" && GOV_DEFAULT_BRANCH=main bash "$UKIT/unattended.sh" --liveness tRun 2>/dev/null | sed -n 's/^verdict: //p')" "FINISHED-UNSTAMPED"
GOV_DEFAULT_BRANCH=main run_tick_over "$TICK" --dry-run
check_same "U62 the unobserved landing is resumed exactly once" "$(printf '%s\n' "$OUT" | grep -c 'resumed · attempt 1')" "1"
check_hit  "$OUT" "resume-tick: tRun · $FX · resumed · attempt 1" "U62 ...from the run's own worktree"
check_hit  "$OUT" "resume-tick: tRun · $SIB · skip · ELSEWHERE" "U62 ...and never from the sibling copy"
( cd "$FX" && git worktree remove --force "$SIB" ) >/dev/null 2>&1; rm -rf "$SIB"

# ---- U64 (TOOL-dDerivedDocket-64) AC3: a QUEUED close. A BUILDING record whose commit is past the
# ---- bound and whose only fresh signal is the heartbeat the gate runner rewrites beside `gate-logs/`
# ---- while its bar waits in the turnstile is skipped LIVE and never resumed; the same heartbeat
# ---- dated past the bound is resumed. Dated five minutes AHEAD, for AC2's reason above. The record
# ---- names the branch its HEAD has checked out, so the aged half reaches a resume rather than NO RUN
# ---- BRANCH. RED against a driver copy whose `derive_last_move` lacks the queue term: the fresh
# ---- heartbeat decides `resumed · attempt 1`, which on a live node kills a bar waiting to acquire.
build_fixture 999999999
printf 'waited\t4\n' > "$FX_GITDIR/gate-queue-heartbeat"; touch -d '+5 minutes' "$FX_GITDIR/gate-queue-heartbeat"
run_tick_over "$TICK" --dry-run
check_hit  "$OUT" "resume-tick: tRun · $FX · beat · --beat tRun would run (dry-run)" "U64 a record whose only fresh signal is the queue heartbeat is skipped LIVE"
check_miss "$OUT" "resumed ·" "U64 ...and is never resumed"
touch -d '2000-01-01T00:00:00Z' "$FX_GITDIR/gate-queue-heartbeat"
run_tick_over "$TICK" --dry-run
check_hit  "$OUT" "resume-tick: tRun · $FX · resumed · attempt 1" "U64 the same heartbeat dated past the bound is resumed"

# ---- U65 (TOOL-dDerivedDocket-65) AC3: an orchestrator WAITING on its own Workflow. A BUILDING
# ---- record whose commit and session transcript are past the bound and whose only fresh signal is a
# ---- sub-agent transcript under that session's `subagents/workflows/wf_x/` is skipped LIVE and never
# ---- resumed; the same file dated past the bound is resumed. The bound is 1800 s, because the
# ---- fixture's declared 1 s is shorter than one tick call, and the hour-old commit is still past it.
# ---- The transcript root is this arm's own, so no later arm reads the files. RED against a driver
# ---- copy whose `derive_last_move` lacks the sub-agent term: the fresh file decides `resumed ·
# ---- attempt 1`, which on a node with a registered tick kills the waiting orchestrator.
CONF_EXTRA='RESUME_STALE_BOUND="1800"' build_fixture 999999999
U65_CFG="$TMP/cfg-u65"; U65_P="$U65_CFG/projects/$(printf '%s' "$FX" | tr ':\\/.' '----')"
mkdir -p "$U65_P/$SID/subagents/workflows/wf_x" && touch -d '2000-01-01T00:00:00Z' "$U65_P/$SID.jsonl"
touch "$U65_P/$SID/subagents/workflows/wf_x/agent-a1.jsonl"
CLAUDE_CONFIG_DIR="$U65_CFG" run_tick_over "$TICK" --dry-run
check_hit  "$OUT" "resume-tick: tRun · $FX · beat · --beat tRun would run (dry-run)" "U65 a record whose only fresh signal is a sub-agent transcript is skipped LIVE"
check_miss "$OUT" "resumed ·" "U65 ...and is never resumed"
touch -d '2000-01-01T00:00:00Z' "$U65_P/$SID/subagents/workflows/wf_x/agent-a1.jsonl"
CLAUDE_CONFIG_DIR="$U65_CFG" run_tick_over "$TICK" --dry-run
check_hit  "$OUT" "resume-tick: tRun · $FX · resumed · attempt 1" "U65 the same sub-agent transcript dated past the bound is resumed"

# ---- TOOL-aGraftedHelix-1 AC12: a LIVE run takes the beat row, which runs the driver's `--beat` in
# ---- the worktree and quotes its one line, and the run's own claim on the remote is renewed; with
# ---- `--dry-run` the row is named and nothing is pushed. The fixture gains a bare remote, the switch
# ---- on, a bound the hour-old commit is past, a keepalive the claim is keyed on, and a gate log
# ---- dated ahead so the run reads LIVE; the claim is seeded as this run's own, its beat past the
# ---- quarter-bound the holder renews at. RED against a tick whose LIVE row is the generic skip.
CONF_EXTRA="$(printf 'RESUME_STALE_BOUND="1800"\nRUN_CLAIMS="on"')" build_fixture 999999999
G12="$GITTMP/rt-origin.git"; rm -rf "$G12"; git init -q --bare "$G12"
( cd "$FX" && sed -i 's/^phase: BUILDING$/phase: BUILDING\nkeepalive: kT/' memory/builds/tRun/RUN.md && git add -A \
    && GIT_COMMITTER_DATE="$(( $(date -u +%s) - 3600 )) +0000" git commit -q --amend --no-edit && git remote add origin "$G12" )
G12_T=$(git --git-dir="$G12" mktree </dev/null)
G12_C=$(GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t.test GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t.test git --git-dir="$G12" commit-tree "$G12_T" -m "$(printf 'gov-claim tRun\n\nslug: tRun\nnode: n\nhost: h\nsession: %s\nkeepalive: kT\nstatus: live\nlease-utc: %s\nbeat-utc: %s' "$SID" "$OLD_UTC" "$(date -u -d "@$(( $(date -u +%s) - 1000 ))" +%Y-%m-%dT%H:%M:%SZ)")")
git --git-dir="$G12" update-ref refs/gov/runs/tRun "$G12_C"
mkdir -p "$FX_GITDIR/gate-logs" && touch -d '+5 minutes' "$FX_GITDIR/gate-logs/leg.log"
run_tick_over "$TICK" --dry-run
check_hit  "$OUT" "resume-tick: tRun · $FX · beat · --beat tRun would run (dry-run)" "GH1 AC12 a dry run names the beat row"
check_same "GH1 AC12 ...and pushes nothing" "$(git --git-dir="$G12" rev-parse refs/gov/runs/tRun) $(git --git-dir="$G12" rev-parse -q --verify refs/gov/leases/tRun/build || echo none)" "$G12_C none"
run_tick_over "$TICK"
check_hit  "$OUT" "resume-tick: tRun · $FX · beat · unattended: beat — tRun · renewed " "GH1 AC12 a LIVE run's tick renews its claim through --beat"
check_miss "$OUT" "skip · verdict LIVE" "GH1 AC12 ...and never falls to the generic skip"
# The beat writes the slug's build lease on the legacy tip (TOOL-dPlacedRequest-1), so the renewed claim
# is read at refs/gov/leases/tRun/build (TOOL-dPlacedRequest-34 S35).
n12=$(git --git-dir="$G12" log -1 --format=%B refs/gov/leases/tRun/build | sed -n 's/^beat-utc: //p')
check_same "GH1 AC12 the claim's beat moved off the seeded one" "$([ -n "$n12" ] && [ "$n12" != "$(git --git-dir="$G12" log -1 --format=%B "$G12_C" | sed -n 's/^beat-utc: //p')" ] && echo moved || echo unmoved)" "moved"
rm -rf "$G12"

# ---- TOOL-aGraftedHelix-11 AC1: the tick runs `--beat` with NO session id, as the OS scheduler
# ---- launches it, and the claim it renews, then the one it creates over an empty remote, carries the
# ---- LEASE's identity: the record's session, keepalive, host and lease-utc. Between the two, the
# ---- holder's own --resume under the lease's session and pid reads that claim as its own. The record
# ---- carries every lease fact, so each comparison has a value to miss. RED against a driver whose
# ---- claim write reads the session back from the environment: `absent`, then check 108.
# ---- THE RECORD DOOR (TOOL-dWellOiledMachine-58 §8 F7): a write with no session id is refused `no-session`,
# ---- so this sessionless tick's renewal and create are refused, and this arm reds, until
# ---- TOOL-dWellOiledMachine-63 gives the tick the lease's session; it plants no binding, having no session.
CONF_EXTRA="$(printf 'RESUME_STALE_BOUND="1800"\nRUN_CLAIMS="on"')" build_fixture 999999999
G11="$GITTMP/rt-origin11.git"; rm -rf "$G11"; git init -q --bare "$G11"
G11_HOST=$(read_host_name)
( cd "$FX" && sed -i "s/^phase: BUILDING\$/phase: BUILDING\nkeepalive: kT\nhost: $G11_HOST\nlease-utc: $OLD_UTC/" memory/builds/tRun/RUN.md \
    && git add -A && GIT_COMMITTER_DATE="$(( $(date -u +%s) - 3600 )) +0000" git commit -q --amend --no-edit && git remote add origin "$G11" )
G11_C=$(GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t.test GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t.test git --git-dir="$G11" commit-tree "$(git --git-dir="$G11" mktree </dev/null)" -m "$(printf 'gov-claim tRun\n\nslug: tRun\nnode: n\nhost: h\nsession: %s\nkeepalive: kT\nstatus: live\nlease-utc: %s\nbeat-utc: %s' "$SID" "$OLD_UTC" "$(date -u -d "@$(( $(date -u +%s) - 1000 ))" +%Y-%m-%dT%H:%M:%SZ)")")
git --git-dir="$G11" update-ref refs/gov/runs/tRun "$G11_C"
mkdir -p "$FX_GITDIR/gate-logs" && touch -d '+5 minutes' "$FX_GITDIR/gate-logs/leg.log"
G11_SID=${CLAUDE_CODE_SESSION_ID-}; unset CLAUDE_CODE_SESSION_ID
run_tick_over "$TICK"
check_hit  "$OUT" "resume-tick: tRun · $FX · beat · unattended: beat — tRun · renewed " "GH11 AC1 the tick with no session id renews the run's claim"
check_same "GH11 AC1 ...under the lease's session, never absent" "$(git --git-dir="$G11" log -1 --format=%B refs/gov/leases/tRun/build | sed -n 's/^session: //p')" "$SID"
G11_OUT=$(cd "$FX" && CLAUDE_CODE_SESSION_ID="$SID" CLAUDE_PID=999999999 bash "$UKIT/unattended.sh" --resume tRun --keepalive-id kT 2>&1); G11_RC=$?
check_same "GH11 AC1 the holder's resume under the lease's session exits 0" "$G11_RC" "0"
check_miss "$G11_OUT" "UNATTENDED check 108 FAILED" "GH11 AC1 ...and reads the claim the tick wrote as its own"
git --git-dir="$G11" update-ref -d refs/gov/runs/tRun; git --git-dir="$G11" update-ref -d refs/gov/leases/tRun/build
run_tick_over "$TICK"
check_hit  "$OUT" "resume-tick: tRun · $FX · beat · unattended: beat — tRun · renewed " "GH11 AC1 the tick with no session id creates a claim over an empty remote"
check_same "GH11 AC1 the created claim names the lease's session, keepalive, host and lease-utc" \
  "$(git --git-dir="$G11" log -1 --format=%B refs/gov/leases/tRun/build | sed -n -e 's/^host: //p' -e 's/^session: //p' -e 's/^keepalive: //p' -e 's/^lease-utc: //p' | tr '\n' ' ')" \
  "$G11_HOST $SID kT $OLD_UTC "
[ -z "$G11_SID" ] || export CLAUDE_CODE_SESSION_ID="$G11_SID"
rm -rf "$G11"
rm -rf "$U65_CFG"

# ---- AC12: the two announced skips of the walk. A driver whose --liveness exits non-zero is a dead
# ---- probe: the run is skipped naming its first line, nothing launches, no line is written. A
# ---- second worktree with no conf is skipped by name while the first tree's run still gets its
# ---- decision line.
build_kit_pair "$TMP/kit2"; KIT2="$PAIR_RT"; cp "$TICK" "$KIT2/"; cp "$UKIT/lib-unattended.sh" "$PAIR_UD/"
# The stub NOTEs on stderr BEFORE it refuses, as the real driver does for every undeclared bound at
# source time: the tick's line must name check 52 and not the NOTE (closing review id 16). RED
# against a tick taking the first merged line.
printf '#!/bin/sh\necho "unattended: NOTE - this project declares no GATE_BOUND, so a declared command is bounded at the kit default (stubbed)" >&2\necho "UNATTENDED check 52 FAILED — the liveness cannot be measured on this node (stubbed)"\nexit 1\n' > "$PAIR_UD/unattended.sh"
build_fixture 999999999
run_tick_over "$KIT2/resume-tick.sh"
check_same "AC12 a dead probe exits 0" "$RC" "0"
check_hit "$OUT" "resume-tick: tRun · $FX · liveness probe failed: UNATTENDED check 52 FAILED — the liveness cannot be measured on this node (stubbed)" "AC12 the dead probe is announced with its check line, not the NOTE before it"
check_miss "$OUT" "declares no GATE_BOUND" "AC12 the stub's NOTE is not the diagnostic"
check_same "AC12 a dead probe launches nothing" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
check_same "AC12 a dead probe writes no line" "$([ -s "$SIDECAR/resume.tRun.log" ] && echo written || echo none)" "none"
build_fixture 999999999
WT2="$GITTMP/rt-wt2"; rm -rf "$WT2"
( cd "$FX" && git worktree add -q "$WT2" -b wt2 ) || print_bad "AC12 fixture: git worktree add failed"
WT2=$( cd "$FX" && git worktree list --porcelain | sed -n 's/^worktree //p' | sed -n 2p )
rm -f "$WT2/.unattended.conf"
run_tick_over "$TICK" --dry-run
check_same "AC12 a conf-less tree exits 0" "$RC" "0"
check_hit "$OUT" "resume-tick: $WT2 · skipped: no .unattended.conf in this worktree" "AC12 the conf-less tree is skipped by name"
check_hit "$OUT" "resume-tick: tRun · $FX · resumed · attempt 1" "AC12 the first tree's run still gets its decision line"
check_same "AC12 two lines, one per tree" "$(printf '%s\n' "$OUT" | grep -c '^resume-tick: ')" "2"
( cd "$FX" && git worktree remove --force "$WT2" ) >/dev/null 2>&1; rm -rf "$WT2"

# ---- U13 (TOOL-aWokenSentinel-13): the tick sources the ROOT conf into its own shell before its
# ---- two bound reads, so a declared bound is honoured and the NOTE names the file. Each arm is
# ---- named with the tick copy it is RED against; a pass observes those from a sourced copy of
# ---- this prologue, and only the BLOCK copy is staged here, because unit 18 re-reads it:
# ----   SOURCE   — `. "$CONF"` removed: a declared 2 reads as 6, a declared 7 as 40, the NOTE prints
# ----   BLOCK    — `CONF=` through `. "$CONF"` removed, both read_bound_key calls kept: at unit
# ----              13's order the copy died under set -u at the NOTE's $CONF — exit 1, zero NOTEs;
# ----              from unit 18 on it is the library's own refusal, exit 2, and the rows below
# ----              read that, because a suite holds one reading and it is the tip's
# ----   WORKTREE — each worktree's conf sourced into the tick's shell mid-walk: the tree's 6 wins
# ----   CLEAR    — the two clearing assignments removed: an exported `abc` is blamed on the conf
# AC1 — a declared RESUME_ATTEMPTS="2" with two post-move lines is EXHAUSTED, and no NOTE prints.
CONF_EXTRA='RESUME_ATTEMPTS="2"' build_fixture 999999999; seed_log 2 "$NOW_UTC"
run_tick_over "$TICK"
check_same "U13 a declared cap exits 0" "$RC" "0"
check_hit "$OUT" "resume-tick: tRun · $FX · skip · ATTEMPTS EXHAUSTED · last $NOW_UTC · out $SIDECAR/resume.tRun.2.out" "U13 a declared cap of 2 is exhausted by two lines"
check_miss "$ERR" "declares no RESUME_ATTEMPTS" "U13 a declared cap prints no NOTE"
check_same "U13 a declared cap invokes nothing" "$([ -f "$STUB_LOG" ] && echo invoked || echo nothing)" "nothing"
# AC3 — a declared RESUME_TURNS="7" reaches the launcher and the stub's argv.
CONF_EXTRA='RESUME_TURNS="7"' build_fixture 999999999
run_tick_over "$TICK"
check_hit "$OUT" "· resumed · attempt 1 · out " "U13 a declared turns count still resumes"
check_same "U13 the launcher carries the declared turns" "$(grep -c -- '--max-turns 7 ' "$SIDECAR"/resume.tRun.*.sh)" "1"
check_hit "$(read_stub_log)" "--max-turns 7 " "U13 the stub was invoked with the declared turns"
check_miss "$ERR" "declares no RESUME_TURNS" "U13 a declared turns count prints no NOTE"
# AC2 — neither key declared: the two NOTEs print once each and every `Declare one in ` names a
# file that exists; the two-space signature `Declare one in  to change it` is absent. Then the
# BLOCK copy over a fresh fixture: the count of NOTEs naming a file is zero, which is the read
# unit 18 keeps; the copy is the helper's, and the helper asserts its shape (unit 24).
build_fixture 999999999
run_tick_over "$TICK"
check_same "U13 the NOTE for RESUME_ATTEMPTS prints once" "$(printf '%s\n' "$ERR" | grep -c 'declares no RESUME_ATTEMPTS')" "1"
check_same "U13 the NOTE for RESUME_TURNS prints once" "$(printf '%s\n' "$ERR" | grep -c 'declares no RESUME_TURNS')" "1"
check_same "U13 two NOTEs name a file that exists" "$(measure_note_files "$ERR")" "2"
check_same "U13 no NOTE carries the empty-path signature" "$(printf '%s\n' "$ERR" | grep -c 'Declare one in  to change it')" "0"
build_kit_pair "$TMP/kit-block"; BLOCK="$PAIR_RT"; cp "$UKIT/lib-unattended.sh" "$UKIT/unattended.sh" "$PAIR_UD/"
build_tick_without_conf_block "$TICK" "$BLOCK/resume-tick.sh"
build_fixture 999999999
run_tick_over "$BLOCK/resume-tick.sh"
check_same "U13 the BLOCK copy names a file in no NOTE" "$(measure_note_files "$ERR")" "0"
check_same "U13 the BLOCK copy exits 2 from unit 18 on" "$RC" "2"
check_hit "$ERR" "read_bound_key was called with CONF unset" "U13 the BLOCK copy is refused by the library, not by set -u"
check_same "U13 the BLOCK copy prints no NOTE and no launcher" "$(printf '%s\n' "$ERR" | grep -c 'declares no') · $(ls "$SIDECAR"/resume.tRun.*.sh 2>/dev/null | grep -c '')" "0 · 0"
# AC4 — the bounds are ROOT-scoped. A second worktree whose conf declares MEMORY_ROOT=mem2 and
# RESUME_ATTEMPTS="6" is walked under mem2 (MEMORY_ROOT stays that tree's, a subshell read) and
# capped by the ROOT's 2: two seeded lines read EXHAUSTED and no launcher is written. Every file
# the arm writes into the worktree is dated an hour back, or the tree's newest write reads LIVE.
CONF_EXTRA='RESUME_ATTEMPTS="2"' build_fixture 999999999 absent
WT4="$GITTMP/rt-wt4"; rm -rf "$WT4"
( cd "$FX" && git worktree add -q "$WT4" -b wt4 ) || print_bad "U13 fixture: git worktree add failed"
WT4=$( cd "$FX" && git worktree list --porcelain | sed -n 's/^worktree //p' | sed -n 2p )
sed -e 's/^MEMORY_ROOT=.*/MEMORY_ROOT=mem2/' -e 's/^RESUME_ATTEMPTS=.*/RESUME_ATTEMPTS="6"/' "$FX/.unattended.conf" > "$WT4/.unattended.conf"
mkdir -p "$WT4/mem2/builds/tWt"
printf -- '---\nslug: tWt\nnode: a\nopened: 2026-08-01\nstreams: architecture\nroster: ARCH\nids: ARCH-tWt-1\n---\n\n# tWt\n' > "$WT4/mem2/builds/tWt/README.md"
printf '# tWt — run state\n\n<!-- run:generated -->\n<!-- /run:generated -->\n\n## Run facts\nwitness: abc\nphase: BUILDING\nsession: %s\npid: 999999999\nrun-branch: refs/heads/wt4\n\n## Parked\n' "$SID" > "$WT4/mem2/builds/tWt/RUN.md"
touch -d '-1 hour' "$WT4/.unattended.conf" "$WT4/mem2/builds/tWt/README.md" "$WT4/mem2/builds/tWt/RUN.md"
# STAGED, because the tick reads a lease from the index and announces an untracked record without
# probing it (AC14); staging leaves the mtimes alone, so the tree still reads an hour old.
( cd "$WT4" && GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null git add mem2 )
SIDECAR4="$( cd "$WT4" && git rev-parse --absolute-git-dir )/unattended"
seed_log 2 "$NOW_UTC" tWt "$SIDECAR4"
run_tick_over "$TICK"
check_same "U13 the two-worktree walk exits 0" "$RC" "0"
check_hit "$OUT" "resume-tick: tWt · $WT4 · skip · ATTEMPTS EXHAUSTED · last $NOW_UTC · out $SIDECAR4/resume.tWt.2.out" "U13 the worktree's record is walked under mem2 and capped by the root's 2"
check_same "U13 one decision line, the worktree's" "$(printf '%s\n' "$OUT" | grep -c '^resume-tick: ')" "1"
check_same "U13 the worktree's 6 wrote no launcher" "$(ls "$SIDECAR4"/resume.tWt.*.sh 2>/dev/null | grep -c '')" "0"
check_miss "$ERR" "declares no RESUME_ATTEMPTS" "U13 the root's declaration is the one read"
( cd "$FX" && git worktree remove --force "$WT4" ) >/dev/null 2>&1; rm -rf "$WT4"
# AC5 — an exported RESUME_ATTEMPTS=abc never stands in for a declaration: under the conf's 2 the
# cap is 2 and nothing REFUSES; with no declaration the NOTE prints and the kit default caps, so
# two lines launch attempt 3.
CONF_EXTRA='RESUME_ATTEMPTS="2"' build_fixture 999999999; seed_log 2 "$NOW_UTC"
RESUME_ATTEMPTS=abc run_tick_over "$TICK"
check_same "U13 exported junk under a declared cap exits 0" "$RC" "0"
check_hit "$OUT" "· skip · ATTEMPTS EXHAUSTED · last $NOW_UTC · out " "U13 the declared cap wins over the environment"
check_miss "$ERR" "REFUSING" "U13 the exported junk is not blamed on the conf"
build_fixture 999999999; seed_log 2 "$NOW_UTC"
RESUME_ATTEMPTS=abc run_tick_over "$TICK"
check_hit "$ERR" "declares no RESUME_ATTEMPTS" "U13 exported junk with no declaration still announces the default"
check_hit "$OUT" "· resumed · attempt 3 · out " "U13 the kit default caps, not the environment"

# ---- U18 (TOOL-aWokenSentinel-18): `read_bound_key` refuses a caller that named no conf, exit 2.
# ---- Both arms are RED against the lib at the tip of order 13, which holds the hoisted function and
# ---- no guard: there the bare-shell call exits 0 with `Declare one in  to change it`, the empty
# ---- path, and the BLOCK copy dies under set -u at the NOTE's $CONF, exit 1 — a shell error, not
# ---- a refusal that names the contract.
# AC1 — a bare bash that sourced the library and named no CONF exits 2 with the guard's sentence, and
# so does one whose CONF names no file: two conjuncts of one guard, one failing observation each.
LIB_ERR=$(env -u CONF bash -c ". \"$UKIT/lib-unattended.sh\"; read_bound_key RESUME_ATTEMPTS 6 attempts n" 2>&1 >/dev/null); LIB_RC=$?
check_same "U18 a bound read with CONF unset exits 2" "$LIB_RC" "2"
check_hit "$LIB_ERR" "read_bound_key was called with CONF unset" "U18 the unset refusal names the contract"
check_miss "$LIB_ERR" "Declare one in  to change it" "U18 the empty-path NOTE is not producible"
LIB_ERR=$(CONF=/nonexistent/path bash -c ". \"$UKIT/lib-unattended.sh\"; read_bound_key RESUME_ATTEMPTS 6 attempts n" 2>&1 >/dev/null); LIB_RC=$?
check_same "U18 a bound read with CONF naming no file exits 2" "$LIB_RC" "2"
check_hit "$LIB_ERR" "read_bound_key was called with CONF unset or naming no file" "U18 the missing-file refusal is the same sentence"
check_miss "$LIB_ERR" "Declare one in /nonexistent/path" "U18 no NOTE names a file that does not exist"
# AC2 — the BLOCK copy (the conf block gone, both calls kept) over a fresh fixture: exit 2, the
# sentence, no NOTE, no launcher. The copy is the same helper's as U13's, so the two arms stage one
# break by name (unit 24).
build_kit_pair "$TMP/kit-block18"; BLOCK18="$PAIR_RT"; cp "$UKIT/lib-unattended.sh" "$UKIT/unattended.sh" "$PAIR_UD/"
build_tick_without_conf_block "$TICK" "$BLOCK18/resume-tick.sh"
build_fixture 999999999
run_tick_over "$BLOCK18/resume-tick.sh"
check_same "U18 a tick that named no conf exits 2" "$RC" "2"
check_hit "$ERR" "read_bound_key was called with CONF unset" "U18 the tick's refusal is the guard's sentence"
check_same "U18 the refused tick prints no NOTE and no launcher" "$(printf '%s\n' "$ERR" | grep -c 'declares no') · $(ls "$SIDECAR"/resume.tRun.*.sh 2>/dev/null | grep -c '')" "0 · 0"

n=$((pass+fail))
# FLOOR_ASSERTIONS — a shrink-only pin on the EXECUTED count, not on the written one. Derived from
# the ten arm blocks each run ALONE from the sourced prologue on node a, 2026-09-20/21 (the pass
# that wrote this file may not run the suite): AC8 6, AC7 11, AC2 10, AC1 15, AC3 7, AC4 4, U12 6,
# AC12 8, U13 29, U18 12 — 108 executed, pinned at ~10% headroom; unit 24's helper adds three
# shape assertions per BLOCK copy and each arm gave up its own calls-count line, net +2 per arm.
# The main loop's first green at VERIFYING confirms the executed count against this floor. Lower
# it in a reviewed diff or not at all.
# RAISED 97 -> 125 by TOOL-aWokenSentinel-5's fold of the closing review, the blocks again run
# alone on node a, 2026-09-21: AC1 15 -> 21 (the in-flight half of AC13), AC13's hung half 2,
# AC14 10, AC15 6, AC16 6, AC12 8 -> 9 — 139 executed, pinned at ~10% headroom.
# RAISED 125 -> 145 by the same unit's fold of the closing review's round 2, every block again run
# alone on node a, 2026-09-21: AC1 21 -> 22 (the launched field's shape), AC13's image-and-start
# block 8 (its last row the class arm over the kit's call sites), AC13's in-flight-bound block 4,
# AC17 6, AC14 10 -> 15 (the drifted working copy and the aimed kill) — 163 executed, pinned at ~10% headroom. AC17 is MSYS-only and announces its
# skip elsewhere, so a POSIX run reaches 157 against the same floor.
# RAISED 145 -> 155 by TOOL-dDerivedDocket-61: the HELD arm's 6 assertions and the observed-landing
# arm's 4, beside AC16, COUNTED off their own `check_*` lines, every one unconditional; the pass
# that wrote them ran no suite, and both blocks were run alone over a replica of this prologue.
# RAISED 155 -> 173 by TOOL-dDerivedDocket-62: the sibling-worktree arms' 18 assertions beside the
# observed-landing arm — the live-and-stale pair 6, the HELD-beside-a-stale-copy arm 4 on a host
# that yields the sleep's pid, the no-run-branch arm 3 and the unobserved-landing arm 5 — COUNTED
# off their own `check_*` lines; the retargeted U61 line is one for one and moves nothing. The pass
# that wrote them ran no suite, and each arm was run alone over a replica of this prologue.
# RAISED 173 -> 176 by TOOL-dDerivedDocket-64: the queued-close arm's 3 assertions, after the U62
# block, COUNTED off its own `check_*` lines, every one unconditional. The pass that wrote it ran no
# suite; the arm was run alone over a replica of this prologue, against the kit and against a
# driver copy without the queue term.
# RAISED 176 -> 179 by TOOL-dDerivedDocket-65: the waiting-orchestrator arm's 3 assertions, after
# the U64 block, COUNTED off its own `check_*` lines, every one unconditional. The pass that wrote
# it ran no suite; the arm was run alone over a replica of this prologue, against the kit and
# against a driver copy without the sub-agent term.
# RAISED 179 -> 184 by TOOL-aGraftedHelix-1 AC12: the LIVE beat row's 5 assertions after the U65
# block, COUNTED off its own `check_*` lines, every one unconditional; the four arms that read the
# LIVE skip are retargeted to the beat row one for one. The pass that wrote it ran no suite; the
# block was run alone over a replica of this prologue, against the kit and against a tick whose
# LIVE row is the generic skip.
# RAISED 184 -> 190 by TOOL-aGraftedHelix-11 AC1: the session-less beat block's 6 assertions after
# the AC12 block, COUNTED off its own `check_*` lines, every one unconditional. The pass that wrote
# it ran no suite; the block was run alone over a replica of this prologue, against the kit, against
# a driver whose claim write reads the session from the environment, and against the parent's driver.
# RAISED 190 -> 192 by TOOL-aGraftedHelix-8: the health-log lines of AC1 and AC13, COUNTED off their
# own `check_*` lines and unconditional; AC17's third is MSYS-only and stays out of the floor, as
# AC17's own arms do. The pass that wrote them ran no suite; the AC1, AC13 and AC17 blocks were run
# alone over a replica of this prologue, against the kit and against a tick whose call sat above
# the pid check.
# RAISED 192 -> 213 by TOOL-dWellOiledMachine-28: the HELD restart, driver.sh and forwarder blocks' 23 assertions,
# after the U61 HELD arm, COUNTED off their own `check_*` lines (DERIVED), every one unconditional,
# less a headroom of 2. The pass that wrote them ran no suite; the main loop's first reading re-derives it.
FLOOR_ASSERTIONS=213
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent"; fail=$((fail+1)); }
echo "---- $pass passed, $fail failed ----"
# THE TRAILER IS UNCONDITIONAL. `run-selftests.sh --pooled` reads a completed run by its trailer
# (SWEEP_TRAILER_RX); a red-but-complete run that prints only a green-gated `PASS (` is UNTRAILED
# there, writes no calibrate reading, and refuses every later pooled run (aBatchedArm closing D4,
# applied at the merge that brought this suite in).
echo "  ($n assertions executed)"
[ "$fail" = 0 ] && echo "PASS ($n assertions)"
[ "$fail" = 0 ]
