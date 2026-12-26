#!/usr/bin/env bash
# run-unattended-gates.sh — this kit's SELF-TESTS, run on demand and never on the merge bar.
#
# THE SPLIT, which is the whole point of this file. Two kinds of check live in this directory and they
# have different subjects:
#
#   * the RECORD AND WIRING checks read the REPOSITORY — run-state records, the shipped skill's
#     wiring. They can go stale without anyone editing this kit, so they are bar legs, except the
#     kit gate, held off every automatic bar by owner ruling 2026-11-10 (TOOL-aShelvedLeg-1).
#     WHICH ones is the `checks` rows below and nothing else: the three names that used to be typed
#     here had already fallen behind by one leg before this line was rewritten, which is what a
#     hand-kept list of a machine-readable population always does. Nothing here replaces them and
#     they are listed below only so one command answers for the whole kit.
#   * the SELF-TESTS read THIS KIT. Each stages a break into a copy of a checker and asserts the
#     checker still catches it. Their subject is the checker, so they have a job only when the source
#     under this directory changes — and none at all in an adopter's repo that copy-installs the kit
#     and never edits it. Owner ruling, 2026-08-23: they run when the owner asks, never on the bar,
#     in this repo and in every adopter alike.
#
# MEASURED BEFORE THE RULING, node d, 2026-08-23: as bar legs the self-tests cost 3339 s of a 4926 s
# bar — 68% of all leg-seconds — and the largest put a 26-minute FLOOR under every full run, because
# wall clock cannot fall below the longest leg however wide the pool is. The record is
# memory/builds/dScriptedRepeat/build/2026-08-23-build-TOOL-dScriptedRepeat-5-bar-cost-measurement.md.
#
# WHAT IS THEREFORE NOT COVERED, said plainly because an exemption is not coverage (charter [gate]):
# no merge bar and no push runs the self-tests. In gov itself the daily schedule in
# `.github/workflows/remote-ci.yml` runs each one AFTER landing, under its hang bound and with no
# cost verdict (TOOL-dDerivedDocket-32); an adopter's tree has that schedule only if it writes one.
# So a change under this directory that guts a check still lands green. The compensating check is
# a person invoking this script, and the DoD for any work touching `<prefix>/unattended/` is ONE of two
# verdicts pasted into the landing report: a GREEN parity verdict from `--selftests --pooled`, or
# `--selftests --serial --attribute <BASE>` reading `verdict clean` — no NEW FAIL, no DEAD PROBE at
# L and no OVER BUDGET at L — with every suite reporting an INHERITED FAIL or a DEAD PROBE at R
# named by a filed backlog record.
#
# THE MODE IS DECLARED (TOOL-aBatchedArm-4): --serial grades each suite against its budget, --pooled
# runs them through the runner's pool and withholds every cost verdict, and a route that reaches the
# self-test half with neither REFUSES rather than defaulting.
#
# WHY NOT A BARE GREEN, which is what this line demanded until `TOOL-dDerivedDocket-1`: this kit's
# own suites are red at their base for causes filed elsewhere (`TOOL-aHoistedPass-36`,
# `TOOL-aHoistedPass-38`), so the old wording named a state nobody could reach and every run of it
# produced a red that said nothing about the change in front of it. `--attribute` forwards to the
# self-test half, which is where those suites live, and composes with `--serial` alone: the pooled
# route answers the same question another way, as parity against the runner's calibrated evidence,
# and the runner refuses a baseline there. The `--checks` half is NOT attributed, because those are
# repository checks, run here on demand; the kit gate among them is held off every automatic bar.
#
# WHAT THIS DOES NOT CHECK: whether an unattended run was HONEST. These read records and stage
# fixtures; §9 of the protocol says what a check running under the run's own uid can and cannot buy,
# and that limit is unchanged by how this script is invoked.
set -u
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel 2>/dev/null) || {
  echo "run-unattended-gates: not a git work tree"; exit 2; }
cd "$ROOT" || exit 2
# THIS KIT'S OWN PATHS ARE DERIVED (TOOL-aRepatriatedFork-2 S2): the `--kit` filter is this kit's
# repo-relative dir, and the runner sits in the run-gates kit beside it. Both were spelled at gov's
# prefix, so at another install `--selftests` ran a missing script and the filter matched nothing.
KIT_REL=$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-prefix 2>/dev/null) || KIT_REL=""
KIT_REL=${KIT_REL%/}
# TOOL-aRepatriatedFork-46: the runner's kit is a SIBLING, found through the resolver, which reads the
# install receipt before it probes beside this kit and one level up, rather than typed after this
# kit's parent. A miss leaves RUNNER naming the miss, and the route that needs it refuses by name.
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
# The sibling-kit resolver (TOOL-aRepatriatedFork-2 S3), INLINED byte-identically from the
# canonical copy named on its marker line and gated by the resolve-python self-test's parity
# table. A shell consumer runs it with the python it already resolved, so the receipt rung is
# read in Python and never parsed in bash. `resolve_kit_dir <python> <home> <anchor> <here>`
# prints the kit directory REPO-RELATIVE, or the resolver's named refusal on stderr and exits 1.
resolve_kit_dir() {
  local _rkd
  IFS= read -r -d '' _rkd <<'RKD' || :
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
  "$1" -c "${_rkd%$'\n'}"'
import sys
try:
    d = resolve_kit_dir(*sys.argv[1:4])
except LookupError as e:
    sys.exit(str(e))
r = next((p for p in (d, *d.parents) if (p / ".git").exists()), d.anchor)
print(d.relative_to(r).as_posix())' "$2" "$3" "$4"
}
RUNNER="<no run-gates kit resolved beside $HERE>/run-selftests.sh"
if _rug_py=$(resolve_python 2>/dev/null) && _rug_rg=$(resolve_kit_dir "$_rug_py" run-gates run-selftests.sh "$HERE" 2>/dev/null); then
  RUNNER="$ROOT/$_rug_rg/run-selftests.sh"
fi
SELF="${KIT_REL:+$KIT_REL/}$(basename -- "$0")"

# ---- THE BUDGET, AND IT IS A VERDICT RATHER THAN A COMPLAINT. A check nobody can afford to run is a
# ---- check nobody runs, and this kit proved it: its suites were pulled off the merge bar for costing
# ---- 68% of it, and the compensating check that replaced them then took an hour, so it was re-run
# ---- across two days and repeatedly abandoned. Slowness that only annoys never gets fixed. Slowness
# ---- that REDS gets either fixed or re-declared with a reason, and both of those are progress.
# ----
# ---- These are CEILINGS in seconds, paired with the reading they were set against so a raise is
# ---- visibly a raise. Raising one is fine; raising one silently is not, which is the same rule this
# ---- repo applies to every other pin it owns.
# ----
# ---- THE READINGS ARE NOT ALL FROM ONE NODE, and a single global integer cannot be right for a cost
# ---- that is node-relative (TOOL-aCollapsedScan-4). FIVE of the eight below are the 2026-08-23
# ---- readings on node `d`, and two more (`gate_selftest`, `driver_selftest`) are 2026-08-25 node-`d`
# ---- re-declarations under TOOL-dNarrowedAnchor-1. `BUDGET_kit_gate` is a node-`a` one, because the
# ---- node-`d` figure was never
# ---- a statement about node `a` at all: the same leg with check 30 removed costs about 70 s here
# ---- against 28 s there, a 2.5x ratio that holds across this kit's work. Whether the SHAPE should be
# ---- per node rather than one integer is `TOOL-aCollapsedScan-9`, not this line.
# ---- IT IS CALIBRATED IDLE, AND A BUSY BOX WILL BREACH IT. Measured the same day on the same node:
# ---- 187 s idle, 362 s while a concurrent session ran a full bar with self-tests. The obvious answer
# ---- is a bigger number and it is WRONG here: this file's own note prices ambient load at 2.4x, which
# ---- would put the ceiling near 450 s — above the 305 s the leg cost when check 30 landed unmeasured,
# ---- so the very regression this whole build exists to have caught would pass. A single integer
# ---- cannot separate "the leg regressed" from "the box was busy", so this one is set to catch the
# ---- former and is EXPECTED to fire on the latter. READ A BREACH THIS WAY: re-run it on an idle box
# ---- before believing it. Making the shape load-aware instead of re-arguing the integer is
# ---- `TOOL-aCollapsedScan-9`.
# ---- RE-DECLARED UPWARD by TOOL-aQuenchedHarness-7, which made the leg 57% cheaper in processes.
# ---- Both halves of that sentence are true and the second does not rescue the first: the 240 was
# ---- set against 187 s IDLE on 2026-08-26, when this repo held 25 `RUN*.md` records and 71
# ---- builds. It now holds 49 and 102 -- records x1.96 -- and the leg measured 625 s idle BEFORE
# ---- this unit touched it, x3.34 over the same span. It grows FASTER than the tree does, because
# ---- the number of (anchor, unit) pairs and the window each pair walks grow together, so the
# ---- product is roughly quadratic in history. That is the finding; the number below is its
# ---- consequence.
# ---- The unit cut 5420 external processes to 2321 with the stdout byte-identical, and 435 s idle
# ---- is where that lands. 660 is 435 x 1.5, the same headroom every other row here carries, and
# ---- it is still LOWER than the 187 x 3.34 = 625 the growth alone would have demanded. A budget
# ---- moving up while the code gets faster is what a monotonically growing population looks like
# ---- from inside a single integer, and `TOOL-aCollapsedScan-9` is the row for making the SHAPE
# ---- population-relative instead of re-arguing this figure a third time.
BUDGET_kit_gate=660           # measured 435 s IDLE on node `a` 2026-09-07 on a frozen clone,
                              # after TOOL-aQuenchedHarness-7; was 240 against 187 s on a tree
                              # holding half the records

BUDGET_playbook_validity_gate=120   # measured 13 s
BUDGET_playbook_set_check=60        # measured 3 s
BUDGET_skill_wiring=60        # measured 0 s
BUDGET_pass_order_history=1800 # TOOL-aStagedLane-1 widened the population to builds carrying no
                              # run-state file and added a pre-anchor probe per unresolved unit.
                              # THREE readings on node `a`, 2026-09-04/05, all with other builds
                              # running: 804 s, 889 s, 1141 s. Up from 463 s before the widening and
                              # from the 12 s this line was set at when the leg walked 45 closed
                              # units; it now walks 65. The 337 s spread across three runs of the
                              # SAME code is the contention, not the leg, which is exactly why a
                              # single integer cannot separate "regressed" from "busy". 1800 clears
                              # the highest reading with margin.
                              # BOTH READINGS WERE TAKEN UNDER LOAD — two other builds ran
                              # concurrently throughout — and this file's own header says this
                              # figure is meant to be calibrated IDLE. I could not obtain an idle
                              # box, so this is a LOADED reading wearing an idle ceiling's slot, and
                              # saying so is the point: an idle re-declaration is owed and until it
                              # lands this bound is looser than the doctrine above wants. It does
                              # NOT match the gate-legs.json row, and must not — that row is a kill
                              # bound under the 8-wide pool (TOOL-dRetiredFork-40) and this one is a
                              # cost verdict. The claim that they are one figure was deleted with
                              # this edit.
# ---- THE TWO *_selftest BUDGETS THAT USED TO SIT HERE ARE GONE, and their absence is the merge
# ---- rather than a deletion: TOOL-aQuenchedHarness-4 moved every self-test budget into
# ---- `<prefix>/run-gates/selftest-budgets.txt`, and this branch and main each added a suite while
# ---- the other was in flight. `BUDGET_brief_recorded` stays because its leg is a REPOSITORY
# ---- check on the merge bar, which is the line this delegation does not cross.
BUDGET_brief_recorded=900     # measured 38 s on node `a` 2026-09-05, on the day it landed, when the
                              # cutoff drops every build before any rev-list runs. 900 is NOT that
                              # measurement plus headroom - it is the sibling's declared ceiling,
                              # taken because this leg's walk IS the sibling's walk plus one blob read
                              # per graded unit, so the honest bound is the one the population grows
                              # into rather than the one an empty population happens to cost.
                              # IT EQUALS THE gate-legs.json ROW TODAY AND IS NOT THE SAME BOUND. The
                              # sibling's note above spells the distinction out — that row is a kill
                              # bound under the 8-wide pool, this one is a cost verdict — and the two
                              # coinciding here is arithmetic, not a claim. Moving one does not move
                              # the other, and neither should be edited to match.
BUDGET_driver_populations=60  # AC10's PINNED 10 s bound x1.5 is 15, floored at 60, the floor
                              # selftest-budgets.txt applies and the figure BUDGET_skill_wiring
                              # declares (TOOL-aHoistedArms-1); measured 1 s on node `a` 2026-11-17.

# ---- THE ARGV IS A LOOP, and it was a single positional. A VERB, a MODE and a baseline arrive in
# ---- any order and compose rather than replace one another (TOOL-dDerivedDocket-1, onto
# ---- TOOL-aBatchedArm-4 S3's verb-and-mode pair). The verb defaults to --selftests, as it always has
# ---- (F3: the smaller diff, and the one that fits the charter's byte headroom). The mode never
# ---- defaults: three routes reach the self-test half — bare, --selftests, --all — and a rule
# ---- covering one of them would let --all print RED with "12 ran" for seven suites that never ran,
# ---- which is the defect rev-3 of that spec was built on. --checks reaches no self-test and takes no
# ---- mode. A shifting loop, not a `for` over "$@", because `--attribute` takes the next word.
ONLY=selftests; MODE=""; ATTRIBUTE=""
while [ $# -gt 0 ]; do
case "$1" in
  --all)       ONLY=""; shift ;;
  --checks)    ONLY=checks; shift ;;
  --selftests) ONLY=selftests; shift ;;
  --serial|--pooled)
    # A SECOND MODE IS NOT A DECLARATION. Last-wins would run the one the caller typed last and
    # never say so, which is the silent-default class in a new coat.
    [ -z "$MODE" ] || { echo "run-unattended-gates: two modes were given (--$MODE and $1); declare ONE" >&2; exit 2; }
    MODE=${1#--}; shift ;;
  # THE VALUE IS REQUIRED BEFORE THE SHIFT. `shift 2` with one positional left fails and leaves
  # `$#` where it was, which spins this loop forever on a trailing bare `--attribute`.
  --attribute)
    ATTRIBUTE=${2:-}
    [ -n "$ATTRIBUTE" ] || { echo "run-unattended-gates: --attribute needs a commit-ish to baseline against"; exit 2; }
    shift 2 ;;
  -h|--help)
    echo "usage: bash $SELF [--selftests|--all] (--serial [--attribute <R>]|--pooled) | --checks"
    echo "  --selftests  every suite that stages breaks into this kit, and the only thing that"
    echo "               exercises them since none is a bar leg. The verb when none is given."
    echo "               It REFUSES without a mode: --serial runs each suite alone and grades it"
    echo "               against its budget; --pooled runs them through the runner's bounded pool"
    echo "               and WITHHOLDS every cost verdict, saying how many on the summary line."
    echo "               Its GREEN is PARITY (TOOL-aBatchedArm-5): every row ran to its own end and"
    echo "               matched the (rc, FAIL, executed) baseline run-selftests.sh --pooled --calibrate"
    echo "               took for it; a row with no baseline refuses the run by name. Landing order:"
    echo "               calibrate, commit the evidence, --pooled GREEN, then the flip. --pooled after"
    echo "               calibration is the fast path; the serial mode stays the cost pass, on demand."
    # THE BUDGET IS DERIVED, NEVER TYPED. Round 7's low 2: this help text quoted ~60 minutes beside a
    # ceiling this same unit had just re-declared, in the same file - a value stated in prose beside
    # the source that owns it, broken inside the file that owns it. The sum below is the declarations.
    # ---- SUMMED OVER THE DECLARED SET, never over a hand-typed list of names. Round 8's low 4: the
    # ---- first cut derived the number but spelled five of the eight `BUDGET_*` identifiers by hand,
    # ---- so a ninth suite would have been silently outside the figure - a hand-kept inventory of a
    # ---- machine-enumerable set, which is the class this repo gates elsewhere.
    # ONLY THE NAMES THIS FILE DECLARES. Round 9's low 10: `${!BUDGET_@}` enumerates every
    # BUDGET_-prefixed variable in the ENVIRONMENT too, so an exported `BUDGET_FOO` from the
    # caller joined the sum - and its contents were evaluated by the arithmetic. The declared
    # set is read from this file's own text, and a value that is not a plain integer is skipped.
    _bsum=0
    for _bk in $(sed -n 's/^\(BUDGET_[A-Za-z0-9_]*\)=.*/\1/p' "$0"); do
      _bv=${!_bk}
      case "$_bv" in *[!0-9]*|"") continue ;; esac
      _bsum=$(( _bsum + _bv ))
    done
    echo "               Budget: every BUDGET_* ceiling this file declares, summed - currently"
    echo "               $(( (_bsum + 59) / 60 )) minutes, dominated by the gate selftest. Do NOT wrap this"
    echo "               in a timeout below that - a killed suite prints no PASS and no FAIL, and"
    echo "               greping for a verdict then reads a kill as silence. This script reads the"
    echo "               EXIT CODE for that reason."
    echo "  --checks     the record/wiring checks, bar legs too except the kit gate, which the"
    echo "               bar holds and only this or GATE_SELFTESTS=1 runs. Their own"
    echo "               ceilings are in the same BUDGET_* block; no wall figure is typed here,"
    echo "               because the one that was is what round 8 filed. Takes no mode."
    echo "  --all        both, and it REFUSES without a mode exactly as --selftests does"
    echo "  --attribute <R>"
    echo "               forwarded to the SELF-TEST half only, and with --serial only, which runs"
    echo "               each suite at this tree AND at R and reports NEW, INHERITED and FIXED"
    echo "               failure sets. It exists because this kit's suites are red at their base"
    echo "               for causes filed elsewhere, so an unqualified green is unreachable. The"
    echo "               run ends in 'verdict clean' or 'verdict red', or 'verdict skipped' when a"
    echo "               suite was refused for want of the owner's opt-in; a DEAD PROBE at L and an"
    echo "               L-side OVER BUDGET red it, an inherited failure never does. --pooled"
    echo "               takes no baseline: its parity against the calibrated evidence is the"
    echo "               same question asked another way. The --checks half is NOT attributed:"
    echo "               those are repository checks, run here on demand; the kit gate"
    echo "               among them is held off every automatic bar."
    echo "  OPT-IN       under an agent (CLAUDECODE set) a slow suite, the kit gate included, runs"
    echo "               only on the owner's grant; a refused one prints a 'skipped' line, and a run"
    echo "               with one and no red ends 'unattended gates SKIPPED' with exit 77."
    echo ""
    echo "The gate selftest and the driver suite are each declared as --shard rows, one per region;"
    echo "a --shard run is evidence about its region and nothing else, and the whole-suite claim"
    echo "for a sharded suite is the shard JOIN in run-selftests.sh --check: one arity per script,"
    echo "every index 1..n declared exactly once, so no region is green by absence."
    exit 0 ;;
  *) echo "run-unattended-gates: unknown argument '$1'"; exit 2 ;;
esac
done
# EVERY ROUTE TO THE SELF-TEST HALF REFUSES WITHOUT A MODE, and the refusal names both spellings so
# the caller who reads only the exit code is told what to type rather than what went wrong.
if [ "$ONLY" != checks ] && [ -z "$MODE" ]; then
  echo "run-unattended-gates: no execution mode was given, and every route to the self-test half (bare, --selftests, --all) declares --serial or --pooled:" >&2
  echo "run-unattended-gates:   --serial   each suite alone, graded against its budget — the on-demand cost reading" >&2
  echo "run-unattended-gates:   --pooled   the runner's bounded pool, parity against the calibrated evidence — the recorded DoD path" >&2
  echo "run-unattended-gates: --checks takes no mode. Nothing was run." >&2
  exit 2
fi
# AND THE CONVERSE HOLDS TOO: `--checks --pooled` used to set the mode, skip both the refusal above
# and the self-test block, and print a GREEN summary with no mode token — the mode silently
# dropped, against the usage text and the refusal that both say --checks takes none
# (aBatchedArm closing review D10).
if [ "$ONLY" = checks ] && [ -n "$MODE" ]; then
  echo "run-unattended-gates: --checks takes no mode; --$MODE was given and would have been dropped silently. Nothing was run." >&2
  exit 2
fi
# A BASELINE UNDER THE POOL IS REFUSED HERE, BY NAME, before anything runs. The runner takes
# `--attribute` beside `--serial` only, so forwarding it under `--pooled` would stop the self-test
# half AFTER the --checks half had already run, with the runner's refusal as the only word on why.
if [ -n "$ATTRIBUTE" ] && [ "$MODE" = pooled ]; then
  echo "run-unattended-gates: --attribute composes with --serial only; --pooled grades parity against the runner's calibrated evidence and takes no baseline. Nothing was run." >&2
  exit 2
fi

# SAID ON EVERY ATTRIBUTED RUN, rather than left to be inferred from its absence: attributing a bar
# leg needs the per-leg signature rules this kit does not own, so the repository checks are
# reported exactly as they always were and carry no baseline.
if [ -n "$ATTRIBUTE" ]; then
  echo "run-unattended-gates: --attribute forwards to the SELF-TEST half only; the --checks half is NOT attributed"
fi

#
# THE GATE SELFTEST'S CEILING WAS RE-DECLARED RATHER THAN MET, which TOOL-dScriptedRepeat-15's own
# spec named as one of its two acceptable outcomes, and this note is the reason beside the number.
#
# WHAT THE COST ACTUALLY IS, measured on node d 2026-08-23 rather than reasoned about. The leg is not
# compute-bound and never was: one invocation inside the suite's own fixture reported `real 14.4s
# user 0.33s sys 0.62s`, so 93% of it is spent waiting rather than working. What it waits on is
# PROCESS CREATION - an on-access antivirus scanner sits in front of every exec on this node, and one
# spawn costs 0.019-0.039 s here against roughly a millisecond on a machine without one. The leg made
# 469 of them per invocation and the suite invokes it 243 times, so the suite's real unit of cost is
# about 114,000 process creations. 469 x 0.022 s = 10.3 s against a 10.7 s measured invocation, which
# is the whole of it.
#
# WHAT THE UNIT DID: cut the spawns, which is the only term in that product this repo owns. Three
# loops that ran a grep or a `bash -c` per (item, file) now read each file once - 469 spawns per
# invocation became 220, counted both ways from an execution trace rather than estimated. The suite's
# last recorded sharded pair was 846.0 + 2013.7 = 2859.7 s; scaled by 220/469 that is 1342 s, and
# 243 x 5.2 s + fixture overhead lands in the same place from the other direction.
#
# WHY 1800 AND NOT 1342: the same reading taken under ambient load on this node ran 2.4x slower, and a
# ceiling that reds on someone else's antivirus scan is a ceiling that gets ignored. 1800 has headroom
# for that and still reds long before the 3200 s this suite used to cost.
#
# NOW OBSERVED, and the derivation above was WRONG (TOOL-dNarrowedAnchor-1). The paragraph below
# closes with "nobody has run the suite end to end at this commit", and this is that run: 3565 s,
# against a derived 1342 s and a 1800 s ceiling chosen to have headroom over it. The derivation was
# low by 2.6x, and the sentence it ended with is the reason it went unnoticed — a pin nobody could
# falsify is a pin nobody did.
#
# WHOSE COST: gov's own gate-legs.json records this suite at 3188 s before this build touched it, so
# the great majority of the 3565 s predates TOOL-dNarrowedAnchor-1 and its four new arms are the
# remainder. That split is stated rather than measured — separating them needs a baseline end-to-end
# run, which is another hour of the thing this ceiling exists to bound, and the number that matters
# for a ceiling is the total either way. 3800 keeps this file's own measured-plus-headroom habit.
#
# WHAT IS NOT OBSERVED, said plainly: nobody has run the suite end to end at this commit. The owner
# stopped these suites after two days of re-runs and the instruction stands, so the 1342 s is DERIVED
# from a spawn count and a per-spawn cost, both measured, and not from a stopwatch on the whole thing.
# The equivalence that replaces it is 19 staged breaks, 18 of them red, whose output and exit status
# are byte-identical before and after the unit. To settle it, one command:
#   bash <prefix>/unattended/run-unattended-gates.sh --selftests --serial

st=0
ran=0
over=0
# `sk` IS SET, NEVER `st`, by a check or a delegated run that exited 77: the owner's opt-in was
# absent (TOOL-aWarnedSuite-2 S8). It is neither green nor red, and the run's exit says so with 77.
sk=0
MODE_TOKEN=""
run_one() { # label · kind · argv...
  local label=$1 kind=$2; shift 2
  case "$ONLY" in ''|"$kind") ;; *) return 0 ;; esac
  ran=$((ran + 1))
  local s e out rc took bkey budget
  s=$EPOCHSECONDS
  out=$("$@" 2>&1); rc=$?
  e=$EPOCHSECONDS
  took=$((e - s))
  bkey="BUDGET_$(printf '%s' "$label" | tr ' -' '__')"
  eval "budget=\${$bkey:-}"
  if [ "$rc" -eq 77 ]; then
    sk=1
    printf 'skipped %-30s %5ss  (owner opt-in absent)\n' "$label" "$took"
    [ -z "$out" ] || printf '        %s\n' "${out//$'\n'/$'\n'        }"
    return 0
  elif [ "$rc" -eq 0 ]; then
    printf 'ok    %-30s %5ss  %s\n' "$label" "$took" "$(printf '%s\n' "$out" | grep -E '^PASS' | tail -1)"
  else
    st=1
    printf 'FAIL  %-30s %5ss  (exit %s)\n' "$label" "$took" "$rc"
    printf '%s\n' "$out" | grep -E '^FAIL|FAILED' | head -6 | sed 's/^/        /'
  fi
  # A MISSING BUDGET IS ITSELF A FAILURE. A suite added here without one would be exempt from the rule
  # by the act of arriving, which is how every population in this repo has previously gone quiet.
  if [ -z "$budget" ]; then
    st=1; over=$((over + 1))
    printf '      OVER BUDGET  %s declares no ceiling, so its cost is unbounded by construction\n' "$label"
  elif [ "$took" -gt "$budget" ]; then
    st=1; over=$((over + 1))
    printf '      OVER BUDGET  %s took %ss against a declared %ss ceiling — fix it or raise the ceiling with a reason beside it\n' "$label" "$took" "$budget"
  fi
}

run_one "kit gate"                  checks bash "$HERE/check-unattended.sh"
run_one "playbook validity gate"    checks bash "$HERE/check-playbook.sh"
run_one "playbook set check"        checks bash "$HERE/check-playbook.sh" --sets
run_one "skill wiring"              checks bash "$HERE/adopt-unattended.sh" --check
run_one "pass-order history"        checks bash "$HERE/check-pass-order.sh"
run_one "brief-recorded"            checks bash "$HERE/check-brief-recorded.sh"
run_one "driver populations"        checks bash "$HERE/check-driver-populations.sh"

# THE SELF-TEST HALF IS DELEGATED. TOOL-aQuenchedHarness-4 S7. These six suites are now rows in
# `<prefix>/run-gates/selftest-budgets.txt` alongside every other kit's, and one runner executes them
# all -- which is what the 2026-08-23 ruling always implied and what this file could only do for one
# kit. Their budgets travelled with them; the `--checks` half above keeps its own, because the
# `run_one ... checks` rows above are REPOSITORY checks, bar legs but for the held kit gate, and are
# not this delegation's business.
#
# WHY THEY WERE THE HARD CASE, recorded because it is why the population is declared rather than
# derived: the ruling removed all six from `<prefix>/gate-legs.json` AND from `<prefix>/unattended/kit.toml`,
# so they exist in no manifest at all. A runner deriving its population from held manifest legs sees
# none of them, which a spec audit caught before this was built.
# THE COUNT IS DERIVED, NOT TYPED. It read `ran + 6` and this merge is exactly why that was
# wrong: main added a SEVENTH suite (`brief-recorded selftest`) while this delegation was in
# flight, and a typed 6 would have under-reported the population forever without anything
# noticing. `--list` prints the rows the declaration actually holds for this kit.
if [ "$ONLY" = selftests ] || [ -z "$ONLY" ]; then
  [ -f "$RUNNER" ] || { echo "run-unattended-gates: the run-gates kit is not beside this one, so no suite can run: $RUNNER is missing" >&2; exit 2; }
  _uc=$(bash "$RUNNER" --kit "$KIT_REL" --list 2>/dev/null \
        | grep -cE "^  [a-z]" || true)
  case "$_uc" in ''|*[!0-9]*|0) echo "run-unattended-gates: the declaration holds NO unattended row, so this half would grade nothing" >&2; st=1 ;;
    *) ran=$((ran + _uc)) ;;
  esac
  # THE MODE IS PASSED THROUGH, and the two paths differ in one more way than the flag. Under
  # --serial the runner's output streams exactly as it always has -- byte-identical to the bare
  # run this replaced, which is what a recorded DoD verdict is compared against. Under --pooled
  # the same stream is ALSO captured to a file, because the summary line below states how many
  # cost verdicts the pool withheld and that number is the runner's own, parsed from its
  # `cost verdict(s) WITHHELD` line rather than typed here. TOOL-aBatchedArm-4 S4/S5.
  # `st` FOLLOWS THE RUNNER'S EXIT, WHICH UNDER --pooled MEANS PARITY (TOOL-aBatchedArm-5 S4): a
  # red-by-design row that ran to its own end and matched its calibrated (rc, FAIL, executed)
  # baseline is green, so a perfect pass over the shard rows prints GREEN here; a crash, a
  # kill, a wall, an unrun, an unstarted or a mismatched row is red. The `WITHHELD` line the parse
  # below reads survives parity — the cost verdict stays withheld — so the parse is unchanged.
  # THE BASELINE FLAG IS FORWARDED, not re-implemented (TOOL-dDerivedDocket-1). The baseline
  # machinery — the R worktree, the FAIL normaliser, the per-(R, suite, blob) cache — lives in the
  # one on-demand runner, and a second copy here would be a second answer to "what failed before
  # this tree touched anything". It rides the serial path, the only one the runner attributes.
  if [ "$MODE" = pooled ]; then
    _pf=$(mktemp) || { echo "run-unattended-gates: cannot create a scratch file for the pooled withheld count" >&2; exit 2; }
    bash "$RUNNER" --kit "$KIT_REL" --pooled | tee "$_pf"
    case "${PIPESTATUS[0]}" in 0) ;; 77) sk=1 ;; *) st=1 ;; esac
    _k=$(sed -n 's/^run-selftests: \([0-9][0-9]*\) cost verdict(s) WITHHELD .*/\1/p' "$_pf" | head -1)
    rm -f "$_pf"
    # AN UNPARSED COUNT IS SAID, NOT ZEROED. The runner refuses before that line on a missing
    # timeout binary or an unbounded declaration, and "0 withheld" would read as a budget-clean run.
    [ -n "$_k" ] || _k="an UNPARSED number of"
    MODE_TOKEN=" · pooled, $_k cost verdicts withheld"
  elif [ -n "$ATTRIBUTE" ]; then
    bash "$RUNNER" --kit "$KIT_REL" --serial --attribute "$ATTRIBUTE"
    case $? in 0) ;; 77) sk=1 ;; *) st=1 ;; esac
    MODE_TOKEN=" · serial, attributed against $ATTRIBUTE"
  else
    bash "$RUNNER" --kit "$KIT_REL" --serial
    case $? in 0) ;; 77) sk=1 ;; *) st=1 ;; esac
    MODE_TOKEN=" · serial"
  fi
fi

# LIVENESS. A run that executed nothing must not print a green line: an unknown filter and a clean
# sweep are indistinguishable from the outside, which is the class this kit has spent six review
# rounds on.
if [ "$ran" -eq 0 ]; then
  echo "run-unattended-gates: no check matched the filter, so this run graded nothing at all"
  exit 2
fi
echo "----"
# ONE MODE TOKEN, APPENDED, whenever the self-test half ran: ` · serial`, or ` · pooled, <k> cost
# verdicts withheld` so neither GREEN can be read as a cost claim. `--checks` ran no suite under
# any mode and carries none.
if [ "$st" -eq 0 ] && [ "$sk" = 1 ]; then
  echo "unattended gates SKIPPED — $ran ran on demand, some refused for want of the owner's opt-in$MODE_TOKEN"
  st=77
elif [ "$st" -eq 0 ]; then
  echo "unattended gates GREEN — $ran ran on demand; no self-test here runs on the merge bar$MODE_TOKEN"
elif [ "$over" -gt 0 ]; then
  echo "unattended gates RED — $ran ran on demand, $over over budget$MODE_TOKEN"
else
  echo "unattended gates RED — $ran ran on demand$MODE_TOKEN"
fi
exit "$st"
