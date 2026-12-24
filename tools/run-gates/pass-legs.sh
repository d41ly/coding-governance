#!/usr/bin/env bash
# pass-legs.sh — the declared pass legs, run over ONE pass's diff through the bar runner.
# TOOL-aNimbleMend-5.
#
#   bash <this kit>/pass-legs.sh --base <rev> [--at <rev>]
#
# Exit: the runner's own code where it is red, and 1 where no leg started in time, below. Where the runner
# is green or did not start, 1 when the shell scans below found or refused, else 0. 0 too when
# `pass.fast-legs` is off or cannot be read. 130, 143 or 129 on INT, TERM or HUP, its runner ended first.
# 2 when --base is absent or resolves to no commit, with nothing run; with `--at`, also when that value
# names no commit, its tree holds no copy of this script at this path, or no copy of it could be made.
#
# WITH `--at <rev>` (TOOL-aCountedHours-37) a finished commit is checked in a copy of its own, so the
# next unit is built in this tree meanwhile. The copy is a detached worktree at
# `<git common dir>/gate-pass.<pid>`. The COPY'S OWN script runs there with `--base` alone, so the legs,
# the manifest and the kits are the checked commit's. Its record, its run directory and its ledger rows
# then come back to this tree's git dir (`write_copy_records` holds the row rule) and its exit code is
# this one's. The copy goes on every exit but a KILL, and the next `--at` run removes a killed run's, where
# the copy's owner line names this shell install, machine and user. Any other copy stays and is named.
#
# THE SHELL SCANS (TOOL-dEarlyRed-1). After the runner, whether or not a leg was declared, it runs
# `pass_shell.py --base <base>` beside it ONCE: the shell-role and spawn-idiom legs' own manifest rows,
# each run once over the bar's own files, and each finding that names a shell file the diff touches one
# `pass-legs: FINDING shell:` line in the scanner's own words and figures, followed by its
# `pass-legs: remedy:` line: for growth, raise the row through the ratchet's widen door to the measured
# figure and record growth the unit's spec does not name as a deviation record of risk `additive`; for
# a shrink, lower or delete the row (TOOL-dEarlyRed-13). A scan that crashed reads refused. Those two legs
# stay bar legs with their ceilings; neither carries `pass_leg`. No module beside the kit is a NOTE and
# reads unarmed. A finding that names no touched file, a ledger row that does not parse included, is
# counted in one NOTE line per scan and reds nothing here: the bar does. The scans do not check a raised
# row's deviation record or any other scanner mode.
#
# WHAT IT DOES. It holds no leg command and no verdict logic. It filters the leg manifest to the
# rows whose `pass_leg` is true (`pass_legs.py` derives that field), writes them to
# `<git-dir>/gate-pass-legs.json`, each with its `argv` behind `bash <kit>/run-held-wsl.sh --leg`,
# the shim that unsets `GATE_LEGS`, so every pass leg reads the manifest beside its kit and only the
# list the runner starts is narrow. It starts `run-gates.sh` beside it ONCE with that file as
# `GATE_LEGS`, the resolved base as `GATE_BASE`, a pinned `GATE_RUN_ID` of the form
# `pass-<UTC stamp>-<pid>`, and `GATE_FULL` and `GATE_SELFTESTS` EMPTY, so each leg's own guard
# decides against the pass's diff and a flag the calling session exported cannot widen the run.
# `GATE_TURNSTILE=0`: the run starts beside a queued bar instead of behind it, because a run that
# waits out another worktree's bar cannot be held to a budget of its own.
#
# THE RUNNER'S OUTPUT IS NEVER CAPTURED. A captured runner is bounded through a pipe, which is not
# bounded. Only the two small python calls are read; the shell scans speak uncaptured too.
#
# THE RECORD, `<git-dir>/gate-pass-legs.txt`, `key TAB value` per line, replaced on every run that
# got as far as reading the manifest: run_id, base, head, started, exit, verdict, declared, wall_s,
# budget_s, limit_s, over, held, shell (the scans' word: clean, red, refused, unarmed or none), and one
# `leg TAB name TAB status TAB seconds` line per declared leg.
# A declared leg with no row in the runner's record reads `not-run`: its guard skipped it, or the
# runner held it.
#
# TWO FINDINGS, each one stdout line opening `pass-legs: FINDING`, and NEITHER MOVES THE EXIT CODE:
# the wall time around the runner call went over `PASS_LIMIT_SECONDS`, and the runner held a
# declared leg. Over `PASS_BUDGET_SECONDS` and inside the limit is a `pass-legs: NOTE` line. Both
# figures are constants of `pass_legs.py`, read from it at each run and typed nowhere here.
#
# A THIRD FINDING FAILS THE RUN (TOOL-aLeashedReaper-1): no leg started within `PASS_START_LIMIT_SECONDS` of
# the runner's start. The runner runs in the background and this script watches for the first `*.start` file
# of its run directory. At the limit it names the innermost process the runner waits on, ends the runner and
# that tree, records the verdict `NOT-STARTED` and exits 1. A runner that ends by itself with no leg started
# keeps its own code and verdict. A process of another run that is wedged is not ended, and can slow the
# runner to that limit; the finding then says what it waited on.
#
# WHAT IT DOES NOT CHECK. Whether the declared list is the rule's own output or inside its budget:
# those are `pass_legs.py --check` and `--budget`. Which legs a guard skipped for a good reason. And
# it scrubs no runner knob beyond the two named above: an inherited `GATE_DOCS_BASE` or `GATE_REUSE`
# reaches the runner as the caller set it. A caller's own `GATE_LEGS` is the manifest filtered, and
# its legs still grade the one beside the kit. With `--at`, six more things:
#   - files the commit does not hold: an ignored or untracked file of the caller's tree is absent there;
#   - two checks that end at the same moment: each replaces the ledger whole, so the later rename wins
#     and one row can be lost, and the closing bar grades that leg again;
#   - a process id used again by another process: the dead run's copy stays until that process ends;
#   - whether the run of a copy it keeps for its owner line is over: a person removes that copy by hand;
#   - two shells that share host, system, user and root mount and still cannot see each other's processes, as
#     two process namespaces of one container host can: their owner lines are equal, so only `kill -0` decides;
#   - that a unit depending on the checked one waited: that is an instruction, and nothing refuses it.
#
# WHAT A RUN COSTS THE BAR'S RECORDS is in this kit's README, under the pass-leg runner.
set -u
case "$0" in */*) KITDIR=${0%/*} ;; *) KITDIR=. ;; esac
KITDIR=$(cd "$KITDIR" && pwd)

# The python-launcher resolver, INLINED byte-identically from its canonical copy: this kit is
# copy-installed and gov's lib dir travels to nobody. The parity gate finds this copy by its marker.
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

# The sibling-kit resolver, inlined the same way and read ONCE into a variable by a builtin. The
# `|| :` is owed because `read -d ''` returns 1 at the end of its input.
RKD_PROGRAM=""
IFS= read -r -d '' RKD_PROGRAM <<'RKD' || :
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

# ---- 0. the copy `--at` checks in (TOOL-aCountedHours-37) ------------------------------------------
PL_COPY=""; PL_CHILD=""; PL_OWNER=""

# remove_dead_copies <git common dir> — a run killed outright ran no trap, so its copy is removed here.
# `kill -0` fails for a dead process and also for a live one of another shell install, container or user.
# So the copy's OWNER LINE is compared first, and the process id is asked only where it is PL_OWNER. A copy
# of our own under this process's id is a dead run's: this run has made none yet.
remove_dead_copies() {
  local d p gd own
  for d in "$1"/gate-pass.*; do
    p=${d##*.}
    case "$p" in ''|*[!0-9]*) continue ;; esac
    gd=""; own=""
    { read -r _ gd < "$d/.git"; } 2>/dev/null
    case "$gd" in /*|[A-Za-z]:*) ;; *) gd="$d/$gd" ;; esac
    { IFS= read -r own < "$gd/gate-owner"; } 2>/dev/null
    if [ "$own" != "$PL_OWNER" ]; then
      echo "pass-legs: NOTE the copy at $d is kept: it has no owner line, or one of another shell install, machine or user, so its check may be running — remove it by hand once none is"
      continue
    fi
    [ "$p" = "$$" ] || ! kill -0 "$p" 2>/dev/null || continue
    remove_scratch_worktree "$d" \
      || echo "pass-legs: NOTE the copy of a dead run at $d could not be removed — remove it by hand"
  done
}

# remove_copy_check — the EXIT trap's body. A child still running was interrupted: its group gets TERM
# and ten seconds to empty, in which the runner reaps its own legs, and then the copy goes.
remove_copy_check() {
  local stop=$((SECONDS + 10))
  trap '' INT TERM HUP
  if [ -n "$PL_CHILD" ] && kill -TERM -- "-$PL_CHILD" 2>/dev/null; then
    while kill -0 -- "-$PL_CHILD" 2>/dev/null && [ "$SECONDS" -lt "$stop" ]; do sleep 0.2; done
  fi
  [ ! -e "$PL_COPY" ] || remove_scratch_worktree "$PL_COPY" \
    || echo "pass-legs: NOTE the copy at $PL_COPY could not be removed — remove it by hand"
}

# write_copy_records <the copy's git dir> <the checked commit> — the record, the run directory it names
# and this run's ledger rows, written to the caller's git dir, each by a temporary name and a rename.
# THE ROW RULE. A red row is written unless ours is at a descendant of the checked commit, which knows
# more. A green row is written only over a red of ours at that commit or an ancestor of it: so a red
# brought back closes once its fix is seen green, and a green of one branch closes no red of another.
write_copy_records() {
  "$PYBIN" -B -c '
import os, re, shutil, subprocess, sys
src, dst, sha = sys.argv[1:4]
sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")

def read_text(path):
    try:
        with open(path, encoding="utf-8", errors="surrogateescape", newline="") as f:
            return f.read()
    except FileNotFoundError:
        return ""

def write_text(path, text):
    tmp = "%s.%d.tmp" % (path, os.getpid())
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8", errors="surrogateescape", newline="") as f:
        f.write(text)
    os.replace(tmp, path)

def check_ancestor(old, new):
    if not all(re.fullmatch("[0-9a-f]{40,64}", s) for s in (old, new)):
        return False
    return old == new or subprocess.run(["git", "merge-base", "--is-ancestor", old, new],
                                        stderr=subprocess.DEVNULL).returncode == 0

record = read_text(os.path.join(src, "gate-pass-legs.txt"))
if not record:
    print("pass-legs: the check of %s wrote no run record, so the one in %s stands as it was" % (sha[:8], dst))
    sys.exit(0)
run_id = dict(l.split("\t", 1) for l in record.splitlines() if "\t" in l).get("run_id", "-")
run = os.path.join(src, "gate-run", run_id)
if re.fullmatch("pass-[0-9TZ]+-[0-9]+", run_id) and os.path.isdir(run):
    tmp = os.path.join(dst, "gate-pass-run.%d.tmp" % os.getpid())
    try:
        os.makedirs(os.path.join(dst, "gate-run"), exist_ok=True)
        shutil.copytree(run, tmp)
        os.rename(tmp, os.path.join(dst, "gate-run", run_id))
    except OSError as e:
        shutil.rmtree(tmp, ignore_errors=True)
        print("pass-legs: NOTE the run directory %s could not be brought back: %s" % (run_id, e))

RED, GREEN = ("fail", "timeout"), ("ok", "retried")
ledger = os.path.join(dst, "gate-ledger.tsv")
ours = [l.split("\t") for l in read_text(ledger).split("\n") if l]
at = {}
for i, f in enumerate(ours):
    at.setdefault(f[0], i)
moved = 0
for line in read_text(os.path.join(src, "gate-ledger.tsv")).split("\n"):
    new = line.rstrip("\r").split("\t")
    if len(new) != 9 or new[5] != run_id:
        continue
    i = at.get(new[0])
    old = ours[i] if i is not None else None
    head = old[8].rstrip("\r") if old and len(old) >= 9 else ""
    if new[2] in RED:
        take = old is None or head == sha or not check_ancestor(sha, head)
    else:
        take = (new[2] in GREEN and old is not None and len(old) >= 9 and old[2] in RED
                and check_ancestor(head, sha))
    if not take:
        continue
    moved += 1
    if old is None:
        ours.append(new)
    else:
        ours[i] = new
if moved:
    write_text(ledger, "".join("\t".join(f) + "\n" for f in ours))
write_text(os.path.join(dst, "gate-pass-legs.txt"), record)
print("pass-legs: checked %s in a copy; its record, its run directory %s and %d ledger row(s) are in %s"
      % (sha[:8], run_id, moved, dst))
' "$1" "$PL_GD" "$2"
}

# run_copy_check — the whole of a `--at` run, from the root of the caller's tree. It returns the exit code.
# The child starts under `set -m`, so it leads a group of its own, and is WAITED for: a signal is then
# answered at once, where a foreground child would hold the trap until it ended.
run_copy_check() {
  local sha rel cdir cgd rc root
  # An inherited GIT_DIR would point the copy's git calls at the caller, and GATE_LEGS names its manifest.
  unset GATE_LEGS GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE
  sha=$(git rev-parse --verify -q "$PL_AT^{commit}" 2>/dev/null) \
    || { echo "pass-legs: --at '$PL_AT' resolves to no commit, so nothing ran" >&2; return 2; }
  rel=$(unset GIT_DIR GIT_WORK_TREE; git -C "$KITDIR" rev-parse --show-prefix 2>/dev/null) || rel=""
  git cat-file -e "$sha:${rel}pass-legs.sh" 2>/dev/null \
    || { echo "pass-legs: ${sha:0:8} holds no ${rel}pass-legs.sh, so nothing ran" >&2; return 2; }
  . "$KITDIR/lib-attribute.sh" 2>/dev/null && declare -F remove_scratch_worktree >/dev/null \
    || { echo "pass-legs: lib-attribute.sh beside this script did not load, so nothing ran" >&2; return 2; }
  cdir=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) \
    || { echo "pass-legs: no git common dir resolves, so nothing ran" >&2; return 2; }
  # The owner line: the host, the system, the user, and the mount at `/`, which tells one Windows shell
  # install from another and one container from another. Builtins alone, so it costs no process.
  [ ! -r /proc/mounts ] || while IFS= read -r root; do
    case "$root" in *" / "*) break ;; esac
  done < /proc/mounts
  PL_OWNER="${HOSTNAME:-} ${OSTYPE:-} $EUID ${root:-}"
  remove_dead_copies "$cdir"
  # Before the trap is set: the trap removes PL_COPY, and this one is another run's.
  [ ! -e "$cdir/gate-pass.$$" ] \
    || { echo "pass-legs: the copy at $cdir/gate-pass.$$ is not this run's, so nothing ran" >&2; return 2; }
  PL_COPY="$cdir/gate-pass.$$"
  trap remove_copy_check EXIT
  trap 'exit 130' INT; trap 'exit 143' TERM; trap 'exit 129' HUP
  add_scratch_worktree "$PL_COPY" "$sha" && cgd=$(git -C "$PL_COPY" rev-parse --absolute-git-dir 2>/dev/null) \
    && printf '%s\n' "$PL_OWNER" > "$cgd/gate-owner" \
    || { echo "pass-legs: a copy of ${sha:0:8} could not be made at $PL_COPY, so nothing ran" >&2; return 2; }
  set -m
  ( cd "$PL_COPY" || exit 2; exec "${BASH:-bash}" "${rel}pass-legs.sh" --base "$PL_BASE" ) </dev/null &
  PL_CHILD=$!
  set +m
  wait "$PL_CHILD"; rc=$?
  PL_CHILD=""
  write_copy_records "$cgd" "$sha" \
    || echo "pass-legs: the records of the copy were not all brought back to $PL_GD" >&2
  return "$rc"
}

# ---- 1. the arguments ----------------------------------------------------------------------------
# A value opening with `-` is refused here, so nothing git could read as an option reaches it.
PL_ASK=${2:-}; PL_AT=${4:-}; _pl_usage=1
case "$#:${1:-}:${3:-}" in 2:--base:|4:--base:--at) _pl_usage=0 ;; esac
case "$PL_ASK" in ''|-*) _pl_usage=1 ;; esac
[ "$#" != 4 ] || case "$PL_AT" in ''|-*) _pl_usage=1 ;; esac
if [ "$_pl_usage" = 1 ]; then
  echo "pass-legs: usage: bash pass-legs.sh --base <rev> [--at <rev>] — --base is required and names the commit the pass started from; nothing ran" >&2
  exit 2
fi

# ---- 2. the git dir and the base -----------------------------------------------------------------
ROOT=$(git rev-parse --show-toplevel 2>/dev/null) || { echo "pass-legs: not a git repo" >&2; exit 2; }
cd "$ROOT" || exit 2
PL_GD=$(git rev-parse --absolute-git-dir 2>/dev/null) || { echo "pass-legs: no git dir resolves" >&2; exit 2; }
# An unresolvable base must stop HERE: the runner reads one as empty and runs every leg.
PL_BASE=$(git rev-parse --verify -q "$PL_ASK^{commit}" 2>/dev/null) || PL_BASE=""
if [ -z "$PL_BASE" ]; then
  echo "pass-legs: --base '$PL_ASK' resolves to no commit, so nothing ran" >&2
  exit 2
fi
PL_HEAD=$(git rev-parse --verify -q HEAD 2>/dev/null) || PL_HEAD="-"

PYBIN=$(resolve_python) || { echo "pass-legs: no usable python — required to read the leg manifest" >&2; exit 2; }

# ---- 3. the switch, asked once and before anything starts ----------------------------------------
# The ask contract's five rows (the policy kit's README): on acts; off is absent and silent; no
# policy kit acts with one NOTE; a refused read is absent under the reader's own line, which goes
# to stderr uncaptured; any other value is absent under one line naming it.
PL_POLICY=$("$PYBIN" -I -c "${RKD_PROGRAM%$'\n'}"'
import sys
try:
    print(resolve_kit_dir("policy", "policy.py", sys.argv[1]).as_posix())
except LookupError as e:
    sys.exit(str(e))' "$KITDIR" 2>/dev/null) || PL_POLICY=""
PL_POLICY=${PL_POLICY%$'\r'}
if [ -z "$PL_POLICY" ]; then
  echo "pass-legs: NOTE - no policy kit resolves beside this kit, so pass.fast-legs reads on." >&2
else
  PL_ANSWER=$("$PYBIN" "$PL_POLICY/policy.py" get pass.fast-legs) || exit 0
  PL_ANSWER=${PL_ANSWER%$'\r'}
  case "$PL_ANSWER" in
    on) ;;
    off) exit 0 ;;
    *) echo "pass-legs: pass.fast-legs answered '$PL_ANSWER', which is neither on nor off, so no pass leg ran." >&2
       exit 0 ;;
  esac
fi

# ---- 3b. a finished commit, checked in its copy --------------------------------------------------
# One compound command, read whole: bash reads a script as it runs, and the build beside this check may
# rewrite this file. Nothing below it is read.
if [ -n "$PL_AT" ]; then run_copy_check; exit; fi

# check_runner_job — is the runner still a running job of this shell? Once bash has reaped it, its pid can name
# any process, which `kill -0` cannot tell. Read through a file, so it forks nothing; whoever asks last removes it.
check_runner_job() {
  local p
  jobs -pr > "$PL_GD/gate-pass-legs.$$.jobs" || return 1
  while read -r p; do [ "$p" != "$PL_RUNNER" ] || return 0; done < "$PL_GD/gate-pass-legs.$$.jobs"
  return 1
}

# remove_runner_tree [seconds] — ends the runner and its descendants, each step bounded. With the seconds a run
# took to start no leg, the finding names what the runner waits on first, the deepest descendant. TERM goes to
# the runner, then KILL to the descendants, the deepest first, so its trap runs once nothing holds it; after ten
# seconds it gets KILL. `/proc` is read by builtins; `ps`, where it has no `ppid` file, is bounded, through a file.
# The runner is signalled only while it is this shell's job, and a runner that has ended is a 1 with nothing sent.
remove_runner_tree() {
  local d p n i left="" stop tree=("$PL_RUNNER")
  local -a par=() name=()
  check_runner_job || return 1
  if [ -r "/proc/$$/ppid" ]; then
    for d in /proc/[0-9]*; do
      n=""; { read -r p < "$d/ppid" || continue; IFS= read -r n < "$d/exename"; } 2>/dev/null  # no newline ends it
      par[${d#/proc/}]=$p; name[${d#/proc/}]=${n##*[/\\]}
    done
  else
    timeout -k 1 10 ps -e -o pid= -o ppid= -o comm= > "$PL_GD/gate-pass-legs.ps" 2>/dev/null
    while read -r d p n; do par[d]=$p; name[d]=${n##*/}; done < "$PL_GD/gate-pass-legs.ps"
    rm -f "$PL_GD/gate-pass-legs.ps"
  fi
  unset "par[PL_RUNNER]"
  for ((i=0; i<${#tree[@]}; i++)); do
    for p in "${!par[@]}"; do
      [ "${par[p]}" != "${tree[i]}" ] || { tree+=("$p"); unset "par[p]"; }
    done
  done
  p=${tree[-1]}
  [ -z "${1:-}" ] || echo "pass-legs: FINDING no leg started: ${1}s passed and the runner waits on ${name[p]:-a process} (pid $p), so the run was ended"
  ! check_runner_job || kill -TERM "$PL_RUNNER" 2>/dev/null
  for ((i=${#tree[@]}-1; i>0; i--)); do kill -9 "${tree[i]}" 2>/dev/null; done
  stop=$((SECONDS + 10))
  while kill -0 "${tree[@]}" 2>/dev/null && [ "$SECONDS" -lt "$stop" ]; do sleep 0.2; done
  ! check_runner_job || ! kill -9 "$PL_RUNNER" 2>/dev/null || sleep 1
  for p in "${tree[@]}"; do ! kill -0 "$p" 2>/dev/null || left="$left $p"; done
  [ -z "$left" ] || echo "pass-legs: NOTE still running after the run was ended:$left"
}

# ---- 4. the list and the three figures, one python call --------------------------------------------
# `read_manifest` is the declaration module's own reader, so `GATE_LEGS` outranks the kit dir's
# sibling here exactly as it does there. Each selected row is copied in manifest order with its
# `argv` behind the leg shim (TOOL-aNimbleMend-13): the runner exports `GATE_LEGS` to every leg, and
# a leg that reads it as its subject must grade the manifest beside its kit, never this filtered
# list. The shim is the held tier's own, named by `held_halves.SHIM`; an import that fails ends
# this call, and the `|| exit 2` below, with nothing run.
PL_FIGURES=$("$PYBIN" -B -c '
import json, os, sys
sys.path.insert(0, sys.argv[1])
import held_halves
import pass_legs
try:
    _text, legs = pass_legs.read_manifest()
except pass_legs.Refusal as e:
    sys.exit("pass-legs: REFUSED — %s" % e)
rows = [dict(l, argv=["bash", held_halves.SHIM, "--leg"] + list(l.get("argv") or []))
        for l in legs if l.get("pass_leg") is True]
tmp = "%s.%d.tmp" % (sys.argv[2], os.getpid())
with open(tmp, "w", encoding="utf-8", newline="\n") as f:
    json.dump(rows, f, indent=2, ensure_ascii=False)
    f.write("\n")
os.replace(tmp, sys.argv[2])
sys.stdout.reconfigure(newline="\n")
print("%d %d %d %d" % (len(rows), pass_legs.PASS_BUDGET_SECONDS, pass_legs.PASS_LIMIT_SECONDS,
                       pass_legs.PASS_START_LIMIT_SECONDS))
' "$KITDIR" "$PL_GD/gate-pass-legs.json") || exit 2
read -r PL_DECLARED PL_BUDGET PL_LIMIT PL_START <<<"${PL_FIGURES%$'\r'}"
case "$PL_DECLARED:$PL_BUDGET:$PL_LIMIT:$PL_START" in
  *[!0-9:]*|:*|*::*|*:) echo "pass-legs: the declaration module answered '$PL_FIGURES', which is not four integers, so nothing ran" >&2; exit 2 ;;
esac

# ---- 5 to 7. the runner, once, timed by the shell's own clock ------------------------------------
TZ=UTC0 printf -v PL_STARTED '%(%Y-%m-%dT%H:%M:%SZ)T' -1
PL_RUN="-"; PL_RC="-"; PL_WALL=0; PL_RUNNER=""; PL_VERDICT=""
if [ "$PL_DECLARED" -gt 0 ]; then
  TZ=UTC0 printf -v PL_RUN 'pass-%(%Y%m%dT%H%M%SZ)T-%s' -1 "$$"
  # A background child ignores INT, so whatever ends this script is passed to the runner as TERM.
  _pl_end='trap "" INT TERM HUP; remove_runner_tree; rm -f "$PL_GD/gate-pass-legs.$$.jobs"; exit'
  trap "$_pl_end 130" INT; trap "$_pl_end 143" TERM; trap "$_pl_end 129" HUP
  _pl_t0=$SECONDS
  # `GATE_CAUSE` names this pass's head in the runner's verdict (TOOL-dWitnessedBar-25 S2).
  GATE_LEGS="$PL_GD/gate-pass-legs.json" GATE_BASE="$PL_BASE" GATE_RUN_ID="$PL_RUN" GATE_CAUSE="pass:$PL_HEAD" \
    GATE_FULL= GATE_SELFTESTS= GATE_TURNSTILE=0 "${BASH:-bash}" "$KITDIR/run-gates.sh" &
  PL_RUNNER=$!
  while check_runner_job; do
    for _pl_f in "$PL_GD/gate-run/$PL_RUN"/*.start; do [ ! -e "$_pl_f" ] || break 2; done
    if [ $((SECONDS - _pl_t0)) -ge "$PL_START" ]; then
      remove_runner_tree $((SECONDS - _pl_t0)) || break  # it ended by itself, so its own code stands
      PL_RC=1; PL_VERDICT=NOT-STARTED
      break
    fi
    sleep 1
  done
  [ -n "$PL_VERDICT" ] || { wait "$PL_RUNNER"; PL_RC=$?; }
  trap - INT TERM HUP
  rm -f "$PL_GD/gate-pass-legs.$$.jobs"
  PL_WALL=$((SECONDS - _pl_t0))
fi

# ---- 7b. the shell scans for the pass's own shell files, whether or not a leg was declared --------
# TOOL-dEarlyRed-1. The module's output passes through uncaptured; its exit spells the record's word.
# The words sit on 10 to 14 and every other code reads refused, so a traceback's exit 1 is never a red
# scan (TOOL-dEarlyRed-13).
PL_SHELL=unarmed
if [ -f "$KITDIR/pass_shell.py" ]; then
  "$PYBIN" -B "$KITDIR/pass_shell.py" --base "$PL_BASE" --verdict-exit
  case $? in 10) PL_SHELL=clean ;; 11) PL_SHELL=red ;; 13) PL_SHELL=unarmed ;; 14) PL_SHELL=none ;; *) PL_SHELL=refused ;; esac
else
  echo "pass-legs: NOTE shell scan unarmed — no pass_shell.py beside the kit"
fi

# ---- 8. the record and the findings --------------------------------------------------------------
# Every status and count is COPIED from the runner's own record of this run id; the one comparison
# made here is the wall time against the two declared figures.
"$PYBIN" -B -c '
import json, os, sys
gd, run_id, base, head, started, rc = sys.argv[1:7]
wall, budget, limit = (int(a) for a in sys.argv[7:10])
shell = sys.argv[10]
with open(os.path.join(gd, "gate-pass-legs.json"), encoding="utf-8") as f:
    names = [l["name"] for l in json.load(f)]
run = os.path.join(gd, "gate-run", run_id)
keys, rows = {}, {}
try:
    with open(os.path.join(run, "verdict"), encoding="utf-8", errors="replace") as f:
        for line in f:
            k, _, v = line.rstrip("\r\n").partition("\t")
            keys[k] = v
except OSError:
    pass
# A retried leg leaves `<i>.retry.leg` beside `<i>.leg`; sorted last, the retry row wins.
for fn in sorted(os.listdir(run) if os.path.isdir(run) else [], key=lambda n: n.endswith(".retry.leg")):
    if not fn.endswith(".leg"):
        continue
    try:
        with open(os.path.join(run, fn), encoding="utf-8", errors="replace") as f:
            fields = f.read().rstrip("\r\n").split("\t")
    except OSError:
        continue
    if len(fields) >= 4:
        rows[fields[0]] = (fields[1], fields[3])
held = keys.get("held", "0")
verdict = sys.argv[11] or ("EMPTY" if not names else keys.get("verdict") or "NO-VERDICT")
over = "limit" if wall > limit else "tolerance" if wall > budget else "none"
out = [("run_id", run_id), ("base", base), ("head", head), ("started", started), ("exit", rc),
       ("verdict", verdict), ("declared", len(names)), ("wall_s", wall), ("budget_s", budget),
       ("limit_s", limit), ("over", over), ("held", held), ("shell", shell)]
text = "".join("%s\t%s\n" % kv for kv in out)
text += "".join("leg\t%s\t%s\t%s\n" % ((n,) + rows.get(n, ("not-run", "-"))) for n in names)
path = os.path.join(gd, "gate-pass-legs.txt")
tmp = "%s.%d.tmp" % (path, os.getpid())
fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
    f.write(text)
os.replace(tmp, path)
sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
if not names:
    print("pass-legs: 0 legs declared, nothing ran")
if over == "limit":
    print("pass-legs: FINDING overrun: the run took %ds, over the %ds limit (budget %ds)" % (wall, limit, budget))
elif over == "tolerance":
    print("pass-legs: NOTE the run took %ds, inside the tolerance above the %ds budget" % (wall, budget))
if held.isdigit() and int(held) > 0:
    print("pass-legs: FINDING held: %s declared leg(s) did not run, held as a self-test or a kit-subject leg" % held)
' "$PL_GD" "$PL_RUN" "$PL_BASE" "$PL_HEAD" "$PL_STARTED" "$PL_RC" "$PL_WALL" "$PL_BUDGET" "$PL_LIMIT" \
  "$PL_SHELL" "$PL_VERDICT" || echo "pass-legs: the run record at $PL_GD/gate-pass-legs.txt was not written" >&2

# A red runner keeps its own code; a green or absent runner with a red or refused scan exits 1.
case "$PL_RC" in -|0) ;; *) exit "$PL_RC" ;; esac
case "$PL_SHELL" in red|refused) exit 1 ;; esac
exit 0
