#!/usr/bin/env bash
# resume-tick.sh — the OS-scheduled, OUT-OF-PROCESS resumer for a stalled unattended run, and the
# restarter of a held one. TOOL-aWokenSentinel-5; the runtime kit's since TOOL-dWellOiledMachine-28 S4,
# the unattended kit's old path keeping a forwarder to it. Registered by the owner as a scheduled task (the README has the line per
# OS), never by this kit: unregistered it does nothing, and the adopter's --check and the driver's
# --preflight report that as a WARNING that refuses nothing, because an adopter who has not
# registered it has a working kit, not a broken one.
#
#   resume-tick.sh [--repo <root>] [--dry-run] [--build <slug>]
#
# WHY IT EXISTS. Every recorded resume of a stalled run was a human starting a session. The two
# hooks beside this file (stop-guard, stall-recorder) act INSIDE the session, so a session that is
# idle-on-error, hung, locked out or dead gets nothing from them. This script does not share the
# session's process: every ten minutes it walks every worktree of the repo, asks the unattended kit's
# driver, found through `driver.sh` beside it, `--liveness` about every run whose lease names a session, and on `STALE` kills the recorded
# pid's tree, appends an attempt line and launches the session resumed DETACHED with a payload that
# forbids re-parking, its argv the runtime kit's `build_act_launch` builds (TOOL-dWellOiledMachine-6
# S11). Then it starts the supervisor of each build lease this node holds (S2, below), runs each cadence item
# once per period (TOOL-dWellOiledMachine-59, THE CADENCE ITEMS below), and claims the
# first row the runtime kit's pick lists for this node (TOOL-dWellOiledMachine-54, THE PICK below). Everything it
# decides from is `--liveness`'s output: it never
# re-derives `stale`, `pid-alive` or the terminal predicate, because a second spelling of any of
# them is the two-answers class the driver's `--liveness` exists to remove.
#
# THE DECISION, per bound run — one line each, `resume-tick: <slug> · <worktree> · <act>`:
#   RUN.md not in the index               -> skip · RUN.md is not tracked (nothing probed, nothing launched)
#   RUN.md on disk differs from the index -> skip · RUN.md differs from the index (nothing probed, nothing launched)
#   host: names another node              -> skip · leased on <host>, not this node <me>
#   verdict HELD                          -> `run_held_restart` (TOOL-dWellOiledMachine-28 S6), off the record's `resume-owed`:
#     resume-owed none · <why>               skip · HELD · no restart owed (<why>)
#     its fire instant still ahead           skip · HELD · fire <utc>
#     an attempt line for this held-at       skip · HELD · restart launched <pid> at <utc>
#     RESUME_ATTEMPTS or more since          skip · ATTEMPTS EXHAUSTED · last <utc> · out <path>
#     the fire instant passed, none of those restart · HELD · fire <utc> passed · attempt <n> · out <path>, one fresh
#                                            act launched with the driver's `--restart-prompt` lines as its prompt
#     resume-owed unreadable                 skip · HELD · resume-owed unreadable
#   verdict ELSEWHERE                     -> skip · ELSEWHERE · the run's branch is <ref>, and this worktree is not on it ...
#   verdict LIVE or STALE, before its row -> `run_session_stop` (TOOL-aNarrowedTick-2): where the run's transcript ends
#                                            in a login or usage-limit error, `session stop — <slug> · <error> · since
#                                            <utc>` and one owner item `session-stopped`, once per stop; else no line
#   verdict LIVE                          -> beat · <the driver's `--beat` line>, run in the worktree; a run
#     waiting on one long Workflow gets no idle-wake, so this is what keeps its remote claim fresh
#   verdict not STALE, and not            -> skip · verdict <V>
#     FINISHED-UNSTAMPED with stale: yes
#   holder-ref absent                     -> skip · NO RUN BRANCH · the record names neither run-branch nor branch-ref ...
#   STALE, RESUME_ATTEMPTS or more since  -> skip · ATTEMPTS EXHAUSTED · last <utc> · out <path>
#     the run's last move
#   STALE, newest attempt's launched pid  -> skip · IN-FLIGHT · launched <pid> alive since <utc>
#     alive AND the line newer than the run's last move AND the line inside the stale bound
#   STALE, pid-alive yes, and no launch   -> skip · STALE OVER A LIVE PID · pid <pid> is alive and this tick did
#     of this tick's alive                   not launch it ... — one stale-live-pid health line, nothing killed
#   STALE, under the cap, not logged in   -> SKIP — the CLI is not logged in ... (kills nothing, writes nothing)
#   STALE, under the cap, a launched pid  -> kill the tree — the launched pid's, still alive after the run moved
#     alive                                  or past the stale bound (a resumed session that hung), and the
#                                            recorded pid's with it — then the row below
#   STALE, under the cap, logged in       -> append the attempt line, launch detached, resumed · attempt <n> · out <path>
#   ...and the argv was refused, or the   -> launch failed: <the refusal or the launcher's first line> (the line
#     launch reported no pid                 stays and counts)
# The login row PRECEDES the kill row and the order is the point: a kill is useful only where a
# launch will follow, so the probe that decides whether one can happen runs first, and
# a logged-out node kills nothing (TOOL-aWokenSentinel-12 owns that ordering's proof). `--dry-run`
# prints the line it would act on with ` (dry-run)` appended and does nothing else — no kill, no
# attempt line, no launch, no login probe.
#
# THE TICK KILLS ONLY WHAT IT LAUNCHED (TOOL-aSparedHolder-1). On 2026-10-10 a STALE verdict over
# `pid-alive yes` killed the owner's interactive session of run aFrugalTurnstile: it was waiting on a
# Workflow whose agent had sat in one Bash call for two hours, so nothing had moved, and the verdict
# was true. Nothing this file can read tells idle-on-error from a wait on hung background work, and
# the session belongs to whoever started it, so a live recorded pid with no live launch of this
# tick's own is REPORTED: one `stale-live-pid` health line, which the orientation card counts, and no
# login probe, kill, attempt line or launch. A live LAUNCHED pid is the tick's own resumer, and a
# resumer re-records the lease's pid as its own child, so that pair is still killed and relaunched.
#
# THE MANDATE IS THE INDEX, NOT THE FILESYSTEM (the closing review's id 1). This script hands a
# session id to a headless `claude -p --resume`, launched under the one `--settings` grant the runtime
# kit's `build_act_launch` carries and never a permission-skipping flag (TOOL-dWellOiledMachine-6 S11),
# and the record it reads that id from must be one the owner's act put in the index — `stage_or_fail` writes it there at --preflight and
# at --resume --keepalive-id — never a file an `acceptEdits` session, a sub-agent or an injected edit
# dropped under a worktree. So the lease is read from the INDEX BLOB (`git grep --cached`), an
# untracked RUN.md is announced and skipped, and a tracked one whose working copy differs from its
# blob is announced and skipped BEFORE the probe — `--liveness` reads the file on disk, so without
# that gate a rewritten copy aimed the kill and picked the phase while the index picked the session
# (the closing review's round 2, defect B). The working copy's bytes therefore decide nothing: what
# is acted on equals what the owner's act staged. What this does NOT close: an actor who can stage
# is the shell-access case protocol section 9 concedes.
#
# THE ATTEMPT CAP IS LIFETIME, RESET ONLY BY A WITNESS (TOOL-dWellOiledMachine-46 S5). The sidecar
# lines newer than the run worktree's last commit count against RESUME_ATTEMPTS, as the supervisor
# counts an instance's relaunches since its last `new: yes` progress row: a resume that produced a
# commit resets the count, and a write or a transcript entry resets nothing, since activity is no
# progress. The `attempt <n>` ordinal in the line is the lifetime one, so an owner reading the
# sidecar sees both. A commit time that does not read counts every line.
#
# THE IN-FLIGHT GUARD IS THE LAUNCHED PID (the closing review's id 3), BOUNDED (round 2, defect D).
# The pid the tick launched is written onto the attempt line as `launched <pid> <utc> <image>` and
# read back by the next tick through the library's `check_pid_alive` with all three — a number some
# later process took is not the launch, whatever its image, because it started after the stamp
# (round 2, defect A). Alive with the tree unmoved since the launch and the line inside
# `--liveness`'s `stale-bound`, the resumer has not produced its first turn yet — throttled, or
# still starting — and a second launch would put two resumed agents on one tree, so the
# tick skips; alive with the tree moved since, the resumed session ran and then hung; alive with the
# line past the bound and the tree still unmoved, it hung before its first turn. Both hung cases are
# what the tree kill exists for, so its tree is killed beside the recorded pid's, the run is
# relaunched and the line counts toward the cap, which is what ends a resumer that hangs every
# time. A resumed session that ran `--resume --keepalive-id` is the recorded pid and takes the
# ordinary row. ponytail: the launched pid is `bash.exe` running the launcher, and the resumed CLI is
# its child, so the tree kill reaches it; if a launcher ever exits while its child lives, record
# the child instead.
#
# THE TWO KNOBS are ROOT-SCOPED: this file sources the root's `.unattended.conf` into its own shell
# and reads RESUME_ATTEMPTS and RESUME_TURNS through the library's `read_bound_key`, exactly as the
# driver reads its bound keys — one repo, one pair of bounds, and a NOTE that names the file
# (TOOL-aWokenSentinel-13). RESUME_STALE_BOUND is `--liveness`'s number and is not read here: the
# driver prints it as `stale-bound`, and the in-flight read is bounded by that line.
#
# WHAT THIS FILE DOES NOT DO, said where it is read: it defines no `fail()` helper and has no
# numbered checks, so it joins no population the harness meta-gate discovers — its refusal lines are
# its own suite's to assert. It notifies nobody itself: `ATTEMPTS EXHAUSTED` is the line a notification
# would key on, and a session stop reaches the owner through its owner item alone, pushed only where a
# row is registered at `point.notification-adapters`. It never re-derives liveness: `pid-alive` for
# the RECORDED pid is `--liveness`'s, and the one probe it runs itself, on the pid it launched, is the library's `check_pid_alive`, the
# same function `--liveness` calls. And it spells no path outside its own directory: the kit dir is
# derived from `$0`, the driver's from `driver.sh --dir` beside it, the repo root from `--repo` or
# git, and the sidecar root from the library's one derivation.
set -u

# THE KIT'S OWN DIRECTORY, DERIVED, for the runtime siblings, and THE DRIVER'S, from `driver.sh --dir`
# beside this file (TOOL-dWellOiledMachine-28 S4): the driver and its library are the unattended
# kit's, which an adopter may home at another path, so they are found by the resolver and never
# beside this file. An empty derivation refuses naming what it looked for; a path composed from an
# empty root would name a file at the filesystem root.
KIT_DIR=${0//\\//}; [[ $KIT_DIR == */* ]] || KIT_DIR=./; KIT_DIR=${KIT_DIR%/*}; KIT_DIR="$(cd "$KIT_DIR" && pwd)"
[ -n "$KIT_DIR" ] || { echo "resume-tick: REFUSED — could not derive the kit directory from \$0 ($0), so neither driver.sh nor the runtime siblings can be found" >&2; exit 2; }
DRIVER_DIR=$("$BASH" "$KIT_DIR/driver.sh" --dir </dev/null) && DRIVER_DIR=$(cd "$DRIVER_DIR" && pwd) \
  || { echo "resume-tick: REFUSED — driver.sh found no unattended kit, and --liveness is the only predicate this tick acts on" >&2; exit 2; }
DRIVER="$DRIVER_DIR/unattended.sh"
[ -f "$DRIVER_DIR/lib-unattended.sh" ] || { echo "resume-tick: REFUSED — the kit library is missing beside the driver: $DRIVER_DIR/lib-unattended.sh" >&2; exit 2; }
[ -f "$DRIVER" ] || { echo "resume-tick: REFUSED — the driver is missing where driver.sh resolved it, and --liveness is the only predicate this tick acts on: $DRIVER" >&2; exit 2; }
# shellcheck disable=SC1091
. "$DRIVER_DIR/lib-unattended.sh"

# THE PYTHON RESOLVER, INLINE (TOOL-dWellOiledMachine-16 S6): the journal prune at the end of the
# tick runs the runtime kit's `journal.py`, and this kit is copy-installed, so the resolver is the
# canonical block the driver carries too, held byte-identical by its parity row.
# >>> resolve_python — canonical copy: resolve-python.sh in gov's lib dir (byte-identical; gated)
resolve_python() {
  # Candidates in order: the caller's own published override, then $GOV_PYTHON, then the three
  # launcher names. Every candidate is ONE WORD — `py -3` cannot work here, because the probe quotes
  # the candidate and every consumer uses "$PY" as a single word (measured: exit 127).
  # THE FLOOR is declared once, in python-floor.txt in gov's lib dir. The literal below is its
  # generated copy, held equal to it by the floor module's `check` and by these blocks' parity rows,
  # because a copy-installed kit has no lib dir to read. A candidate that runs below it is passed
  # over and named, exactly as a candidate that does not run.
  _rp_floor="3.15"
  _rp_fv=$(( ${_rp_floor%%.*} * 1000 + ${_rp_floor#*.} ))
  # THE BAR'S OWN RESOLUTION, taken with no spawn (TOOL-aMeasuredDrag-11). The run-gates runner
  # exports GATE_RESOLVED_PY as four lines: the version, the launcher it resolved, and GOV_PYTHON and
  # PATH as it saw them. With no caller override the loop below is decided by GOV_PYTHON, PATH and the
  # floor, so a memo matching both byte for byte, at or above THIS floor, is what the loop would print.
  # Anything else, malformed or partial included, is ignored and the loop runs. Only an absolute
  # launcher is admitted (TOOL-aMeasuredDrag-12): a relative one names another file once a leg
  # changes directory, and a bare name does too under a PATH holding `.`.
  _rp_re=$'^([0-9]+)\\.([0-9]+)\n(/[^\n]*|[A-Za-z]:/[^\n]*|[A-Za-z]:\\\\[^\n]*)\n([^\n]*)\n(.*)$'
  if [ -z "${1:-}" ] && [[ ${GATE_RESOLVED_PY:-} =~ $_rp_re ]] \
    && [ "${BASH_REMATCH[4]}" = "${GOV_PYTHON:-}" ] && [ "${BASH_REMATCH[5]}" = "$PATH" ] \
    && [ $(( 10#${BASH_REMATCH[1]} * 1000 + 10#${BASH_REMATCH[2]} )) -ge "$_rp_fv" ]; then
    printf '%s\n' "${BASH_REMATCH[3]}"
    return 0
  fi
  _rp_tried=""; _rp_seen=""; _rp_best=""; _rp_bv=0; _rp_bver=""; _rp_o1=""; _rp_og=""; _rp_i=0
  for _rp_c in "${1:-}" "${GOV_PYTHON:-}" python3 python py; do
    _rp_i=$((_rp_i + 1))
    [ -n "$_rp_c" ] || continue
    _rp_tried="$_rp_tried $_rp_c"
    # ONE spawn per candidate, isolated: its major.minor and its own executable, forward-slashed,
    # because a backslashed C:\ path handed to MSYS bash loses its separators.
    _rp_out=$("$_rp_c" -I -c 'import sys; print("%d.%d" % sys.version_info[:2], sys.executable.replace("\\", "/"))' 2>/dev/null) || _rp_out=""
    _rp_out=${_rp_out%$'\r'}
    if [[ ${_rp_out%% *} =~ ^([0-9]+)\.([0-9]+)$ ]]; then
      _rp_cv=$(( 10#${BASH_REMATCH[1]} * 1000 + 10#${BASH_REMATCH[2]} ))
      if [ "$_rp_cv" -ge "$_rp_fv" ]; then
        # An override, the caller's or GOV_PYTHON, names the command a consumer spawns, a wrapper
        # or a venv launcher included, and is echoed as given. Only the three launcher names give
        # way to the direct executable where the probe named a file; the launcher's own name
        # otherwise. The `[ -f ]` HOLDS on a Windows App Execution Alias, so a Store Python whose
        # own sys.executable is an alias is echoed as printed: a gap the run-gates kit's
        # check_app_alias closes for the legs it measures, and this block does not.
        _rp_exe=${_rp_out#* }
        if [ "$_rp_i" -gt 2 ] && [ "$_rp_exe" != "$_rp_out" ] && [ -f "$_rp_exe" ]; then printf '%s\n' "$_rp_exe"; else printf '%s\n' "$_rp_c"; fi
        return 0
      fi
      _rp_why="ran ${_rp_out%% *}, below the floor $_rp_floor"
      if [ "$_rp_cv" -gt "$_rp_bv" ]; then _rp_best=$_rp_c; _rp_bv=$_rp_cv; _rp_bver=${_rp_out%% *}; fi
    else
      _rp_why="did not run"
    fi
    _rp_seen="${_rp_seen}resolve_python:   $_rp_c: $_rp_why"$'\n'
    [ "$_rp_i" != 1 ] || _rp_o1=$_rp_why
    [ "$_rp_i" != 2 ] || _rp_og=$_rp_why
  done
  {
    echo "resolve_python: no usable python launcher at the floor $_rp_floor (python-floor.txt in gov's lib dir)."
    echo "resolve_python: Each candidate was RUN with -I -c — being on PATH is not evidence (the Microsoft Store"
    echo "resolve_python: python3 stub answers \`command -v\` and exits 9009 without running anything)."
    printf '%s' "$_rp_seen"
    if [ -n "${1:-}" ]; then
      echo "resolve_python: the caller's override '$1' was tried FIRST and $_rp_o1."
    fi
    if [ -n "${GOV_PYTHON:-}" ]; then
      echo "resolve_python: GOV_PYTHON is set to '$GOV_PYTHON' and $_rp_og. An override that is"
      echo "resolve_python: set and unusable is THIS failure, never a silent fall-through — the"
      echo "resolve_python: operator believes they chose, and would not have."
    fi
    # THE INSTALL COMMAND, as platforms.provision says. The policy kit's own reader answers it at the
    # landed revision, run by the newest candidate that ran, since its tomllib needs 3.11, and never
    # through the policy shim, which resolves a launcher itself and would re-enter this refusal.
    _rp_prov=name; _rp_pwhy=""
    if [ -z "$_rp_best" ]; then
      _rp_pwhy="no reader ran, because no candidate ran"
    elif [ "$_rp_bv" -lt 3011 ]; then
      _rp_pwhy="no reader ran, because the newest candidate that ran, $_rp_best, is $_rp_bver, below the 3.11 the reader needs"
    else
      IFS= read -r -d '' _rp_rkd <<'RKD' || :
# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir
RKD
      case "${BASH_SOURCE[0]:-}" in */*) _rp_here=${BASH_SOURCE[0]%/*} ;; *) _rp_here=. ;; esac
      _rp_kit=$("$_rp_best" -I -c "${_rp_rkd%$'\n'}"'
import sys
try:
    print(resolve_kit_dir("policy", "policy.py", sys.argv[1]).as_posix())
except LookupError as e:
    sys.exit(str(e))' "$_rp_here" 2>&1) || _rp_pwhy="no reader ran, because ${_rp_kit%$'\r'}"
      if [ -z "$_rp_pwhy" ]; then
        _rp_kit=${_rp_kit%$'\r'}
        _rp_val=$("$_rp_best" "$_rp_kit/policy.py" get platforms.provision 2>/dev/null) || _rp_pwhy="the reader, policy.py get, exited $?"
        _rp_val=${_rp_val%$'\r'}
        case "$_rp_pwhy:$_rp_val" in
          :name|:uv|:off) _rp_prov=$_rp_val ;;
          :*) _rp_pwhy="the reader, policy.py get, printed '$_rp_val', which is no value of the key" ;;
        esac
      fi
    fi
    [ -z "$_rp_pwhy" ] || echo "resolve_python: platforms.provision reads its catalogue default, name: $_rp_pwhy."
    if [ "$_rp_prov" = uv ]; then
      if [ ! -t 2 ]; then _rp_no="not offered, because stderr is not a terminal"
      elif ! uv --version >/dev/null 2>&1; then _rp_no="not offered, because uv does not run"
      else
        printf 'resolve_python: platforms.provision is uv. Run `uv python install %s` now? [y/N] ' "$_rp_floor"
        _rp_a=""; read -r _rp_a </dev/tty || :
        if [ "$_rp_a" = y ]; then
          uv python install "$_rp_floor" || :
          echo "resolve_python: re-run once the floor is on PATH, or name it in GOV_PYTHON."
          _rp_prov=offered
        else
          _rp_no="declined at the prompt"
        fi
      fi
      [ "$_rp_prov" = offered ] || echo "resolve_python: platforms.provision is uv, and the install was $_rp_no."
    fi
    case "$_rp_prov" in
      off) echo "resolve_python: platforms.provision is off, so this refusal names no install command." ;;
      name|uv)
        echo "resolve_python: install the floor with: uv python install $_rp_floor"
        case "${OSTYPE:-}" in msys*|cygwin*|win*) echo "resolve_python: or, on Windows: py install $_rp_floor" ;; esac ;;
    esac
    # LAST, verbatim: the first line names the refusal and this one the candidates, and the lines
    # between them carry the outcomes, the overrides and the install (TOOL-dSafePassage-26 S20).
    echo "resolve_python: tried:$_rp_tried"
  } >&2
  return 1
}
# <<< resolve_python
# >>> refuse_wrong_shell — canonical copy: refuse-wrong-shell.sh in gov's lib dir (byte-identical; gated)
wrong_shell_at() {   # <abs path> <wsl 0|1>; returns 0 when the path is a Windows checkout under WSL
  [ "$2" = 1 ] || return 1
  case "$1" in /mnt/[a-z]/*) return 0 ;; esac
  return 1
}
refuse_wrong_shell() {
  _rws_wsl=0
  { [ -n "${WSL_DISTRO_NAME:-}" ] || [ -e /proc/sys/fs/binfmt_misc/WSLInterop ]; } && _rws_wsl=1
  _rws_p=${BASH_SOURCE[0]:-$0}
  case "$_rws_p" in /*) ;; *) _rws_p=$PWD/$_rws_p ;; esac
  wrong_shell_at "$_rws_p" "$_rws_wsl" || return 0
  echo "refuse_wrong_shell: WSL's bash is running $_rws_p from a Windows checkout under /mnt/;" >&2
  echo "refuse_wrong_shell: run it with Git's bash (C:/Program Files/Git/bin/bash.exe)." >&2
  return 1
}
# <<< refuse_wrong_shell
refuse_wrong_shell || exit 2

# KIT DEFAULTS, named so no call below types a digit. Six consecutive fruitless launches, and forty
# turns per resumed session — a run that needs more is resumed again by the next tick.
RESUME_ATTEMPTS_DEFAULT=6
RESUME_TURNS_DEFAULT=40

ROOT=""; DRY_RUN=0; ONLY_BUILD=""
while [ $# -gt 0 ]; do
  case "$1" in
    --repo) [ $# -ge 2 ] || { echo "resume-tick: REFUSED — --repo takes a path" >&2; exit 2; }; ROOT="$2"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    --build) [[ ${2:-} =~ ^[A-Za-z0-9][A-Za-z0-9_.-]*$ ]] \
      || { echo "resume-tick: REFUSED — --build takes a build slug, not '${2:-}'" >&2; exit 2; }
      ONLY_BUILD="$2"; shift 2 ;;
    *) echo "resume-tick: REFUSED — unknown argument '$1'; this script takes [--repo <root>] [--dry-run] [--build <slug>]" >&2; exit 2 ;;
  esac
done
# THE ROOT: `--repo` when given, else the checkout this runs inside. A root that is not a git
# repository is a refusal, never an empty walk that exits 0 — a scheduler starts a task in a cwd
# nobody chose, and an empty worktree list from the wrong place reads exactly like a repo with no
# bound run. Re-spelled through `pwd` so it shares one spelling with KIT_DIR (MSYS prints the two
# differently), which is what lets the CONTINUE payload derive the kit's repo-relative path.
[ -n "$ROOT" ] || ROOT=$(git rev-parse --show-toplevel 2>/dev/null) || ROOT="$PWD"
_top=$(unset GIT_DIR GIT_WORK_TREE; git -C "$ROOT" rev-parse --show-toplevel 2>/dev/null) || _top=""
[ -n "$_top" ] || { echo "resume-tick: REFUSED — $ROOT is not a git repository, so there is no worktree list to walk" >&2; exit 2; }
ROOT=$(cd "$_top" && pwd)

# THE ROOT CONF, sourced into THIS shell before the two bound reads, so `read_bound_key` reads a
# declaration rather than the scheduler's environment and its NOTE names the file. The two clearing
# assignments are the driver's idiom: `${!name}` reads the calling shell INCLUDING its environment,
# so without them an exported RESUME_ATTEMPTS would stand in for a declaration the conf never made.
CONF="$ROOT/.unattended.conf"
[ -f "$CONF" ] || { echo "resume-tick: REFUSED — $ROOT carries no .unattended.conf, so the tick has no bounds to read" >&2; exit 2; }
RESUME_ATTEMPTS=""; RESUME_TURNS=""
# shellcheck disable=SC1090
. "$CONF"
read_bound_key RESUME_ATTEMPTS "$RESUME_ATTEMPTS_DEFAULT" attempts "a stalled run is resumed at most the kit default of ${RESUME_ATTEMPTS_DEFAULT} time(s) since its last commit before the tick says ATTEMPTS EXHAUSTED"
read_bound_key RESUME_TURNS "$RESUME_TURNS_DEFAULT" turns "a resumed session gets the kit default of ${RESUME_TURNS_DEFAULT} turns, and a run that needs more is resumed again by the next tick"

print_decision() { # slug · worktree · act
  if [ "$DRY_RUN" = 1 ]; then echo "resume-tick: $1 · $2 · $3 (dry-run)"; else echo "resume-tick: $1 · $2 · $3"; fi
}

# THE LOGIN PROBE, consulted before any kill. `claude auth status` printed, on node `a` 2026-09-16
# with the CLI logged in, a JSON object whose second line is `"loggedIn": true`, exit 0. The grep
# is over the measured shape and anything else — `false`, an error, an empty answer, a timeout —
# is not logged in, because the logged-out exit code was not measured and a grep is right in both.
# Bounded by `timeout 60` where `timeout` works (the driver's measured liveness probe, which
# `timeout 1 true` fails under load); a bound may never turn the check into a skip. THE ANSWER GOES
# TO A FILE, never through `$( )`: a substitution reads until the LAST write end closes, so a
# child the CLI leaves behind would hold the tick past the bound with the verdict already in —
# `memory/gotchas/bounded-through-a-pipe-is-unbounded.md`, and the suite asserts the CLI's orphan
# outlives the tick.
check_login() { # scratch-file -> 0 when the CLI answers logged in
  if timeout -k 1s 10 true >/dev/null 2>&1; then timeout -k 5s 60 claude auth status </dev/null >"$1" 2>&1
  else claude auth status </dev/null >"$1" 2>&1; fi
  grep -qE '"loggedIn":[[:space:]]*true' "$1" 2>/dev/null; local rc=$?
  rm -f -- "$1"
  return "$rc"
}

# THE TREE KILL. Under MSYS the recorded pid is `claude.exe`'s Windows pid, a native parent, so
# `taskkill /T` walks the tree from a Windows edge; the `//` doubling is the MSYS path-mangling
# guard. Measured on node `a` 2026-09-16: a bash-started child killed this way is gone from both
# `tasklist` and `ps`. Elsewhere the process group then the pid, UNVERIFIED — no registered node is
# POSIX. ponytail: one taskkill; route through a per-row reaper if a resumed turn ever re-stalls on
# an MSYS-forked survivor whose parent edge is not a Windows one.
run_kill_tree() { # pid
  local pg
  case "$(uname -s 2>/dev/null)" in
    MINGW*|MSYS*|CYGWIN*) taskkill //PID "$1" //T //F >/dev/null 2>&1 </dev/null ;;
    *) pg=$(ps -o pgid= -p "$1" 2>/dev/null | tr -d ' '); [ -n "$pg" ] && kill -- -"$pg" 2>/dev/null; kill "$1" 2>/dev/null ;;
  esac
  return 0
}

# THE DETACH: the tick returns while the resumed session runs. Under MSYS a PowerShell
# `Start-Process -WindowStyle Hidden` gives the child a console of its own — measured on node `a`
# 2026-09-16 to return in 0 s with the child alive two seconds later and its output file written —
# where a `nohup … &` inside the scheduler's console rests on a property nobody measured. The
# launcher path rides in double quotes inside the single-quoted argument list, so a repo path with
# a space still arrives as one argument. THE LAUNCHED PID GOES TO A FILE (`-PassThru`'s `.Id`; `$!`
# elsewhere), never through `$( )` — the same rule as the login probe — and `RD_PID` carries it,
# EMPTY WHEN THE LAUNCH REPORTED NONE: the file holds stdout AND stderr, and only a WHOLE line that
# is an integer is a pid — a failed `Start-Process` writes `At line:1 char:2` and the argv echo, and
# a digit sieve read that as pid 12 and reported it `resumed` (the closing review's round 2, defect
# C). `RD_FIRST` is the file's first line, the failure's own sentence when there was one.
RD_PID=""; RD_FIRST=""
run_detached() { # launcher · pid-file
  local b l
  RD_PID=""; RD_FIRST=""
  case "$(uname -s 2>/dev/null)" in
    MINGW*|MSYS*|CYGWIN*)
      b=$(cygpath -m "$(command -v bash)"); l=$(cygpath -m "$1")
      powershell.exe -NoProfile -NonInteractive -Command "(Start-Process -WindowStyle Hidden -FilePath '$b' -ArgumentList '\"$l\"' -PassThru).Id" </dev/null >"$2" 2>&1 ;;
    *) setsid nohup bash "$1" </dev/null >/dev/null 2>&1 & printf '%s\n' "$!" > "$2" ;;
  esac
  RD_PID=$(tr -d '\r' < "$2" 2>/dev/null | grep -m 1 -xE '[0-9]+')
  RD_FIRST=$(head -n 1 -- "$2" 2>/dev/null | tr -d '\r')
  rm -f -- "$2"
  return 0
}

# ATTEMPTS SINCE THE LAST WITNESS: the sidecar lines whose UTC stamp is newer than `now - <seconds>`,
# the seconds since the worktree's last commit (TOOL-dWellOiledMachine-46 S5).
# ISO-8601 stamps compare as strings, so awk's `>` is the whole comparison. Sets RT_TOTAL (every
# line, the lifetime count), RT_SINCE (the lines that count against the cap), RT_LAST (the last
# line, or empty), and off the last line's `launched <pid> <utc> <image>` field RT_LAUNCHED, RT_LUTC
# and RT_LIMG — the pid, the stamp taken once the launch had returned, and the image holding the pid
# then, the image LAST because it may carry spaces; each empty for a line that carries none, and the
# stamp and image empty for a line written before they existed, which then keeps the pid-only
# reading it always had (the closing review's round 2, defect A) — globals, because a `$( )` capture
# would lose all but one.
RT_TOTAL=0; RT_SINCE=0; RT_LAST=""; RT_LAUNCHED=""; RT_LUTC=""; RT_LIMG=""
derive_attempts() { # log · seconds since the last witness
  local cutoff rest
  RT_TOTAL=0; RT_SINCE=0; RT_LAST=""; RT_LAUNCHED=""; RT_LUTC=""; RT_LIMG=""
  [ -s "$1" ] || return 0
  cutoff=$(date -u -d "@$(( $EPOCHSECONDS - $2 ))" +%Y-%m-%dT%H:%M:%SZ)
  RT_TOTAL=$(grep -c '' "$1")
  RT_SINCE=$(awk -v t="$cutoff" '$1 > t { c++ } END { print c + 0 }' "$1")
  RT_LAST=$(tail -n 1 -- "$1"); RT_LAST=${RT_LAST%$'\r'}
  case "$RT_LAST" in *" launched "*)
    rest=${RT_LAST##* launched }; RT_LAUNCHED=${rest%% *}
    rest=${rest#"$RT_LAUNCHED"}; rest=${rest# }; RT_LUTC=${rest%% *}
    rest=${rest#"$RT_LUTC"}; RT_LIMG=${rest# } ;;
  esac
  case "$RT_LAUNCHED" in *[!0-9]*) RT_LAUNCHED="" ;; esac
}

# THE SIX VALUES, off the driver's `key: value` lines. RL_RC is the driver's exit; a non-zero one —
# the `fail 52` dead-probe refusal included — means no verdict is answerable and the run is skipped,
# because the alternative reads a dead probe as a verdict. RL_FIRST is the line for that skip: the
# driver's `UNATTENDED check` sentence when one printed, else the first line that is not a NOTE,
# else the first line — because the driver NOTEs every undeclared bound on stderr at source time,
# so for an adopter on a kit default the first merged line was `NOTE - this project declares no …`
# and the scheduler log kept that instead of the check (the closing review's id 16). RL_BOUND is
# the driver's `stale-bound`, the seconds `stale` was graded against; a verdict with no bound
# beside it is a driver this tick cannot bound its own reads by, and is skipped naming that.
# RL_HOLDER is the driver's `holder-ref`, the run's branch, and a missing line reads `absent`: a
# driver older than the key names no branch, which is the side that acts nowhere
# (TOOL-dDerivedDocket-62 S3). Which worktree holds the slug is `--liveness`'s ELSEWHERE, never
# re-derived here from the worktree list this file walks.
# RL_TRANSCRIPT is the driver's `transcript`, the run session's own file or `absent`, which
# `run_session_stop` reads the end of (TOOL-aNarrowedTick-2).
RL_RC=0; RL_FIRST=""; RL_VERDICT=""; RL_PID=""; RL_ALIVE=""; RL_MOVE=""; RL_STALE=""; RL_BOUND=""; RL_HOLDER=""; RL_TRANSCRIPT=""
read_liveness() { # worktree · slug
  local out
  out=$(cd "$1" && bash "$DRIVER" --liveness "$2" 2>&1 </dev/null); RL_RC=$?
  RL_FIRST=$(printf '%s\n' "$out" | grep -m 1 '^UNATTENDED check')
  [ -n "$RL_FIRST" ] || RL_FIRST=$(printf '%s\n' "$out" | grep -m 1 -v '^unattended: NOTE')
  [ -n "$RL_FIRST" ] || RL_FIRST=${out%%$'\n'*}
  RL_VERDICT=$(printf '%s\n' "$out" | sed -n 's/^verdict: //p' | head -n 1)
  RL_PID=$(printf '%s\n' "$out" | sed -n 's/^pid: //p' | head -n 1)
  RL_ALIVE=$(printf '%s\n' "$out" | sed -n 's/^pid-alive: //p' | head -n 1)
  RL_MOVE=$(printf '%s\n' "$out" | sed -n 's/^last-move: //p' | head -n 1)
  RL_STALE=$(printf '%s\n' "$out" | sed -n 's/^stale: //p' | head -n 1)
  RL_BOUND=$(printf '%s\n' "$out" | sed -n 's/^stale-bound: //p' | head -n 1)
  RL_TRANSCRIPT=$(printf '%s\n' "$out" | sed -n 's/^transcript: //p' | head -n 1)
  RL_HOLDER=$(printf '%s\n' "$out" | sed -n 's/^holder-ref: //p' | head -n 1); [ -n "$RL_HOLDER" ] || RL_HOLDER=absent
  [ "$RL_RC" = 0 ] && [ -n "$RL_VERDICT" ] || { [ "$RL_RC" = 0 ] && RL_RC=1; return 1; }
  case "$RL_BOUND" in ""|*[!0-9]*) RL_RC=1; RL_FIRST="the driver printed a verdict and no stale-bound line, so the in-flight read cannot be bounded"; return 1 ;; esac
  return 0
}

# THE NODE'S FACTS (TOOL-dWellOiledMachine-15 S6): the runtime kit's `facts.py measure-node --due`, which
# measures `[git]`, `[process]` and `[[user-guard]]` only where the facts file's `[process] measured-utc` is
# over a day old, so one bound run a day pays the measure and every other one only the age read.
# Its one line, or a miss, goes to stderr, so the decision lines on stdout stay one per bound run; a
# dry run measures nothing, and nothing here changes the tick's exit.
measure_node_due() {
  [ "$DRY_RUN" != 1 ] || return 0
  resolve_runtime_kit facts.py || { echo "resume-tick: facts — not measured · $RK_WHY" >&2; return 0; }
  "$RK_PY" "$RK_DIR/facts.py" measure-node --due --repo "$ROOT" </dev/null >&2 || :
}

# THE RESUME ARGV (TOOL-dWellOiledMachine-6 S11, its M3 fold): the runtime kit's `supervise.py
# resume-argv <slug> <session> <payload file>`, run in the worktree with the python the inline block
# resolves, writes the words `build_act_launch` built, NUL-separated, to `<stem>.argv`, and the payload
# rides `<stem>.payload`. An EMPTY session is a held run's restart (TOOL-dWellOiledMachine-28 S6):
# `supervise.py restart-argv <slug> <payload file>`, `build_act_launch` with no `resume`, one fresh
# session. -> 0 with RA_ARGV, or 1 with RA_WHY, the refusal's last line.
RA_ARGV=(); RA_WHY=""
read_resume_argv() { # worktree · slug · session or empty · payload · file stem
  local w rc verb
  RA_ARGV=(); RA_WHY=""
  resolve_runtime_kit supervise.py || { RA_WHY=$RK_WHY; return 1; }
  printf '%s' "$4" > "$5.payload" || { RA_WHY="the payload file cannot be written: $5.payload"; return 1; }
  if [ -n "$3" ]; then verb=(resume-argv "$2" "$3"); else verb=(restart-argv "$2"); fi
  (cd "$1" && "$RK_PY" "$RK_DIR/supervise.py" "${verb[@]}" "$5.payload" </dev/null >"$5.argv" 2>"$5.err"); rc=$?
  if [ "$rc" != 0 ]; then
    RA_WHY=$(tail -n 1 -- "$5.err" 2>/dev/null | tr -d '\r'); RA_WHY=${RA_WHY:-resume-argv exited $rc}
    rm -f -- "$5.payload" "$5.argv" "$5.err"; return 1
  fi
  while IFS= read -r -d '' w; do RA_ARGV+=("$w"); done < "$5.argv"
  rm -f -- "$5.payload" "$5.argv" "$5.err"
  [ "${#RA_ARGV[@]}" -gt 0 ] || { RA_WHY="resume-argv printed no argv"; return 1; }
}

# ONE BOUND RUN, the decision table above. The sidecar root is the library's one derivation, called
# with cwd in the worktree so it answers THAT tree's git dir, made absolute because the main
# worktree's answer is the relative `.git`.
run_tick() { # worktree · slug · session · host · record
  local wt="$1" slug="$2" sid="$3" host="$4" rec="$5" me sidecar log utc stamp launcher out n payload kitrel lastutc lastout boundcut lalive limg lutc lastc killed=""
  # THE NODE FIRST: a record leased on another node is not this tick's to probe, kill or launch —
  # its pid is a number in another process table (closing review id 2). A lease with no host
  # recorded (`absent`, or written before the fact existed) is judged as it always was.
  me=$(read_host_name) || me=""
  measure_node_due
  case "$host" in ""|absent|"$me") ;; *) print_decision "$slug" "$wt" "skip · leased on $host, not this node ${me:-unknown}"; return 0 ;; esac
  if ! read_liveness "$wt" "$slug"; then
    echo "resume-tick: $slug · $wt · liveness probe failed: $RL_FIRST"; return 0
  fi
  # STALE acts; so does FINISHED-UNSTAMPED with `stale: yes` — a session that died between the
  # lander's push and `--landed` outranks STALE in the verdict order and nothing else stamps it,
  # the B1 wedge for a dead session (closing review id 5); the payload's "continue from the phase
  # the run-state file names" is `--landed` there.
  # HELD IS NAMED, before the generic skip it would otherwise fall to (TOOL-dDerivedDocket-61 S6):
  # `--liveness` reads HELD ahead of STALE, and a paused run's restart is this tick's own HELD row
  # (TOOL-dWellOiledMachine-28 S6), each hold restarted at most once, as each durable task was one-shot.
  if [ "$RL_VERDICT" = HELD ]; then
    run_held_restart "$wt" "$slug" "$rec"; return 0
  fi
  # ELSEWHERE IS NAMED too (TOOL-dDerivedDocket-62 S3): another branch than the run's is checked out
  # here, so this copy of the record is not the run's, and a kill and relaunch from it would drive
  # one slug from two worktrees while the run's own copy is graded in its own.
  if [ "$RL_VERDICT" = ELSEWHERE ]; then
    print_decision "$slug" "$wt" "skip · ELSEWHERE · the run's branch is $RL_HOLDER, and this worktree is not on it, so nothing is killed or launched from this copy"; return 0
  fi
  # A STOP ON A LOGIN OR A LIMIT IS REPORTED before either verdict's own row acts (TOOL-aNarrowedTick-2 S4):
  # the idle wake keeps a stopped run LIVE, and a STALE one may be killed and relaunched below.
  case "$RL_VERDICT" in LIVE|STALE) run_session_stop "$slug" ;; esac
  # LIVE RENEWS THE RUN'S CLAIM (TOOL-aGraftedHelix-1 S11): the driver's `--beat`, run in the run's
  # worktree, decides whether the claim is this run's and due and prints its one `beat —` line, which
  # is quoted whole; this tick re-derives nothing. `--dry-run` names the row and runs nothing.
  if [ "$RL_VERDICT" = LIVE ]; then
    if [ "$DRY_RUN" = 1 ]; then print_decision "$slug" "$wt" "beat · --beat $slug would run"; return 0; fi
    out=$(cd "$wt" && bash "$DRIVER" --beat "$slug" 2>/dev/null </dev/null)
    out=$(printf '%s\n' "$out" | grep -m 1 '^unattended: beat — ')
    print_decision "$slug" "$wt" "beat · ${out:-the driver printed no beat line}"; return 0
  fi
  case "$RL_VERDICT:$RL_STALE" in STALE:*|FINISHED-UNSTAMPED:yes) ;; *) print_decision "$slug" "$wt" "skip · verdict $RL_VERDICT"; return 0 ;; esac
  # A VERDICT THAT WOULD ACT, ON A RECORD NAMING NO BRANCH: no one worktree can be shown to hold it,
  # so every copy of it would be graded alone, and this tick, the one actor that kills with nobody
  # watching, acts on none of them.
  if [ "$RL_HOLDER" = absent ]; then
    print_decision "$slug" "$wt" "skip · NO RUN BRANCH · the record names neither run-branch nor branch-ref, so no one worktree holds it and no copy of it is acted on"; return 0
  fi
  sidecar=$(cd "$wt" && resolve_sidecar_dir) || { echo "resume-tick: $slug · $wt · liveness probe failed: the sidecar root cannot be derived in this worktree"; return 0; }
  case "$sidecar" in /*|[A-Za-z]:*) ;; *) sidecar="$wt/$sidecar" ;; esac
  log="$sidecar/resume.$slug.log"
  # THE LAST WITNESS, the worktree's last commit: a transcript entry, the move `--liveness` also reads, resets
  # nothing (TOOL-dWellOiledMachine-46 S5); an unread commit time counts every line.
  lastc=$(GIT -C "$wt" log -1 --format=%ct 2>/dev/null) || lastc=""
  lastc=${lastc%$'\r'}
  case "$lastc" in ""|*[!0-9]*) lastc=0 ;; esac
  derive_attempts "$log" "$(( EPOCHSECONDS - lastc ))"
  lastutc=${RT_LAST%% *}; lastout=${RT_LAST##* out }; lastout=${lastout%% launched *}
  if [ "$RT_SINCE" -ge "$RESUME_ATTEMPTS" ]; then
    print_decision "$slug" "$wt" "skip · ATTEMPTS EXHAUSTED · last $lastutc · out $lastout"; return 0
  fi
  # THE LAUNCHED PID, read back through the same probe as the recorded one — pid, image AND the
  # stamp the launch was recorded under, so a number some later process took is not the launch
  # (round 2, defect A). Alive with the tree unmoved since its line AND the line inside the stale
  # bound, the resumer is still starting and a second launch would be a second agent on this tree;
  # alive with the tree moved since, it ran and hung; alive with its line OLDER than the bound and
  # the tree still unmoved, it hung before its first turn — an auth loop, an MCP init that never
  # returns — and nothing else would ever end it (round 2, defect D). Both hung cases join the kill
  # below and count against the cap. The bound is `--liveness`'s own number, read off its line.
  lalive=no
  [ -z "$RT_LAUNCHED" ] || lalive=$(check_pid_alive "$RT_LAUNCHED" "$RT_LIMG" "$RT_LUTC")
  boundcut=$(date -u -d "@$(( $EPOCHSECONDS - RL_BOUND ))" +%Y-%m-%dT%H:%M:%SZ)
  if [ "$lalive" = yes ] && [ "$RT_SINCE" -gt 0 ] && [ "$lastutc" \> "$boundcut" ]; then
    print_decision "$slug" "$wt" "skip · IN-FLIGHT · launched $RT_LAUNCHED alive since $lastutc"; return 0
  fi
  # A LIVE PID THIS TICK DID NOT LAUNCH IS REPORTED, never killed (TOOL-aSparedHolder-1, the header's
  # rule). Logged on every tick it holds, so the card's count is how long the owner has left it.
  if [ "$RL_ALIVE" = yes ] && [ "$lalive" != yes ]; then
    if [ "$DRY_RUN" != 1 ]; then
      TICK_HEALTH_LOG=${TICK_HEALTH_LOG:-$(resolve_health_log "$ROOT")}
      add_health_event "$TICK_HEALTH_LOG" resume-tick stale-live-pid "$slug pid $RL_PID last-move ${RL_MOVE}s"
    fi
    print_decision "$slug" "$wt" "skip · STALE OVER A LIVE PID · pid $RL_PID is alive and this tick did not launch it, so nothing is killed or launched"; return 0
  fi
  n=$((RT_TOTAL + 1))
  TZ=UTC printf -v utc '%(%Y-%m-%dT%H:%M:%SZ)T' -1; TZ=UTC printf -v stamp '%(%Y%m%dT%H%M%SZ)T' -1
  out="$sidecar/resume.$slug.$stamp.out"; launcher="$sidecar/resume.$slug.$stamp.sh"
  if [ "$DRY_RUN" = 1 ]; then print_decision "$slug" "$wt" "resumed · attempt $n · out $out"; return 0; fi
  # The sidecar dir first: the login answer lands in a file there (see check_login) and the attempt
  # line follows it. A dir that cannot be made is announced like a dead probe, and nothing is killed.
  mkdir -p "$sidecar" || { echo "resume-tick: $slug · $wt · liveness probe failed: the sidecar directory cannot be created: $sidecar"; return 0; }
  if ! check_login "$sidecar/resume.$slug.$stamp.auth"; then
    echo "resume-tick: $slug · $wt · SKIP — the CLI is not logged in on this node; nothing can resume $slug"; return 0
  fi
  [ "$RL_ALIVE" = yes ] && { run_kill_tree "$RL_PID"; killed="$RL_PID"; }
  [ "$lalive" = yes ] && { run_kill_tree "$RT_LAUNCHED"; killed="${killed:+$killed }$RT_LAUNCHED"; }
  # THE CONTINUE PAYLOAD, one string. The driver kit's repo-relative path is derived, never spelled; a
  # kit outside the root keeps its absolute path, which still runs.
  kitrel=${DRIVER_DIR#"$ROOT"/}
  payload="You are the resumed session of unattended run \`$slug\`. First delete every idle-wake job your scheduler lists, because a resumed session inherits the dead one's. Then run \`bash $kitrel/unattended.sh --resume $slug --keepalive-id <the idle-wake id you schedule now, per the unattended Skill>\` so this session's lease replaces the dead one. Then continue from the phase the run-state file names. The owner is absent: never park a question the protocol lets you decide — take the option that makes no measured observable worse and record why. If the run is terminal, reap the idle-wake and stop."
  # THE ATTEMPT LINE, appended BEFORE the launch, so a tick that dies mid-launch still counts; the
  # launched pid is written onto it AFTER, because it exists only then.
  printf '%s attempt %s session %s pid %s pid-alive %s out %s\n' "$utc" "$n" "$sid" "$RL_PID" "$RL_ALIVE" "$out" >> "$log"
  TICK_HEALTH_LOG=${TICK_HEALTH_LOG:-$(resolve_health_log "$ROOT")}
  # THE ARGV IS THE RUNTIME KIT'S (TOOL-dWellOiledMachine-6 S11): `supervise.py resume-argv` runs
  # `build_act_launch` with `resume=<session>` in the worktree, so the resume carries the one
  # `--settings` grant, `--resume <session>` and no `--session-id`, and no hand-built argv remains
  # here. The words arrive NUL-separated in a file, never through `$( )`. A refusal, or a kit that
  # does not resolve, is a failed launch whose attempt line stays and counts.
  if ! read_resume_argv "$wt" "$slug" "$sid" "$payload" "$sidecar/resume.$slug.$stamp"; then
    add_health_event "$TICK_HEALTH_LOG" resume-tick resume-failed "$slug attempt $n $RA_WHY"
    print_decision "$slug" "$wt" "launch failed: $RA_WHY"; return 0
  fi
  # THE LAUNCHER: five statements, and the record of what was launched, argv included. The
  # GOV_SESSION_KIND export marks the resume a machine launch, so its session binding reads
  # `owner: machine` and never `yes` (TOOL-dWellOiledMachine-77). The PATH
  # export is what lets a suite's stub `claude` win — a login shell would re-read its profile and
  # put the real CLI back. `-p` warns after 3 s with no stdin, so stdin is /dev/null. `--max-turns`
  # is absent from `claude --help` on CLI 2.1.178 and ACCEPTED by it, measured 2026-09-16 on node
  # `a`; a withdrawn flag leaves `unknown option` in the .out, and the attempt still counts.
  # THE BACKGROUND-WAIT CEILING OFF (TOOL-aSparedHolder-1). `-p` stops a background agent or Workflow
  # ten minutes after the last turn and says so on its first output line, which is how every resumed
  # aFrugalTurnstile session lost its unit builder. Measured on node `a` 2026-10-11, CLI 2.1.292: with
  # `0` a background agent outlived the turn end and the CLI took the follow-up turn; at 5000 ms it
  # was stopped. A resumer whose background work hangs never exits, and the hung-launch row ends it.
  write_launcher "$launcher" "$wt" "$out"
  run_detached "$launcher" "$sidecar/resume.$slug.$stamp.pid"
  # A launch that reported no pid is announced as a failure, never as `resumed`; its line stays and
  # counts, because the cap is what ends a launch that fails every time (round 2, defect C).
  # BOTH OUTCOMES ARE LOGGED (I3, TOOL-aGraftedHelix-8), each beside the line it already prints:
  # a relaunch is the self-heal, and a relaunch that failed is the heal the card must not miss.
  if [ -z "$RD_PID" ]; then
    add_health_event "$TICK_HEALTH_LOG" resume-tick resume-failed "$slug attempt $n $RD_FIRST"
    print_decision "$slug" "$wt" "launch failed: $RD_FIRST"; return 0
  fi
  # THE LAUNCHED FIELD: the pid, the stamp taken now that the launch has returned — the process
  # existed before it, so a holder that started after it is not the launch — and the image holding
  # the pid, LAST because `System Idle Process` has spaces. `absent` where a probe answered nothing.
  # ponytail: the image rides through sed unescaped; a `&` in an image name would garble it into a
  # mismatch that reads `no`, the safe side. `|` is the delimiter because an image may not carry it.
  TZ=UTC printf -v lutc '%(%Y-%m-%dT%H:%M:%SZ)T' -1
  limg=$(read_pid_image "$RD_PID") || limg=absent
  sed -i "\$ s|\$| launched $RD_PID $lutc ${limg:-absent}|" "$log"
  add_health_event "$TICK_HEALTH_LOG" resume-tick run-resumed "$slug attempt $n session $sid killed ${killed:-none}"
  print_decision "$slug" "$wt" "resumed · attempt $n · out $out"
  return 0
}

# THE LAUNCHER a resume and a restart share: the five statements the STALE row's comment above
# accounts for, RA_ARGV the words `read_resume_argv` read, then `--max-turns` and the output file.
write_launcher() { # launcher · worktree · out
  {
    printf 'export PATH=%q\n' "$PATH"
    printf 'export GOV_SESSION_KIND=machine\n'
    printf 'export CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0\n'
    printf 'cd %q || exit 2\n' "$2"
    printf '%q ' "${RA_ARGV[@]}"
    printf -- '--max-turns %q </dev/null >%q 2>&1\n' "$RESUME_TURNS" "$3"
  } > "$1"
}

# THE RESTART DUE (TOOL-dWellOiledMachine-28 S6): the record's `resume-owed` and `held-at` facts, read off
# the INDEX blob under `## Run facts` as the walk reads `session:`, never off the working copy, which the
# walk has already shown equals it. -> 0 with RR_OWED and RR_HELDAT, 1 where `resume-owed` reads nothing.
RR_OWED=""; RR_HELDAT=""
read_restart_due() { # worktree · record
  local f
  RR_OWED=""; RR_HELDAT=""
  f=$(mktemp) || return 1
  GIT -C "$1" grep --cached -h -E '^(## |resume-owed: |held-at: )' -- "$2" >"$f" 2>/dev/null || :
  RR_OWED=$(awk '/^## /{ s = (index($0, "## Run facts") == 1); next } s && /^resume-owed: / { sub(/^resume-owed: */, ""); sub(/\r$/, ""); print; exit }' "$f")
  RR_HELDAT=$(awk '/^## /{ s = (index($0, "## Run facts") == 1); next } s && /^held-at: / { sub(/^held-at: */, ""); sub(/\r$/, ""); print; exit }' "$f")
  rm -f -- "$f"
  [ -n "$RR_OWED" ]
}

# THE HELD RESTART (TOOL-dWellOiledMachine-28 S6): the restart a hold owes, which an agent once filed as a
# durable one-shot, launched by this tick once its fire instant has passed. The rows are the header's HELD
# table. ONE-SHOT: the attempt line `<utc> held <held-at> attempt <n> out <path>`, its `launched <pid>
# <utc> <image>` appended after the launch as the STALE row's is, is written BEFORE the launch, so a second
# tick over the same `held-at` finds it and launches nothing, whatever the launch did; RESUME_ATTEMPTS caps
# these lines as it caps the STALE row's, through `derive_attempts`. The session is fresh, its prompt the
# three lines `--restart-prompt` prints, its argv `build_act_launch` with no `resume`, so the one
# `--settings` grant rides it as it rides a resume. `--dry-run` prints the row and launches nothing.
run_held_restart() { # worktree · slug · record
  local wt="$1" slug="$2" rec="$3" fire now sidecar log line lpid lutc limg lastc lastutc lastout n utc stamp out launcher prompt
  if ! read_restart_due "$wt" "$rec"; then print_decision "$slug" "$wt" "skip · HELD · resume-owed unreadable"; return 0; fi
  case "$RR_OWED" in
    "none · "*) print_decision "$slug" "$wt" "skip · HELD · no restart owed (${RR_OWED#none · })"; return 0 ;;
    *" · fire "*) fire=${RR_OWED##* · fire } ;;
    *) fire="" ;;
  esac
  if ! [[ $fire =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$ ]] || [ -z "$RR_HELDAT" ]; then
    print_decision "$slug" "$wt" "skip · HELD · resume-owed unreadable"; return 0
  fi
  TZ=UTC printf -v now '%(%Y-%m-%dT%H:%M:%SZ)T' -1
  if [ "$now" \< "$fire" ]; then print_decision "$slug" "$wt" "skip · HELD · fire $fire"; return 0; fi
  sidecar=$(cd "$wt" && resolve_sidecar_dir) || { echo "resume-tick: $slug · $wt · liveness probe failed: the sidecar root cannot be derived in this worktree"; return 0; }
  case "$sidecar" in /*|[A-Za-z]:*) ;; *) sidecar="$wt/$sidecar" ;; esac
  log="$sidecar/resume.$slug.log"
  # ONE RESTART PER HOLD: a line for this hold that LAUNCHED is the skip; one whose launch failed is
  # an attempt like the stalled row's, retried by the next tick until the attempts cap below.
  line=$(grep -F " held $RR_HELDAT " "$log" 2>/dev/null | grep -F " launched " | tail -n 1)
  if [ -n "$line" ]; then
    lpid=${line##* launched }; lpid=${lpid%% *}; lutc=${line##* launched "$lpid" }; lutc=${lutc%% *}
    print_decision "$slug" "$wt" "skip · HELD · restart launched $lpid at $lutc"; return 0
  fi
  lastc=$(GIT -C "$wt" log -1 --format=%ct 2>/dev/null) || lastc=""
  lastc=${lastc%$'\r'}
  case "$lastc" in ""|*[!0-9]*) lastc=0 ;; esac
  derive_attempts "$log" "$(( EPOCHSECONDS - lastc ))"
  if [ "$RT_SINCE" -ge "$RESUME_ATTEMPTS" ]; then
    lastutc=${RT_LAST%% *}; lastout=${RT_LAST##* out }; lastout=${lastout%% launched *}
    print_decision "$slug" "$wt" "skip · ATTEMPTS EXHAUSTED · last $lastutc · out $lastout"; return 0
  fi
  n=$((RT_TOTAL + 1))
  TZ=UTC printf -v utc '%(%Y-%m-%dT%H:%M:%SZ)T' -1; TZ=UTC printf -v stamp '%(%Y%m%dT%H%M%SZ)T' -1
  out="$sidecar/restart.$slug.$stamp.out"; launcher="$sidecar/restart.$slug.$stamp.sh"
  if [ "$DRY_RUN" = 1 ]; then print_decision "$slug" "$wt" "restart · HELD · fire $fire passed · attempt $n · out $out"; return 0; fi
  mkdir -p "$sidecar" || { echo "resume-tick: $slug · $wt · liveness probe failed: the sidecar directory cannot be created: $sidecar"; return 0; }
  if ! check_login "$sidecar/restart.$slug.$stamp.auth"; then
    echo "resume-tick: $slug · $wt · SKIP — the CLI is not logged in on this node; nothing can restart $slug"; return 0
  fi
  prompt=$(cd "$wt" && "$BASH" "$DRIVER" --restart-prompt "$slug" 2>/dev/null </dev/null) || prompt=""
  if [ -z "$prompt" ]; then
    print_decision "$slug" "$wt" "launch failed: the driver's --restart-prompt printed no prompt for this hold"; return 0
  fi
  printf '%s held %s attempt %s out %s\n' "$utc" "$RR_HELDAT" "$n" "$out" >> "$log"
  TICK_HEALTH_LOG=${TICK_HEALTH_LOG:-$(resolve_health_log "$ROOT")}
  if ! read_resume_argv "$wt" "$slug" "" "$prompt" "$sidecar/restart.$slug.$stamp"; then
    add_health_event "$TICK_HEALTH_LOG" resume-tick restart-failed "$slug attempt $n $RA_WHY"
    print_decision "$slug" "$wt" "launch failed: $RA_WHY"; return 0
  fi
  write_launcher "$launcher" "$wt" "$out"
  run_detached "$launcher" "$sidecar/restart.$slug.$stamp.pid"
  if [ -z "$RD_PID" ]; then
    add_health_event "$TICK_HEALTH_LOG" resume-tick restart-failed "$slug attempt $n $RD_FIRST"
    print_decision "$slug" "$wt" "launch failed: $RD_FIRST"; return 0
  fi
  TZ=UTC printf -v lutc '%(%Y-%m-%dT%H:%M:%SZ)T' -1
  limg=$(read_pid_image "$RD_PID") || limg=absent
  sed -i "\$ s|\$| launched $RD_PID $lutc ${limg:-absent}|" "$log"
  add_health_event "$TICK_HEALTH_LOG" resume-tick run-restarted "$slug attempt $n held-at $RR_HELDAT"
  print_decision "$slug" "$wt" "restart · HELD · fire $fire passed · attempt $n · out $out"
  return 0
}

# THE WALK: every worktree of the root, every run-state file IN THE INDEX whose `session:` fact is
# present and not `absent`. That read — one `git grep --cached` per tree, the lease's `session:`
# and `host:` off the index blob — is the only read this file makes of a record, with the HELD row's
# `resume-owed` and `held-at` off the same blob (TOOL-dWellOiledMachine-28 S6); the `diff --quiet`
# per candidate compares the working copy to that blob and reads no value; everything else is
# `--liveness`'s. A RUN.md on disk and not in the index is announced and skipped, and so is one
# whose working copy differs from the index: the index is what the owner's act wrote, the working
# copy is what anything with a file handle wrote. A tree without
# `.unattended.conf` is a checkout predating the kit: announced and skipped while the other trees
# are still walked. Zero candidates is an announced nothing.
scan_worktrees() {
  local wts wt mr hits stray line f slug sid host seen ntrees=0 ncand=0 wtf strayf hitsf
  # SCRATCH FILES, NEVER COMMAND SUBSTITUTIONS FEEDING A LOOP. `GIT` is a shell FUNCTION, so
  # `$(GIT ...)` forks a subshell which forks git and the reader waits on a GRANDCHILD's write
  # end -- the 63-minute zero-CPU stall lib-unattended.sh's `pass_commit` carries the account
  # of. This engine runs on a TICK, so a hang here wedges the thing that exists to unwedge runs.
  # The two `GIT`-fed reads are the real exposure; the worktree list is an external pipeline and
  # moves with them because one shape in one function is easier to keep right than two. The leg
  # could not see any of them until TOOL-cMendedVintage-12 widened its predicate to follow one
  # assignment. Class: `memory/gotchas/bounded-through-a-pipe-is-unbounded.md`.
  wtf=$(mktemp) && strayf=$(mktemp) && hitsf=$(mktemp) || { echo "resume-tick: cannot create the scratch files for the worktree scan" >&2; return 1; }
  git -C "$ROOT" worktree list --porcelain 2>/dev/null | sed -n 's/^worktree //p' >"$wtf"
  # fd 9, not stdin: the driver, the login probe and the launcher all take stdin, and a loop fed
  # on fd 0 would hand them the remaining worktree lines.
  while IFS= read -r -u 9 wt; do
    [ -n "$wt" ] || continue
    ntrees=$((ntrees + 1))
    [ -f "$wt/.unattended.conf" ] || { echo "resume-tick: $wt · skipped: no .unattended.conf in this worktree, a checkout predating the kit"; continue; }
    mr=$( MEMORY_ROOT=memory; . "$wt/.unattended.conf" >/dev/null 2>&1; printf '%s' "$MEMORY_ROOT" )
    # TWO spawns per tree, not one per record: a spawn costs most of a second on this fleet, and a
    # tree with sixty build folders walked five times over was 21 s of nothing. The untracked
    # records first, each one line; then `<file>:session: <value>` and `<file>:host: <value>` off
    # the INDEX, and the split is on the first `:session:` / `:host:`, which a drive letter's colon
    # precedes but never contains. The first `session:` per file is the one `set_fact` rewrites.
    GIT -C "$wt" ls-files --others -- ":(glob)$mr/builds/*/RUN.md" >"$strayf" 2>/dev/null || :
    while IFS= read -r -u 8 f; do
      [ -n "$f" ] || continue
      slug=${f%/RUN.md}; slug=${slug##*/}
      ncand=$((ncand + 1))
      print_decision "$slug" "$wt" "skip · RUN.md is not tracked, and the tick launches only on a lease the index holds"
    done 8<"$strayf"
    # THE HEADINGS RIDE WITH THE KEYS (closing review round 2 M1), so the awk keeps only the lines in
    # each file's `## Run facts` section, the scope the driver's `fact` reads - a `session:` above the
    # heading or under `## Parked` is not the lease. One more spawn per tree, not per record.
    GIT -C "$wt" grep --cached -H -E '^(## |session: |host: )' -- ":(glob)$mr/builds/*/RUN.md" 2>/dev/null \
      | awk 'match($0, /:(## |session: |host: )/) { f = substr($0, 1, RSTART - 1); r = substr($0, RSTART + 1)
               if (substr(r, 1, 3) == "## ") { sec[f] = (index(r, "## Run facts") == 1); next }
               if (sec[f]) print }' >"$hitsf" || :
    # The host lookup below needs the whole answer as a VALUE, so it is read in with no fork at
    # all rather than re-spawned per candidate, which would be one spawn per record again.
    hits=""; IFS= read -r -d '' hits <"$hitsf" || :
    seen=""
    while IFS= read -r -u 8 line; do
      case "$line" in *:session:*) ;; *) continue ;; esac
      f=${line%%:session:*}; sid=${line#*:session:}; sid=${sid#"${sid%%[![:space:]]*}"}; sid=${sid%$'\r'}
      [ "$f" != "$seen" ] || continue; seen=$f
      case "$sid" in ""|absent) continue ;; esac
      host=""
      case $'\n'"$hits" in *$'\n'"$f:host:"*) host=${hits#*"$f:host:"}; host=${host%%$'\n'*}; host=${host#"${host%%[![:space:]]*}"}; host=${host%$'\r'} ;; esac
      slug=${f%/RUN.md}; slug=${slug##*/}
      ncand=$((ncand + 1))
      # THE WORKING COPY MUST EQUAL THE INDEX BLOB, or nothing is acted on: `--liveness` reads the
      # file on disk, so a rewritten copy would aim the kill and pick the phase while the index
      # picked the session (round 2, defect B). One spawn; a legitimate record equals its blob
      # except inside one verb's set-then-stage window, where the tick skips once and says so.
      if ! GIT -C "$wt" diff --quiet -- "$f" 2>/dev/null; then
        print_decision "$slug" "$wt" "skip · RUN.md differs from the index, and the tick acts only on the lease the index holds"; continue
      fi
      run_tick "$wt" "$slug" "$sid" "$host" "$f"
    done 8<"$hitsf"
  done 9<"$wtf"
  rm -f "$wtf" "$strayf" "$hitsf"
  [ "$ncand" -gt 0 ] || echo "resume-tick: no bound run in $ntrees worktree(s)"
  return 0
}

# THE JOURNAL PRUNE (TOOL-dWellOiledMachine-16 S6), once per tick after the worktree scan: the
# runtime kit's `journal.py prune` applies `runtime.journal` to every producer file under the root's
# git common dir. The kit is found by the library's `resolve_kit_dir` from this script's directory,
# run with the python the inline block resolves, as `resolve_index_generator` does. Its output goes
# straight to this tick's stdout, never through `$( )`. A miss or a failed prune prints ONE line, on
# stderr so the decision lines on stdout stay one per bound run, and leaves the tick's exit as it was:
# retention is housekeeping, and the resumer is what this tick is for. `resolve_runtime_kit` is that
# lookup, shared with `measure_node_due` (TOOL-dWellOiledMachine-15 S6).
resolve_runtime_kit() { # anchor -> RK_PY and RK_DIR, the runtime kit's absolute directory; 1 with RK_WHY
  local d top
  RK_PY=$(resolve_python 2>/dev/null) || RK_PY=""
  [ -n "$RK_PY" ] || { RK_WHY="no python resolves"; return 1; }
  d=$(resolve_kit_dir "$RK_PY" runtime "$1" "$KIT_DIR" 2>/dev/null) || d=""
  top=$(unset GIT_DIR GIT_WORK_TREE; git -C "$KIT_DIR" rev-parse --show-toplevel 2>/dev/null) || top=""
  RK_DIR="$top/$d"
  { [ -n "$d" ] && [ -n "$top" ] && [ -f "$RK_DIR/$1" ]; } || { RK_WHY="no runtime kit holding $1 in this install"; return 1; }
}
run_journal_prune() {
  local rc
  resolve_runtime_kit journal.py || { echo "resume-tick: journal — not pruned · $RK_WHY" >&2; return 0; }
  if [ "$DRY_RUN" = 1 ]; then echo "journal — would prune · $ROOT (dry-run)"; return 0; fi
  "$RK_PY" "$RK_DIR/journal.py" prune --repo "$ROOT" </dev/null; rc=$?
  [ "$rc" = 0 ] || echo "resume-tick: journal — prune failed, exit $rc; the tick's exit is unchanged" >&2
  return 0
}

# THE OWNER ITEMS (TOOL-dWellOiledMachine-48 S4), once per tick after the worktree scan: the runtime kit's
# `owner_items.py decide`, run in the root, decides each owner item the mailbox reads past its own deadline as
# `run.on-owner-silence` says. Its lines go straight to stdout; a miss or a non-zero exit prints ONE line on
# stderr and leaves the tick's exit as it was, as the journal prune's does.
# THE MAIL SENDER (TOOL-dMendedMail-9 S2): the tick holds no session, and the driver refuses a sessionless mail
# post nobody declared, so each process this tick starts that posts mail is handed GOV_MAIL_SENDER=node and
# posts as this node: this decision, the waits sweep, the `restarts` raise and the supervisor's launcher. It is
# never exported here, since a resumed session's launcher would inherit it.
run_owner_items() {
  local rc
  resolve_runtime_kit owner_items.py || { echo "resume-tick: owner items — not decided · $RK_WHY" >&2; return 0; }
  if [ "$DRY_RUN" = 1 ]; then echo "owner items — would decide · $ROOT (dry-run)"; return 0; fi
  (cd "$ROOT" && GOV_MAIL_SENDER=node "$RK_PY" "$RK_DIR/owner_items.py" decide </dev/null); rc=$?
  [ "$rc" = 0 ] || echo "resume-tick: owner items — decide exited $rc; the tick's exit is unchanged" >&2
  return 0
}

# THE SESSION STOP (TOOL-aNarrowedTick-2), once per LIVE or STALE run, called by `run_tick`: the runtime kit's
# `owner_items.py stopped <slug> <transcript>`, run in the root, raises one owner item `session-stopped` for a run
# whose transcript ends in an expired login or a usage limit, and prints nothing for any other. A scheduler gives this
# tick no session id and the driver refuses a post without one, so this one call names `absent`, the driver's word
# for a write with no session, which the record door judges as the node writer. The output goes to a scratch file,
# for the reason `scan_worktrees` gives, and is then printed. A newly posted item leaves the health event
# `session-stopped`, whatever the call's exit; a failed call prints ONE line on stderr, and with nothing posted leaves
# `session-stop-unreported`, its exit and none of its text, which can hold the remote's URL; a duplicate leaves
# neither. `--dry-run` passes on and leaves no event. Every path returns 0: the decision and the tick's exit are unchanged.
run_session_stop() { # slug
  local f rc said="" why="" args=(stopped "$1" "$RL_TRANSCRIPT")
  case "$RL_TRANSCRIPT" in ""|absent) why="the driver names no transcript of its session on this node" ;; esac
  [ -n "$why" ] || resolve_runtime_kit owner_items.py || why=$RK_WHY
  [ -n "$why" ] || f=$(mktemp) || why="no scratch file"
  [ -z "$why" ] || { echo "resume-tick: $1 · session stop — not read · $why" >&2; return 0; }
  [ "$DRY_RUN" != 1 ] || args+=(--dry-run)
  (cd "$ROOT" && CLAUDE_CODE_SESSION_ID="${CLAUDE_CODE_SESSION_ID:-absent}" "$RK_PY" "$RK_DIR/owner_items.py" "${args[@]}" </dev/null >"$f"); rc=$?
  IFS= read -r -d '' said <"$f" || :
  rm -f -- "$f"
  said=${said//$'\r'/}; printf '%s' "$said"
  [ "$rc" = 0 ] || echo "resume-tick: $1 · session stop — exited $rc; the decision and the tick's exit are unchanged" >&2
  [ "$DRY_RUN" != 1 ] || return 0
  TICK_HEALTH_LOG=${TICK_HEALTH_LOG:-$(resolve_health_log "$ROOT")}
  case $'\n'"$said" in
    *$'\n'"mail — posted "*)
      said=${said#*"session stop — "}
      add_health_event "$TICK_HEALTH_LOG" resume-tick session-stopped "${said%%$'\n'*}" ;;
    *) [ "$rc" = 0 ] || add_health_event "$TICK_HEALTH_LOG" resume-tick session-stop-unreported "$1 · exited $rc" ;;
  esac
  return 0
}

# THE WAITS (TOOL-dWellOiledMachine-18 S8), once per tick after the owner items, so a wait raised in one tick has
# its item decided no earlier than the next: the runtime kit's `waits.py sweep`, run in the root, wakes each wait
# whose record arrived and raises each past its deadline once. `--dry-run` passes on, so the sweep prints what it
# would wake or raise and writes nothing. A miss or a non-zero exit prints ONE line on stderr and leaves the
# tick's exit as it was, as the owner items' does.
run_waits() {
  local rc
  resolve_runtime_kit waits.py || { echo "resume-tick: waits — not swept · $RK_WHY" >&2; return 0; }
  if [ "$DRY_RUN" = 1 ]; then (cd "$ROOT" && "$RK_PY" "$RK_DIR/waits.py" sweep --dry-run </dev/null); rc=$?
  else (cd "$ROOT" && GOV_MAIL_SENDER=node "$RK_PY" "$RK_DIR/waits.py" sweep </dev/null); rc=$?; fi
  [ "$rc" = 0 ] || echo "resume-tick: waits — sweep exited $rc; the tick's exit is unchanged" >&2
  return 0
}

# THE CADENCE ITEMS (TOOL-dWellOiledMachine-59 S6), once per tick after the worktree scan and the supervisors:
# the runtime kit's `cadence.py tick`, run in the root, runs each item registered at `point.cadence-items` once
# per period under its own rework budget, one `cadence —` line per item. `--dry-run` passes on, so the tick
# prints each item's decision and takes no lease. A miss or a non-zero exit prints ONE line on stderr and leaves
# the tick's exit as it was, as the waits' does.
run_cadence() {
  local rc
  resolve_runtime_kit cadence.py || { echo "resume-tick: cadence — not run · $RK_WHY" >&2; return 0; }
  if [ "$DRY_RUN" = 1 ]; then (cd "$ROOT" && "$RK_PY" "$RK_DIR/cadence.py" tick --dry-run </dev/null); rc=$?
  else (cd "$ROOT" && "$RK_PY" "$RK_DIR/cadence.py" tick </dev/null); rc=$?; fi
  [ "$rc" = 0 ] || echo "resume-tick: cadence — tick exited $rc; the tick's exit is unchanged" >&2
  return 0
}

# THE MEMORY MIRROR'S CATCH-UP (TOOL-dWellOiledMachine-44 S5), once per tick: the runtime kit's `mirror.py relay`,
# run in the root, sends every feed event a crashed or busy relay left unsent, and under `memory.mirror = none`
# removes the relay file the feed's appenders start. `--dry-run` sends nothing, so it skips it. A miss or a
# non-zero exit prints ONE line on stderr and leaves the tick's exit as it was.
run_mirror_catchup() {
  local rc
  [ "$DRY_RUN" = 1 ] && return 0
  resolve_runtime_kit mirror.py || { echo "resume-tick: mirror — not relayed · $RK_WHY" >&2; return 0; }
  (cd "$ROOT" && "$RK_PY" "$RK_DIR/mirror.py" relay </dev/null); rc=$?
  [ "$rc" = 0 ] || echo "resume-tick: mirror — relay exited $rc; the tick's exit is unchanged" >&2
  return 0
}

# THE SUPERVISORS (TOOL-dWellOiledMachine-6 S2, S3, S6), once per tick after the worktree scan: for
# each build lease `--claims` lists (a row whose name holds no `/`) whose fleet tag is this node's,
# the library's `resolve_fleet_tag`, and whose status is `live` or `held`: a hosted marker
# `<git-common-dir>/gov/supervisors/<slug>.hosted`, written by the runtime kit's `run.py` when the owner's
# session hosts the driver, prints `supervisor — <slug> · hosted in session` and starts none, one driver per
# build (TOOL-dWellOiledMachine-25 S3); else a pid file
# `<git-common-dir>/gov/supervisors/<slug>.pid` naming a pid `check_pid_alive` reads `yes`, under its
# image and stamp, prints `supervisor — <slug> · live`. Otherwise `run.host`, through the policy
# kit's `policy-shim.sh get`, names the host `hosts.py ready` asks of; the reconcile below runs; and
# `run_detached` starts `supervise.py run <slug> --epoch <n> [--adopt <act>]...` with the two knobs
# this tick read, printing `supervisor — <slug> · started · adopted <n> · killed <m>`. The tick writes
# the pid file first, with the launcher's pid, so a tick inside the supervisor's start reads it live.
# ONE START PER BUILD (TOOL-dWellOiledMachine-78): a liveness `unknown` starts nothing; a start is
# claimed by `<slug>.starting` beside the pid file, taken through the library's directory lock,
# `write_dir_lock` with the token `<pid> <utc stamp> <image>` (TOOL-dWellOiledMachine-90 S19) and `check_supervisor_claim_stale` as its stale
# test (TOOL-dWellOiledMachine-83), so a stale claim is broken only under its `.break` guard and
# re-read there, and no breaker removes a claim another breaker made; a break appends the health event
# `supervisor-start-lock-broken`, a cleared abandoned guard `supervisor-start-guard-cleared`. The
# lock writes `owner` and `until`, the tick then writes the same token to `tick`; the tick that loses
# prints `supervisor — <slug> · starting elsewhere` only while the claim is there (TOOL-dWellOiledMachine-89
# S2): a take that failed with no claim present prints `not started · claim <claim> not created`. The
# claim's parent is made first, `mkdir -p`, so a fresh node's first tick can claim (89 S1); a parent
# it cannot make prints `not started · cannot make <dir>: <mkdir's stderr>`. The winner re-reads the
# pid file under the claim, and releases it with `remove_dir_lock` and its token once the pid file names the new pid.
# A claim with no whole pid and stamp older than two beats is reaped, printing `supervisor — <slug> ·
# claim reaped · incomplete, <age>s old` (TOOL-dWellOiledMachine-80). `--dry-run` names the row and starts nothing. Every line goes to stdout; a node holding no build
# lease prints none. How many restarts an hour allows is `check_supervisor_restarts`'s (TOOL-dWellOiledMachine-47 S7).
# Under `--build` one `--lease status build <slug>` stands in for `--claims`, and the epoch of its row is the one the
# supervisor starts under: a lease that moves after that read has a higher epoch, on which the supervisor's first
# beat ends it, `run_fence` of supervise.py, so no second read is made (TOOL-aNarrowedTick-1).
RS_COMMON=""
# THE TICK'S OWN PID, IMAGE AND START, for its claim (TOOL-dWellOiledMachine-90 S19): under MSYS the Windows pid,
# `/proc/$$/winpid`, which the library's `check_pid_alive` reads through `tasklist`, and `$$` elsewhere; its image
# through `read_pid_image`, `absent` where none reads. The claim's own stamp is its start bound: the tick began
# before it, and a later holder of the number began after it. Read once a tick, into TS_PID and TS_IMG.
TS_PID=""; TS_IMG=""
read_tick_self() {
  local w=""
  { read -r w </proc/$$/winpid; } 2>/dev/null
  w=${w%$'\r'}; [[ $w =~ ^[0-9]+$ ]] || w=$$
  TS_PID=$w
  TS_IMG=$(read_pid_image "$TS_PID") || TS_IMG=absent
}
run_supervisors() {
  local claimsf leasef me="" name fleet status epoch _rest pidf claim tok err seen="" ask=(--claims)
  resolve_runtime_kit supervise.py || { echo "resume-tick: supervisor — not checked · $RK_WHY" >&2; return 0; }
  RS_COMMON=$(unset GIT_DIR GIT_WORK_TREE; git -C "$ROOT" rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || RS_COMMON=""
  [ -n "$RS_COMMON" ] || { echo "resume-tick: supervisor — not checked · the git common dir is unread" >&2; return 0; }
  [ -z "$ONLY_BUILD" ] || ask=(--lease status build "$ONLY_BUILD")
  claimsf=$(mktemp) && leasef=$(mktemp) || { echo "resume-tick: supervisor — not checked · no scratch file" >&2; return 0; }
  if ! (cd "$ROOT" && bash "$DRIVER" "${ask[@]}" </dev/null >"$claimsf" 2>/dev/null); then
    echo "resume-tick: supervisor — not checked · ${ask[*]} did not answer" >&2; rm -f "$claimsf" "$leasef"; return 0
  fi
  while IFS= read -r -u 7 _rest; do
    epoch=""
    if [ -z "$ONLY_BUILD" ]; then IFS=$'\x1f' read -r name fleet status _ <<<"${_rest//$'\t'/$'\x1f'}"
    else IFS=$'\x1f' read -r name fleet _ status _ epoch <<<"${_rest//$'\t'/$'\x1f'}"; name=${name%/build}; fi
    name=${name%$'\r'}; status=${status%$'\r'}
    case "$name" in ""|*/*|*:*|*" "*) continue ;; esac
    [ -z "$ONLY_BUILD" ] || [ "$name" = "$ONLY_BUILD" ] || continue
    case "$status" in live|held) ;; *) continue ;; esac
    if [ -z "$me" ]; then
      me=$(resolve_fleet_tag) || { echo "supervisor — $name · not started: this node's fleet tag is unread · $me"; me=""; seen=1; continue; }
    fi
    [ "$fleet" = "$me" ] || continue
    seen=1
    pidf="$RS_COMMON/gov/supervisors/$name.pid"; claim="${pidf%.pid}.starting"
    [ ! -f "${pidf%.pid}.hosted" ] || { echo "supervisor — $name · hosted in session"; continue; }
    check_supervisor_live "$name" "$pidf" && continue
    if [ "$DRY_RUN" = 1 ]; then echo "supervisor — $name · would start (dry-run)"; continue; fi
    err=$(mkdir -p "${pidf%/*}" 2>&1) \
      || { echo "supervisor — $name · not started · cannot make ${pidf%/*}: ${err//$'\n'/ }"; continue; }
    [ -n "$TS_PID" ] || read_tick_self
    CS_AGE=""; CS_CAUSE=""; TZ=UTC printf -v tok '%(%Y-%m-%dT%H:%M:%SZ)T' -1; tok="$TS_PID $tok $TS_IMG"
    if ! write_dir_lock "$claim" "$tok" 0 supervisor-start check_supervisor_claim_stale; then
      if [ -d "$claim" ]; then echo "supervisor — $name · starting elsewhere"
      else echo "supervisor — $name · not started · claim $claim not created"; fi
      continue
    fi
    [ -z "$CS_AGE" ] || echo "supervisor — $name · claim reaped · $CS_CAUSE, ${CS_AGE}s old"
    printf '%s\n' "$tok" > "$claim/tick"
    check_supervisor_live "$name" "$pidf" || run_supervisor_start "$name" "$pidf" "$leasef" "${epoch%$'\r'}"
    remove_dir_lock "$claim" "$tok"
  done 7<"$claimsf"
  [ -z "$ONLY_BUILD" ] || [ -n "$seen" ] \
    || echo "supervisor — $ONLY_BUILD · not started: this node holds no live or held build lease of it"
  rm -f "$claimsf" "$leasef"
  return 0
}

# THE LIVENESS READ (TOOL-dWellOiledMachine-78 S1, S2): the pid file's pid under its recorded image and
# stamp, so a recycled pid reads `no`. `yes` prints `live`; `unknown` prints `liveness unknown · not
# started`, since a probe that cannot look must never double a supervisor. -> 0 having printed, 1 to start.
check_supervisor_live() { # slug · pid file
  local spid="" sutc="" simg="" alive=no
  [ -f "$2" ] && IFS=' ' read -r spid sutc simg < "$2"
  simg=${simg%$'\r'}
  [ -z "$spid" ] || alive=$(check_pid_alive "$spid" "$simg" "$sutc")
  case "$alive" in
    yes) echo "supervisor — $1 · live" ;;
    unknown) echo "supervisor — $1 · liveness unknown · not started" ;;
    *) return 1 ;;
  esac
}

# A CLAIM LEFT BY A DEAD TICK (78 S4): its `tick` file's pid reads `no` and its stamp is older than two
# of the supervisor's beats, read off supervise.py's SUPERVISOR_BEAT_SECONDS. A claim whose pid or stamp
# is missing, empty or unparseable — a tick that died between its `mkdir` and its write — is INCOMPLETE
# (TOOL-dWellOiledMachine-80): stale once the directory itself is older than two beats, by the
# `find -maxdepth 0 -mmin` reading the library's dir-lock age arm takes; younger, its writer may still be
# writing, so it holds. On both arms a stale claim leaves its cause, `incomplete` or `dead`, in CS_CAUSE and its
# age in seconds in CS_AGE, the directory's or the tick stamp's, for the reap line the tick prints after a take
# returns 0 (TOOL-dWellOiledMachine-94 S8); the test reads `tick` alone, never the factory's `owner` or `until`
# (S7). The pid is the
# tick's own, `read_tick_self`'s, judged by `check_pid_alive` under its recorded image and stamp
# (TOOL-dWellOiledMachine-90 S19). A tick reading `yes` is kept at any age; one reading `unknown`, a probe that
# could not look, is judged by the age bound alone, as `no` is (90 S50), so a dead probe never blocks every
# start. A claim written before the image was recorded keeps the pid-and-stamp reading. -> 0 stale, 1 not.
CS_AGE=""; CS_CAUSE=""
check_supervisor_claim_stale() { # claim directory
  local tpid="" tutc="" timg="" beat cutoff
  CS_AGE=""; CS_CAUSE=""
  beat=$(sed -n 's/^SUPERVISOR_BEAT_SECONDS = \([0-9][0-9]*\).*/\1/p' "$RK_DIR/supervise.py")
  [ -n "$beat" ] || return 1
  { IFS=' ' read -r tpid tutc timg < "$1/tick"; } 2>/dev/null
  tutc=${tutc%$'\r'}; timg=${timg%$'\r'}
  if ! [[ $tpid =~ ^[0-9]+$ && $tutc =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$ ]]; then
    [ -n "$(find "$1" -maxdepth 0 -mmin +$(( (2 * beat + 59) / 60 )) 2>/dev/null)" ] || return 1
    CS_AGE=$(date -r "$1" +%s 2>/dev/null) || return 1
    CS_AGE=$(( EPOCHSECONDS - CS_AGE )); CS_CAUSE=incomplete; return 0
  fi
  [ "$(check_pid_alive "$tpid" "$timg" "$tutc")" != yes ] || return 1
  cutoff=$(date -u -d "@$(( EPOCHSECONDS - 2 * beat ))" +%Y-%m-%dT%H:%M:%SZ)
  [ "$tutc" \< "$cutoff" ] || return 1
  CS_AGE=$(date -u -d "$tutc" +%s 2>/dev/null) || return 1
  CS_AGE=$(( EPOCHSECONDS - CS_AGE )); CS_CAUSE=dead; return 0
}

# THE START, under the tick's claim (78 S3): run.host, the lease's epoch, the reconcile, the launcher
# through `run_detached`, and the pid file written with the launcher's pid before the claim is removed,
# so the next tick to win the claim reads it live.
run_supervisor_start() { # slug · pid file · lease scratch file · under `--build`, the epoch already read
  local epoch=$4 launcher log
  check_supervisor_restarts "$1" "${2%.pid}.starts" || return 0
  check_run_host "$1" || return 0
  if [ -z "$ONLY_BUILD" ]; then
    (cd "$ROOT" && bash "$DRIVER" --lease status build "$1" </dev/null >"$3" 2>/dev/null)
    epoch=$(awk -F'\t' 'NR == 1 { print $6 }' "$3" | tr -d '\r')
  fi
  case "$epoch" in ""|*[!0-9]*) echo "supervisor — $1 · not started: the lease's epoch is unread"; return 0 ;; esac
  run_reconcile "$1" "$epoch"
  launcher="${2%.pid}.sh"; log="${2%.pid}.log"
  {
    printf 'export PATH=%q\n' "$PATH"
    printf 'export RESUME_ATTEMPTS=%q RESUME_TURNS=%q\n' "$RESUME_ATTEMPTS" "$RESUME_TURNS"
    printf 'export GOV_MAIL_SENDER=node\n'
    printf 'cd %q || exit 2\n' "$ROOT"
    printf '%q %q run %q --epoch %q' "$RK_PY" "$RK_DIR/supervise.py" "$1" "$epoch"
    [ "${#RC_ADOPT[@]}" -eq 0 ] || printf ' %q' "${RC_ADOPT[@]}"
    printf ' </dev/null >>%q 2>&1\n' "$log"
  } > "$launcher"
  run_detached "$launcher" "${2%.pid}.started"
  [ -n "$RD_PID" ] || { echo "supervisor — $1 · start failed: $RD_FIRST"; return 0; }
  TZ=UTC printf '%s %(%Y-%m-%dT%H:%M:%SZ)T %s\n' "$RD_PID" -1 "$(read_pid_image "$RD_PID" || echo absent)" > "$2"
  printf '%s\n' "$EPOCHSECONDS" >> "${2%.pid}.starts"
  echo "supervisor — $1 · started · adopted $(( ${#RC_ADOPT[@]} / 2 )) · killed $RC_NKILLED"
}

# THE RESTARTS CAP (TOOL-dWellOiledMachine-47 S7): each start appends its epoch to `<slug>.starts` beside the pid
# file, and before a start the epochs within the last 3600 seconds on this node's clock are counted. More than
# `runtime.restarts`, read through the policy kit's `policy-shim.sh get` (a refusal takes the catalogue default 3,
# its line printed), starts nothing: it prints `supervisor — <slug> · stopped: <n> restart(s) in an hour` and raises
# the runtime kit's owner item `restarts`, keyed `<slug>@<UTC hour>`, whose mailbox duplicate keeps it to one an
# hour. -> 0 to start, 1 having printed the stop.
check_supervisor_restarts() { # slug · starts file
  local d top shim out cap n hour
  n=$(awk -v now="$EPOCHSECONDS" '$1 ~ /^[0-9]+$/ && now - $1 < 3600 { n++ } END { print n + 0 }' "$2" 2>/dev/null) || n=0
  d=$(resolve_kit_dir "$RK_PY" policy policy-shim.sh "$KIT_DIR" 2>/dev/null) || d=""
  top=$(unset GIT_DIR GIT_WORK_TREE; git -C "$KIT_DIR" rev-parse --show-toplevel 2>/dev/null) || top=""
  shim="$top/$d/policy-shim.sh"
  cap=""
  if [ -n "$d" ] && [ -f "$shim" ] && out=$(cd "$ROOT" && bash "$top/$d/policy-shim.sh" get runtime.restarts </dev/null 2>&1); then
    cap=$(printf '%s\n' "$out" | sed -n 's/.*"value": *\([0-9][0-9]*\).*/\1/p' | head -n 1)
  fi
  if [ -z "$cap" ]; then
    echo "supervisor — $1 · runtime.restarts unread, so its catalogue default 3 holds · $(printf '%s\n' "${out:-no policy kit holding policy-shim.sh}" | tail -n 1 | tr -d '\r')"
    cap=3
  fi
  [ "${n:-0}" -gt "$cap" ] || return 0
  echo "supervisor — $1 · stopped: $n restart(s) in an hour"
  TZ=UTC printf -v hour '%(%Y-%m-%dT%H)T' -1
  (cd "$ROOT" && GOV_MAIL_SENDER=node "$RK_PY" "$RK_DIR/owner_items.py" raise restarts "$1" \
    --option restart withdraw --recommend restart --key "$1@$hour" </dev/null)
  return 1
}

# RUN.HOST (S3): the policy kit's `policy-shim.sh get run.host`, its `"value"` read off the JSON, asked
# of `hosts.py ready <name>`: exit 0 starts, since `requesting-node` and `os-scheduler` are both this
# tick; 1 is not registered; 2 is no such host, or could not ask. -> 0 to start, else 1 having printed
# the one `supervisor — <slug> · not started: ...` line.
check_run_host() { # slug
  local d top shim out host hout hrc
  d=$(resolve_kit_dir "$RK_PY" policy policy-shim.sh "$KIT_DIR" 2>/dev/null) || d=""
  top=$(unset GIT_DIR GIT_WORK_TREE; git -C "$KIT_DIR" rev-parse --show-toplevel 2>/dev/null) || top=""
  shim="$top/$d/policy-shim.sh"
  { [ -n "$d" ] && [ -f "$shim" ]; } || { echo "supervisor — $1 · not started: could not ask · no policy kit holding policy-shim.sh"; return 1; }
  if ! out=$(cd "$ROOT" && bash "$shim" get run.host </dev/null 2>&1); then
    echo "supervisor — $1 · not started: could not ask · run.host is unread: $(printf '%s\n' "$out" | tail -n 1 | tr -d '\r')"; return 1
  fi
  host=${out##*'"value": "'}; host=${host%%'"'*}
  hout=$(cd "$ROOT" && "$RK_PY" "$RK_DIR/hosts.py" ready "$host" </dev/null 2>&1); hrc=$?
  hout=$(printf '%s\n' "$hout" | tail -n 1 | tr -d '\r')
  case "$hrc:$hout" in
    0:*) return 0 ;;
    1:*) echo "supervisor — $1 · not started: run.host $host not registered" ;;
    *"· no such host ·"*) echo "supervisor — $1 · not started: no host adapter $host" ;;
    *) echo "supervisor — $1 · not started: could not ask · ${hout#*could not ask · }" ;;
  esac
  return 1
}

# THE RECONCILE BEFORE THE FIRST BEAT (S6, §8 F2: here, with this tick's own liveness probe and tree
# kill, never a second spelling in Python). Every `act-launch` line of the slug in the runtime journal
# with no `act-exit` or `act-killed` after it is a candidate. One whose pid has a ledger row in
# `<git-common-dir>/unattended/<slug>.procs`, reads `yes` to `check_pid_alive` under its image and
# stamp, and was launched under the lease's current epoch is adopted, journaled `act-adopt` and passed
# on as `--adopt <act>`; every other live candidate has its tree killed and is journaled `act-killed`.
# A dead one is left to the process monitor's sweep. THE SLOTS (TOOL-dWellOiledMachine-9 S7, §8 F3):
# an adopted act's agent slots are rebuilt by the runtime kit's `slots.py adopt <act> <size> <pid>`,
# its size the `slots=` field of its `act-launch` line, 1 where the line carries none; a killed act's
# are released by `slots.py release <res>`, its `res=` field. -> RC_ADOPT, `--adopt <act>` pairs, and
# RC_NKILLED.
RC_ADOPT=(); RC_NKILLED=0
run_reconcile() { # slug · epoch
  local jf ledger candf a pid ep img utc key nslots res alive
  RC_ADOPT=(); RC_NKILLED=0
  jf="$RS_COMMON/runlog/runtime.log"; ledger="$RS_COMMON/unattended/$1.procs"
  [ -f "$jf" ] || return 0
  candf=$(mktemp) || return 0
  awk -F'\t' -v s="$1" '
    { split("", f); for (i = 1; i <= NF; i++) { k = $i; sub(/=.*/, "", k); f[k] = substr($i, length(k) + 2) } }
    f["slug"] != s { next }
    f["class"] == "act-launch" { if (!(f["act"] in row)) order[++n] = f["act"]
                                 row[f["act"]] = f["pid"] "\t" f["epoch"] "\t" f["image"] "\t" f["utc"] "\t" f["key"] "\t" \
                                   (f["slots"] == "" ? "-" : f["slots"]) "\t" (f["res"] == "" ? "-" : f["res"]); done[f["act"]] = 0 }
    f["class"] == "act-exit" || f["class"] == "act-killed" { done[f["act"]] = 1 }
    END { for (i = 1; i <= n; i++) if (!done[order[i]]) print order[i] "\t" row[order[i]] }' "$jf" > "$candf"
  while IFS= read -r -u 6 res; do
    IFS=$'\x1f' read -r a pid ep img utc key nslots res <<<"${res//$'\t'/$'\x1f'}"
    case "$pid" in ""|*[!0-9]*) continue ;; esac
    alive=$(check_pid_alive "$pid" "$img" "$utc")
    [ "$alive" = yes ] || continue
    if [ "$ep" = "$2" ] && grep -q "^$pid " "$ledger" 2>/dev/null; then
      RC_ADOPT+=(--adopt "$a")
      (cd "$ROOT" && "$RK_PY" "$RK_DIR/journal.py" write act-adopt "act=$a" "slug=$1" "key=$key" "epoch=$2" "pid=$pid" </dev/null >/dev/null 2>&1)
      case "$nslots" in ""|*[!0-9]*|0) nslots=1 ;; esac
      (cd "$ROOT" && "$RK_PY" "$RK_DIR/slots.py" adopt "$a" "$nslots" "$pid" </dev/null 2>/dev/null)
    else
      run_kill_tree "$pid"; RC_NKILLED=$((RC_NKILLED + 1))
      (cd "$ROOT" && "$RK_PY" "$RK_DIR/journal.py" write act-killed "act=$a" "slug=$1" "key=$key" "epoch=$ep" "pid=$pid" reason=reconcile </dev/null >/dev/null 2>&1)
      case "$res" in res-*) (cd "$ROOT" && "$RK_PY" "$RK_DIR/slots.py" release "$res" </dev/null >/dev/null 2>&1) ;; esac
    fi
  done 6<"$candf"
  rm -f "$candf"
  return 0
}

# THE PICK (TOOL-dWellOiledMachine-54 S4), once per tick after this node's own leases, under RUN_CLAIMS: the runtime
# kit's `pick.py next --repo <root>` prints this project's claimable rows in the order this node takes them, each
# `pick — <slug>/<unit|build> · <class> · offer <offer>`, and the tick claims the first it can through the driver,
# `--lease take-over` for an `expired` row and `--lease acquire` for a fresh or released one. The acquisition is the
# witness: its line is printed, and a refusal, a lost compare-and-swap among them, moves to the next row. Every
# other line of the pick is printed as it came. `--dry-run` names the claim and takes none. A miss or a refused pick
# prints its line and leaves the tick's exit as it was, as the journal prune's does.
run_pick() {
  local pickf rc line name cls rest verb kind slug sub said
  [ "${RUN_CLAIMS:-off}" = on ] || return 0
  resolve_runtime_kit pick.py || { echo "resume-tick: pick — not run · $RK_WHY" >&2; return 0; }
  # A scratch file, never a variable fed to the loop: the class scan_worktrees carries the account of.
  pickf=$(mktemp) || { echo "resume-tick: pick — not run · no scratch file" >&2; return 0; }
  "$RK_PY" "$RK_DIR/pick.py" next --repo "$ROOT" </dev/null >"$pickf" 2>&1; rc=$?
  line=$(<"$pickf"); printf '%s\n' "${line//$'\r'/}"
  [ "$rc" = 0 ] || { rm -f "$pickf"; return 0; }
  # fd 7, not stdin, as the other scratch-file loops here: the driver takes stdin.
  while IFS= read -r -u 7 line || [ -n "$line" ]; do
    line=${line%$'\r'}
    case "$line" in "pick — set aside · "*|"pick — plan priority"*|"pick — none"*|"pick — refused"*) continue ;; "pick — "*) ;; *) continue ;; esac
    rest=${line#"pick — "}; name=${rest%% · *}; rest=${rest#* · }; cls=${rest%% · *}
    slug=${name%%/*}; sub=${name#*/}
    [ "$cls" = expired ] && verb=take-over || verb=acquire
    if [ "$sub" = build ]; then kind=build; sub=""; else kind=unit; fi
    if [ "$DRY_RUN" = 1 ]; then echo "pick — would $verb $kind $slug${sub:+ $sub} (dry-run)"; break; fi
    said=$(cd "$ROOT" && bash "$DRIVER" --lease "$verb" "$kind" "$slug" $sub </dev/null 2>&1) && { printf '%s\n' "$said" | grep -v '^unattended: NOTE' | tr -d '\r'; break; }
    printf '%s\n' "$said" | grep -v '^unattended: NOTE' | tr -d '\r'
  done 7<"$pickf"
  rm -f "$pickf"
  return 0
}

# ONE BUILD (TOOL-aNarrowedTick-1): `--build <slug>` serves that build's lease alone and runs no other step, so a
# start by the runtime kit's `run.py` reads and starts nothing of another build. The scheduled tick passes none.
if [ -n "$ONLY_BUILD" ]; then run_supervisors; exit 0; fi
scan_worktrees
run_owner_items
run_waits
run_supervisors
run_cadence
run_mirror_catchup
run_pick
run_journal_prune
exit 0
