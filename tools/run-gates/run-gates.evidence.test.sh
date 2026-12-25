#!/usr/bin/env bash
# run-gates.evidence.test.sh — fixture harness for DURABLE LEG EVIDENCE (TOOL-dNomadicAtlas-1).
# Exit 0 = all cases pass.
#
# What this gates that nothing else can: when a leg goes red, its own output must survive on disk, so
# a caller who pipes/backgrounds/scrolls away the runner can still name the failing test without
# re-running the whole bar. leg() already held every leg's merged output in $out and printed it, then
# kept only the ROW for the durable summary — the reason was in scope at the exact line the durable
# record was built, and dropped there.
#
# This is a FIXTURE harness, not a canary: run-gates.test.sh is static (it parses the manifest and
# greps the runner) and never executes run-gates.sh. Executing the real runner in place would re-run
# the whole bar recursively and clobber the live gate-last-summary.txt mid-run, so every case here
# drives it through GATE_LEGS with its own scratch GIT_DIR.
#
# It also carries the post-merge bar's arms (TOOL-aFrugalTurnstile-6 AC1-AC10, between the
# `post-merge arms` markers near the end): a bare remote and a clone, the kit's `post-merge.sh` run on
# landed red and green commits, and the remote ref, the two records and the refusals read back.
set -u
# THE OWNER'S OPT-IN (TOOL-aWarnedSuite-2), INLINED byte-identically from the canonical copy named
# on its marker line and gated by the resolve-python self-test. Under an agent this suite starts
# only on the owner's typed grant, and an admitted run clears CLAUDECODE so what it nests runs too.
# >>> check_suite_grant — canonical copy: suite-grant.sh in gov's lib dir (byte-identical; gated)
check_suite_grant() { # <suite name> <what it covers>
  [ -n "${CLAUDECODE:-}" ] || return 0
  local _csg_life=43200 _csg_sid=${CLAUDE_CODE_SESSION_ID:-} _csg_now=${EPOCHSECONDS:-}
  local _csg_here=$PWD _csg_d=. _csg_g="" _csg_c="" _csg_l="" _csg_at="" _csg_s="" _csg_n=""
  # 1. the session id must be id-shaped and the clock must read; otherwise refuse
  case $_csg_sid in ''|[!A-Za-z0-9]*|*[!A-Za-z0-9._-]*) _csg_sid="" ;; esac
  case $_csg_now in ''|*[!0-9]*) _csg_now="" ;; esac
  # 2. the suite's own directory, from $0, made absolute with the builtin cd and back
  case $0 in */*) _csg_d=${0%/*} ;; esac
  if [ -n "$_csg_sid" ] && [ -n "$_csg_now" ] && CDPATH= cd -- "${_csg_d:-/}" 2>/dev/null; then
    _csg_d=$PWD
    CDPATH= cd -- "$_csg_here" 2>/dev/null || :
    # 3. walk up to the nearest .git; a FILE means a linked worktree: read its gitdir line,
    #    then the commondir file beside it; relative paths resolve against the file's directory
    while :; do
      if [ -d "$_csg_d/.git" ]; then _csg_c=$_csg_d/.git; break; fi
      if [ -f "$_csg_d/.git" ]; then
        { read -r _csg_l || :; } 2>/dev/null < "$_csg_d/.git" || :
        _csg_l=${_csg_l%$'\r'}
        case $_csg_l in "gitdir: "?*) _csg_g=${_csg_l#gitdir: } ;; *) break ;; esac
        case $_csg_g in /*|[A-Za-z]:*) ;; *) _csg_g=$_csg_d/$_csg_g ;; esac
        _csg_l=""
        { read -r _csg_l || :; } 2>/dev/null < "$_csg_g/commondir" || :
        _csg_l=${_csg_l%$'\r'}
        case $_csg_l in '') _csg_c=$_csg_g ;; /*|[A-Za-z]:*) _csg_c=$_csg_l ;; *) _csg_c=$_csg_g/$_csg_l ;; esac
        break
      fi
      [ "${_csg_d%/*}" != "$_csg_d" ] || break
      _csg_d=${_csg_d%/*}
    done
  fi
  # 4. one read of <common>/suite-grants/<sid>.tsv; a live line naming "$1" or all returns 0
  if [ -n "$_csg_c" ]; then
    while IFS=$'\t' read -r _csg_at _csg_s _csg_n || [ -n "$_csg_at" ]; do
      _csg_n=${_csg_n%$'\r'}
      case $_csg_at in ''|*[!0-9]*) continue ;; esac
      if [ "$_csg_s" = "$_csg_sid" ] && [ $((_csg_now - 10#$_csg_at)) -ge 0 ] && [ $((_csg_now - 10#$_csg_at)) -le "$_csg_life" ]; then
        case " $_csg_n " in *" ${1:-} "*|*" all "*) return 0 ;; esac
      fi
    done 2>/dev/null < "$_csg_c/suite-grants/$_csg_sid.tsv" || :
  fi
  printf 'skipped — %s · owner opt-in absent\n' "${1:-}"
  printf '  %s covers %s. To let an agent run it in this session, the owner types this line in chat: slow suites: %s\n' "${1:-}" "${2:-}" "${1:-}"
  exit 77
}
# <<< check_suite_grant
check_suite_grant "${0##*/}" "the run-gates evidence leg"
unset CLAUDECODE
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "evidence-test: not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
case "$KIT_REL" in */*) PFX="${KIT_REL%/*}/" ;; *) PFX="" ;; esac
KIT="${KIT_REL##*/}"   # this kit's own directory NAME (TOOL-aRepatriatedFork-46)

ROOT=$(git rev-parse --show-toplevel 2>/dev/null) || { echo "evidence-test: not a git repo"; exit 2; }
cd "$ROOT" || exit 2
# Fixture identity and line endings for every git below, through the environment and not per repo
# (TOOL-aSparedSpawn-9 S1): no spawn, and command scope outranks a node's global autocrlf=true. The
# runner arms over this tree run under a scratch GIT_DIR, so this repository's own index and config
# are never read with the environment's value (S5).
export GIT_AUTHOR_NAME=rec-test GIT_AUTHOR_EMAIL=rec@test.invalid GIT_COMMITTER_NAME=rec-test GIT_COMMITTER_EMAIL=rec@test.invalid
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.autocrlf GIT_CONFIG_VALUE_0=false
RUNNER="$ROOT/${PFX}${KIT}/run-gates.sh"
# The launcher is RESOLVED, not assumed, ONCE, for every python arm below: on Windows the bare name
# `python` can be the Store stub that answers `command -v` and exits 9009, and an arm that dies on
# the launcher would print FAIL and accuse the subject of a defect it never saw. `PYBIN=` overrides.
# TOOL-aRepatriatedFork-46: the resolver is carried INLINE; it was sourced from the library
# directory, which ships nowhere.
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
DC_PY="${PYBIN:-}"
[ -n "$DC_PY" ] || DC_PY=$(resolve_python 2>/dev/null)
# NO BARE FALLBACK. The idiom ban this repo's own bar carries reads `DC_PY=python` as a launcher
# invoked without being resolved, and it was right: on the Store-stub machine that name is the
# one launcher guaranteed NOT to run. A resolver that answered nothing is a refusal, said aloud.
[ -n "$DC_PY" ] || { echo "evidence-test: no python launcher resolves, so the ceiling arms cannot run"; exit 2; }
# TOOL-aRepatriatedFork-46: a kit is named by the name its directory has in THIS install, never
# as a literal segment: this suite's own from where it sits, a sibling's through the resolver,
# which reads the install receipt first. A fixture mirrors that layout by the resolved NAME. This
# suite's own NAME is bound beside PFX, above, because RUNNER reads it before this point.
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
LIB_DIR=$(resolve_kit_dir "$DC_PY" lib resolve-python.sh "$HERE") || exit 2
LIB="${LIB_DIR##*/}"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
# THE HOST TURNSTILE IS THIS SUITE'S OWN (TOOL-aFrugalTurnstile-5 S7): on the host default a fixture bar
# queues behind every real bar, and inside a real bar's leg it nests and never holds, which AC14's
# `queued_from held` control would read as the turnstile not running.
export GATE_TURNSTILE_DIR="$tmp/gate-turnstile"
# THE MEMORY PAUSE IS OFF for every bar here (TOOL-aGraftedHelix-7): the shipped table turns it on and
# it reads the HOST's memory, so a box above its threshold would narrow these bars' pools and move the
# census and timing arms for a reason that is the box's. The canary drives the pause over fixtures.
export GATE_MEMPAUSE=0
bad=0
# the run-gates promotion spec's S11. The count is INCREMENTED where the assertions actually happen -- in the
# two helpers every arm routes through -- so it can never drift from the arms the way a hardcoded
# literal does. That drift is the recorded failure this leg exists for: a suite printed a fixed
# `PASS (130 assertions)` for its whole life with no counter behind it.
FLOOR_ASSERTIONS=447
# 426 -> 447 at the merge of TOOL-dTimedGlance-1 and -3 with main: the process-table block's 21 cases, one
# assertion each. Its two start-up cases went, since the scope probe reads its winpid from /proc and runs no `ps`.
# 418 and 418 -> 426 at the merge of the two builds below: each raised 410 by its own eight.
# RAISED 412 -> 418 by TOOL-dSteadyBar-12 on 2026-12-24: the AC3 loop's `failrows` case, one, the check
# that a breached `ps` is gone in its two sleep cases, and the three stopped callers. Counted one per
# executed `ok … || nope` pair; this pass runs no suite.
# RAISED 410 -> 412 by TOOL-dSteadyBar-10 on 2026-12-24: the AC3 loop's `sleep-notimeout` case, its
# shared assertion and its wall-seconds bound. Counted one per executed `ok … || nope` pair; this pass
# runs no suite.
# RAISED 415 -> 418 by TOOL-aLeashedReaper-1's review fold on 2026-12-23: `check_residue_gone` beside a hanging
# `ps`, its skip counted the same, and a residue verb that refuses and one that is absent. Counted as below.
# RAISED 410 -> 415 by TOOL-aLeashedReaper-1 on 2026-12-23: the listings beside a hanging `ps`, two, the start
# records, two, and the bounded residue call, one. Counted one per executed `ok … || nope` pair, each skip
# counted the same; this pass runs no suite.
# RAISED 409 -> 410 by TOOL-cFencedWalk-10 on 2026-12-22: a conf naming the runner is the default bar.
# RAISED 405 -> 409 by TOOL-cFencedWalk-7 on 2026-12-22: three refused GATE_CMD shapes and one commented
# declaration. Counted one per executed `ok … || nope` pair; this pass runs no suite.
# RAISED 403 -> 405 by TOOL-cFencedWalk-2 on 2026-12-22: the declared GATE_CMD as post-merge's
# default, and its shape refusal. Counted one per executed
# `ok … || nope` pair; this pass runs no suite.
# RAISED 399 -> 401 by TOOL-aNamedWedge-2 on 2026-12-16: the AC3 loop's `sleep` iteration, its
# shared assertion and its wall-seconds bound. Counted one per executed `ok … || nope` pair; this pass
# runs no suite. RAISED 401 -> 403 by its fix pass: the V3 census.ps truncation arm, one per `ps`.
# RAISED 389 -> 399 by TOOL-aLoweredFloor-10 on 2026-12-03, the review's items H2 and M7: P5's fallback
# control, N1's three, N2's one, N3's one, N4's three and N5's one. Counted one per executed
# `ok … || nope` pair; this pass runs no suite.
# RAISED 380 -> 389 by TOOL-aLoweredFloor-9 on 2026-12-03, the review's item M6: the proving verb's refusing
# arms R1 to R6, the environment arm R7 and the --paths-check arms R8 and R9, one each. Counted one per
# executed `ok … || nope` pair; this pass runs no suite.
# RAISED 372 -> 380 by TOOL-aLoweredFloor-8 on 2026-12-03, the review's items M1, M5, M8 and L1: the
# scope verb's arms, M1's two, M5's two, M8's one, L1's three. Counted one per executed `ok … || nope` pair; this pass runs no suite.
# RAISED 366 -> 372 by TOOL-aLoweredFloor-6 on 2026-12-03, the review's item H1: the sampled-child arm's
# precondition, control and four. Counted one per executed `ok … || nope` pair; this pass runs no suite.
# RAISED 357 -> 366 by TOOL-aLoweredFloor-7 on 2026-12-03: the path-proof arms, the fixture's one, P1's two,
# P2's one, P3's two, P4's two and P5's one. Counted one per executed `ok … || nope` pair; this pass runs no suite.
# RAISED 336 -> 357 by TOOL-aLoweredFloor-3 on 2026-12-02: the key-spec and lineage-row arms, K1's one, K2's
# one, K3's one, K4's three, K5's three, K6's six, K7's two and K8's six, twenty-three, less the two of the
# retired manifest-blob arm. Counted one per executed `ok … || nope` pair; this pass runs no suite.
# RAISED 320 -> 336 by TOOL-aLoweredFloor-6 on 2026-12-02: the scope proof, AC2's three, AC3's six, AC5's three
# and AC4's four. Counted one per executed `ok … || nope` pair, the stale check's five calls among them;
# this pass runs no suite.
# RAISED 317 -> 320 by TOOL-aTetheredBrood-5 on 2026-11-25: the post-merge bar's owner, its control and the
# option's refusal, one assertion each. Counted one per `ok … || nope` pair; this pass runs no suite.
# RAISED 316 -> 317 by TOOL-dWitnessedBar-67 on 2026-11-21: the runner's record reader over an unterminated
# last line, one assertion. Counted one per `ok … || nope` pair; this pass runs no suite.
# RAISED 314 -> 316 by TOOL-dWitnessedBar-65 on 2026-11-21: the runner's record reader over a CRLF verdict
# line and a repeated key, one assertion each. Counted one per `ok … || nope` pair; this pass runs no suite.
# RAISED 312 -> 314 by TOOL-dWitnessedBar-63 on 2026-11-21: the runner's record reader cut alone, an empty
# last field kept and a no-TAB line unset. Counted one per `ok … || nope` pair; this pass runs no suite.
# RAISED 311 -> 312 by TOOL-dWitnessedBar-62 on 2026-11-20: the runner's record of an empty-note selection
# row. Counted one per `ok … || nope` pair; this pass runs no suite.
# RAISED 310 -> 311 by TOOL-dWitnessedBar-60 on 2026-11-20: the post-merge run under an inherited
# GATE_SELECTION and GATE_BASE_FROM. Counted one per `ok … || nope` pair; this pass runs no suite.
# RAISED 309 -> 310 by TOOL-dWitnessedBar-58 on 2026-11-20: the leg-output and no-.scoped assertion after
# unit 56's AC8 run. Counted one per `ok … || nope` pair; this pass runs no suite.
# RAISED 304 -> 309 by TOOL-dWitnessedBar-56 on 2026-11-20: the selection's CRLF, ` · ` and ignored-row
# arm's three, base_from's inherited field's one and the aged staging temps' one. Counted one per
# `ok … || nope` pair; this pass runs no suite.
# RAISED 302 -> 304 by TOOL-dWitnessedBar-56 on 2026-11-20 for TOOL-dWitnessedBar-41, whose pass left the
# floor where it was: its AC1 arm's two. Counted one per `ok … || nope` pair; this pass runs no suite.
# RAISED 297 -> 302 by TOOL-dWitnessedBar-51: the declarative-key quarantine's precondition and two arms,
# the two-worktree verdict prune's one and keep_tails' fence and cut's one. Counted one per `ok … || nope`
# pair; this pass runs no suite.
# RAISED 292 -> 297 by TOOL-dWitnessedBar-42: the every-worktree tail sweep, AC1's one, AC2's two, AC3's
# one and the two-worktree control's one. Counted one per `ok … || nope` pair; this pass runs no suite.
# RAISED 287 -> 292 by TOOL-dWitnessedBar-40: the per-tree verdict's declines and reuse pair, AC1's two,
# AC2's two and AC3's one. Counted one per `ok … || nope` pair; this pass runs no suite.
# RAISED 278 -> 287 by TOOL-dWitnessedBar-25: the verdict's run, cause and tail arms, AC1's one, AC2's
# four, AC3's one, AC4's one and AC5's two. Counted one per `ok … || nope` pair; this pass runs no suite.
# RAISED 272 -> 278 by TOOL-dWitnessedBar-10: the node-keyed evidence arms, AC8's one, AC7's two,
# AC9's one, and AC10's two. Counted one per `ok … || nope` pair; this pass runs no suite.
# RAISED 253 -> 270 by TOOL-aNimbleMend-15: the pass-leg rule arms over fixtures F and B, S8's thirteen,
# S2's one and S3's three. Counted one per `ok … || nope` pair; this pass runs no suite.
# RAISED 270 -> 272 by a further pass of the same unit: the two absent-manifest arms of --check.
# RAISED 250 -> 253 by TOOL-aNimbleMend-13: the kit-subject arms, AC3's two and AC4's one. Counted one
# per `ok … || nope` pair; this pass runs no suite.
# RAISED 240 -> 250 by TOOL-aNimbleMend-3: the pass-budget arms, AC2's two, AC3's one, AC4's one, AC5's
# two, AC6's one, AC7's two and AC8's one. Counted one per `ok … || nope` pair.
# RAISED 234 -> 240 by TOOL-aSparedSpawn-32: the composed reuse designs, AC9's one, AC10's one, AC12's
# three and the lineage stamp's reused_cache one. Counted one per `ok … || nope` pair.
# MERGED 208 / 141 -> 234 at the reconcile with origin/main fcba0600 (TOOL-aSparedSpawn-32): base 115,
# plus this branch's 93, plus main's 26.
# RAISED 163 -> 208 by TOOL-aSparedSpawn-13 and -16: unit 13's reuse-cache arms, forty-one assertions net
# of the six they replaced, never counted when they landed; and unit 16's three AC12 assertions and
# AC17's one. Counted one per `ok … || nope` pair; the executed total is owed at VERIFYING.
# RAISED 151 -> 163 by TOOL-aSparedSpawn-17: the executed-red-under-a-cached-ok arms, AC1's five assertions and AC2's seven.
# RAISED 131 -> 151 by TOOL-aSparedSpawn-4: the worker-builtin arms, AC1 to AC4, AC6 and AC7, twenty assertions.
# RAISED 129 -> 131 by TOOL-aSparedSpawn-3: the dispatch-prior arms, AC5 and AC6, one assertion each.
# RAISED 115 -> 129 by TOOL-aSparedSpawn-1: the content-keyed reuse arms, AC1 to AC6, fourteen assertions.
# RAISED 138 -> 141 by TOOL-aFrugalTurnstile-17: a dirty-tree wrapper, a RED-verdict runner, a HEAD-moving bar.
# RAISED 136 -> 138 by TOOL-aFrugalTurnstile-14: a moved tree writes no full row, and lineage reuses none.
# RAISED 116 -> 136 by TOOL-aFrugalTurnstile-6: the post-merge bar's twenty assertions.
# RAISED 115 -> 116 by TOOL-aFrugalTurnstile-1: the control stamp's `manifest` key.
# MERGED 112 / 87 -> 115 at the reconcile with origin/main 290d0d2d5: base 84, plus this branch's 28, plus main's 3.
# RAISED 110 -> 112 by TOOL-aGraftedHelix-7: AC10's two assertions over a reading taken during a memory pause.
# RAISED 84 -> 87 by TOOL-dThriftyLanding-2: the shared-stamp control and its two assertions.
n=0
ok()   { n=$((n+1)); echo "  ok   — $1"; }
nope() { n=$((n+1)); echo "  FAIL — $1"; bad=1; }
# A SKIP THAT ANNOUNCES ITSELF. This file had `ok` and `nope` and nothing else, so an arm that could
# not be exercised had only two ways to end: claim a pass it had not earned, or accuse the subject of
# a defect it had not observed. It chose the second, which is worse. `skipped` counts toward the same
# floor as the other two, so an arm that stops running still cannot vanish quietly.
skipped() { n=$((n+1)); echo "  SKIP — $1"; }

# mk_legs <file> <json-array-body>
mk_legs() { printf '[%s]\n' "$2" > "$1"; }

# fresh_gitdir <n> — a scratch GIT_DIR per case, so cases cannot read each other's logs and the real
# gate-last-summary.txt is never touched
fresh_gitdir() {
  local d="$tmp/gd$1"; rm -rf "$d"; git init -q --template= --bare "$d" 2>/dev/null || mkdir -p "$d"
  printf '%s' "$d"
}
# GIT_WORK_TREE is required, not decoration: the runner resolves ROOT with `--show-toplevel`,
# which refuses a bare GIT_DIR outright. Without it every case dies at line 7 with exit 2.
run() { GIT_DIR="$1" GIT_WORK_TREE="$ROOT" GATE_LEGS="$2" bash "$RUNNER" 2>&1; }

# ---------------------------------------------------------------------------------------------
# 1. a failing leg's own output survives on disk, and the caller's stdout is irrelevant to that
# ---------------------------------------------------------------------------------------------
gd="$(fresh_gitdir 1)"
mk_legs "$tmp/l1.json" '{"name":"red-leg","argv":["bash","-c","echo NEEDLE_UP_4c1; exit 1"]}'
run "$gd" "$tmp/l1.json" > /dev/null 2>&1
log="$gd/gate-logs/red-leg.log"
if [ -f "$log" ] && grep -q NEEDLE_UP_4c1 "$log"; then
  ok "a red leg's output survives on disk"
else
  nope "a red leg's output is NOT on disk (looked in $log)"
fi
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${bad:-0}" = 0 ] && echo "PASS ($n assertions)" || echo "FAIL ($n assertions)"; [ "${bad:-0}" = 0 ] && exit 0; exit 1; fi

# the durable summary must POINT at it — a pointer, never the bytes: this file is what an operator
# is told to read after a refused push
sum="$gd/gate-last-summary.txt"
if [ -f "$sum" ] && grep -q 'red-leg.log' "$sum"; then
  ok "the durable summary points at the failing leg's log"
else
  nope "the durable summary does not name the failing leg's log"
fi
if [ -f "$sum" ] && grep -q NEEDLE_UP_4c1 "$sum"; then
  nope "raw leg bytes leaked into gate-last-summary.txt (must be a POINTER only)"
else
  ok "gate-last-summary.txt carries a pointer, not raw leg output"
fi

# ---------------------------------------------------------------------------------------------
# 2. a PASSING leg is captured too — a later bisect reads the green run's output, and the bytes are
#    already in memory
# ---------------------------------------------------------------------------------------------
gd="$(fresh_gitdir 2)"
mk_legs "$tmp/l2.json" '{"name":"green-leg","argv":["bash","-c","echo NEEDLE_GREEN_88; exit 0"]}'
run "$gd" "$tmp/l2.json" > /dev/null 2>&1
if grep -q NEEDLE_GREEN_88 "$gd/gate-logs/green-leg.log" 2>/dev/null; then
  ok "a passing leg's output is captured as well"
else
  nope "a passing leg's output was not captured"
fi

# ---------------------------------------------------------------------------------------------
# 3. gate-last-failure.txt is written on RED and SURVIVES a later green run. gate-last-summary.txt is
#    overwritten by every run, so the reflexive re-run would otherwise erase the failing evidence.
# ---------------------------------------------------------------------------------------------
gd="$(fresh_gitdir 3)"
mk_legs "$tmp/l3red.json"   '{"name":"r","argv":["bash","-c","echo NEEDLE_KEEP_d2; exit 1"]}'
mk_legs "$tmp/l3green.json" '{"name":"r","argv":["bash","-c","echo fine; exit 0"]}'
run "$gd" "$tmp/l3red.json"   > /dev/null 2>&1
run "$gd" "$tmp/l3green.json" > /dev/null 2>&1
if [ -f "$gd/gate-last-failure.txt" ] && grep -q 'gates RED' "$gd/gate-last-failure.txt"; then
  ok "gate-last-failure.txt survives a subsequent GREEN run"
else
  nope "gate-last-failure.txt was erased by the green re-run"
fi
if grep -q 'gates GREEN' "$gd/gate-last-summary.txt" 2>/dev/null; then
  ok "gate-last-summary.txt still reflects the LATEST run"
else
  nope "gate-last-summary.txt did not follow the latest run"
fi

# ---------------------------------------------------------------------------------------------
# 4. THE CAPTURE PATH MUST NEVER DECIDE WHETHER A LEG RUNS.
#
# Two distinct states, and only one of them is reachable through GIT_DIR. An absent GIT_DIR is
# refused at line 7 by `git rev-parse --show-toplevel` — before any capture code — so the evidence
# layer can never compose a path from an empty root that way. The capture-off branch is reached by a
# gate-logs that cannot be CREATED, which a plain file in its place produces exactly.
# ---------------------------------------------------------------------------------------------
mk_legs "$tmp/l4.json" '{"name":"fine","argv":["bash","-c","echo hi; exit 0"]}'
out="$(GIT_DIR="$tmp/nope.git" GIT_WORK_TREE="$ROOT" GATE_LEGS="$tmp/l4.json" bash "$RUNNER" 2>&1)"; rc=$?
if [ "$rc" -eq 2 ] && printf '%s' "$out" | grep -q 'not a git repo'; then
  ok "an absent git dir is refused at the repo guard, before any capture"
else
  nope "an absent git dir was not refused cleanly (rc=$rc)"
fi

gd="$(fresh_gitdir 4)"; : > "$gd/gate-logs"   # a FILE where the directory must go
out="$(run "$gd" "$tmp/l4.json")"; rc=$?
if [ "$rc" -eq 0 ] && printf '%s' "$out" | grep -q 'gates GREEN'; then
  ok "an uncreatable log dir does not change the verdict"
else
  nope "an uncreatable log dir changed the verdict (rc=$rc)"
fi
if printf '%s' "$out" | grep -qi 'evidence capture OFF'; then
  ok "capture-off is STATED, not silent"
else
  nope "capture was disabled silently — green-by-absence"
fi

# ---------------------------------------------------------------------------------------------
# 5. REDACTION — a leg can echo an operator-exported credential, and a file outlives a terminal
# ---------------------------------------------------------------------------------------------
gd="$(fresh_gitdir 5)"
mk_legs "$tmp/l5.json" '{"name":"secret","argv":["bash","-c","echo using postgresql://carol:topsecret@db.example/x; exit 1"]}'
run "$gd" "$tmp/l5.json" > /dev/null 2>&1
sl="$gd/gate-logs/secret.log"
if [ -f "$sl" ] && ! grep -q 'topsecret' "$sl" && grep -q 'db.example' "$sl"; then
  ok "URL userinfo is redacted, the rest of the line is kept"
else
  nope "a credential survived into a durable log"
fi

# ---------------------------------------------------------------------------------------------
# 6. the GATE_LEGS seam itself: without it this harness cannot exist, so it is part of the contract
# ---------------------------------------------------------------------------------------------
out="$(GIT_DIR="$(fresh_gitdir 6)" GIT_WORK_TREE="$ROOT" GATE_LEGS="$tmp/definitely-absent.json" bash "$RUNNER" 2>&1)"; rc=$?
if [ "$rc" -eq 2 ] && printf '%s' "$out" | grep -q 'definitely-absent.json'; then
  ok "an unreadable GATE_LEGS exits 2 and names the file it could not parse"
else
  nope "an unreadable GATE_LEGS did not fail cleanly (rc=$rc)"
fi

# =================================================================================================
# THE RUN RECORD (the run-record unit). Every arm below drives the real runner inside its OWN scratch
# repository, because the record lives in the git dir and these arms have to make trees dirty, kill
# runs, and plant files. The bare-GIT_DIR fixtures above cannot do that: they borrow this repo's
# working tree, so "make the tree dirty" would mean dirtying the tree under test.
#
# WHY SO MANY NEGATIVE ARMS. The full-green stamp has five preconditions, and an implementation that
# forgets exactly one of them passes every arm written for the other four. Each therefore gets its
# own control, and the two that historically had none — the red run and the untracked-only dirty
# tree — get theirs first.

REC_OUT=$(mktemp)   # runner stdout goes OUTSIDE the repo under test: writing it inside makes the
                    # tree untracked-dirty before the runner starts, which silently turns every
                    # full-green arm into a no-op. Measured while building this suite.

rec_repo() {  # -> sets REC_T (worktree) and REC_GD (git dir)
  REC_T=$(mktemp -d)
  mkdir -p "$REC_T/${PFX}${KIT}" "$REC_T/${PFX}${LIB}" "$REC_T/fx"
  cp "$ROOT/${PFX}${KIT}/run-gates.sh" "$ROOT/${PFX}${KIT}/gate-fingerprint.sh" \
     "$ROOT/${PFX}${KIT}/gate-profiles.txt" "$REC_T/${PFX}${KIT}/" || return 1
  cp "$ROOT/${LIB_DIR}/resolve-python.sh" "$REC_T/${PFX}${LIB}/" 2>/dev/null || true
  ( cd "$REC_T" && git init -q --template= -b main . ) >/dev/null 2>&1 || return 1
  printf '#!/usr/bin/env bash\necho hello\nexit 0\n' > "$REC_T/fx/a.sh"
  printf '#!/usr/bin/env bash\necho boom\nexit 3\n'  > "$REC_T/fx/red.sh"
  printf '#!/usr/bin/env bash\nsleep 60\nexit 0\n'    > "$REC_T/fx/slow.sh"
  printf '#!/usr/bin/env bash\necho "https://u:p@example.com"\nexit 0\n' > "$REC_T/fx/leak.sh"
  printf '%s\n' '[' \
    '  {"name": "one", "argv": ["bash", "fx/a.sh"]},' \
    '  {"name": "guarded", "argv": ["bash", "fx/a.sh"], "guard": ["fx/"]}' \
    ']' > "$REC_T/${PFX}gate-legs.json"
  ( cd "$REC_T" && git add -A && git commit -qm seed ) >/dev/null 2>&1 || return 1
  # A resolvable origin, so guards can compute a BASE and a skip is actually reachable. Without it
  # BASE is empty, changed() fails safe to "run", and every skip arm passes by finding nothing. The
  # remote is CONFIGURED, because the runner's remote ladder reads configuration (TOOL-dLadderedRemote-2).
  ( cd "$REC_T" && git remote add origin ../origin.git && git update-ref refs/remotes/origin/main HEAD \
      && git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main ) >/dev/null 2>&1
  REC_GD="$REC_T/.git"
}
# THE AMBIENT SCOPING ENV IS CLEARED, and this is load-bearing rather than tidy. This fixture builds
# a scratch repo and drives a nested runner to grade what that runner RECORDS — including whether a
# guard fired. `.githooks/pre-push` exports GATE_BASE before it runs the bar, so when this leg runs
# at the push boundary the nested runner inherits a sha that does not exist in the scratch repo,
# resolves an EMPTY base, and falls back to running everything. Nothing is skipped, and the arm whose
# whole subject is a skipped leg refuses — correctly, and for a reason outside its own repo.
#
# This is the `inputs-inside-the-subjects-reach` class: the harness measuring the subject shares an
# input with it. Every call site's own `KEY=VALUE` still wins, because `-u` is applied first.
rec_run()  { ( cd "$REC_T" && env -u GATE_BASE -u GATE_FULL -u GATE_REUSE -u GATE_JOBS -u GATE_PROFILES -u GATE_DOCS_BASE "$@" bash $KIT_REL/run-gates.sh >"$REC_OUT" 2>&1; echo $? ); }
rec_legs() { printf '%s\n' "$1" > "$REC_T/${PFX}gate-legs.json"
             ( cd "$REC_T" && git add -A && git commit -qm legs ) >/dev/null 2>&1; }
rec_dir()  { printf '%s/gate-run/%s' "$REC_GD" "$(cat "$REC_GD/gate-run/current" 2>/dev/null)"; }
rec_done() { rm -rf "$REC_T"; }

# --- the header is readable BY A LEG while the run is in flight ----------------------------------
rec_repo || { echo "evidence-test: cannot build a record scratch"; exit 2; }
printf '%s\n' '#!/usr/bin/env bash' \
  'gd=$(git rev-parse --git-dir)' \
  'id=$(cat "$gd/gate-run/current" 2>/dev/null)' \
  '[ -n "$id" ] || { echo "no current"; exit 1; }' \
  'grep -q "^run_id	$id$" "$gd/gate-run/$id/header" || { echo "header does not name this run"; exit 1; }' \
  'echo "read the header of run $id"' > "$REC_T/fx/reader.sh"
rec_legs '[ {"name": "reader", "argv": ["bash", "fx/reader.sh"]} ]'
# BRACKETED, because the hard-kill arm below needs to know how slow THIS host is rather than assume
# it. This arm already drives a full run to completion, so the measurement is free.
REC_T0=$(date +%s)
rc=$(rec_run GATE_FULL=1)
REC_STARTUP=$(( $(date +%s) - REC_T0 ))
[ "$REC_STARTUP" -ge 1 ] 2>/dev/null || REC_STARTUP=1
if [ "$rc" = 0 ] && grep -q 'GATE ok    reader' "$REC_OUT"; then
  ok "a leg resolved gate-run/current and read this run's header WHILE the run was in flight"
else
  nope "a leg could not read the in-flight header (rc=$rc)"; sed 's/^/      /' "$REC_OUT"
fi
rec_done

# --- a hard kill leaves a header and NO verdict ---------------------------------------------------
# THE KILL LANDS AT 20s AGAINST A 60s LEG, and the margin is wide on purpose. It was 2s, which
# measured 2136 ms to write the header on this platform, so the arm was grading the runner's STARTUP
# BUDGET; widening to 5s against a 6s leg fixed that STANDALONE and left a one-second window that
# ambient load closes. Measured 2026-08-21: this arm passed alone and failed inside the concurrent
# 90-leg bar on the same tree, twice, because startup under that load exceeds 5s — the same defect
# the 2s note describes, one order of magnitude up.
#
# Widening the KILL alone would let the leg finish first and leave no crash to observe, so the leg
# sleeps 60s and the kill lands at 20s: any startup under 20s is mid-run with room on both sides.
# The file's own better idiom is at the sweep arm below — "THE EDIT WAITS FOR A FACT, NOT A CLOCK" —
# and it is not used here because `timeout -s KILL` is what makes the descendants die; polling for
# the header and then killing a backgrounded pipeline leaks the nested legs, which is the orphan
# class this repo catalogues under bounded-through-a-pipe-is-unbounded.
# ...AND THE DEADLINE IS DERIVED NOW, because a fourth hand-widening buys margin without removing
# the class. Startup here was measured at 5, 6, 14, 15 and 17 seconds inside ten minutes with no code
# change — a 3.4x spread straddling a fixed 20. Three times the run measured above, floored at the 20
# this arm already used so no host gets a TIGHTER deadline than before, and capped at 50 so the 60s
# leg still cannot finish first and leave no crash to observe.
REC_KILL=$(( REC_STARTUP * 3 ))
[ "$REC_KILL" -lt 20 ] && REC_KILL=20
[ "$REC_KILL" -gt 50 ] && REC_KILL=50
rec_repo
rec_legs '[ {"name": "slow", "argv": ["bash", "fx/slow.sh"]} ]'
( cd "$REC_T" && timeout -s KILL "$REC_KILL" env GATE_FULL=1 bash $KIT_REL/run-gates.sh ) >/dev/null 2>&1
d=$(rec_dir)
# A MISSING HEADER IS NOT AUTOMATICALLY A DEFECT, and this arm used to say it was. The header is
# written late in startup — after the fingerprint, the porcelain walk, python resolution and the
# manifest parse — while `gate-run/current` is written well before it. A kill landing DURING startup
# therefore leaves `current` present and `header` absent: a run that was never graded, not a runner
# that loses its header on a crash. Measured on this platform, `current` at 7.65s and 12.13s against
# headers at 15.53s and 18.04s. Printing "the crash case is unreadable" for that state is a starved
# host manufacturing a defect claim about code it never exercised. `nope` survives for the genuine
# shape only.
if [ -f "$d/header" ]; then
  ok "the header survived a hard kill"
elif [ -f "$REC_GD/gate-run/current" ]; then
  skipped "the kill at ${REC_KILL}s landed during startup (a full run here measured ${REC_STARTUP}s) — the run never reached its header, so the crash case went UNEXERCISED rather than failing"
else
  nope "no header and no run directory after a hard kill — the crash case is unreadable"
fi
[ -f "$d/verdict" ] && nope "a verdict exists after a hard kill, so its absence is not the crash signal" \
                    || ok "no verdict after a hard kill (absence IS the crash signal)"
rec_done

# --- the failed leg's ledger row, and the control that stops it passing by finding nothing --------
rec_repo
rec_legs '[ {"name": "red", "argv": ["bash", "fx/red.sh"]}, {"name": "one", "argv": ["bash", "fx/a.sh"]} ]'
rec_run GATE_FULL=1 >/dev/null
if awk -F'\t' '$1=="red" && $3=="fail" && $4=="-" {f=1} END{exit !f}' "$REC_GD/gate-ledger.tsv" 2>/dev/null; then
  ok "a failed leg's ledger row is status fail with no reusable input key"
else
  nope "the failed leg's ledger row is wrong"; sed 's/^/      /' "$REC_GD/gate-ledger.tsv" 2>/dev/null
fi
if awk -F'\t' '$1=="one" && $3=="ok" && $4!="-" && length($4)>=7 {f=1} END{exit !f}' "$REC_GD/gate-ledger.tsv" 2>/dev/null; then
  ok "control: a PASSING leg does carry an input key, so the dash above is a verdict and not a default"
else
  nope "no leg carries an input key at all — the dash assertion above proves nothing"
fi
rec_done

# --- a corrupt ledger is survived ------------------------------------------------------------------
rec_repo
printf 'not\ta\tnumber\n\x00garbage\n' > "$REC_GD/gate-ledger.tsv"
rc=$(rec_run GATE_FULL=1)
[ "$rc" = 0 ] && ok "a corrupt ledger did not change the verdict" \
              || nope "a corrupt ledger failed the run (rc=$rc)"
rec_done

# --- the full-green stamp, and its five preconditions, each with a control -------------------------
rec_repo
rc=$(rec_run GATE_FULL=1)
if [ -f "$REC_GD/gate-full-green" ]; then
  ok "control: a clean, fully-green, nothing-skipped run DOES stamp gate-full-green"
  blob=$( cd "$REC_T" && git hash-object -- ${PFX}gate-legs.json )
  grep -q "^manifest_blob	$blob$" "$REC_GD/gate-full-green" \
    && ok "the stamp's manifest_blob is the hash of the manifest THAT RUN READ" \
    || { nope "the stamp's manifest_blob does not match the manifest the run read"; sed 's/^/      /' "$REC_GD/gate-full-green"; }
  # WHICH manifest, repo-relative (TOOL-aFrugalTurnstile-1 AC6): the pre-push hook refuses a record
  # whose `manifest` is not the kit sibling, so an absolute or `./`-prefixed spelling costs a full bar.
  [ "$(awk -F'\t' '$1=="manifest"{print $2}' "$REC_GD/gate-full-green")" = "${PFX}gate-legs.json" ] \
    && ok "the stamp's manifest names the kit sibling ${PFX}gate-legs.json, repo-relative" \
    || { nope "the stamp's manifest is not ${PFX}gate-legs.json"; sed 's/^/      /' "$REC_GD/gate-full-green"; }
  stamp_before=$(cat "$REC_GD/gate-full-green")
  # a RED run must neither write nor UPDATE it — the arm that distinguishes the two
  printf '#!/usr/bin/env bash\necho boom\nexit 3\n' > "$REC_T/fx/a.sh"
  ( cd "$REC_T" && git add -A && git commit -qm red ) >/dev/null 2>&1
  rc=$(rec_run GATE_FULL=1)
  [ "$rc" = 1 ] || nope "control: the red fixture did not red (rc=$rc)"
  [ "$(cat "$REC_GD/gate-full-green")" = "$stamp_before" ] \
    && ok "a RED run neither wrote nor updated an existing full-green stamp" \
    || nope "a RED run rewrote the full-green stamp"
else
  nope "the control failed: a clean fully-green run did not stamp, so every arm below proves nothing"
fi
rec_done

# --- TOOL-dThriftyLanding-2: a green earned in a LINKED worktree is shared through the common dir ---
# Its own git dir keeps its stamp, the common dir gains `gate-full-green.shared` carrying the same sha,
# and the common dir's OWN stamp, which is the primary tree's, is never written from a worktree.
rec_repo
# autocrlf OFF before the checkout, through the prologue's environment: on a host that converts, the
# worktree's copy of the profile table reads CRLF and the runner refuses it, so the control would
# fail for a reason outside this unit.
( cd "$REC_T" && git worktree add -q "$REC_T.wt" -b side ) >/dev/null 2>&1
( cd "$REC_T.wt" && env -u GATE_BASE -u GATE_REUSE -u GATE_JOBS -u GATE_PROFILES -u GATE_DOCS_BASE GATE_FULL=1 \
    bash $KIT_REL/run-gates.sh >"$REC_OUT" 2>&1 )
_wgd=$( cd "$REC_T.wt" && git rev-parse --git-dir 2>/dev/null )
_ws1=$(awk -F'\t' '$1=="sha"{print $2}' "$_wgd/gate-full-green" 2>/dev/null)
_ws2=$(awk -F'\t' '$1=="sha"{print $2}' "$REC_GD/gate-full-green.shared" 2>/dev/null)
if [ -n "$_ws1" ]; then
  ok "control: a fully-green run in a linked worktree stamps its own git dir"
  [ "$_ws1" = "$_ws2" ] && ok "the common dir's gate-full-green.shared carries the worktree green's sha" \
                        || nope "no shared stamp, or one naming another sha ([$_ws1] vs [$_ws2])"
  [ -f "$REC_GD/gate-full-green" ] && nope "a linked worktree's green wrote the primary tree's own stamp" \
                                   || ok "the primary tree's own stamp is untouched by a worktree's green"
else
  nope "the control failed: the linked worktree's run stamped nothing, so the sharing arms prove nothing"
fi
rm -rf "$REC_T.wt"; rec_done

# --- TOOL-dWitnessedBar-4 AC1-AC3: the runner's verdict per tree ------------------------------------
# A full green writes `<common-dir>/gate-verdict/<tree>` reading GREEN, kind full, by runner, and the run
# record's verdict names the same tree; a red leg rewrites it RED; a dirty start writes none and says
# why; a scoped run after the full green of the same tree writes the `.scoped` slot and leaves the full
# one; and a linked worktree's run writes into the COMMON dir, keyed by the tree, never by the sha.
rec_repo
rv_tree=$(git -C "$REC_T" rev-parse 'HEAD^{tree}'); rv_f="$REC_GD/gate-verdict/$rv_tree"
rec_run GATE_FULL=1 >/dev/null
rv_rec=$(rec_dir)/verdict
[ "$(awk -F'\t' '$1=="verdict"||$1=="kind"||$1=="by"{print $2}' "$rv_f" 2>/dev/null | tr '\n' ' ')" = "GREEN full runner " ] \
  && [ "$(awk -F'\t' '$1=="tree"{print $2}' "$rv_rec" 2>/dev/null)" = "$rv_tree" ] \
  && ok "AC1 a full green writes gate-verdict/<tree> reading GREEN, kind full, by runner, and the run record names the tree" \
  || { nope "AC1 no full per-tree verdict, or the run record names another tree"; sed 's/^/      /' "$rv_f" "$REC_OUT" 2>/dev/null; }
rec_run GATE_FULL= >/dev/null
[ "$(awk -F'\t' '$1=="kind"{print $2}' "$rv_f.scoped" 2>/dev/null)|$(awk -F'\t' '$1=="kind"{print $2}' "$rv_f" 2>/dev/null)" = "scoped|full" ] \
  && ok "AC3 a scoped run after the full green writes the .scoped slot and the full record still reads kind full" \
  || { nope "AC3 the scoped run overwrote the full record or wrote no .scoped slot"; sed 's/^/      /' "$rv_f" "$rv_f.scoped" 2>/dev/null; }
rec_legs '[ {"name": "red", "argv": ["bash", "fx/red.sh"]} ]'
rv_tree=$(git -C "$REC_T" rev-parse 'HEAD^{tree}'); rv_f="$REC_GD/gate-verdict/$rv_tree"
rec_run GATE_FULL=1 >/dev/null
[ "$(awk -F'\t' '$1=="verdict"{print $2}' "$rv_f" 2>/dev/null)" = RED ] \
  && ok "AC2 a red leg's full run writes the per-tree verdict reading RED" \
  || { nope "AC2 a red run wrote no RED per-tree verdict"; sed 's/^/      /' "$rv_f" 2>/dev/null; }
rm -f "$rv_f"; touch "$REC_T/scratch.tmp"
rec_run GATE_FULL=1 >/dev/null
[ ! -e "$rv_f" ] && grep -q 'no per-tree verdict written — the tree was not clean when the run started' "$REC_OUT" \
  && [ "$(awk -F'\t' '$1=="tree"{print $2}' "$(rec_dir)/verdict" 2>/dev/null)" = - ] \
  && ok "AC2 a dirty start writes no per-tree verdict, says why, and the run record's tree reads -" \
  || nope "AC2 a dirty start wrote a per-tree verdict for a tree nobody tested, or said nothing"
rm -f "$REC_T/scratch.tmp"
( cd "$REC_T" && git worktree add -q "$REC_T.wt" -b side ) >/dev/null 2>&1
( cd "$REC_T.wt" && printf 'wt\n' > fx/wt.txt && git add fx/wt.txt && git commit -qm wt ) >/dev/null 2>&1
rv_wtree=$(git -C "$REC_T.wt" rev-parse 'HEAD^{tree}'); rv_wsha=$(git -C "$REC_T.wt" rev-parse HEAD)
( cd "$REC_T.wt" && env -u GATE_BASE -u GATE_REUSE -u GATE_JOBS -u GATE_PROFILES -u GATE_DOCS_BASE GATE_FULL=1 \
    bash $KIT_REL/run-gates.sh >"$REC_OUT" 2>&1 )
rv_wgd=$( cd "$REC_T.wt" && git rev-parse --absolute-git-dir 2>/dev/null )
[ -f "$REC_GD/gate-verdict/$rv_wtree" ] && [ ! -e "$rv_wgd/gate-verdict" ] && [ ! -e "$REC_GD/gate-verdict/$rv_wsha" ] \
  && ok "AC1 a linked worktree's run writes gate-verdict/<tree> in the common dir, not its own git dir, and keys it by the tree" \
  || nope "AC1 the linked worktree's per-tree verdict is missing from the common dir, written under its own git dir, or keyed by the sha"
rm -rf "$REC_T.wt"; rec_done

# --- TOOL-dWitnessedBar-41 AC1: the per-tree verdict carries the selection its run held legs by ------
# A full run under a GATE_SELECTION holding one `quarantine` row for `guarded`, beside `one` which runs,
# writes `selection.1` naming the held leg and a `selection` equal to `git hash-object` of the canonical
# text, its `held` rows alone; with no GATE_SELECTION the record reads `selection none`. The file sits
# OUTSIDE the clone, since an untracked file inside it starts the run dirty and no per-tree verdict is
# written. Red against a writer that drops the `selection` keys.
rec_repo
sl_f="$REC_GD/gate-verdict/$(git -C "$REC_T" rev-parse 'HEAD^{tree}')"; sl_sel="$REC_T.sel"
printf '# planted\nheld\tguarded\tquarantine\tTOOL-xFix-7\n' > "$sl_sel"
sl_want=$(printf 'held\tguarded\tquarantine\tTOOL-xFix-7\n' | git hash-object --stdin)
rec_run GATE_FULL=1 GATE_SELECTION="$sl_sel" >/dev/null
[ "$(awk -F'\t' '$1=="selection.1"{sub(/^[^\t]*\t/, ""); print}' "$sl_f" 2>/dev/null)" = $'guarded\tquarantine\tTOOL-xFix-7' ] \
  && [ "$(awk -F'\t' '$1=="selection"{print $2}' "$sl_f" 2>/dev/null)" = "$sl_want" ] \
  && ok "TOOL-dWitnessedBar-41 AC1 a run under a one-row selection writes selection.1 naming the held leg and selection as the hash of its canonical text" \
  || { nope "TOOL-dWitnessedBar-41 AC1 the per-tree verdict omits the selection, or its hash is not the canonical text's"; sed 's/^/      /' "$sl_f" 2>/dev/null; }
rec_run GATE_FULL=1 >/dev/null
[ "$(awk -F'\t' '$1=="selection"{print $2}' "$sl_f" 2>/dev/null)" = none ] \
  && [ -z "$(awk -F'\t' '$1=="selection.1"' "$sl_f" 2>/dev/null)" ] \
  && ok "TOOL-dWitnessedBar-41 AC1 with no GATE_SELECTION the per-tree verdict reads selection none and no selection.1" \
  || { nope "TOOL-dWitnessedBar-41 AC1 a run with no GATE_SELECTION did not write selection none"; sed 's/^/      /' "$sl_f" 2>/dev/null; }
# TOOL-dWitnessedBar-56 AC1 AC2: a CRLF selection whose one accepted row's note holds ` · `, beside a
# three-field row and a row whose source is `bogus`. The accepted row is written as four TAB fields, the
# hash is the LF canonical text of that row alone, the two others are counted as `selection_ignored`, and
# the LF twin holding the accepted row alone yields the same `selection`. Red against a writer joining
# `selection.<n>` with ` · `, or one hashing an ignored row.
printf '# planted\r\nheld\tguarded\tquarantine\tTOOL-xFix-7 · 3/10\r\nheld\tone\tquarantine\r\nheld\tone\tbogus\tnote\r\n' > "$sl_sel"
sl_want=$(printf 'held\tguarded\tquarantine\tTOOL-xFix-7 · 3/10\n' | git hash-object --stdin)
rec_run GATE_FULL=1 GATE_SELECTION="$sl_sel" >/dev/null
sl_got=$(awk -F'\t' '$1=="selection"{print $2}' "$sl_f" 2>/dev/null)
[ "$(awk -F'\t' '$1=="selection.1"{print NF}' "$sl_f" 2>/dev/null)" = 4 ] && [ "$sl_got" = "$sl_want" ] \
  && ok "TOOL-dWitnessedBar-56 AC1 a CRLF row whose note holds ' · ' is written as four TAB fields and hashed as its LF canonical text" \
  || { nope "TOOL-dWitnessedBar-56 AC1 selection.1 is not four TAB fields, or selection is not the LF canonical text's hash"; sed 's/^/      /' "$sl_f" 2>/dev/null; }
[ "$(grep -c '^selection\.[0-9]' "$sl_f" 2>/dev/null)|$(awk -F'\t' '$1=="selection_ignored"{print $2}' "$sl_f" 2>/dev/null)" = "1|2" ] \
  && ok "TOOL-dWitnessedBar-56 AC2 the three-field row and the bogus-source row are left out of the keys and counted as selection_ignored 2" \
  || { nope "TOOL-dWitnessedBar-56 AC2 an ignored row entered the keys, or selection_ignored does not read 2"; sed 's/^/      /' "$sl_f" 2>/dev/null; }
printf '# planted\nheld\tguarded\tquarantine\tTOOL-xFix-7 · 3/10\n' > "$sl_sel"
rec_run GATE_FULL=1 GATE_SELECTION="$sl_sel" >/dev/null
[ -n "$sl_got" ] && [ "$(awk -F'\t' '$1=="selection"{print $2}' "$sl_f" 2>/dev/null)" = "$sl_got" ] \
  && ok "TOOL-dWitnessedBar-56 AC1 the LF twin of the selection yields the same selection hash" \
  || nope "TOOL-dWitnessedBar-56 AC1 the LF twin hashed differently from the CRLF file"
# TOOL-dWitnessedBar-62 AC8 (S13): a `quarantine` row whose note is EMPTY, its last field. The record's
# `selection.1` keeps the empty field, four TAB fields the last one empty, and its `selection` is the
# hash of the row's own text. Red against a runner cutting the row with a TAB-IFS `read`, which merges
# the trailing TAB away and refuses or rewrites the row.
printf '# planted\nheld\tguarded\tquarantine\t\n' > "$sl_sel"
sl_want=$(printf 'held\tguarded\tquarantine\t\n' | git hash-object --stdin)
rec_run GATE_FULL=1 GATE_SELECTION="$sl_sel" >/dev/null
[ "$(awk -F'\t' '$1=="selection.1"{print NF "|" $2 "|" $3 "|" $4}' "$sl_f" 2>/dev/null)" = "4|guarded|quarantine|" ] \
  && [ "$(awk -F'\t' '$1=="selection"{print $2}' "$sl_f" 2>/dev/null)" = "$sl_want" ] \
  && ok "TOOL-dWitnessedBar-62 AC8 an empty-note quarantine row keeps its empty last field in selection.1 and hashes as its own text" \
  || { nope "TOOL-dWitnessedBar-62 AC8 selection.1 lost the empty note, or selection is not the row's hash"; sed 's/^/      /' "$sl_f" 2>/dev/null; }
rm -f "$sl_sel"; rec_done

# --- TOOL-dWitnessedBar-25 AC1-AC5: the verdict names its run and cause, and a failing leg's tail is kept by hash
# One red leg printing 100 numbered lines and a credential-shaped URL, beside a leg printing whether it
# sees GATE_CAUSE. The verdict carries `run_id` (the header's), `cause` (the export, `attended` unset or
# refused) and `tail.1`; the tail file is the redacted copy's last 60 lines, named by its blob hash; and
# the sweep past GATE_RUN_KEEP removes a tail only a swept run named. The leg prints one labelled line,
# `cause_seen <n>`, and the arm reads that line: the run record's copy opens with the runner's own
# `# run-gates | leg` header, so the whole file never equals the leg's answer (TOOL-dSteadyBar-3).
rec_repo
printf '%s\n' '#!/usr/bin/env bash' 'for i in $(seq 1 100); do echo "line $i"; done' \
  'echo "see https://user:secret@example.com/x"' 'exit 1' > "$REC_T/fx/hundred.sh"
printf '%s\n' '#!/usr/bin/env bash' 'echo "cause_seen $(env | grep -c "^GATE_CAUSE=")"' 'exit 0' > "$REC_T/fx/cause.sh"
printf '%s\n' '#!/usr/bin/env bash' 'echo "varied ${FX_N:-0}"' 'exit 1' > "$REC_T/fx/varied.sh"
rec_legs '[ {"name": "hundred", "argv": ["bash", "fx/hundred.sh"]}, {"name": "cause", "argv": ["bash", "fx/cause.sh"]} ]'
tl_sha=$(git -C "$REC_T" rev-parse HEAD); tl_tree=$(git -C "$REC_T" rev-parse 'HEAD^{tree}')
rec_run GATE_FULL=1 GATE_CAUSE="push:$tl_sha" >/dev/null
tl_d=$(rec_dir); tl_v="$tl_d/verdict"
tl_id=$(awk -F'\t' '$1=="run_id"{print $2}' "$tl_d/header" 2>/dev/null)
[ -n "$tl_id" ] && [ "$(awk -F'\t' '$1=="run_id"{print $2}' "$tl_v" 2>/dev/null)" = "$tl_id" ] \
  && ok "AC1 the run record's verdict names run_id, the id its header names" \
  || { nope "AC1 the verdict names no run_id, or another run's"; sed 's/^/      /' "$tl_v" 2>/dev/null; }
[ "$(awk -F'\t' '$1=="cause"{print $2}' "$tl_v" 2>/dev/null)|$(awk -F'\t' '$1=="cause"{print $2}' "$REC_GD/gate-verdict/$tl_tree" 2>/dev/null)" = "push:$tl_sha|push:$tl_sha" ] \
  && ok "AC2 the verdict and the per-tree verdict both read cause push:<sha>" \
  || { nope "AC2 the verdict or the per-tree verdict does not read the exported cause"; sed 's/^/      /' "$tl_v" 2>/dev/null; }
grep -q '^cause_seen 0$' "$tl_d/1.out" 2>/dev/null \
  && ok "AC2 a leg's own environment holds no GATE_CAUSE" \
  || nope "AC2 a leg inherited GATE_CAUSE, or the cause leg wrote no output: $(cat "$tl_d/1.out" 2>/dev/null)"
tl_h=$(awk -F'\t' '$1=="tail.1"{split($2, a, " "); print a[1]; exit}' "$tl_v" 2>/dev/null)
tl_f="$REC_GD/gate-tails/$tl_h"
[ -n "$tl_h" ] && [ "$(awk -F'\t' '$1=="tail.1"{print $2}' "$tl_v")" = "$tl_h hundred" ] && [ -f "$tl_f" ] \
  && [ "$(wc -l < "$tl_f")" -eq 60 ] && [ "$(head -n 1 "$tl_f")" = "line 42" ] \
  && [ "$(git -C "$REC_T" hash-object --stdin < "$tl_f")" = "$tl_h" ] \
  && ok "AC3 tail.1 names the red leg, and gate-tails/<hash> holds its last 60 lines under its own blob hash" \
  || { nope "AC3 no tail.1 for the red leg, or its file is not the last 60 lines named by their hash"; sed 's/^/      /' "$tl_v" 2>/dev/null; }
grep -q '://\*\*\*:\*\*\*@' "$tl_f" 2>/dev/null && ! grep -q 'secret' "$tl_f" 2>/dev/null \
  && ok "AC4 the tail holds the masked credential and not the secret, so it was cut from the redacted copy" \
  || nope "AC4 the tail carries the secret, or holds no masked form to prove it was read"
rec_run GATE_FULL=1 >/dev/null
tl_unset="$(awk -F'\t' '$1=="cause"{print $2}' "$(rec_dir)/verdict" 2>/dev/null)|$(awk -F'\t' '$1=="cause"{print $2}' "$REC_GD/gate-verdict/$tl_tree" 2>/dev/null)"
[ "$tl_unset" = "attended|attended" ] \
  && ok "AC2 with GATE_CAUSE unset the verdict and the per-tree verdict read cause attended" \
  || nope "AC2 an unset GATE_CAUSE did not read attended: $tl_unset"
rec_run GATE_FULL=1 GATE_CAUSE=$'push:a\tb' >/dev/null
[ "$(awk -F'\t' '$1=="cause"{print $2}' "$(rec_dir)/verdict" 2>/dev/null)" = attended ] && grep -q 'GATE_CAUSE refused' "$REC_OUT" \
  && ok "AC2 a tabbed GATE_CAUSE reads attended and stderr names the refusal" \
  || { nope "AC2 a malformed GATE_CAUSE reached the record, or nothing named the refusal"; sed 's/^/      /' "$REC_OUT" 2>/dev/null | tail -5; }
# AC5: the first run's tail is named by no other run, and two runs are kept: three more red runs, each
# naming a tail of its own, sweep the first run and its tail with it, and keep every tail a kept run names.
rec_legs '[ {"name": "varied", "argv": ["bash", "fx/varied.sh"]} ]'
[ -f "$tl_f" ] && ok "AC5 control: the first run's tail is on disk before the sweep, so its removal is the sweep's" \
               || nope "AC5 control: the first run's tail was gone before the sweep, so the arm below proves nothing"
# Every tail is aged past TAIL_GRACE_S before each run (TOOL-dWitnessedBar-42 S4), so the grace keeps
# none of them and the exact named-equals-on-disk check below still reads the sweep's naming rule.
for tl_k in 1 2 3; do
  touch -d '8 days ago' "$REC_GD"/gate-tails/* 2>/dev/null
  rec_run GATE_FULL=1 GATE_RUN_KEEP=2 FX_N=$tl_k >/dev/null; sleep 1
done
tl_named=$(awk -F'\t' '$1 ~ /^tail\.[0-9]+$/ {split($2, a, " "); print a[1]}' "$REC_GD"/gate-run/*/verdict 2>/dev/null | sort -u)
tl_files=$(ls -1 "$REC_GD/gate-tails" 2>/dev/null | sort -u)
[ ! -e "$tl_f" ] && [ -n "$tl_named" ] && [ "$tl_named" = "$tl_files" ] \
  && ok "AC5 the sweep past GATE_RUN_KEEP removed the swept run's tail and kept exactly the tails the kept runs name" \
  || nope "AC5 a tail outlived every run that named it, or a named tail was removed: named [$tl_named] on disk [$tl_files]"
rec_done

# --- TOOL-dWitnessedBar-42 AC1-AC3: the tail sweep keeps every worktree's named tails and every fresh one
# A linked worktree B's red run names a tail, aged past the grace; beside it an aged tail nobody names
# and a one-minute-old one nobody names. Worktree A then runs past GATE_RUN_KEEP: B's tail and the fresh
# one survive, the aged unnamed one goes. A red run whose tail is on disk, aged, freshens it and leaves
# no `tail.*` temp. Red when the sweep reads only RUNROOT, drops the grace, or drops the `touch -c`.
rec_repo
printf '%s\n' '#!/usr/bin/env bash' 'echo "varied ${FX_N:-0}"' 'exit 1' > "$REC_T/fx/varied.sh"
rec_legs '[ {"name": "varied", "argv": ["bash", "fx/varied.sh"]} ]'
( cd "$REC_T" && git worktree add -q "$REC_T.wt" -b side ) >/dev/null 2>&1
( cd "$REC_T.wt" && env -u GATE_BASE -u GATE_REUSE -u GATE_JOBS -u GATE_PROFILES -u GATE_DOCS_BASE GATE_FULL=1 FX_N=b \
    bash $KIT_REL/run-gates.sh >"$REC_OUT" 2>&1 )
wt_gd=$( cd "$REC_T.wt" && git rev-parse --absolute-git-dir 2>/dev/null )
wt_h=$(awk -F'\t' '$1=="tail.1"{split($2, a, " "); print a[1]; exit}' "$wt_gd"/gate-run/*/verdict 2>/dev/null)
wt_d="$REC_GD/gate-tails"
printf 'aged\n' > "$wt_d/deadbeef" 2>/dev/null; printf 'fresh\n' > "$wt_d/cafe01" 2>/dev/null
touch -d '8 days ago' "$wt_d/$wt_h" "$wt_d/deadbeef" 2>/dev/null; touch -d '1 minute ago' "$wt_d/cafe01" 2>/dev/null
if [ -n "$wt_h" ] && [ -f "$wt_d/$wt_h" ] && [ -f "$wt_d/deadbeef" ]; then
  ok "AC1 control: B's run names a tail and both aged tails are on disk before A's sweep"
  for wt_k in 1 2 3; do rec_run GATE_FULL=1 GATE_RUN_KEEP=1 FX_N=a$wt_k >/dev/null; sleep 1; done
  [ -f "$wt_d/$wt_h" ] && [ ! -e "$wt_d/deadbeef" ] \
    && ok "AC1 past GATE_RUN_KEEP in A, the aged tail only B's retained run names survives and the aged unnamed one is removed" \
    || nope "AC1 B's named tail was swept from A, or an aged unnamed tail outlived the sweep: on disk [$(ls -1 "$wt_d" 2>/dev/null | tr '\n' ' ')]"
  [ -f "$wt_d/cafe01" ] \
    && ok "AC2 a one-minute-old tail no run names survives the sweep" \
    || nope "AC2 a fresh unnamed tail was swept, so a bar still running elsewhere loses its tail"
else
  nope "AC1 control: B's run kept no tail, or the planted tails are missing, so the sweep arms prove nothing"
fi
[ "$(grep -c 'TAIL_GRACE_S' "$ROOT/${PFX}${KIT}/run-gates.sh")" -ge 2 ] \
  && ok "AC2 run-gates.sh spells TAIL_GRACE_S at least twice" \
  || nope "AC2 run-gates.sh does not declare and read TAIL_GRACE_S"
wt_a=$(awk -F'\t' '$1=="tail.1"{split($2, a, " "); print a[1]; exit}' "$(rec_dir)/verdict" 2>/dev/null)
touch -d '8 days ago' "$wt_d/$wt_a" 2>/dev/null
rec_run GATE_FULL=1 GATE_RUN_KEEP=1 FX_N=a3 >/dev/null
[ -n "$wt_a" ] && [ -n "$(find "$wt_d" -maxdepth 1 -name "$wt_a" -mmin -10080 2>/dev/null)" ] \
  && ! ls -1 "$wt_d" 2>/dev/null | grep -q '^tail\.' \
  && ok "AC3 a red run re-hashing an aged tail freshens it inside the grace and leaves no tail.* temp" \
  || nope "AC3 the re-hashed tail kept its old time, or a tail.* temp was left: [$wt_a] on disk [$(ls -1 "$wt_d" 2>/dev/null | tr '\n' ' ')]"
# TOOL-dWitnessedBar-56 AC11 (S13): a crashed bar's staging temps, both of `derive_temp_path`'s spellings,
# aged past the grace, are removed by the next sweep, and a fresh one, a tail in flight, is kept. Red
# against a sweep that skips every name that is not a hash.
: > "$wt_d/tail.123456789.tmp"; : > "$wt_d/tail.AbCd1234"; : > "$wt_d/tail.987654321.tmp"
touch -d '8 days ago' "$wt_d/tail.123456789.tmp" "$wt_d/tail.AbCd1234" 2>/dev/null
rec_run GATE_FULL=1 GATE_RUN_KEEP=1 FX_N=a4 >/dev/null
[ ! -e "$wt_d/tail.123456789.tmp" ] && [ ! -e "$wt_d/tail.AbCd1234" ] && [ -f "$wt_d/tail.987654321.tmp" ] \
  && ok "TOOL-dWitnessedBar-56 AC11 the sweep removes both aged staging temps and keeps the fresh one" \
  || nope "TOOL-dWitnessedBar-56 AC11 an aged temp outlived the sweep or the fresh one was removed: on disk [$(ls -1 "$wt_d" 2>/dev/null | tr '\n' ' ')]"
rm -rf "$REC_T.wt"; rec_done

# --- TOOL-dWitnessedBar-40 AC1-AC3: the per-tree verdict's two declines and its reuse pair ----------
# Over a fixture manifest named by GATE_LEGS: a scoped run in docs mode writes no `.scoped` record and
# says why, and the same run with the docs base unset writes one; a scoped run told GATE_BASE_FROM=
# inherited writes none, names the inherited green, and its leg's environment holds no GATE_BASE_FROM;
# a full green's record carries `reused` and `reused_cache` with the run's counts. Red when the
# DOCS_BASE guard is removed, a leg inherits the knob, or the record omits either key.
rec_repo
printf '%s\n' '#!/usr/bin/env bash' 'echo "base_from_seen $(env | grep -c "^GATE_BASE_FROM=")"' 'exit 0' > "$REC_T/fx/basefrom.sh"
printf '%s\n' '[ {"name": "basefrom", "argv": ["bash", "fx/basefrom.sh"]} ]' > "$REC_T/fx/legs.json"
( cd "$REC_T" && git add -A && git commit -qm basefrom ) >/dev/null 2>&1
dw_tree=$(git -C "$REC_T" rev-parse 'HEAD^{tree}'); dw_f="$REC_GD/gate-verdict/$dw_tree"
rec_run GATE_FULL= GATE_LEGS=fx/legs.json GATE_DOCS_BASE=HEAD >/dev/null
[ ! -e "$dw_f.scoped" ] && grep -q 'no gate-verdict written — docs mode' "$REC_OUT" \
  && ok "AC1 a docs-mode scoped run writes no .scoped per-tree verdict and says docs mode" \
  || { nope "AC1 a docs-mode scoped run wrote a per-tree verdict, or did not say why"; sed 's/^/      /' "$REC_OUT" 2>/dev/null | tail -5; }
rec_run GATE_FULL= GATE_LEGS=fx/legs.json >/dev/null
[ "$(awk -F'\t' '$1=="kind"{print $2}' "$dw_f.scoped" 2>/dev/null)" = scoped ] \
  && ok "AC1 control: the same scoped run with GATE_DOCS_BASE unset writes the .scoped record" \
  || { nope "AC1 control: the scoped run wrote no .scoped record, so the decline above proves nothing"; sed 's/^/      /' "$REC_OUT" 2>/dev/null | tail -5; }
rm -f "$dw_f.scoped"
rec_run GATE_FULL= GATE_LEGS=fx/legs.json GATE_BASE_FROM=inherited >/dev/null
[ ! -e "$dw_f.scoped" ] && grep -q 'no gate-verdict written — scoped on an inherited green' "$REC_OUT" \
  && ok "AC2 a scoped run told GATE_BASE_FROM=inherited writes no .scoped record and names the inherited green" \
  || { nope "AC2 a scoped run on an inherited base wrote a record, or did not say why"; sed 's/^/      /' "$REC_OUT" 2>/dev/null | tail -5; }
grep -q '^base_from_seen 0' "$(rec_dir)/0.out" 2>/dev/null \
  && ok "AC2 a leg's own environment holds no GATE_BASE_FROM" \
  || nope "AC2 a leg inherited GATE_BASE_FROM, or the leg wrote no output: $(cat "$(rec_dir)/0.out" 2>/dev/null)"
# TOOL-dWitnessedBar-56 AC8 (S10): the same decline under GATE_BASE puts `inherited` on the header's
# `base_from` row as a third field, and the decline line names that row. Red when the record cannot show
# why no verdict was written.
rec_run GATE_FULL= GATE_LEGS=fx/legs.json GATE_BASE="$(git -C "$REC_T" rev-parse HEAD)" GATE_BASE_FROM=inherited >/dev/null
dw_bf=$(awk -F'\t' '$1=="base_from"{print NF "|" substr($2, 1, 9) "|" $3}' "$(rec_dir)/header" 2>/dev/null)
[ "$dw_bf" = "3|GATE_BASE|inherited" ] && grep -q "scoped on an inherited green, as the run record header's base_from row reads" "$REC_OUT" \
  && ok "TOOL-dWitnessedBar-56 AC8 an inherited base reads GATE_BASE and inherited on the header's base_from row, and the decline line names the row" \
  || { nope "TOOL-dWitnessedBar-56 AC8 the base_from row reads '$dw_bf', or the decline line does not name it"; sed 's/^/      /' "$REC_OUT" 2>/dev/null | tail -3; }
# TOOL-dWitnessedBar-58 AC2 (S2): that run carries the hook's real export pair, GATE_BASE and
# GATE_BASE_FROM=inherited, and its leg still reads no GATE_BASE_FROM, since the runner read the knob and
# unset it before any leg started, and the decline wrote no .scoped record for the tree. Red when the
# runner's unset is dropped, so the leg reads base_from_seen 1, or the decline writes a .scoped record.
[ ! -e "$dw_f.scoped" ] && grep -q '^base_from_seen 0' "$(rec_dir)/0.out" 2>/dev/null \
  && ok "TOOL-dWitnessedBar-58 AC2 under the hook's GATE_BASE and GATE_BASE_FROM=inherited pair no .scoped record is written and the leg reads base_from_seen 0" \
  || nope "TOOL-dWitnessedBar-58 AC2 a .scoped record was written ($([ -e "$dw_f.scoped" ] && echo yes || echo no)), or the leg read: $(cat "$(rec_dir)/0.out" 2>/dev/null || echo 'no output')"
rec_run GATE_FULL=1 GATE_LEGS=fx/legs.json >/dev/null
[ "$(awk -F'\t' '$1=="reused"||$1=="reused_cache"{printf "%s:%s ", $1, $2}' "$dw_f" 2>/dev/null)" = "reused:0 reused_cache:0 " ] \
  && ok "AC3 a full green's per-tree verdict carries reused and reused_cache with the run's counts" \
  || { nope "AC3 the per-tree verdict omits reused or reused_cache, or misreads the counts"; sed 's/^/      /' "$dw_f" 2>/dev/null; }
rec_done

rec_repo
rc=$(rec_run GATE_FULL=)     # guards live: the guarded leg is unchanged vs origin/main
if grep -q 'GATE skip' "$REC_OUT"; then
  ok "control: a leg actually skipped, so the skip precondition has something to grade"
  [ -f "$REC_GD/gate-full-green" ] && nope "full-green stamped despite a skipped leg" \
                                   || ok "a skipped leg defeats the full-green stamp"
else
  nope "nothing skipped, so the skip precondition arm would pass by finding nothing"
fi
rec_done

rec_repo
echo scribble >> "$REC_T/fx/a.sh"
rec_run GATE_FULL=1 >/dev/null
[ -f "$REC_GD/gate-full-green" ] && nope "full-green stamped from a tracked-dirty tree" \
                                 || ok "a tracked modification at start defeats the full-green stamp"
rec_done

rec_repo
touch "$REC_T/scratch.tmp"
rec_run GATE_FULL=1 >/dev/null
# THE FIXTURE THAT SEPARATES THE TWO READINGS OF "CLEAN". `git diff --quiet` is blind to an untracked
# file, so an implementation using it passes every other dirty-tree arm and stamps a green here.
[ -f "$REC_GD/gate-full-green" ] \
  && nope "full-green stamped from a tree whose only dirt is UNTRACKED — CLEAN is being read as git diff --quiet" \
  || ok "untracked-only dirt defeats the stamp (CLEAN means porcelain EMPTY, not diff --quiet)"
rec_done

rec_repo
rec_legs '[ {"name": "slow", "argv": ["bash", "fx/slow.sh"]} ]'
# THE EDIT WAITS FOR A FACT, NOT A CLOCK. `sleep 2` raced the runner's startup: the fingerprint is
# taken before the first leg dispatches, so under an 8-wide bar the edit could land BEFORE it and
# there was nothing to detect. Measured — this arm passed alone and failed inside a full bar run.
# The run record's own header is the observable that says "the fingerprint has been taken".
# AND THE MOVE WAITS FOR NOTHING ELSE (TOOL-aSparedSpawn-15 S4). The mover gave up after 20 polls
# and moved the tree ANYWAY, so on a loaded host the edit could land after the run had ended and the
# arm graded a tree that never moved mid-run. It now moves only once the header exists, and if the
# run ends first it moves nothing and says so: that is a FAIL naming the mover, never a verdict read.
mv_mark=$REC_T.mover; mv_end=$REC_T.ended; rm -f "$mv_mark" "$mv_end"
( while :; do
    c="$REC_GD/gate-run/current"
    cur=""; [ -f "$c" ] && { IFS= read -r cur < "$c"; } 2>/dev/null
    if [ -n "$cur" ] && [ -f "$REC_GD/gate-run/$cur/header" ]; then
      echo moved >> "$REC_T/fx/a.sh"; echo yes > "$mv_mark"; exit 0
    fi
    [ -f "$mv_end" ] && { echo no > "$mv_mark"; exit 0; }
    sleep 1
  done ) &
mv_pid=$!
rec_run GATE_FULL=1 >/dev/null
: > "$mv_end"
wait "$mv_pid"
if ! grep -qx yes "$mv_mark" 2>/dev/null; then
  nope "the mover never saw the header: the run ended before its record's header existed, so nothing moved mid-run and there is no verdict to grade"
else
  grep -q '^tree_moved	yes' "$(rec_dir)/verdict" 2>/dev/null \
    && ok "a tree that moved mid-run is recorded as moved in the verdict" \
    || { nope "mid-run tree movement was not recorded"; cat "$(rec_dir)/verdict" 2>/dev/null | sed 's/^/      /'; }
fi
rm -f "$mv_mark" "$mv_end"
[ -f "$REC_GD/gate-full-green" ] && nope "full-green stamped although the tree moved mid-run" \
                                 || ok "a tree that moved mid-run defeats the stamp"
rec_done

# --- a planted completion file cannot suppress a leg ----------------------------------------------
# The run id is pinned through its seam so the plant lands in the directory this run actually opens.
# Without the pin the plant goes somewhere the run never looks and the arm passes by finding nothing,
# which is the exact shape it exists to rule out.
rec_repo
mkdir -p "$REC_GD/gate-run/PINNED"
printf '0' > "$REC_GD/gate-run/PINNED/1.rc"
printf '0' > "$REC_GD/gate-run/1.rc"
rec_run GATE_FULL=1 GATE_RUN_ID=PINNED >/dev/null
[ -f "$REC_GD/gate-run/PINNED/1.leg" ] \
  && ok "a completion file planted in this run's own directory did NOT suppress its leg" \
  || nope "a planted completion file suppressed a leg — a leftover reads as a green verdict"
rec_done

# --- retention, and the control that proves the sweep runs after the verdict ----------------------
rec_repo
for i in 1 2 3 4 5 6 7 8; do mkdir -p "$REC_GD/gate-run/old$i"; sleep 0.05; done
rec_run GATE_FULL=1 >/dev/null
left=$(ls -1 "$REC_GD/gate-run" 2>/dev/null | grep -cv '^current$')
keep=$(grep -m1 -oE 'GATE_RUN_KEEP:-[0-9]+' "$ROOT/${PFX}${KIT}/run-gates.sh" | grep -oE '[0-9]+')
# GRADED AGAINST THE CONSTANT BY NAME, read out of the runner. A bound written only into this arm is
# satisfied by whatever a builder picked, including one above the fixture's size, which passes by
# finding nothing.
[ -n "$keep" ] || nope "could not read GATE_RUN_KEEP out of the runner, so this arm has no bound to grade"
[ "$left" = "${keep:-x}" ] && ok "the sweep left exactly GATE_RUN_KEEP=$keep run directories" \
                           || nope "the sweep left $left run directories, expected ${keep:-?}"
rec_done

rec_repo
for i in 1 2 3 4 5 6 7 8; do mkdir -p "$REC_GD/gate-run/old$i"; done
rec_legs '[ {"name": "slow", "argv": ["bash", "fx/slow.sh"]} ]'
( cd "$REC_T" && timeout -s KILL 20 env GATE_FULL=1 bash $KIT_REL/run-gates.sh ) >/dev/null 2>&1
left=$(ls -1 "$REC_GD/gate-run" 2>/dev/null | grep -cv '^current$')
[ "$left" -ge 9 ] && ok "a run KILLED before its verdict swept nothing (the sweep is after the verdict)" \
                  || nope "a killed run swept $((9-left)) record(s) — the sweep is running before the verdict"
rec_done

# --- the durable output copy is redacted and restrictive, with a control --------------------------
rec_repo
rec_legs '[ {"name": "leak", "argv": ["bash", "fx/leak.sh"]} ]'
rec_run GATE_FULL=1 >/dev/null
d=$(rec_dir)
if grep -rq 'u:p@example.com' "$d" 2>/dev/null; then
  nope "the DURABLE per-leg output copy carries an unmasked credential"
else
  ok "the durable per-leg output copy is redacted"
fi
if grep -rq '\*\*\*:\*\*\*@example.com' "$d" 2>/dev/null; then
  ok "control: the masked form IS present, so the arm above is not passing on an empty file"
else
  nope "neither the raw nor the masked credential is in the record — the redaction arm proves nothing"
fi
rec_done

# --- the fingerprint helper's two forms ------------------------------------------------------------
rec_repo
FP="$REC_T/${PFX}${KIT}/gate-fingerprint.sh"
a=$( cd "$REC_T" && bash "$FP" ); b=$( cd "$REC_T" && bash "$FP" HEAD )
[ -n "$a" ] && [ "$a" = "$b" ] \
  && ok "on a clean tree the no-argument and at-a-rev forms agree" \
  || nope "the two fingerprint forms disagree on a clean tree ('$a' vs '$b')"
echo second > "$REC_T/fx/a.sh"; ( cd "$REC_T" && git add -A && git commit -qm second ) >/dev/null 2>&1
c=$( cd "$REC_T" && bash "$FP" HEAD ); p=$( cd "$REC_T" && bash "$FP" HEAD~1 )
[ -n "$p" ] && [ "$p" != "$c" ] \
  && ok "the helper at HEAD~1 differs from the helper at HEAD (the argument is LIVE)" \
  || nope "the helper returns the same digest for two different revs — the argument is dead, and the push boundary would take the digest at the tip"
( cd "$REC_T" && git checkout -q HEAD~1 )
q=$( cd "$REC_T" && bash "$FP" )
[ "$q" = "$p" ] \
  && ok "the at-a-rev digest equals the no-argument digest measured with that rev checked out clean" \
  || nope "the at-a-rev form does not reproduce the working-tree form at the same rev"
( cd "$REC_T" && git checkout -q main )
echo dirty >> "$REC_T/fx/a.sh"
e=$( cd "$REC_T" && bash "$FP" ); f=$( cd "$REC_T" && bash "$FP" HEAD )
{ [ "$e" != "$f" ] && [ "$f" = "$c" ]; } \
  && ok "on a dirty tree the forms differ and the at-a-rev form is unmoved" \
  || nope "the dirty-tree behaviour is wrong (worktree '$e', rev '$f', clean-rev '$c')"
rec_done

# --- the header's run envelope is FOUR keys, across two fixtures with different profile rows -------
# One fixture cannot separate a header that records the envelope from one that hardcodes the
# catch-all row's values.
for prof in capable minimal; do
  rec_repo
  rec_run GATE_FULL=1 GATE_PROFILE="$prof" >/dev/null
  h=$(rec_dir)/header
  pl=$(grep -m1 '^gate profile: ' "$REC_OUT")
  hrow=$(awk -F'\t' '$1=="profile_row"{print $2}' "$h" 2>/dev/null)
  hw=$(awk -F'\t' '$1=="width"{print $2}' "$h" 2>/dev/null)
  ht=$(awk -F'\t' '$1=="leg_timeout"{print $2}' "$h" 2>/dev/null)
  hf=$(awk -F'\t' '$1=="profile_from"{print $2}' "$h" 2>/dev/null)
  if [ "$hrow" = "$prof" ] && [ -n "$hw" ] && [ -n "$ht" ] && [ -n "$hf" ] \
     && printf '%s' "$pl" | grep -q "^gate profile: $prof " \
     && printf '%s' "$pl" | grep -q "width $hw"; then
    ok "the header's four envelope keys match the PROF_LINE this run printed (row $prof)"
  else
    nope "the header envelope disagrees with PROF_LINE for row $prof (row='$hrow' width='$hw' timeout='$ht' from='$hf' line='$pl')"
  fi
  rec_done
done

# =================================================================================================
# THE FOREIGN-LOAD CENSUS (TOOL-aGraftedHelix-5). Every arm drives the real runner in its own scratch
# repo and reads what it recorded: the run's `census` file and the eighth field of its `.leg` rows,
# `foreign`. NO ARM ASSERTS A TOTAL: another session's suite on this host is foreign gate work, so an
# arm reading the census's count would red on a busy host for a reason that is not its own. The arms
# assert ROOTS BY PID, a process the arm started or one it must never see, and the fields a census
# that could not see must write.
#
# load.sh sleeps its first argument, after touching its second when one is given, and takes its
# sleep down with it on TERM, so an arm that stops its outside load leaves no orphan behind.
write_load_fixture() { printf '%s\n' '#!/usr/bin/env bash' '[ -n "${2:-}" ] && : > "$2"' 'trap "kill \$! 2>/dev/null; exit 0" TERM' \
              'sleep "${1:-5}" & wait' 'exit 0' > "$REC_T/fx/load.sh"; }
# check_census_root <census file> <pid:token> [<first line to read>] — rc 0 when a sample names that root
check_census_root() { awk -F'\t' -v w="$2" -v from="${3:-1}" 'NR >= from { n = split($3, r, " "); for (i = 1; i <= n; i++) if (r[i] == w) f = 1 } END { exit !f }' "$1" 2>/dev/null; }
read_foreign_field() { awk -F'\t' 'NR == 1 { print $8 }' "$1" 2>/dev/null; }
# The stub `ps` dirs go FIRST on PATH, and PATH is colon-separated, so a drive-letter spelling of the
# scratch dir (`C:/...`, which `mktemp` returns under a Windows-spelled TMPDIR) would split the stub
# dir in two and put no stub first.
cn_pd=$(cygpath -u "$tmp" 2>/dev/null) || cn_pd=$tmp
# check_ps_gone <pid log> — rc 0 when the log names a stub ps and none is alive, polled for up to 5 s.
# CN_LEFT says what was found otherwise: the live pids, or that none was logged.
check_ps_gone() {
  local p i=0
  CN_LEFT="none was logged"; [ -s "$1" ] || return 1
  while :; do
    CN_LEFT=""; while read -r p; do kill -0 "$p" 2>/dev/null && CN_LEFT="$CN_LEFT $p"; done < "$1"
    [ -n "$CN_LEFT" ] || return 0
    [ "$i" -lt 50 ] || return 1
    sleep 0.1; i=$((i + 1))
  done
}

# --- AC1: an outside run of the leg's own script, alive beside the bar, is a foreign root ----------
# STARTED THROUGH `exec`, so the pid the arm holds is the process the census sees: a subshell that
# did not exec would be a fork of this harness, whose own line ends `.test.sh`.
rec_repo; write_load_fixture
rec_legs '[ {"name": "loaded", "argv": ["bash", "fx/load.sh", "5"]} ]'
( cd "$REC_T" && exec bash fx/load.sh 120 ) & cn_out=$!
rc=$(rec_run GATE_FULL=1)
d=$(rec_dir); cn_f=$(read_foreign_field "$d/0.leg")
case "$cn_f" in ''|*[!0-9]*) cn_n=0 ;; *) cn_n=$cn_f ;; esac
[ "$rc" = 0 ] && [ "$cn_n" -ge 1 ] \
  && ok "AC1 a leg run beside an outside run of its own script records foreign $cn_f" \
  || { nope "AC1 the leg's foreign field reads '$cn_f' (rc=$rc) with an outside run of its script alive"; sed 's/^/      /' "$d/census" 2>/dev/null; }
check_census_root "$d/census" "$cn_out:fx/load.sh" \
  && ok "AC1 the census names the outside process as a root, by pid $cn_out and the leg's script as its token" \
  || { nope "AC1 no census line names $cn_out:fx/load.sh — the outside process was not a root"; sed 's/^/      /' "$d/census" 2>/dev/null; }
kill "$cn_out" 2>/dev/null; wait "$cn_out" 2>/dev/null
rec_done

# --- AC2: the runner's ancestors and descendants are never foreign --------------------------------
# The wrapper is a `bash -c` whose argv names the runner's path, which is exactly what an agent
# session's wrapper looks like; the leg runs nest.sh, which starts a nested nest.sh, so both match
# a manifest token and both are descendants. Sampled every second so a snapshot holds them.
rec_repo
printf '#!/usr/bin/env bash\nif [ "${1:-}" = outer ]; then echo $$ > .git/cn-leg.pid; bash fx/nest.sh inner & echo $! > .git/cn-nested.pid; sleep 5; wait; else sleep 6; fi\nexit 0\n' > "$REC_T/fx/nest.sh"
rec_legs '[ {"name": "nest", "argv": ["bash", "fx/nest.sh", "outer"]} ]'
( cd "$REC_T" && env -u GATE_BASE -u GATE_REUSE -u GATE_JOBS -u GATE_PROFILES GATE_FULL=1 GATE_CENSUS_EVERY=1 \
    bash -c 'echo $$ > .git/cn-wrapper.pid; bash "$1"; true' _ "$REC_T/$KIT_REL/run-gates.sh" ) >"$REC_OUT" 2>&1
d=$(rec_dir); cn_id=$(cat "$REC_GD/gate-run/current" 2>/dev/null)
cn_lines=$(wc -l < "$d/census" 2>/dev/null | tr -d ' ')
[ "${cn_lines:-0}" -ge 2 ] \
  && ok "AC2 control: the census took $cn_lines samples, so a snapshot held the leg and its nested run" \
  || nope "AC2 the census holds ${cn_lines:-0} line(s), so no snapshot ever held the leg — the arm below would pass by finding nothing"
cn_bad=""
for cn_p in "$(cat "$REC_GD/cn-wrapper.pid" 2>/dev/null)" "${cn_id##*-}" "$(cat "$REC_GD/cn-leg.pid" 2>/dev/null)" "$(cat "$REC_GD/cn-nested.pid" 2>/dev/null)"; do  # census: kept slug-grammar not a unit id: a process id
  [ -n "$cn_p" ] || { cn_bad="$cn_bad (a pid file is missing)"; continue; }
  awk -F'\t' -v p="$cn_p" '{ n = split($3, r, " "); for (i = 1; i <= n; i++) if (r[i] ~ "^" p ":") f = 1 } END { exit !f }' "$d/census" 2>/dev/null \
    && cn_bad="$cn_bad $cn_p"
done
[ -z "$cn_bad" ] \
  && ok "AC2 no root is the wrapper's, the runner's, the leg's or its nested run's pid" \
  || { nope "AC2 the census counted an ancestor or descendant of the runner as foreign:$cn_bad"; sed 's/^/      /' "$d/census" 2>/dev/null; }
rec_done

# --- AC3 and AC6: a census that cannot see writes `unknown`, never `0`, and moves no verdict --------
rec_repo
rec_legs '[ {"name": "one", "argv": ["bash", "fx/a.sh"]}, {"name": "two", "argv": ["bash", "fx/a.sh"]} ]'
rc=$(rec_run GATE_FULL=1)
cn_v0=$(grep '^gates ' "$REC_OUT")
# AC6 rides this control run: the ledger block's read of a `.leg` row takes field 7 alone.
# Nine fields since TOOL-aFrugalTurnstile-4 S1 added run, full, manifest_blob and head after ended-at.
[ "$(grep -c . "$REC_GD/gate-ledger.tsv" 2>/dev/null)" = 2 ] && [ -z "$(awk -F'\t' 'NF != 9' "$REC_GD/gate-ledger.tsv" 2>/dev/null)" ] \
  && ok "AC6 every gate-ledger row stays nine fields, so no key absorbed the eighth" \
  || { nope "AC6 the ledger lost its nine-field shape"; cat -A "$REC_GD/gate-ledger.tsv" 2>/dev/null | sed 's/^/      /'; }
mkdir -p "$tmp/ps-fail" "$tmp/ps-failrows" "$tmp/ps-nocol" "$tmp/ps-noself" "$tmp/ps-sleep" "$tmp/ps-sleep-notimeout"
printf '#!/bin/sh\nexit 1\n' > "$tmp/ps-fail/ps"
# TOOL-dSteadyBar-12 M3: a `ps` that prints this host's rows, this runner's among them, and THEN fails.
# `ps-fail` prints nothing, so awk answers `unknown` over it whether or not the exit code is read; over
# these rows a function that ignores the code prints a number.
printf '#!/bin/sh\n"%s" "$@"\nexit 1\n' "$(command -v ps)" > "$tmp/ps-failrows/ps"
# TOOL-aNamedWedge-2: a `ps -ef` that never answers, its `sleep` child holding the descriptor the way a
# killed `ps`'s child does. Every pid it starts is logged, and killed after the run. It prints a header
# and one row first, so a `census.ps` the `unknown` path does not truncate is non-empty, which V3 reads.
# TOOL-dSteadyBar-12: it logs its OWN pid before that, to CN_PS_SELF where an arm names one, so an arm
# can ask whether the breach killed it. CN_PS_DEAF makes it ignore TERM, and its `sleep` inherits that,
# which is why every cleanup kill of `ps-sleep.pids` is a `kill -9`. It hangs on `-e` and `-W` too, the
# runner's other two reads (TOOL-dTimedGlance-1).
printf '#!/bin/sh\ncase "$1" in -ef|-e|-W) [ -z "${CN_PS_DEAF:-}" ] || trap "" TERM\n  echo $$ >> "${CN_PS_SELF:-%s/ps-sleep.self}"\n  echo "  UID   PID  PPID  TTY  STIME COMMAND"; echo "  u       7     1  ?    10:00 bash fx/a.sh"\n  sleep 300 & echo $! >> "%s/ps-sleep.pids"; wait ;; *) exit 1 ;; esac\n' "$cn_pd" "$cn_pd" > "$tmp/ps-sleep/ps"
printf '#!/bin/sh\necho "  UID  TTY  STIME COMMAND"\necho "  u    ?    10:00 bash fx/a.sh"\n' > "$tmp/ps-nocol/ps"
printf '#!/bin/sh\necho "  UID   PID  PPID  TTY  STIME COMMAND"\necho "  u       7     1  ?    10:00 bash fx/a.sh"\n' > "$tmp/ps-noself/ps"
# TOOL-dSteadyBar-10: the same `ps` on a host whose `timeout` does not run, the one place a bound
# spelled through `timeout -k` is off. The runner's own probe of it reads the stub's 127.
cp "$tmp/ps-sleep/ps" "$tmp/ps-sleep-notimeout/ps"
printf '#!/bin/sh\nexit 127\n' > "$tmp/ps-sleep-notimeout/timeout"
chmod +x "$tmp/ps-fail/ps" "$tmp/ps-failrows/ps" "$tmp/ps-nocol/ps" "$tmp/ps-noself/ps" "$tmp/ps-sleep/ps" "$tmp/ps-sleep-notimeout"/*
for cn_s in fail failrows nocol noself sleep sleep-notimeout; do
  rm -f "$tmp/ps-sleep.self"
  cn_t0=$(date +%s)
  rc=$(rec_run GATE_FULL=1 PATH="$cn_pd/ps-$cn_s:$PATH")
  cn_took=$(( $(date +%s) - cn_t0 ))
  d=$(rec_dir)
  cn_rows=$(awk -F'\t' '{ print $8 }' "$d"/*.leg 2>/dev/null | sort -u | tr '\n' ' ')
  [ "$cn_rows" = "unknown " ] && [ "$(grep '^gates ' "$REC_OUT")" = "$cn_v0" ] \
    && ok "AC3 with a ps that $cn_s, every leg's foreign field reads unknown and the verdict is the stub-free one" \
    || { nope "AC3 with a ps that $cn_s the foreign fields read '$cn_rows' and the verdict '$(grep '^gates ' "$REC_OUT")' against '$cn_v0'"; sed 's/^/      /' "$d/census" 2>/dev/null; }
  if [ "$cn_s" = fail ]; then
    [ "$(cut -f2 "$d/census" 2>/dev/null | sort -u)" = unknown ] && [ "$(grep -c 'run-gates: NOTE.*census' "$REC_OUT")" = 1 ] \
      && ok "AC3 every census line reads unknown, and stderr carries one NOTE naming the census" \
      || { nope "AC3 the census lines or the NOTE are wrong under a failing ps"; sed 's/^/      /' "$d/census" "$REC_OUT" 2>/dev/null; }
  fi
  if [ "$cn_s" = sleep ] || [ "$cn_s" = sleep-notimeout ]; then
    [ "$cn_took" -lt 120 ] \
      && ok "AC3 with a ps that never answers ($cn_s), the run took ${cn_took}s, under 120, so the census's bound held it" \
      || nope "AC3 with a ps that never answers ($cn_s) the run took ${cn_took}s, so the census's ps held the bar"
    # TOOL-dSteadyBar-12 M4: the bound is a KILL, not a caller that stopped waiting. Asked before the
    # cleanup below, which would end a `ps` the runner left behind.
    check_ps_gone "$tmp/ps-sleep.self" \
      && ok "AC3 with a ps that never answers ($cn_s), the breached ps was logged and none is left" \
      || nope "AC3 with a ps that never answers ($cn_s) the breach left its ps running: $CN_LEFT"
    [ -s "$tmp/ps-sleep.pids" ] && kill -9 $(<"$tmp/ps-sleep.pids") 2>/dev/null
  fi
done
rec_done

# --- AC4: the sampler is no live job and holds no caller's stdout ---------------------------------
# The WALL IS OFF: its own watcher holds a captured stdout for up to its 30 s poll, a defect that is
# not the census's, and with it off the census sampler is the only sleeper this bound can measure.
# Bounded, because a sampler counted by `live()` wedges a serial pool for good.
rec_repo
rec_legs '[ {"name": "one", "argv": ["bash", "fx/a.sh"]}, {"name": "two", "argv": ["bash", "fx/a.sh"]} ]'
cn_cap=$( cd "$REC_T" && env -u GATE_BASE -u GATE_REUSE -u GATE_PROFILES -u GATE_CENSUS_EVERY GATE_FULL=1 GATE_JOBS=1 GATE_WALL=0 \
            timeout -k 5s 240 bash $KIT_REL/run-gates.sh 2>&1 ); cn_back=$(date +%s)
cn_end=$(awk -F'\t' '$1 == "ended" { print $2 }' "$(rec_dir)/verdict" 2>/dev/null)
cn_ende=""; [ -n "$cn_end" ] && cn_ende=$(date -d "$cn_end" +%s 2>/dev/null)
if [ -z "$cn_end" ]; then
  nope "AC4 the runner wrote no verdict inside its 240 s bound — a sampler counted as a live job wedged the serial pool"
  printf '%s\n' "$cn_cap" | grep '^GATE\|^gates' | sed 's/^/      /'
elif [ -z "$cn_ende" ]; then
  skipped "AC4 this host's date cannot read the verdict's ended stamp '$cn_end', so the stdout hold went UNMEASURED"
else
  printf '%s\n' "$cn_cap" | grep -q '^GATE ok    one$' && printf '%s\n' "$cn_cap" | grep -q '^GATE ok    two$' \
    && [ $(( cn_back - cn_ende )) -le 30 ] \
    && ok "AC4 at GATE_JOBS=1 both legs report and the capture returns $(( cn_back - cn_ende ))s after the runner ended" \
    || { nope "AC4 the serial pool or the capture wedged: returned $(( cn_back - cn_ende ))s after the runner ended"; printf '%s\n' "$cn_cap" | grep '^GATE\|^gates' | sed 's/^/      /'; }
fi
rec_done

# --- AC5: load arriving mid-leg is sampled ---------------------------------------------------------
# THE OUTSIDE LOAD WAITS FOR A FACT, the leg's start marker, never a clock: the runner's startup here
# varies by seconds, so a clock could start it before the first sample and leave the loop ungraded.
rec_repo; write_load_fixture
rec_legs '[ {"name": "long", "argv": ["bash", "fx/load.sh", "15", ".git/cn-started"]} ]'
( cd "$REC_T" && i=0; while [ ! -f .git/cn-started ] && [ "$i" -lt 1200 ]; do sleep 0.1; i=$((i + 1)); done
  exec bash fx/load.sh 8 ) & cn_out=$!
rc=$(rec_run GATE_FULL=1 GATE_CENSUS_EVERY=2)
wait "$cn_out" 2>/dev/null
d=$(rec_dir); cn_lines=$(wc -l < "$d/census" 2>/dev/null | tr -d ' '); cn_f=$(read_foreign_field "$d/0.leg")
case "$cn_f" in ''|*[!0-9]*) cn_n=0 ;; *) cn_n=$cn_f ;; esac
[ "${cn_lines:-0}" -ge 4 ] && check_census_root "$d/census" "$cn_out:fx/load.sh" 2 && [ "$cn_n" -ge 1 ] \
  && ok "AC5 $cn_lines samples, a line after the first names the mid-leg load $cn_out, and the leg records foreign $cn_f" \
  || { nope "AC5 load arriving mid-leg was missed: $cn_lines samples, foreign '$cn_f'"; sed 's/^/      /' "$d/census" 2>/dev/null; }
rec_done

# --- AC11: the first sample precedes a sub-second first wave --------------------------------------
# Each leg looks for the census AS IT STARTS. The runner writes the first sample before it dispatches
# anything, so a correct runner can never fail this; one that left the first sample to the detached
# loop races its own legs. The race is made one a loaded host loses: `ps` takes two seconds here, as
# a loaded `ps -ef` has been measured to, so an asynchronous first sample lands after the legs ended.
# A census that can see prints no NOTE, which is the other half of keeping the first sample's NOTE
# in the runner's shell: a NOTE written from a file the loop has not filled yet would print always.
rec_repo
printf '%s\n' '#!/usr/bin/env bash' 'id=$(cat .git/gate-run/current 2>/dev/null)' \
  'if [ -s ".git/gate-run/$id/census" ]; then echo seen; else echo unseen; fi > ".git/cn-peek-$1"' 'exit 0' > "$REC_T/fx/peek.sh"
rec_legs '[ {"name": "one", "argv": ["bash", "fx/peek.sh", "one"]}, {"name": "two", "argv": ["bash", "fx/peek.sh", "two"]} ]'
cn_ps=$(command -v ps); mkdir -p "$tmp/ps-slow"
printf '#!/bin/sh\nsleep 2\nexec "%s" "$@"\n' "$cn_ps" > "$tmp/ps-slow/ps"; chmod +x "$tmp/ps-slow/ps"
rc=$(rec_run GATE_FULL=1 GATE_JOBS=2 PATH="$cn_pd/ps-slow:$PATH")
d=$(rec_dir); cn_first=$(awk -F'\t' 'NR == 1 { print $1 }' "$d/census" 2>/dev/null); cn_bad=""
for cn_p in one two; do
  [ "$(cat "$REC_GD/cn-peek-$cn_p" 2>/dev/null)" = seen ] || cn_bad="$cn_bad $cn_p:census-not-yet-written-at-start"
done
[ "$(grep -c 'run-gates: NOTE.*census' "$REC_OUT")" = 0 ] || cn_bad="$cn_bad a-census-NOTE-on-a-host-it-can-see"
for cn_l in "$d/0.leg" "$d/1.leg"; do
  cn_f=$(read_foreign_field "$cn_l"); cn_s=$(awk -F'\t' '{ print $5 }' "$cn_l" 2>/dev/null)
  case "$cn_f" in ''|*[!0-9]*) cn_bad="$cn_bad ${cn_l##*/}:foreign=$cn_f" ;; esac
  case "$cn_first$cn_s" in ''|*[!0-9]*) cn_bad="$cn_bad ${cn_l##*/}:unstamped" ;;
    *) [ "$cn_first" -le $(( cn_s / 1000000000 )) ] || cn_bad="$cn_bad ${cn_l##*/}:first-sample-after-start" ;; esac
done
[ -z "$cn_bad" ] \
  && ok "AC11 both first-wave legs found the census already written, carry a numeric foreign field, and start no earlier than its first stamp" \
  || { nope "AC11 a first-wave leg went uncensused:$cn_bad"; sed 's/^/      /' "$d/census" 2>/dev/null; }
rec_done

# --- AC12: a retried leg's row is eight fields, and a positive count outranks `unknown` -----------
# The fixture is the canary's contended pair: a leg that hangs while the spinner holds its flag and
# passes once it is gone, so its first attempt times out beside the spinner and its retry is green.
if command -v timeout >/dev/null 2>&1; then
  rec_repo
  export HV_FLAG="$tmp/cn-spinner"; rm -f "$HV_FLAG" "$HV_FLAG.done" "$HV_FLAG.hung"
  printf '#!/usr/bin/env bash\n: > "$HV_FLAG"\ni=0; while [ ! -f "$HV_FLAG.hung" ] && [ "$i" -lt 600 ]; do sleep 0.1; i=$((i + 1)); done\nsleep 3\nrm -f "$HV_FLAG"\n: > "$HV_FLAG.done"\n' > "$REC_T/fx/spin.sh"
  printf '#!/usr/bin/env bash\nwhile [ ! -f "$HV_FLAG" ] && [ ! -f "$HV_FLAG.done" ]; do sleep 0.1; done\nif [ -f "$HV_FLAG" ]; then : > "$HV_FLAG.hung"; sleep 60; fi\nexit 0\n' > "$REC_T/fx/contended.sh"
  rec_legs '[ {"name": "spinner", "argv": ["bash", "fx/spin.sh"]}, {"name": "contended", "argv": ["bash", "fx/contended.sh"], "ceiling": 2} ]'
  rc=$(rec_run GATE_FULL=1)
  d=$(rec_dir)
  if grep -q '^GATE ok    contended  (retried after timeout)$' "$REC_OUT"; then
    awk -F'\t' 'NF == 8 && ($8 == "unknown" || $8 ~ /^[0-9]+$/) { f = 1 } END { exit !f }' "$d/1.retry.leg" 2>/dev/null \
      && ok "AC12 the serial retry's row holds eight fields with a census verdict in the eighth" \
      || { nope "AC12 the retry row is not eight fields with a census verdict"; cat -A "$d/1.retry.leg" 2>/dev/null | sed 's/^/      /'; }
  else
    nope "AC12 control: the contended leg did not pass on its serial retry, so no retry row was graded"; grep '^GATE\|^gates' "$REC_OUT" | sed 's/^/      /'
  fi
  unset HV_FLAG
  rec_done
else
  skipped "AC12 no runnable timeout here, so no ceiling fires and the retry row went UNEXERCISED"
fi

# --- TOOL-aSparedSpawn-3 AC5, AC6: a leg the ledger has no seconds for dispatches by its prior -----
# AC5: no ledger and a kit-dir ceiling-evidence.txt at three different maxima, so the header's
# dispatch key lists the legs largest first, not in manifest order. AC6: a ledger row outranks the
# evidence for its leg, and a leg with neither sorts by its ceiling over the median
# ceiling-to-reading ratio (20/1, 50/5 and 30/3 give 10, so a 40 s ceiling reads 4), never as zero.
rec_repo
printf '# fixture\na\t1.0\t1\ta\t2026-10-12\trunner\nb\t5.0\t1\ta\t2026-10-12\trunner\nc\t3.0\t1\ta\t2026-10-12\trunner\n' \
  > "$REC_T/${PFX}${KIT}/ceiling-evidence.txt"
rec_legs '[ {"name": "a", "argv": ["bash", "fx/a.sh"]}, {"name": "b", "argv": ["bash", "fx/a.sh"]}, {"name": "c", "argv": ["bash", "fx/a.sh"]} ]'
rc=$(rec_run GATE_FULL=1)
pr_got=$(awk -F'\t' '$1 == "dispatch" { print $2 }' "$(rec_dir)/header" 2>/dev/null)
[ "$pr_got" = "1 2 0" ] && ok "AC5 with no ledger the evidence orders dispatch largest first" \
  || nope "AC5 the dispatch key reads '$pr_got', wanted '1 2 0' (b, c, a)"
rec_legs '[ {"name": "a", "argv": ["bash", "fx/a.sh"], "ceiling": 20}, {"name": "b", "argv": ["bash", "fx/a.sh"], "ceiling": 50},
  {"name": "c", "argv": ["bash", "fx/a.sh"], "ceiling": 30}, {"name": "d", "argv": ["bash", "fx/a.sh"], "ceiling": 40} ]'
printf 'a\t10.0\tok\t-\t0\n' > "$REC_GD/gate-ledger.tsv"
rc=$(rec_run GATE_FULL=1)
pr_got=$(awk -F'\t' '$1 == "dispatch" { print $2 }' "$(rec_dir)/header" 2>/dev/null)
[ "$pr_got" = "0 1 3 2" ] && ok "AC6 the ledger places its leg, and a ceiling-only leg sorts by its scaled ceiling" \
  || nope "AC6 the dispatch key reads '$pr_got', wanted '0 1 3 2' (a by the ledger, b, d by 40/10, c)"
rec_done
# `derive_foreign`, SLICED out of the runner, over a census of one `unknown` and one `2` inside the
# window; the zeros-only and unknown-only controls are what stop a constant answer passing. The
# fourth census holds its one sample 15 s BEFORE the leg starts, inside the three-period reach at a
# 10 s period, which is the sample a short leg with no sample of its own depends on.
awk '/^derive_foreign\(\) \{/,/^}/' "$RUNNER" > "$tmp/cn-derive.sh"
cn_got=$( RUNDIR="$tmp/cn-rec"; CENSUS_EVERY=10; mkdir -p "$RUNDIR"; . "$tmp/cn-derive.sh"
  printf '1000\tunknown\t\n1010\t2\t7:fx/a.sh\n' > "$RUNDIR/census"; derive_foreign 1005000000000 1030000000000; printf '%s ' "$FOREIGN"
  printf '1000\t0\t\n1010\t0\t\n' > "$RUNDIR/census"; derive_foreign 1005000000000 1030000000000; printf '%s ' "$FOREIGN"
  printf '1000\tunknown\t\n1010\t0\t\n' > "$RUNDIR/census"; derive_foreign 1005000000000 1030000000000; printf '%s ' "$FOREIGN"
  printf '1000\t2\t7:fx/a.sh\n' > "$RUNDIR/census"; derive_foreign 1015000000000 1016000000000; printf '%s' "$FOREIGN" )
[ "$cn_got" = "2 0 unknown 2" ] \
  && ok "AC12 derive_foreign stamps 2 over an unknown and a 2, 0 over zeros, unknown over an unknown and a 0, and reaches back three periods" \
  || nope "AC12 derive_foreign read '$cn_got' for (unknown+2, zeros, unknown+0, a sample 15 s before the leg), want '2 0 unknown 2'"
# TOOL-aNamedWedge-2 V3: `measure_foreign`, SLICED out of the runner, leaves `$WORK/census.ps` present
# and EMPTY after a read, since a `ps -ef` line can carry a credential: with the real `ps` that is the
# truncation after the awk, and with the `ps` that never answers the one on the `unknown` path. The
# file is removed before each call, so a call that never ran reads absent, not empty.
awk '/^(read_ps_table|measure_foreign)\(\) \{/,/^}/' "$RUNNER" > "$tmp/cn-measure.sh"
mkdir -p "$tmp/cn-work"; printf 'fx/none.sh\n' > "$tmp/cn-work/tokens"
for cn_s in real sleep; do
  rm -f "$tmp/cn-work/census.ps"
  cn_got=$( WORK="$tmp/cn-work"; CENSUS_TOKENS="$tmp/cn-work/tokens"
    [ "$cn_s" = sleep ] && PATH="$cn_pd/ps-sleep:$PATH"; . "$tmp/cn-measure.sh"; measure_foreign )
  [ "$cn_s" = sleep ] && [ -s "$tmp/ps-sleep.pids" ] && kill -9 $(<"$tmp/ps-sleep.pids") 2>/dev/null
  [ -f "$tmp/cn-work/census.ps" ] && [ ! -s "$tmp/cn-work/census.ps" ] \
    && ok "V3 with a ps that is $cn_s, measure_foreign leaves census.ps present and empty" \
    || nope "V3 with a ps that is $cn_s, census.ps after the read is '$(wc -c < "$tmp/cn-work/census.ps" 2>&1)' bytes, its line '$cn_got'"
done
# TOOL-dSteadyBar-12 M2: the bound on `ps` outlives the shell that waits on it. Three callers at once,
# each stopped inside the bound: TERM and KILL to its pid alone, as `remove_census_watcher` and an
# operator stop one, and TERM to its whole group, as `timeout` stops a bar. The group case's stub
# ignores TERM, since the signal would otherwise end the stub itself and the arm would pass over a
# function that lost its `trap` line. Each caller must have died of its signal while its `ps` lived.
for cn_s in TERM KILL group; do
  mkdir -p "$tmp/cn-stop-$cn_s"
  cn_deaf=""; [ "$cn_s" = group ] && { cn_deaf=1; set -m; }
  env WORK="$tmp/cn-stop-$cn_s" CENSUS_TOKENS="$tmp/cn-work/tokens" CN_PS_SELF="$cn_pd/cn-stop-$cn_s/self" CN_PS_DEAF="$cn_deaf" PATH="$cn_pd/ps-sleep:$PATH" \
    bash -c '. "$1"; measure_foreign' _ "$tmp/cn-measure.sh" >/dev/null 2>&1 &
  printf '%s\n' "$!" > "$tmp/cn-stop-$cn_s/caller"
  set +m
done
for cn_s in TERM KILL group; do
  i=0; while [ ! -s "$tmp/cn-stop-$cn_s/self" ] && [ "$i" -lt 80 ]; do sleep 0.1; i=$((i + 1)); done
  cn_p=$(<"$tmp/cn-stop-$cn_s/caller")
  kill -0 "$(<"$tmp/cn-stop-$cn_s/self")" 2>/dev/null && : > "$tmp/cn-stop-$cn_s/was-alive"
  case "$cn_s" in group) kill -TERM -- "-$cn_p" ;; *) kill "-$cn_s" "$cn_p" ;; esac 2>/dev/null
  wait "$cn_p" 2>/dev/null; printf '%s\n' "$?" > "$tmp/cn-stop-$cn_s/rc"
done
sleep 11
for cn_s in TERM KILL group; do
  cn_rc=$(<"$tmp/cn-stop-$cn_s/rc")
  [ "$cn_rc" -gt 128 ] && [ -f "$tmp/cn-stop-$cn_s/was-alive" ] && check_ps_gone "$tmp/cn-stop-$cn_s/self" \
    && ok "the census's ps is gone after its bound though its caller was stopped ($cn_s)" \
    || nope "the census's ps outlived a caller stopped inside the bound ($cn_s, rc=$cn_rc): $CN_LEFT"
done
[ -s "$tmp/ps-sleep.pids" ] && kill -9 $(<"$tmp/ps-sleep.pids") 2>/dev/null

# TOOL-dTimedGlance-1: every other `ps` read of the runner, by its caller, under a `ps` that never answers,
# one that fails after its rows, and the real one. The `/proc` table is hidden from the slice, because a host
# that has one never asks `ps`; the block after this one holds that path. All cases run at once, each over process groups of its own.
# The `unset` is taken only from the line under its function's closing brace, so a deleted one and a moved
# one are both missing here, and the steady cases, which start with PS_BREACHED exported, then red.
awk '/^(read_ps_table|scan_descendants|remove_descendants|scan_group|remove_group_residue|run_leg_reap|run_outstanding_reap|arm_wall|check_residue_gone|print_process_rows|read_process_rows)\(\) \{/,/^}/; /^GATE_REAP_BOUND=/
  /^read_ps_table\(\) \{/ {b=1} b && /^}/ {e=NR; b=0} e && NR==e+1 && /^unset PS_BREACHED$/' "$RUNNER" | sed 's#"/proc/$$/pgid"#"/proc/none/pgid"#' > "$tmp/tg-fns.sh"
# Runs one caller over three live process groups and writes what it answered to <dir>/got, in a bash of its own.
run_tg_case() { # <functions> <case> <dir>
d=$3 WORK=$3/work CEILINGS_LIVE=0 PROCMON_OK=0 WALL=1 WALL_ARMED=0 GATE_REAP_BOUND=120 ROOT=$3
export TMPDIR="$d"; mkdir -p "$WORK"; . "$1"; set -m
for n in 1 2 3; do bash -c 'sleep 90 & echo $! > "$1"; wait' _ "$d/kid.$n" & echo $! > "$d/root.$n"; done
set +m; disown -a
# Each kid is waited for until it RUNS its `sleep`: MSYS neither lists nor kills a pid between its fork and
# its exec, so a kid caught there outlived a kill on a loaded host. A host with no /proc waits for the pid.
for n in 1 2 3; do
  until a0=""; [ -s "$d/kid.$n" ] && { [ ! -r "/proc/$$/cmdline" ] || { read -rd '' a0 < "/proc/$(<"$d/kid.$n")/cmdline"; [ "${a0##*/}" = sleep ]; }; } 2>/dev/null; do sleep 0.1; done
done
r=$(<"$d/root.1")
# Prints the numbers of the named processes still alive, or none.
check_alive() { local f a=""; for f in "$d/$1".*; do kill -0 "$(<"$f")" 2>/dev/null && a="$a${f##*.}"; done; printf '%s' "${a:-none}"; }
case "$2" in
  walk)     remove_descendants "$r" 2> "$d/said" ;;
  dead)     kill -9 "$r"; while kill -0 "$r" 2>/dev/null; do sleep 0.1; done; remove_descendants "$r" 2> "$d/said" ;;
  group)    scan_group "$r" > "$d/said"; rc=$? ;;
  residue)  remove_group_residue "$r" 2> "$d/said" >/dev/null ;;
  live)     echo "$r" > "$WORK/1.pid"; echo "$r" > "$WORK/1.tpid"; check_residue_gone 1 ""; rc=$?; echo "$RESIDUE" > "$d/said" ;;
  worker)   echo "$r" > "$WORK/1.pid"; check_residue_gone 1 ""; rc=$?; echo "$RESIDUE" > "$d/said" ;;
  clean)    echo "$r" > "$WORK/1.tpid"; kill -9 "$r" "$(<"$d/kid.1")"; sleep 0.3
            check_residue_gone 1 ""; rc=$?; echo "$RESIDUE" > "$d/said" ;;
  teardown) for n in 1 2 3; do cp "$d/root.$n" "$WORK/$n.pid"; done; run_outstanding_reap 2> "$d/said" ;;
  wall)     for n in 1 2 3; do cp "$d/root.$n" "$WORK/$n.pid"; done; arm_wall 2> "$d/said"
            while kill -0 "$WALL_PID" 2>/dev/null; do sleep 0.1; done ;;
esac
sleep 0.3
said=other; read -r line < "$d/said"
case " $line " in
  "  ") said=silent ;;
  *"did not answer"*" already gone "*"its descendants are unknown"*) said=gone ;;
  *"did not answer"*) said=unknown$(grep -c 'did not answer' "$d/said") ;;
  *" $(<"$d/kid.1") "*) said=listed ;;
esac
asked=0; [ -s "$CN_PS_SELF" ] && asked=$(grep -c . "$CN_PS_SELF")
echo "rc=${rc:-0} roots=$(check_alive root) kids=$(check_alive kid) asked=$asked said=$said" > "$d/got"
}; export -f run_tg_case
# `ps-steady` is the real `ps`, asked again when a signal ended it. The MSYS `ps` has no `-o`, so there the same
# four columns come from its `-e`, whose row may open with a state letter. `ps-lastfail` prints that and fails.
mkdir -p "$tmp/ps-steady" "$tmp/ps-lastfail"
{ printf '#!/bin/sh\np="%s"\n' "$(command -v ps)"; cat <<'PS'
"$p" "$@" > "$CN_PS_SELF.out" 2>/dev/null || {
  for t in 1 2 3; do "$p" -e > "$CN_PS_SELF.out" 2>/dev/null; rc=$?; [ "$rc" -gt 127 ] || break; done
  [ "$rc" = 0 ] || exit "$rc"
  exec awk 'NR == 1 { print "UID PID PPID PGID"; next } { o = ($1 ~ /^[0-9]+$/) ? 0 : 1; print 0, $(1 + o), $(2 + o), $(3 + o) }' "$CN_PS_SELF.out"
}
cat "$CN_PS_SELF.out"
PS
} > "$tmp/ps-steady/ps"
printf '#!/bin/sh\n"%s" "$@"\nexit 1\n' "$cn_pd/ps-steady/ps" > "$tmp/ps-lastfail/ps"
chmod +x "$tmp/ps-steady/ps" "$tmp/ps-lastfail/ps"
tg_all="lastfail:walk lastfail:dead lastfail:group lastfail:worker lastfail:clean"
for tg_c in walk group residue live worker clean teardown wall; do tg_all="sleep:$tg_c steady:$tg_c $tg_all"; done
for tg_k in $tg_all; do
  tg_d="$cn_pd/tg-${tg_k/:/-}"; mkdir -p "$tg_d"
  tg_b=""; [ "${tg_k%:*}" = steady ] && tg_b=PS_BREACHED=1   # which the runner's own `unset` must undo
  env $tg_b CN_PS_SELF="$tg_d/self" PATH="$cn_pd/ps-${tg_k%:*}:$PATH" bash -c 'run_tg_case "$@"' _ "$tmp/tg-fns.sh" "${tg_k#*:}" "$tg_d" >/dev/null 2>&1 & echo "$!" > "$tg_d/pid"
done; export -nf run_tg_case
read_tg_want() { # <stub>:<case> -> TG_WANT, what that caller answers
  case "$1" in
    sleep:walk)                  TG_WANT="rc=0 roots=23 kids=123 asked=1 said=unknown1" ;;
    lastfail:walk)               TG_WANT="rc=0 roots=23 kids=123 asked=0 said=unknown1" ;;
    lastfail:dead)               TG_WANT="rc=0 roots=23 kids=123 asked=0 said=gone" ;;
    lastfail:worker)             TG_WANT="rc=1 roots=123 kids=123 asked=0 said=unknown1" ;;
    sleep:group)                 TG_WANT="rc=3 roots=123 kids=123 asked=1 said=silent" ;;
    lastfail:group)              TG_WANT="rc=3 roots=123 kids=123 asked=0 said=silent" ;;
    sleep:residue)               TG_WANT="rc=0 roots=123 kids=123 asked=1 said=unknown1" ;;
    sleep:live|sleep:worker)     TG_WANT="rc=1 roots=123 kids=123 asked=1 said=unknown1" ;;
    sleep:clean)                 TG_WANT="rc=1 roots=23 kids=23 asked=1 said=unknown1" ;;
    lastfail:clean)              TG_WANT="rc=1 roots=23 kids=23 asked=0 said=unknown1" ;;
    sleep:teardown|sleep:wall)   TG_WANT="rc=0 roots=none kids=123 asked=1 said=unknown3" ;;
    steady:group)                TG_WANT="rc=0 roots=123 kids=123 asked=0 said=listed" ;;
    steady:live|steady:worker)   TG_WANT="rc=1 roots=123 kids=123 asked=0 said=listed" ;;
    steady:teardown|steady:wall) TG_WANT="rc=0 roots=none kids=none asked=0 said=silent" ;;
    *)                           TG_WANT="rc=0 roots=23 kids=23 asked=0 said=silent" ;;
  esac
}
i=0
for tg_k in $tg_all; do
  tg_d="$tmp/tg-${tg_k/:/-}"; read_tg_want "$tg_k"; CN_LEFT=""
  while [ ! -s "$tg_d/got" ] && [ "$i" -lt 600 ]; do sleep 0.1; i=$((i + 1)); done
  tg_got="nothing inside the wait"; [ -s "$tg_d/got" ] && tg_got=$(<"$tg_d/got")
  case "$tg_k" in sleep:*) check_ps_gone "$tg_d/self" ;; esac
  [ "$tg_got" = "$TG_WANT" ] && [ -z "$CN_LEFT" ] \
    && ok "a process table read, stub and caller $tg_k, answers $TG_WANT" \
    || nope "a process table read, stub and caller $tg_k, answers '$tg_got', want '$TG_WANT'${CN_LEFT:+; its ps: $CN_LEFT}"
  for tg_f in "$tg_d"/pid "$tg_d"/root.* "$tg_d"/kid.* "$tg_d"/self; do [ -s "$tg_f" ] && kill -9 $(<"$tg_f") 2>/dev/null; done
done
[ -s "$tmp/ps-sleep.pids" ] && kill -9 $(<"$tmp/ps-sleep.pids") 2>/dev/null

# --- TOOL-aLeashedReaper-1 AC1: the runner's own listings answer beside a `ps` that never returns ----
# The process helpers, SLICED out of the runner, over a tree this arm starts, with the hanging `ps` first
# on the path. A host whose `/proc` names no group lists through `ps` by design, so it is a counted skip.
awk '/^(read_ps_table|print_process_rows|read_process_rows|scan_descendants|remove_descendants|scan_group|check_residue_gone)\(\) \{/,/^}/' "$RUNNER" > "$tmp/lr-fns.sh"
if [ -r "/proc/$$/pgid" ] && timeout -k 1s 10 true >/dev/null 2>&1; then
  timeout 120 bash -c 'echo $$ > "$1"; sleep 100; :' _ "$tmp/lr-kid" & lr_g=$!
  for ((lr_i = 0; lr_i < 100; lr_i++)); do [ -s "$tmp/lr-kid" ] && break; sleep 0.1; done
  read -r lr_kid < "$tmp/lr-kid"
  mkdir -p "$tmp/lr-work"; printf '%s' "$lr_g" > "$tmp/lr-work/0.pid"
  PATH="$cn_pd/ps-sleep:$PATH" WORK="$tmp/lr-work" timeout -k 1s 20 bash -c '. "$1"; check_residue_gone 0; echo "$RESIDUE" > "$2"' _ "$tmp/lr-fns.sh" "$tmp/lr-out"; lr_rc=$?
  lr_got=" $(<"$tmp/lr-out") "
  [ "$lr_rc" = 0 ] && [[ $lr_got == *" $lr_g "* && $lr_got == *" $lr_kid "* ]] \
    && ok "aLR1-AC1 ...and check_residue_gone returns with the live worker and its child" \
    || nope "aLR1-AC1 check_residue_gone exited $lr_rc (124: it hung) and named '$lr_got', want $lr_g and $lr_kid"
  PATH="$cn_pd/ps-sleep:$PATH" timeout -k 1s 20 bash -c '. "$1"; scan_group "$2" > "$3"; remove_descendants "$2"' _ "$tmp/lr-fns.sh" "$lr_g" "$tmp/lr-out"; lr_rc=$?
  lr_got=" $(<"$tmp/lr-out")"; sleep 1
  [ "$lr_rc" = 0 ] && [[ $lr_got == *" $lr_g "* && $lr_got == *" $lr_kid "* ]] \
    && ok "aLR1-AC1 with a ps that never returns, scan_group lists the group and the walk returns" \
    || nope "aLR1-AC1 the sliced listings exited $lr_rc (124: they hung) and listed '$lr_got', want $lr_g and $lr_kid"
  kill -0 "$lr_kid" 2>/dev/null \
    && { nope "aLR1-AC1 the walked tree still holds $lr_kid"; kill -9 "$lr_kid" 2>/dev/null; } \
    || ok "aLR1-AC1 ...and the walked tree is gone"
  wait "$lr_g" 2>/dev/null
else
  skipped "aLR1-AC1 this /proc names no process group, or no timeout runs, so the listings were not run beside a hanging ps"
  skipped "aLR1-AC1 ...nor was the walked tree looked at"
  skipped "aLR1-AC1 ...nor was check_residue_gone"
fi
# --- TOOL-aLeashedReaper-1 AC2: one start record per leg start, written before an unbounded leg runs ---
# `free` declares no ceiling and exits 0 only where its own record is already there.
rec_repo
printf '#!/usr/bin/env bash\nread -r id < .git/gate-run/current || [ -n "$id" ]\n[ -s ".git/gate-run/$id/1.start" ]\n' > "$REC_T/fx/free.sh"
rec_legs '[ {"name": "bound", "argv": ["bash", "fx/a.sh"], "ceiling": 20}, {"name": "free", "argv": ["bash", "fx/free.sh"]} ]'
rc=$(rec_run GATE_FULL=1 CLAUDE_CODE_SESSION_ID=lr-ses)
d=$(rec_dir); lr_0=""; lr_1=""; IFS= read -r lr_0 < "$d/0.start"; IFS= read -r lr_1 < "$d/1.start"
if timeout -k 1s 10 true >/dev/null 2>&1; then
  [[ $lr_0 =~ ^[0-9]+$'\t'[0-9]{10}$'\t'20$'\t'lr-ses$'\t'attended$ ]] \
    && ok "aLR1-AC2 a bounded leg's start record holds its group, start, limit, session and cause" \
    || nope "aLR1-AC2 the bounded leg's start record reads '$lr_0'"
else
  skipped "aLR1-AC2 no timeout runs here, so no leg leads a group"
fi
[ "$rc" = 0 ] && [[ $lr_1 =~ ^-$'\t'[0-9]{10}$'\t'0$'\t'lr-ses$'\t'attended$ ]] \
  && ok "aLR1-AC2 an unbounded leg finds its own record, group '-' and limit 0, while it runs" \
  || nope "aLR1-AC2 rc=$rc, and the unbounded leg's start record reads '$lr_1'"
rec_done
# --- TOOL-aLeashedReaper-1 AC6: the residue call is bounded, and a verb that hangs is one NOTE -------
# `run_own_residue`, SLICED out with its bound lowered, over a verb whose own child holds its output open, one
# that exits 1, and none.
awk '/^run_own_residue\(\) \{/,/^}/' "$RUNNER" | sed 's/-k 5s 30 /-k 1s 2 /' > "$tmp/lr-block.sh"
run_lr_residue() { # -> lr_rc, lr_got
  ( WORK=$tmp; PROCMON_REAP="$tmp/lr-pm/reap.py"; CEILINGS_LIVE=1; PYBIN=$DC_PY; RUN_CAUSE=attended; . "$tmp/lr-block.sh"; run_own_residue ) > "$tmp/lr-out" 2>&1; lr_rc=$?
  lr_got=$(<"$tmp/lr-out")
}
mkdir -p "$tmp/lr-pm"
printf 'import subprocess, sys, time\nsubprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])\ntime.sleep(30)\n' > "$tmp/lr-pm/tether.py"
lr_t=$SECONDS; run_lr_residue; lr_t=$((SECONDS - lr_t))
[ "$lr_rc" = 0 ] && [ "$lr_t" -lt 15 ] && [[ $lr_got == "run-gates: NOTE - "*"did not finish"* && $lr_got != *$'\n'* ]] \
  && ok "aLR1-AC6 a residue verb that hangs is ended at its bound, one NOTE, and the bar goes on" \
  || nope "aLR1-AC6 the call exited $lr_rc after ${lr_t}s and printed '$lr_got'"
printf 'raise SystemExit(1)\n' > "$tmp/lr-pm/tether.py"; run_lr_residue
[ "$lr_rc" = 0 ] && [[ $lr_got == "run-gates: NOTE - "*"did not finish (exit 1)"* && $lr_got != *$'\n'* ]] \
  && ok "aLR1-AC6 a residue verb that refuses is one NOTE naming its exit" \
  || nope "aLR1-AC6 a verb that exits 1 gave $lr_rc and printed '$lr_got'"
rm -f "$tmp/lr-pm/tether.py"; run_lr_residue
[ "$lr_rc:$lr_got" = 0: ] && ok "aLR1-AC6 a kit with no tether.py prints nothing" \
  || nope "aLR1-AC6 an absent verb gave $lr_rc and printed '$lr_got'"

# --- AC14: neither the turnstile ticker nor the census sampler outlives the bar --------------------
# The DEFAULT TTL on purpose: its ticker sleeps a sixth of it, so a ticker the exit does not stop is
# still alive when this looks. The snapshot is taken to a file first, so the pattern grep reads is
# not on the command line the snapshot lists.
rec_repo
rc=$(rec_run GATE_FULL=1 GATE_TURNSTILE=1 GATE_CENSUS_EVERY=60)
sleep 2
ps -ef > "$tmp/cn-ps.txt" 2>/dev/null
cn_left=$(grep -F -- "${REC_T##*/}/$KIT_REL/run-gates.sh" "$tmp/cn-ps.txt")
# THE CONTROL: the bar HELD the turnstile, so it started a ticker, and an absence below is a verdict.
cn_held=$(awk -F'\t' '$1 == "queued_from" { print $2 }' "$(rec_dir)/header" 2>/dev/null)
if [ ! -s "$tmp/cn-ps.txt" ]; then
  skipped "AC14 ps -ef printed nothing here, so a lingering ticker went UNSEEN"
elif [ "$cn_held" != held ]; then
  nope "AC14 control: the bar's turnstile reads '$cn_held', not held, so no ticker started and the absence below would grade nothing"
elif [ -z "$cn_left" ]; then
  ok "AC14 no process naming the finished bar's runner path remains (rc=$rc)"
else
  nope "AC14 the finished bar left processes the next bar's census would count as foreign:"; printf '%s\n' "$cn_left" | cut -c1-160 | sed 's/^/      /'
fi
rec_done

# --- S2's override refusal: a period that is not a positive integer is announced and not used -----
# AC5 shows a valid override is honoured (four samples in a 15 s leg cannot come from 60 s); this is
# the other branch, which no criterion reads: one NOTE naming the value, and the header keeping 60.
rec_repo
rc=$(rec_run GATE_FULL=1 GATE_CENSUS_EVERY=abc)
[ "$(grep -c "run-gates: NOTE - GATE_CENSUS_EVERY='abc'" "$REC_OUT")" = 1 ] \
  && [ "$(awk -F'\t' '$1 == "census_every" { print $2 }' "$(rec_dir)/header" 2>/dev/null)" = 60 ] \
  && ok "S2 a GATE_CENSUS_EVERY that is not a positive integer prints one NOTE and the run samples every 60 s" \
  || { nope "S2 an invalid GATE_CENSUS_EVERY was not announced once, or the header does not keep 60 (rc=$rc)"; grep 'NOTE' "$REC_OUT" | sed 's/^/      /'; }
rec_done
rm -f "$REC_OUT"

# =================================================================================================
# REUSE A PROVEN GREEN (the reuse unit, then TOOL-aSparedSpawn-13). Every arm drives the real runner in
# its own scratch repo, for the reason the record arms above give: these have to make trees dirty and
# re-run over a cache.
#
# EVERY POSITIVE ARM CARRIES ITS CONTROL. "Nothing was reused" is the state a cold cache, a broken
# key and a correct refusal all produce, so an arm that only checks for the absence of the reuse verb
# passes on all three. Each one below therefore also proves that reuse WOULD have fired.
#
# NO ARM HERE SETS GATE_FULL, because under GATE_FULL nothing is reused (S8). Every guarded leg still
# runs: the base is an empty tree, which every guard reads as changed, and GATE_BASE is no input of an
# undeclared leg's key. The sample is 0 unless an arm draws, so a count of reused legs is exact.

ru_repo() {   # -> RU_T, RU_GD, RU_E (an empty-tree base), RU_C2 (a second base with an empty tree)
  RU_T=$(mktemp -d)
  mkdir -p "$RU_T/${PFX}${KIT}" "$RU_T/${PFX}${LIB}" "$RU_T/fx" "$RU_T/ga" "$RU_T/gb"
  # pass_legs.py computes the guarded and path keys these arms grade (TOOL-aLoweredFloor-12 S5).
  cp "$ROOT/${PFX}${KIT}/run-gates.sh" "$ROOT/${PFX}${KIT}/gate-fingerprint.sh" \
     "$ROOT/${PFX}${KIT}/gate-profiles.txt" "$ROOT/${PFX}${KIT}/pass_legs.py" "$RU_T/${PFX}${KIT}/" || return 1
  cp "$ROOT/${LIB_DIR}/resolve-python.sh" "$RU_T/${PFX}${LIB}/" 2>/dev/null || true
  ( cd "$RU_T" && git init -q --template= -b main . ) >/dev/null 2>&1 || return 1
  printf '#!/usr/bin/env bash\necho a\nexit 0\n' > "$RU_T/fx/a.sh"
  printf '#!/usr/bin/env bash\necho b\nexit 0\n' > "$RU_T/fx/b.sh"
  echo x > "$RU_T/ga/f"; echo y > "$RU_T/gb/f"; echo o > "$RU_T/other"
  printf '__pycache__/\n' > "$RU_T/.gitignore"   # the proof verbs some arms run here write bytecode, which is no dirt
  printf '%s\n' '[' \
    '  {"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"]},' \
    '  {"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"]}' \
    ']' > "$RU_T/${PFX}gate-legs.json"
  ( cd "$RU_T" && git add -A && git commit -qm seed ) >/dev/null 2>&1 || return 1
  ( cd "$RU_T" && git remote add origin "$RU_T.origin.git" && git update-ref refs/remotes/origin/main HEAD \
      && git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main ) >/dev/null 2>&1
  RU_GD="$RU_T/.git"
  RU_E=$(git -C "$RU_T" hash-object -w -t tree /dev/null)
  RU_C2=$(git -C "$RU_T" commit-tree "$RU_E" -m alt)
}
write_ru_legs() { # rows... -> the manifest, committed
  { printf '[\n'; local first=1 r; for r in "$@"; do [ "$first" = 1 ] || printf ',\n'; printf '  %s' "$r"; first=0; done; printf '\n]\n'; } \
    > "$RU_T/${PFX}gate-legs.json"
  ( cd "$RU_T" && git add -A && git commit -qm legs ) >/dev/null 2>&1
}
ru_run() { ( cd "$RU_T" && env -u GATE_FULL -u GATE_REUSE -u GATE_REUSE_PUSH -u GATE_REUSE_LINEAGE -u GATE_REUSE_DAY -u GATE_LEGS \
    -u FLIP GATE_BASE="$RU_E" GATE_REUSE_SAMPLE=0 "$@" bash $KIT_REL/run-gates.sh >"$REC_OUT" 2>&1; echo $? ); }
ru_done() { rm -rf "$RU_T" "$RU_T.origin.git"; }
read_ru_rundir() { local c=""; IFS= read -r c < "$RU_GD/gate-run/current" 2>/dev/null; printf '%s' "$RU_GD/gate-run/$c"; }
read_ru_key() { awk -F'\t' -v n="$1" '$1 == n { print $7; exit }' "$(read_ru_rundir)"/[0-9]*.leg 2>/dev/null; }
measure_ru_entries() { find "$RU_GD/gate-cache" -mindepth 2 -type f 2>/dev/null | grep -c .; }
# seed_cache_ok <git dir> <run dir> — an `ok` entry under every executed leg's key in that record: a
# DIRTY tree's run writes none (S4), so an arm about what a dirty tree's key holds plants its own.
seed_cache_ok() {
  local f k
  for f in "$2"/[0-9]*.leg; do
    [ -f "$f" ] || continue
    k=$(cut -f7 "$f"); [ "${#k}" -ge 3 ] || continue
    mkdir -p "$1/gate-cache/${k:0:2}" && printf 'ok\t0\tplanted\t-\t0\n' > "$1/gate-cache/${k:0:2}/$k"
  done
}

REC_OUT=${REC_OUT:-$(mktemp)}

ru_repo || { echo "evidence-test: cannot build a reuse scratch"; exit 2; }
ru_run >/dev/null
ru_run GATE_REUSE=1 >/dev/null
[ "$(grep -c '^GATE reuse ' "$REC_OUT")" = 2 ] \
  && ok "with GATE_REUSE set, an unchanged tree reuses every pure leg" \
  || { nope "reuse did not fire on an unchanged tree"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
grep -qE 'reused\)' "$REC_OUT" && ok "the verdict line reports a non-zero reused count" \
                               || nope "the verdict does not name the reused count"
ru_done

# THE OPT-IN DEFAULT, with the precondition that makes the arm mean something. An advisory input may
# cause LESS work only on a run that is not authoritative. An authoritative run reuses only a `remote`
# or `history` leg, at the exact pushed sha and observed tip, and is then scoped: that is the hook's own
# GATE_REUSE_PUSH, never GATE_REUSE, so this arm first proves the entries WOULD have matched, then
# proves an unset GATE_REUSE used none of them.
ru_repo
ru_run >/dev/null
ru_run GATE_REUSE=1 >/dev/null
[ "$(grep -c '^GATE reuse ' "$REC_OUT")" = 2 ] \
  && ok "precondition: those cache entries WOULD match this run's keys" \
  || nope "the entries do not match, so the opt-in arm below would pass by finding nothing"
ru_run >/dev/null
ru_a=$(grep -E '^GATE ' "$REC_OUT")
grep -q '^GATE reuse ' "$REC_OUT" && nope "a leg was reused with GATE_REUSE unset — the default leaked" \
                                  || ok "no leg is reused with GATE_REUSE unset"
rm -rf "$RU_GD/gate-cache"; ru_run >/dev/null
ru_b=$(grep -E '^GATE ' "$REC_OUT")
[ "$ru_a" = "$ru_b" ] && ok "stdout with a matching cache is byte-identical to the same tree with no cache" \
                      || nope "stdout differs from the cache-removed control — something advisory reached the default path"
ru_done

# A CHANGE INSIDE ONE GUARD, and its control: the arm has to show the OTHER leg still reusing, or a
# runner that simply stopped reusing altogether passes it.
ru_repo
ru_run >/dev/null
echo moved > "$RU_T/ga/f"; ( cd "$RU_T" && git add -A && git commit -qm move ) >/dev/null 2>&1
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE ok    pa' "$REC_OUT" && ok "a leg whose guarded input moved is NOT reused" \
                                    || nope "a leg was reused although a file inside its guard changed"
grep -q '^GATE reuse pb' "$REC_OUT" && ok "control: the untouched leg on the same run WAS reused" \
                                    || nope "no leg reused on that run, so the arm above proves nothing"
ru_done

# A LEGACY IMPURE LEG IS NEVER REUSED (AC10). Fixture-declared: this tree's own corpus is not the
# subject, and a harness that ships must not assert which of an adopter's legs read a remote.
ru_repo
write_ru_legs '{"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"], "impure": "reads a remote"}' \
        '{"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"]}'
ru_run >/dev/null
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE ok    pa' "$REC_OUT" && ok "AC10 a leg declared impure executes even on a byte-identical tree" \
                                    || nope "AC10 an impure leg was reused"
grep -q '^GATE reuse pb' "$REC_OUT" && ok "AC10 control: a pure sibling WAS reused on that same run" \
                                    || nope "AC10 nothing was reused, so the impure arm proves nothing"
ru_done

# A RED LEG IS NEVER REUSABLE, and writes no entry (AC5): the cache holds only verdicts a leg earned.
ru_repo
printf '#!/usr/bin/env bash\necho boom\nexit 3\n' > "$RU_T/fx/a.sh"
( cd "$RU_T" && git add -A && git commit -qm red ) >/dev/null 2>&1
ru_run >/dev/null
ru_k=$(read_ru_key pa)
[ -n "$ru_k" ] && [ ! -e "$RU_GD/gate-cache/${ru_k:0:2}/$ru_k" ] && ok "AC5 a red leg writes no cache entry" \
  || nope "AC5 the red leg's key '$ru_k' has an entry"
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE FAIL  pa' "$REC_OUT" && ok "a leg whose last run was a failure runs again" \
                                    || nope "a red leg was reused"
grep -q '^GATE reuse pb' "$REC_OUT" && ok "control: the green sibling WAS reused on that run" \
                                    || nope "nothing was reused, so the red arm proves nothing"
ru_done

# OPT-IN REUSE DEFEATS THE FULL-GREEN STAMP (AC8). This is the join the push boundary rests on: a stamp
# must never describe a run that copied a verdict no full run earned. The `lineage` mode, whose reuses
# a full run on a clean tree did earn, is the one exception, and its arms follow the profiler's below.
ru_repo
ru_run >/dev/null
[ -f "$RU_GD/gate-full-green" ] && ok "control: the earning run stamped a full green" \
                                || nope "the earning run did not stamp, so the arm below proves nothing"
grep -q $'^reused\t0$' "$RU_GD/gate-full-green" 2>/dev/null && ok "S8 the full green carries reused 0" \
                                                           || nope "S8 the full green carries no reused 0"
rm -f "$RU_GD/gate-full-green"
ru_run GATE_REUSE=1 >/dev/null
[ -f "$RU_GD/gate-full-green" ] && nope "AC8 a run that reused legs stamped a full green" \
                               || ok "AC8 a run that reused ANY leg does not stamp a full green"
# ...and under GATE_FULL nothing is reused at all, whatever else is set.
ru_run GATE_REUSE=1 GATE_FULL=1 >/dev/null
grep -q '^GATE reuse ' "$REC_OUT" && nope "AC8 GATE_FULL with GATE_REUSE reused a leg" \
                                  || ok "AC8 GATE_FULL with GATE_REUSE reuses nothing"
grep -q 'GATE_FULL is set, so nothing is reused' "$REC_OUT" && ok "AC8 the run says why" || nope "AC8 no line says GATE_FULL withheld reuse"
ru_run GATE_REUSE=1 >/dev/null
[ "$(grep -c '^GATE reuse ' "$REC_OUT")" = 2 ] && ok "AC8 control: without GATE_FULL the same entries are reused" \
                                               || nope "AC8 control reused nothing, so the arm above proves nothing"
ru_done

# THE KEY TAKES WHAT A DIRTY GUARDED FILE HOLDS (TOOL-aSparedSpawn-1). A porcelain line reads ` M ga/f`
# after the first unstaged edit and after the second, so a key built from it hands the second edit the
# green the first one earned. A dirty tree writes no entry (S4), so the first edit's keys are planted.
ru_repo
echo e1 > "$RU_T/ga/f"
ru_run >/dev/null
seed_cache_ok "$RU_GD" "$(read_ru_rundir)"
echo e2 > "$RU_T/ga/f"
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE ok    pa' "$REC_OUT" && ok "AC1 a second unstaged edit to a guarded file is NOT reused" \
                                    || nope "AC1 a guarded leg was reused across two different unstaged edits — the key read the status line"
grep -q '^GATE reuse pb' "$REC_OUT" && ok "AC1 control: the untouched leg on that dirty tree WAS reused" \
                                    || nope "AC1 nothing was reused on the dirty tree, so the arm above proves nothing"
ru_done

# A FILE INSIDE A NEW UNTRACKED DIRECTORY. The default status mode reports `?? ga/new/` before and after
# its content changes, so only a walk with `--untracked-files=all` sees the edit.
ru_repo
ru_run >/dev/null
mkdir -p "$RU_T/ga/new"; echo n1 > "$RU_T/ga/new/f"
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE ok    pa' "$REC_OUT" && ok "AC2 a new untracked file under a guard runs its leg" \
                                    || nope "AC2 a leg was reused although an untracked file appeared under its guard"
seed_cache_ok "$RU_GD" "$(read_ru_rundir)"
echo n2 > "$RU_T/ga/new/f"
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE ok    pa' "$REC_OUT" && ok "AC2 changing that untracked file's content runs the leg again" \
                                    || nope "AC2 a leg was reused after a file inside an untracked directory changed — the walk collapsed the directory"
grep -q '^GATE reuse pb' "$REC_OUT" && ok "AC2 control: the sibling leg WAS reused on that run" \
                                    || nope "AC2 nothing was reused, so the arm above proves nothing"
ru_done

# THE FINGERPRINT'S WORKING-TREE FORM, which IS the unguarded leg's key, sees the same file.
ru_repo
fp_w=$( cd "$RU_T" && bash "$KIT_REL/gate-fingerprint.sh" ); fp_h=$( cd "$RU_T" && bash "$KIT_REL/gate-fingerprint.sh" HEAD )
[ -n "$fp_w" ] && [ "$fp_w" = "$fp_h" ] && ok "AC3 on a clean tree the working-tree form equals the HEAD form" \
                                       || nope "AC3 the clean-tree working-tree form '$fp_w' is not the HEAD form '$fp_h'"
mkdir -p "$RU_T/ud"; echo u1 > "$RU_T/ud/f"
fp_1=$( cd "$RU_T" && bash "$KIT_REL/gate-fingerprint.sh" )
echo u2 > "$RU_T/ud/f"
fp_2=$( cd "$RU_T" && bash "$KIT_REL/gate-fingerprint.sh" )
[ -n "$fp_1" ] && [ "$fp_1" != "$fp_w" ] && ok "AC3 control: a file in a new untracked directory moves the digest off the clean one" \
                                         || nope "AC3 the untracked file did not move the digest, so the comparison below grades nothing"
[ -n "$fp_2" ] && [ "$fp_1" != "$fp_2" ] && ok "AC3 changing that file's content changes the working-tree digest" \
                                         || nope "AC3 the digest did not move when a file inside an untracked directory changed — the walk collapsed the directory"
ru_done

# THE ENVIRONMENT IS IN THE KEY, and GATE_REUSE is not: the first reuse arm above is the second half.
ru_repo
ru_run PYTHONUTF8=1 >/dev/null
ru_run GATE_REUSE=1 PYTHONUTF8=0 >/dev/null
grep -q '^GATE reuse ' "$REC_OUT" && nope "AC4 a leg was reused across a PYTHONUTF8 change — the digest omits the environment" \
                                  || ok "AC4 runs that differ only in PYTHONUTF8 reuse no leg"
ru_run GATE_REUSE=1 PYTHONUTF8=0 >/dev/null
[ "$(grep -c '^GATE reuse ' "$REC_OUT")" = 2 ] && ok "AC4 control: the same environment again reuses every pure leg" \
                                               || nope "AC4 a repeat under one environment reused nothing, so the arm above proves nothing"
ru_done

# REUSE_SCHEMA IS IN THE KEY. The control runs AFTER the miss, and the miss is what earns its entries:
# the missing run executed on a clean tree, so it wrote them under the staged schema. The edited copy
# is COMMITTED, because ru_repo tracks it and a run on a dirty tree writes no entry; HEAD is no input of
# an undeclared leg's key, so the commit is not what makes the miss miss.
ru_repo
ru_run >/dev/null
sed -i 's/^REUSE_SCHEMA=.*/REUSE_SCHEMA=staged/' "$RU_T/${PFX}${KIT}/run-gates.sh"
( cd "$RU_T" && git add -A && git commit -qm schema ) >/dev/null 2>&1
grep -q '^REUSE_SCHEMA=staged$' "$RU_T/${PFX}${KIT}/run-gates.sh" && ok "AC5 the staged schema value is in the runner copy" \
                                                                  || nope "AC5 the runner copy carries no REUSE_SCHEMA line to change"
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE reuse ' "$REC_OUT" && nope "AC5 a leg was reused across a REUSE_SCHEMA change — the constant is not in the key" \
                                  || ok "AC5 a changed REUSE_SCHEMA reuses no leg"
ru_run GATE_REUSE=1 >/dev/null
[ "$(grep -c '^GATE reuse ' "$REC_OUT")" = 2 ] && ok "AC5 control: the edited runner copy again reuses every pure leg" \
                                               || nope "AC5 a repeat under the edited runner reused nothing, so the arm above proves nothing"
ru_done

# A RE-SAVE WITH IDENTICAL BYTES IS THE SAME INPUT: a content key fires on a dirty tree.
ru_repo
echo e1 > "$RU_T/ga/f"
ru_run >/dev/null
seed_cache_ok "$RU_GD" "$(read_ru_rundir)"
sleep 1; touch "$RU_T/ga/f"
ru_run GATE_REUSE=1 >/dev/null
[ "$(grep -c '^GATE reuse ' "$REC_OUT")" = 2 ] && ok "AC6 a dirty guarded file re-saved with identical bytes reuses both legs" \
                                               || { nope "AC6 a touch with identical bytes stopped reuse — the key reads mtime or status churn"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
ru_done

# ---- THE READ CLASSES (TOOL-aSparedSpawn-13 S2). Each arm moves ONE thing a class names and shows the
# declaring leg executing while the undeclared sibling, on that same run, is reused.
ru_repo
write_ru_legs '{"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"]}' \
        '{"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"], "reads": {"base": "fixture"}}'
ru_run >/dev/null
ru_run GATE_REUSE=1 GATE_BASE="$RU_C2" >/dev/null
grep -q '^GATE ok    pb' "$REC_OUT" && ok "AC1 a leg declaring base executes when only GATE_BASE moved" \
                                    || nope "AC1 the base leg was reused across another base"
grep -q '^GATE reuse pa' "$REC_OUT" && ok "AC1 a leg declaring no class is reused across that base" \
                                    || nope "AC1 the undeclared leg executed: BASE still enters every key"
ru_done

ru_repo
write_ru_legs '{"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"]}' \
        '{"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"], "reads": {"history": "fixture"}}'
ru_run >/dev/null
echo o2 > "$RU_T/other"; ( cd "$RU_T" && git commit -qam other ) >/dev/null 2>&1
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE ok    pb' "$REC_OUT" && ok "AC2 a leg declaring history executes after a commit off every guard" \
                                    || nope "AC2 the history leg was reused across a commit"
grep -q '^GATE reuse pa' "$REC_OUT" && ok "AC2 the undeclared guarded leg is reused across that commit" \
                                    || nope "AC2 the undeclared leg executed, so the arm above proves nothing"
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE reuse pb' "$REC_OUT" && ok "AC2 at the same HEAD the history leg is reused" \
                                    || nope "AC2 the history leg executed again at an unmoved HEAD"
ru_done

ru_repo
write_ru_legs '{"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"]}' \
        '{"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"], "reads": {"clock": "fixture"}}'
ru_run GATE_REUSE_DAY=5 >/dev/null
ru_run GATE_REUSE=1 GATE_REUSE_DAY=6 >/dev/null
grep -q '^GATE ok    pb' "$REC_OUT" && ok "AC3 a leg declaring clock executes on another pinned day" \
                                    || nope "AC3 the clock leg was reused across days"
grep -q '^GATE reuse pa' "$REC_OUT" && ok "AC3 control: the undeclared leg is reused on that day" \
                                    || nope "AC3 the undeclared leg executed: the day enters every key"
ru_done

# AC4: THE CACHE IS THE CLONE'S, so a fresh worktree reuses what another worktree earned.
ru_repo
ru_run >/dev/null
git -C "$RU_T" worktree add -q "$RU_T.wt" -b wtb >/dev/null 2>&1
( cd "$RU_T.wt" && env -u GATE_FULL -u GATE_REUSE_PUSH -u GATE_REUSE_DAY -u GATE_LEGS GATE_BASE="$RU_E" GATE_REUSE=1 \
    GATE_REUSE_SAMPLE=0 bash $KIT_REL/run-gates.sh >"$REC_OUT" 2>&1 )
[ "$(grep -c '^GATE reuse ' "$REC_OUT")" = 2 ] && ok "AC4 a fresh worktree of the clone reuses the first worktree's legs" \
                                               || { nope "AC4 the fresh worktree executed them"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
git -C "$RU_T" worktree remove --force "$RU_T.wt" >/dev/null 2>&1; rm -rf "$RU_T.wt"
ru_done

# AC5: a dirty tree writes no entry; a reused leg rewrites only its reuse count, the sixth field, from 0
# to 1 (TOOL-aSparedSpawn-16 S11), so the verdict, seconds, run id, HEAD and epoch stay the earner's.
ru_repo
ru_run >/dev/null
ru_n=$(measure_ru_entries); ru_k=$(read_ru_key pa); ru_m=""; { IFS= read -r ru_m < "$RU_GD/gate-cache/${ru_k:0:2}/$ru_k"; } 2>/dev/null
[ "$ru_n" = 2 ] && ok "AC5 control: the clean green run wrote one entry per leg" || nope "AC5 the clean run wrote $ru_n entries"
echo dirt > "$RU_T/gb/new"
ru_run GATE_BASE="$RU_C2" >/dev/null
[ "$(measure_ru_entries)" = "$ru_n" ] && ok "AC5 a run on a dirty tree writes no entry" || nope "AC5 the dirty run wrote $(( $(measure_ru_entries) - ru_n )) entries"
rm -f "$RU_T/gb/new"; sleep 1
ru_run GATE_REUSE=1 >/dev/null
ru_m2=""; { IFS= read -r ru_m2 < "$RU_GD/gate-cache/${ru_k:0:2}/$ru_k"; } 2>/dev/null
grep -q '^GATE reuse pa' "$REC_OUT" && [ "$ru_m2" = "${ru_m%$'\t'*}"$'\t'1 ] \
  && ok "AC5 a reused leg rewrites only its count, 0 to 1" || nope "AC5 the reused leg's entry changed beyond its count, or it was not reused"
ru_done

# AC6: THE SAMPLE CATCHES A WRONG ENTRY. `pa` reads FLIP, which no key holds, so its cached `ok` is
# wrong once FLIP is set; at rate 1 the sample draws it.
ru_repo
write_ru_legs '{"name": "pa", "argv": ["bash", "-c", "[ -z \"${FLIP:-}\" ]"], "guard": ["ga/"]}' \
        '{"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"]}'
ru_run >/dev/null
ru_rc=$(ru_run GATE_REUSE=1 GATE_REUSE_SAMPLE=1 FLIP=1); ru_k=$(read_ru_key pa)
[ "$ru_rc" != 0 ] && ok "AC6 a sampled leg that reds against its cached ok reds the run (rc=$ru_rc)" || nope "AC6 the run was green"
grep -qxF "cache disagreement · pa · $ru_k" "$REC_OUT" && ok "AC6 it prints cache disagreement · pa · <key>" \
  || nope "AC6 no disagreement line names pa and its key"
[ ! -e "$RU_GD/gate-cache/${ru_k:0:2}/$ru_k" ] && ok "AC6 the disagreeing entry is erased" || nope "AC6 the entry survived"
ru_run >/dev/null
[ -e "$RU_GD/gate-cache/${ru_k:0:2}/$ru_k" ] && ok "AC6 precondition: a clean green run earns the same key again" \
  || nope "AC6 the entry was not re-earned, so the arm below proves nothing"
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE ok    pa' "$REC_OUT" && ok "AC6 the quarantined leg executes although its key matches" \
                                    || nope "AC6 the quarantined leg was reused"
grep -q '^GATE reuse pb' "$REC_OUT" && ok "AC6 control: its sibling is reused on that run" || nope "AC6 nothing was reused"
ru_done

# ...and RED THEN GREEN is `nondeterministic`, which quarantines too.
ru_repo
ru_nd="$RU_T.nd"
write_ru_legs "{\"name\": \"pa\", \"argv\": [\"bash\", \"-c\", \"if [ -e '$ru_nd' ]; then rm -f '$ru_nd'; exit 0; fi; : > '$ru_nd'; exit 1\"], \"guard\": [\"ga/\"]}" \
        '{"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"]}'
: > "$ru_nd"; ru_run >/dev/null
rm -f "$ru_nd"; ru_rc=$(ru_run GATE_REUSE=1 GATE_REUSE_SAMPLE=1)
[ "$ru_rc" != 0 ] && grep -qxF "nondeterministic · pa" "$REC_OUT" && ok "AC6 red then green prints nondeterministic · pa and reds the run" \
  || nope "AC6 no nondeterministic line, or the run was green (rc=$ru_rc)"
ls "$RU_GD/gate-cache"/quarantine.* >/dev/null 2>&1 && ok "AC6 the nondeterministic leg is quarantined" || nope "AC6 no quarantine file"
# TOOL-aSparedSpawn-16 AC17: the `log:` pointer the red run records keeps naming the attempt that redded
# it; the sample's green second look, which ran after the pointer was taken, does not overwrite it.
ru_lf=$(sed -n 's/^    log: //p' "$RU_GD/gate-last-failure.txt" 2>/dev/null | head -1); ru_l1=""
case "$ru_lf" in ''|/*|?:/*) ;; *) ru_lf="$RU_T/$ru_lf" ;; esac   # the runner names it from the repository root
[ -n "$ru_lf" ] && { IFS= read -r ru_l1 < "$ru_lf"; } 2>/dev/null
[ "$ru_l1" = "# run-gates | leg pa | exit 1" ] && ok "16-AC17 the log: file the red run names opens with the failing attempt's exit 1" \
  || nope "16-AC17 the log: file '$ru_lf' opens with '$ru_l1', not the failing attempt"
rm -f "$ru_nd"
ru_done

# AC7: A LEG REUSED ON 10 RUNS IN A ROW EXECUTES ON THE NEXT, whatever the sample drew (here: nothing).
# The count is the entry's sixth field (TOOL-aSparedSpawn-16 S11), so the arm sets that field to 10. The
# key is read from the earning run's record: a reused leg writes no row there.
ru_repo
ru_run >/dev/null; ru_k=$(read_ru_key pa)
ru_run GATE_REUSE=1 >/dev/null
[ "$(cut -f6 "$RU_GD/gate-cache/${ru_k:0:2}/$ru_k" 2>/dev/null)" = 1 ] && ok "AC7 precondition: a reuse moves pa's entry count to 1" \
  || nope "AC7 pa's entry carries no count of 1 after one reuse"
for ru_f in "$RU_GD"/gate-cache/??/*; do awk -F'\t' -v OFS='\t' '{ $6 = 10; print }' "$ru_f" > "$ru_f.n" && mv -f "$ru_f.n" "$ru_f"; done
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE reuse ' "$REC_OUT" && nope "AC7 a leg was reused an eleventh time" || ok "AC7 a leg reused on 10 runs executes on the next"
grep -q 'pa was reused on 10 runs in a row, so it executes' "$REC_OUT" && ok "AC7 the run says why" || nope "AC7 no line names the age bound"
ru_nz=""; for ru_f in "$RU_GD"/gate-cache/??/*; do [ "$(cut -f6 "$ru_f")" = 0 ] || ru_nz+=" ${ru_f##*/}"; done
[ -z "$ru_nz" ] && ok "AC7 executing resets the count in a fresh entry" || nope "AC7 counts not reset:$ru_nz"
ru_done

# TOOL-aSparedSpawn-16 AC12: THE COUNT IS PER KEY. pa's entry under K1 stands at 9; pa then executes under
# K2, a dirty tree's key, which writes no entry; back on K1 it is reused a tenth time, and the next K1 run
# executes it. The per-name `age.*` file this replaced was reset by the K2 execution, so K1 kept reusing.
ru_repo
ru_run >/dev/null; ru_k=$(read_ru_key pa); ru_e="$RU_GD/gate-cache/${ru_k:0:2}/$ru_k"
[ -e "$ru_e" ] && awk -F'\t' -v OFS='\t' '{ $6 = 9; print }' "$ru_e" > "$ru_e.n" && mv -f "$ru_e.n" "$ru_e"
echo k2 > "$RU_T/ga/k2"
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE ok    pa' "$REC_OUT" && ok "16-AC12 precondition: pa executes under the dirty tree's key K2" \
  || nope "16-AC12 pa did not execute under K2, so the arm below proves nothing"
rm -f "$RU_T/ga/k2"
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE reuse pa' "$REC_OUT" && ok "16-AC12 back on K1, pa is reused a tenth time" || nope "16-AC12 pa was not reused on K1 after the K2 execution"
ru_run GATE_REUSE=1 >/dev/null
grep -q 'pa was reused on 10 runs in a row, so it executes' "$REC_OUT" \
  && ok "16-AC12 the K2 execution left K1's count alone, so the next K1 run executes pa with the age line" \
  || nope "16-AC12 pa was not aged on K1: an execution under another key reset its count"
ru_done

# TOOL-aSparedSpawn-17 AC1: AN AGED EXECUTION THAT REDS against its cached `ok` erases the entry and
# quarantines the leg, as a sampled one does. `pa` reads FLIP, which no key holds; the sample is 0, so
# only the age bound draws it. Before the fix the stale `ok` survived with its age reset.
ru_repo
write_ru_legs '{"name": "pa", "argv": ["bash", "-c", "[ -z \"${FLIP:-}\" ]"], "guard": ["ga/"]}' \
        '{"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"]}'
# The key comes from the earning run's record, since a reused leg writes no row (TOOL-aSparedSpawn-16),
# and the age is the entry's sixth field (its S11), set to 10.
ru_run >/dev/null; ru_k=$(read_ru_key pa)
ru_run GATE_REUSE=1 >/dev/null
[ "${#ru_k}" -ge 3 ] && [ -f "$RU_GD/gate-cache/${ru_k:0:2}/$ru_k" ] && ok "17-AC1 precondition: pa's key holds an entry before the aged run" \
  || nope "17-AC1 pa's key '$ru_k' holds no entry, so the arm below proves nothing"
for ru_f in "$RU_GD"/gate-cache/??/*; do awk -F'\t' -v OFS='\t' '{ $6 = 10; print }' "$ru_f" > "$ru_f.n" && mv -f "$ru_f.n" "$ru_f"; done
ru_rc=$(ru_run GATE_REUSE=1 FLIP=1)
[ "$ru_rc" != 0 ] && grep -q 'pa was reused on 10 runs in a row, so it executes' "$REC_OUT" \
  && ok "17-AC1 the age bound executed pa and its red reds the run (rc=$ru_rc)" || nope "17-AC1 pa was not aged into a red run (rc=$ru_rc)"
grep -qxF "cache disagreement · pa · $ru_k" "$REC_OUT" && ok "17-AC1 the aged red prints cache disagreement · pa · <key>" \
  || nope "17-AC1 no disagreement line names pa and its key after an aged red"
[ ! -e "$RU_GD/gate-cache/${ru_k:0:2}/$ru_k" ] && ok "17-AC1 the stale entry is erased" || nope "17-AC1 the stale ok survived an aged red"
ls "$RU_GD/gate-cache"/quarantine.* >/dev/null 2>&1 && ok "17-AC1 the aged leg is quarantined" || nope "17-AC1 no quarantine file"
ru_done

# TOOL-aSparedSpawn-17 AC2: A PLAIN BAR'S RED does the same, with no GATE_REUSE at all. The clean green
# run after it earns the key again, so the reuse run's `GATE ok` is the quarantine's, not a cold cache's.
ru_repo
write_ru_legs '{"name": "pa", "argv": ["bash", "-c", "[ -z \"${FLIP:-}\" ]"], "guard": ["ga/"]}' \
        '{"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"]}'
ru_run >/dev/null; ru_k=$(read_ru_key pa)
[ -e "$RU_GD/gate-cache/${ru_k:0:2}/$ru_k" ] && ok "17-AC2 precondition: pa's key holds an ok before the plain red" \
  || nope "17-AC2 pa's key '$ru_k' holds no entry, so the arm below proves nothing"
ru_rc=$(ru_run FLIP=1)
grep -qxF "cache disagreement · pa · $ru_k" "$REC_OUT" && ok "17-AC2 a plain bar's red prints cache disagreement · pa · <key> (rc=$ru_rc)" \
  || nope "17-AC2 no disagreement line after a plain bar's red (rc=$ru_rc)"
[ ! -e "$RU_GD/gate-cache/${ru_k:0:2}/$ru_k" ] && ok "17-AC2 the stale entry is erased" || nope "17-AC2 the stale ok survived a plain bar's red"
ls "$RU_GD/gate-cache"/quarantine.* >/dev/null 2>&1 && ok "17-AC2 the leg is quarantined" || nope "17-AC2 no quarantine file"
ru_run >/dev/null
[ -e "$RU_GD/gate-cache/${ru_k:0:2}/$ru_k" ] && ok "17-AC2 precondition: a clean green run earns the same key again" \
  || nope "17-AC2 the entry was not re-earned, so the arm below proves nothing"
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE ok    pa' "$REC_OUT" && ok "17-AC2 the next reuse run executes pa" || nope "17-AC2 the quarantined leg was reused"
grep -q '^GATE reuse pb' "$REC_OUT" && ok "17-AC2 control: its sibling is reused on that run" || nope "17-AC2 nothing was reused"
ru_done

# AC9: THE PRUNE at run end erases an entry older than 30 days and keeps a younger one.
ru_repo
ru_run >/dev/null
mkdir -p "$RU_GD/gate-cache/zz"
printf 'ok\t1\tx\ty\t1\n' > "$RU_GD/gate-cache/zz/zzold"; printf 'ok\t1\tx\ty\t1\n' > "$RU_GD/gate-cache/zz/zzyoung"
touch -d '31 days ago' "$RU_GD/gate-cache/zz/zzold"; touch -d '29 days ago' "$RU_GD/gate-cache/zz/zzyoung"
ru_run GATE_REUSE=1 >/dev/null
[ ! -e "$RU_GD/gate-cache/zz/zzold" ] && ok "AC9 an entry dated 31 days back is erased" || nope "AC9 the 31-day entry survived"
[ -e "$RU_GD/gate-cache/zz/zzyoung" ] && ok "AC9 an entry dated 29 days back remains" || nope "AC9 the 29-day entry was erased"
ru_done

# AC10 AND THE REMOTE CLASS. A `remote` leg is keyed on the advertisement, so a new head on the remote
# moves its key, and a legacy `impure` leg's with it; an undeclared leg's key does not move.
ru_repo
git init -q --template= --bare "$RU_T.origin.git" >/dev/null 2>&1
git -C "$RU_T" push -q origin main >/dev/null 2>&1
write_ru_legs '{"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"]}' \
        '{"name": "pr", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"], "reads": {"remote": "fixture"}}' \
        '{"name": "pi", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"], "impure": "fixture"}'
git -C "$RU_T" push -q origin main >/dev/null 2>&1
ru_run >/dev/null
ru_ki=$(read_ru_key pi)
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE reuse pr' "$REC_OUT" && ok "S9 a remote leg is reused while the remote advertises what it was keyed on" \
                                    || nope "S9 the remote leg executed on an unmoved remote"
git -C "$RU_T" push -q origin HEAD:refs/heads/elsewhere >/dev/null 2>&1
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE ok    pr' "$REC_OUT" && ok "S2 a new remote head runs the remote leg again" || nope "S2 the remote leg was reused across a new head"
[ "$(read_ru_key pi)" != "$ru_ki" ] && ok "AC10 a legacy impure leg's key moves with the remote, as a remote leg's" \
                                || nope "AC10 the legacy impure leg's key did not move"
grep -q '^GATE reuse pa' "$REC_OUT" && ok "AC10 control: the undeclared leg is reused across the new head, so its key did not move" \
                                    || nope "AC10 the undeclared leg executed: the remote entered a key that declares no class"

# S10, the runner's half: under GATE_REUSE_PUSH only a remote or history leg is reused, at the exact
# pushed sha and tip, and the run's record says push and is never full.
ru_head=$(git -C "$RU_T" rev-parse HEAD)
git -C "$RU_T" ls-remote --heads origin > "$RU_T.adv" 2>/dev/null
ru_tip=$(awk -F'\t' '$2 == "refs/heads/main" { print $1 }' "$RU_T.adv")
ru_dig=$(git -C "$RU_T" hash-object --stdin < "$RU_T.adv")
rm -f "$RU_GD/gate-full-green"
ru_run GATE_REUSE_PUSH="$ru_head $ru_tip $ru_dig" >/dev/null
grep -q '^GATE reuse pr' "$REC_OUT" && ok "AC12 at the exact sha and tip a remote leg is reused at the push" \
                                    || nope "AC12 the remote leg executed at the exact sha and tip"
grep -q '^GATE ok    pa' "$REC_OUT" && ok "AC12 a leg declaring neither class executes at the push" \
                                    || nope "AC12 a leg declaring neither class was reused at the push"
ru_hd=$(read_ru_rundir)
[ "$(awk -F'\t' '$1 == "reuse" { print $2 }' "$ru_hd/header")|$(awk -F'\t' '$1 == "full" { print $2 }' "$ru_hd/header")" = "push|" ] \
  && [ "$(awk -F'\t' '$1 == "reused" { print $2 }' "$ru_hd/verdict")" -gt 0 ] 2>/dev/null \
  && ok "AC13 the run record reads reuse push, no full, and a reused count above 0" || nope "AC13 the run record does not say so"
[ ! -f "$RU_GD/gate-full-green" ] && ok "AC14 the reusing push run stamps no gate-full-green" || nope "AC14 a full green was stamped"
ru_run GATE_REUSE_PUSH="$ru_head 0000000000000000000000000000000000000000 $ru_dig" >/dev/null
grep -q '^GATE ok    pr' "$REC_OUT" && ok "AC12 a moved tip runs the remote leg" || nope "AC12 a moved tip still reused"
ru_run GATE_REUSE_PUSH="$RU_C2 $ru_tip $ru_dig" >/dev/null
grep -q '^GATE reuse ' "$REC_OUT" && nope "AC12 a pushed sha that is not HEAD reused a leg" || ok "AC12 a pushed sha that is not HEAD reuses nothing"
echo moved > "$RU_T/gb/f"; ( cd "$RU_T" && git commit -qam moved ) >/dev/null 2>&1
ru_run GATE_REUSE_PUSH="$(git -C "$RU_T" rev-parse HEAD) $ru_tip $ru_dig" >/dev/null
grep -q '^GATE ok    pr' "$REC_OUT" && ok "AC12 a changed guarded input runs the remote leg" || nope "AC12 a changed input still reused"
# TOOL-aSparedSpawn-33 AC5 and S3: the file `GATE_REUSE_DIGEST_ENV` names, the caller's environment the
# hook restores, is read by the `push` mode's digest alone. The env mode runs FIRST, while the cache
# holds entries under this shell's digest only: a runner that read the altered lines there would find
# no entry and execute, so a reuse here is the file ignored.
ru_vhead=$(git -C "$RU_T" rev-parse HEAD)
printf 'env PATH=/nowhere\nenv GATE_ALTERED=1\n' > "$RU_T.view"
ru_run GATE_REUSE_PUSH="$ru_vhead $ru_tip $ru_dig" >/dev/null
grep -q '^GATE reuse pr' "$REC_OUT" && ok "TOOL-aSparedSpawn-33 control: with no view file the push mode reuses pr on this shell's digest" \
                                    || nope "TOOL-aSparedSpawn-33 control: the push mode with no view file executed pr"
ru_run GATE_REUSE=1 GATE_REUSE_DIGEST_ENV="$RU_T.view" >/dev/null
grep -q '^GATE reuse pa' "$REC_OUT" && ok "TOOL-aSparedSpawn-33 AC5 the env mode ignores a view file of altered lines and reuses the plain entry" \
                                    || nope "TOOL-aSparedSpawn-33 AC5 the env mode read the view file"
ru_run GATE_REUSE_PUSH="$ru_vhead $ru_tip $ru_dig" GATE_REUSE_DIGEST_ENV="$RU_T.view" >/dev/null
grep -q '^GATE ok    pr' "$REC_OUT" && ! grep -q '^GATE reuse' "$REC_OUT" \
  && ok "TOOL-aSparedSpawn-33 S3 the push mode keys on the view file: its altered lines execute pr" \
  || nope "TOOL-aSparedSpawn-33 S3 the push mode ignored the view file"
ru_run GATE_REUSE_PUSH="$ru_vhead $ru_tip $ru_dig" GATE_REUSE_DIGEST_ENV="$RU_T.missing" >/dev/null
grep -q 'could not be measured (the toolchain digest), so nothing is reused or cached this run' "$REC_OUT" \
  && ! grep -q '^GATE reuse' "$REC_OUT" \
  && ok "TOOL-aSparedSpawn-33 S3 a view file that cannot be read fails the digest, says so, and reuses nothing" \
  || nope "TOOL-aSparedSpawn-33 S3 a missing view file did not fail the digest"
rm -f "$RU_T.view"
rm -f "$RU_T.adv"
ru_done

# THE PROFILER STILL SEES A REUSED LEG. Without this the new verb is dropped by that tool's verdict
# grammar and the bar is under-counted in silence — the same class as a leg that stops being
# collected.
if [ -f "$ROOT/${PFX}${KIT}/profile_bar.py" ]; then
  ru_repo
  cp "$ROOT/${PFX}${KIT}/profile_bar.py" "$RU_T/${PFX}${KIT}/"
  ru_run >/dev/null
  ru_out=$( cd "$RU_T" && "$DC_PY" $KIT_REL/profile_bar.py --width 2 2>&1 )
  # Matched on the word the tool uses for a REFUSAL, not on 'executed leg' — which appears in its
  # ordinary success line ('across N executed leg(s)') and made this arm fail on a healthy run.
  if printf '%s' "$ru_out" | grep -qi 'refus'; then
    nope "the profiler refused on the earning run, so its reuse grammar cannot be reached here"
    printf '%s
' "$ru_out" | tail -3 | sed 's/^/      /'
  else
    ok "control: the profiler records a run of this fixture without refusing"
  fi
  ru_done
else
  ok "no profiler ships beside the runner here, so its reuse grammar is not gradeable (stated)"
fi

# =================================================================================================
# LINEAGE REUSE (TOOL-aFrugalTurnstile-4). `GATE_FULL=1 GATE_REUSE_LINEAGE=1` reuses only a row that a
# FULL run on a CLEAN tree earned, under this run's key, at an ancestor of HEAD, and a run whose every
# reuse is of that kind may still stamp. The manifest blob is no term since TOOL-aLoweredFloor-3: arms
# K1 to K8 below pin the key's row, entry-point and read-class terms in its place. The scratch is ru_repo's plus an unguarded leg `pu`, which
# writes the three reuse knobs it sees into the git dir, and a `pb` that stays red until `gb/f` says fixed.
# RE-STAGED BY TOOL-aSparedSpawn-32 S10: the mode is asked for by `GATE_REUSE_LINEAGE`, and the opt-in
# control below runs the cache's `env` mode, the opt-in store since TOOL-aSparedSpawn-13.
# EVERY REFUSAL ARM CARRIES ITS CONTROL: `check_lin_control` runs no bar; `pa`'s saved ledger row must
# carry, in field 4, the input key the lineage run computed. Without that, a key that never matched
# would pass the refusal arm as well as the lineage term it names.
build_lin_repo() {
  ru_repo || return 1
  printf '#!/usr/bin/env bash\ngrep -q fixed gb/f\n' > "$RU_T/fx/b.sh"
  printf '#!/usr/bin/env bash\nprintf "%%s|%%s|%%s" "${GATE_REUSE-unset}" "${GATE_REUSE_PUSH-unset}" "${GATE_REUSE_LINEAGE-unset}" > .git/reuse-leak\n' > "$RU_T/fx/u.sh"
  echo broken > "$RU_T/gb/f"
  printf '%s\n' '[' \
    '  {"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"]},' \
    '  {"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"]},' \
    '  {"name": "pu", "argv": ["bash", "fx/u.sh"]}' \
    ']' > "$RU_T/${PFX}gate-legs.json"
  ( cd "$RU_T" && git add -A && git commit -qm lineage && git update-ref refs/remotes/origin/main HEAD ) >/dev/null 2>&1
}
write_lin_fix() { echo fixed > "$RU_T/gb/f"; ( cd "$RU_T" && git add -A && git commit -qm fix ) >/dev/null 2>&1; }
read_lin_header() { awk -F'\t' -v k="$1" '$1 == k { print $2 }' "$RU_GD/gate-run/$(cat "$RU_GD/gate-run/current" 2>/dev/null)/header" 2>/dev/null; }
read_lin_stamp() { awk -F'\t' '$1 == "reused" { print $2 }' "$RU_GD/gate-full-green" 2>/dev/null; }
# check_lin_control <AC label> — prove the refusal is the named term's, not a key that never matched:
# pa's saved row (field 4, the input key) equals the key the lineage run computed. Not the cache's env
# mode, which runs without GATE_FULL, a key input, so its key never equals a full bar's.
#
# check_lin_control <label> <leg> (TOOL-aLoweredFloor-3) — the form for an arm whose refusal IS the key
# term, where the refused leg's key moved by design and a reused leg writes no leg record to read a key
# from: <leg>'s `GATE reuse` line in the lineage run just taken. Key equality is a lineage term, so that
# line says the mode was matching saved keys in that run, and the refusal beside it is the moved key's.
check_lin_control() {
  local led run
  if [ -n "${2:-}" ]; then
    grep -q "^GATE reuse $2  " "$REC_OUT" \
      && ok "$1 control: $2 was reused in that run, so the mode matched a saved key and the refusal is the moved key's" \
      || nope "$1 control: $2 was not reused in that run, so the refusal above proves nothing"
    return
  fi
  led=$(awk -F'\t' '$1 == "pa" { print $4; exit }' "$tmp/ru.led" 2>/dev/null); run=$(read_ru_key pa)
  [ -n "$led" ] && [ "$led" != - ] && [ "$led" = "$run" ] \
    && ok "$1 control: pa's saved row carries the key the lineage run computed, so the key matched" \
    || nope "$1 control: pa's saved row keys '$led' and the lineage run '$run', so the refusal above proves nothing"
}

# AC1, AC2, AC8 and AC6 share one scratch: the red full run, the fix, the lineage run, the opt-in run.
build_lin_repo || { echo "evidence-test: cannot build the lineage scratch"; exit 2; }
ru_run GATE_FULL=1 >/dev/null
ru_bad=$(awk -F'\t' -v r="$(read_lin_header run_id)" -v m="$(read_lin_header manifest_blob)" -v h="$(cd "$RU_T" && git rev-parse HEAD)" \
  'NF != 9 || $6 != r || $7 != "1" || $8 != m || $9 != h' "$RU_GD/gate-ledger.tsv" 2>/dev/null)
[ "$(grep -c . "$RU_GD/gate-ledger.tsv" 2>/dev/null)" = 3 ] && [ -n "$(read_lin_header run_id)" ] && [ -z "$ru_bad" ] \
  && ok "AC1 a full run on a clean tree writes nine-field rows naming its run, full 1, its manifest_blob and its head" \
  || { nope "AC1 the ledger rows do not carry the run, full, manifest_blob and head fields"; cat -A "$RU_GD/gate-ledger.tsv" 2>/dev/null | sed 's/^/      /'; }
write_lin_fix; rm -f "$RU_GD/gate-full-green"
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 >/dev/null
grep -q '^GATE reuse pa  ' "$REC_OUT" && grep -q '^GATE ok    pb$' "$REC_OUT" && grep -q '^GATE ok    pu$' "$REC_OUT" \
  && [ "$(read_lin_stamp)" = 1 ] \
  && ok "AC2 after a red full run and a fix, a lineage run reuses pa, runs pb and pu, and stamps reused 1" \
  || { nope "AC2 the lineage run after a fix did not reuse pa alone and stamp reused 1 (stamp '$(read_lin_stamp)')"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
[ "$(cat "$RU_GD/reuse-leak" 2>/dev/null)" = "unset|unset|unset" ] && [ "$(read_lin_header reuse)" = lineage ] \
  && ok "AC8 a leg never inherits a reuse knob, and the header records reuse lineage" \
  || nope "AC8 the leg saw '$(cat "$RU_GD/reuse-leak" 2>/dev/null)' and the header reuse reads '$(read_lin_header reuse)'"
grep -q $'^reused_cache\t0$' "$RU_GD/gate-full-green" 2>/dev/null \
  && ok "TOOL-aSparedSpawn-32 S8 the lineage stamp records reused_cache 0 beside reused 1" \
  || nope "TOOL-aSparedSpawn-32 S8 the lineage stamp carries no reused_cache 0"
rm -f "$RU_GD/gate-full-green"
# The earning bar: only a bar without GATE_FULL, a key input, writes an entry under the env mode's key.
# A plain bar on a clean tree stamps a full green too (the AC8 control above), removed before the opt-in run.
ru_run >/dev/null; rm -f "$RU_GD/gate-full-green"
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE reuse pa  ' "$REC_OUT" && [ ! -f "$RU_GD/gate-full-green" ] \
  && ok "AC6 the opt-in mode, the cache's env mode since TOOL-aSparedSpawn-13, reuses and still writes no full green" \
  || nope "AC6 the opt-in run did not reuse pa, or it stamped a full green"
touch "$RU_T/untracked"; ru_run GATE_FULL=1 >/dev/null
[ "$(grep -c . "$RU_GD/gate-ledger.tsv" 2>/dev/null)" = 3 ] && [ -z "$(awk -F'\t' '$7 != ""' "$RU_GD/gate-ledger.tsv" 2>/dev/null)" ] \
  && ok "AC1 a full run over an untracked file writes every row with an empty full" \
  || nope "AC1 a dirty full run wrote a row with full set"
ru_done

# AC3: rows with an empty full are not lineage-qualifying. The touch commit makes every leg execute on
# the earning run, so each one has a row. The earning bar is a FULL bar over an untracked file outside
# ga/: GATE_FULL is a key input, so pa's row keys as the lineage run does, and the dirty tree leaves
# `full` empty. The file goes before write_lin_fix, whose `git add -A` would commit it.
build_lin_repo
echo x2 > "$RU_T/ga/f"; echo broken2 > "$RU_T/gb/f"; ( cd "$RU_T" && git add -A && git commit -qm touch ) >/dev/null 2>&1
touch "$RU_T/untracked"; ru_run GATE_FULL=1 >/dev/null; rm -f "$RU_T/untracked"
write_lin_fix; cp "$RU_GD/gate-ledger.tsv" "$tmp/ru.led"
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 >/dev/null
grep -q '^GATE reuse ' "$REC_OUT" && nope "AC3 lineage reused a row whose full is empty" \
                                  || ok "AC3 lineage reuses nothing from rows with an empty full"
check_lin_control AC3
ru_done

# K1 TO K6 (TOOL-aLoweredFloor-3 AC1 AC2 AC4). K1 replaces TOOL-aFrugalTurnstile-4's AC4, which pinned
# the manifest term this unit retired: a row earned on another manifest blob is reused while its own
# key holds. ONE LOOP, six states staged after the two earning bars on a green tree: a plain bar, which
# writes the env mode's cache entries, then a full bar, which writes the lineage mode's `full` 1 rows.
# Each state is then run three ways, lineage, env and with no reuse, and K6 compares the three: the
# failing legs, each `GATE FAIL  <leg>` row cut before its tail, which carries the leg's seconds, and
# the exit code. A REUSE that carried a planted red green would drop the row and move the exit.
# THE CONTROLS: K2 and K3 assert the sibling's reuse beside the leg that executes. K4 and K5, the
# planted reds, take `check_lin_control` in its two-argument form, the sibling reused in that run.
for lin_st in same row ceiling comment exit1 broken; do
  build_lin_repo; write_lin_fix
  ru_run >/dev/null
  ru_run GATE_FULL=1 >/dev/null; rm -f "$RU_GD/gate-full-green"
  case $lin_st in
    row) sed 's#"guard": \["gb/"\]},#"guard": ["gb/"]}, {"name": "pd", "argv": ["bash", "fx/a.sh"], "guard": ["gd/"]},#' \
           "$RU_T/${PFX}gate-legs.json" > "$tmp/ru.legs" && cp "$tmp/ru.legs" "$RU_T/${PFX}gate-legs.json" ;;
    ceiling) sed 's#"guard": \["ga/"\]}#"guard": ["ga/"], "ceiling": 600}#' \
           "$RU_T/${PFX}gate-legs.json" > "$tmp/ru.legs" && cp "$tmp/ru.legs" "$RU_T/${PFX}gate-legs.json" ;;
    comment) echo '# a comment' >> "$RU_T/fx/a.sh" ;;
    exit1) printf '#!/usr/bin/env bash\nexit 1\n' > "$RU_T/fx/a.sh" ;;
    broken) echo broken > "$RU_T/gb/f" ;;
  esac
  ( cd "$RU_T" && git add -A && git commit -qm "$lin_st" ) >/dev/null 2>&1   # `same` commits nothing
  lin_rc=$(ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1); cp "$REC_OUT" "$tmp/ru.lin"
  case $lin_st in
    row)
      grep -q '^GATE reuse pa  ' "$REC_OUT" && grep -q '^GATE reuse pb  ' "$REC_OUT" && grep -q '^GATE ok    pu$' "$REC_OUT" \
        && grep -q '^GATE ok    pd$' "$REC_OUT" && [ "$(read_lin_stamp)" = 2 ] \
        && ok "K1 a fourth row added to the manifest leaves pa and pb reused, runs pu and pd, and stamps reused 2" \
        || { nope "K1 another row's edit voided a guarded leg's lineage row (stamp '$(read_lin_stamp)')"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; } ;;
    ceiling)
      grep -q '^GATE ok    pa$' "$REC_OUT" && grep -q '^GATE reuse pb  ' "$REC_OUT" \
        && ok "K2 a ceiling added to pa's own row executes pa while pb is reused" \
        || { nope "K2 pa's own row moved and pa did not execute beside a reused pb"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; } ;;
    comment)
      grep -q '^GATE ok    pa$' "$REC_OUT" && grep -q '^GATE reuse pb  ' "$REC_OUT" \
        && ok "K3 a comment committed to pa's script, outside its guard, executes pa while pb is reused" \
        || { nope "K3 pa's entry point moved outside its guard and pa did not execute beside a reused pb"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; } ;;
    exit1)
      grep -q '^GATE FAIL  pa  ' "$REC_OUT" && ! grep -q '^GATE reuse pa  ' "$REC_OUT" \
        && ok "K4 lineage: pa's script rewritten to exit 1 fails pa" \
        || { nope "K4 lineage carried a red entry point green"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
      check_lin_control K4 pb ;;
    broken)
      grep -q '^GATE FAIL  pb  ' "$REC_OUT" && ! grep -q '^GATE reuse pb  ' "$REC_OUT" \
        && ok "K5 lineage: gb/f set back to broken fails pb" \
        || { nope "K5 lineage carried a red guarded file green"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
      check_lin_control K5 pa ;;
  esac
  env_rc=$(ru_run GATE_REUSE=1); cp "$REC_OUT" "$tmp/ru.env"
  case $lin_st in
    exit1)
      grep -q '^GATE FAIL  pa  ' "$REC_OUT" && ! grep -q '^GATE reuse pa  ' "$REC_OUT" && grep -q '^GATE reuse pb  ' "$REC_OUT" \
        && ok "K4 env: the cache mode fails pa on its rewritten script, with pb reused in that run" \
        || { nope "K4 env carried a red entry point green, or reused nothing"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; } ;;
    broken)
      grep -q '^GATE FAIL  pb  ' "$REC_OUT" && ! grep -q '^GATE reuse pb  ' "$REC_OUT" && grep -q '^GATE reuse pa  ' "$REC_OUT" \
        && ok "K5 env: the cache mode fails pb on the broken file, with pa reused in that run" \
        || { nope "K5 env carried a red guarded file green, or reused nothing"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; } ;;
  esac
  non_rc=$(ru_run GATE_FULL=1)
  non_rows=$(awk '$1 == "GATE" && $2 == "FAIL" { print $3 }' "$REC_OUT" | LC_ALL=C sort | tr '\n' ' ')
  lin_rows=$(awk '$1 == "GATE" && $2 == "FAIL" { print $3 }' "$tmp/ru.lin" | LC_ALL=C sort | tr '\n' ' ')
  env_rows=$(awk '$1 == "GATE" && $2 == "FAIL" { print $3 }' "$tmp/ru.env" | LC_ALL=C sort | tr '\n' ' ')
  [ -n "$non_rc" ] && [ "$lin_rc" = "$non_rc" ] && [ "$env_rc" = "$non_rc" ] && [ "$lin_rows" = "$non_rows" ] && [ "$env_rows" = "$non_rows" ] \
    && grep -q '^GATE reuse ' "$tmp/ru.lin" && grep -q '^GATE reuse ' "$tmp/ru.env" \
    && ok "K6 state $lin_st: the lineage and env runs, each reusing, fail the legs and exit as the run with no reuse does (exit $non_rc, failing '${non_rows% }')" \
    || nope "K6 state $lin_st: no reuse exits '$non_rc' failing '$non_rows', lineage '$lin_rc' failing '$lin_rows', env '$env_rc' failing '$env_rows', or a mode reused nothing"
  ru_done
done
rm -f "$tmp/ru.lin" "$tmp/ru.env"

# K7 (AC3): a row earned under schema 4 is not reused. The fixture's runner copy is committed reading 4,
# earns, and is committed back, so both bars run on a clean tree and pa's and pb's guards and scripts
# never move: only the schema in the digest does. A runner whose schema still read 4 would make the
# rewrite a no-op and reuse. The control is the second lineage run, which reuses what the first re-earned.
build_lin_repo; write_lin_fix
cp "$RU_T/${PFX}${KIT}/run-gates.sh" "$tmp/ru.runner"
sed 's/^REUSE_SCHEMA=[0-9]*/REUSE_SCHEMA=4/' "$tmp/ru.runner" > "$RU_T/${PFX}${KIT}/run-gates.sh"
( cd "$RU_T" && git add -A && git commit -qm schema4 ) >/dev/null 2>&1
ru_run GATE_FULL=1 >/dev/null; rm -f "$RU_GD/gate-full-green"
[ "$(read_lin_header reuse_schema)" = 4 ] || nope "K7 fixture: the earning bar's header reads reuse_schema '$(read_lin_header reuse_schema)', not 4"
cp "$tmp/ru.runner" "$RU_T/${PFX}${KIT}/run-gates.sh"
( cd "$RU_T" && git add -A && git commit -qm schema-back ) >/dev/null 2>&1
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 >/dev/null
grep -q '^GATE reuse ' "$REC_OUT" && nope "K7 lineage reused a row earned under schema 4" \
                                  || ok "K7 lineage reuses nothing from rows earned under schema 4"
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 >/dev/null
check_lin_control K7 pa
rm -f "$tmp/ru.runner"
ru_done

# K8 (AC5): one leg per read class, none of which the arms above pin under lineage (AC7 pins `impure`).
# The control run moves nothing and reuses the history, clock and base legs. Then ONE run moves what
# each names: an unrelated commit, GATE_REUSE_DAY, and GATE_BASE. THE BASE MOVE NEEDS THE EARNING
# RECORD'S HEADER GONE: lineage compares the earning run's base with this run's before any key, so a
# moved base refuses every leg and would show nothing about pe's key. A swept record falls through to
# the key, which is where pe misses and pb does not. The remote leg executes on both runs: the
# fixture's remote answers nothing, so no remote is observed and the leg is never reusable.
build_lin_repo; write_lin_fix
write_ru_legs '{"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"]}' \
        '{"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"]}' \
        '{"name": "ph", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"], "reads": {"history": "fixture"}}' \
        '{"name": "pk", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"], "reads": {"clock": "fixture"}}' \
        '{"name": "pe", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"], "reads": {"base": "fixture"}}' \
        '{"name": "pr", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"], "reads": {"remote": "fixture"}}'
ru_run GATE_FULL=1 GATE_REUSE_DAY=5 >/dev/null; rm -f "$RU_GD/gate-full-green"
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 GATE_REUSE_DAY=5 >/dev/null
grep -q '^GATE reuse ph  ' "$REC_OUT" && grep -q '^GATE reuse pk  ' "$REC_OUT" && grep -q '^GATE reuse pe  ' "$REC_OUT" \
  && ok "K8 control: with nothing moved the history, clock and base legs are reused" \
  || { nope "K8 control: a class leg executed with nothing moved, so the arms below prove nothing"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
grep -q '^GATE ok    pr$' "$REC_OUT" && ok "K8 remote: with no remote observed the remote leg executes on an unmoved tree" \
                                    || nope "K8 remote: the remote leg did not execute with no remote observed"
echo o2 > "$RU_T/other"; ( cd "$RU_T" && git commit -qam other ) >/dev/null 2>&1
rm -f "$RU_GD"/gate-run/*/header
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 GATE_REUSE_DAY=6 GATE_BASE="$RU_C2" >/dev/null
grep -q '^GATE ok    ph$' "$REC_OUT" && ok "K8 history: the history leg executes after an unrelated commit" \
                                    || nope "K8 history: the history leg was reused across a commit"
grep -q '^GATE ok    pk$' "$REC_OUT" && ok "K8 clock: the clock leg executes on another pinned day" \
                                    || nope "K8 clock: the clock leg was reused across days"
grep -q '^GATE ok    pe$' "$REC_OUT" && ok "K8 base: the base leg executes once GATE_BASE moved" \
                                    || nope "K8 base: the base leg was reused across another base"
check_lin_control K8 pb
ru_done

# AC5: a row whose head is a SIBLING of HEAD, with the same ga/ bytes and the same base.
build_lin_repo
ru_first=$(cd "$RU_T" && git rev-parse HEAD)
echo sib > "$RU_T/other"; ( cd "$RU_T" && git add -A && git commit -qm sibling ) >/dev/null 2>&1
ru_run GATE_FULL=1 >/dev/null
( cd "$RU_T" && git reset -q --hard "$ru_first" ) >/dev/null 2>&1; write_lin_fix; cp "$RU_GD/gate-ledger.tsv" "$tmp/ru.led"
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 >/dev/null
grep -q '^GATE reuse ' "$REC_OUT" && nope "AC5 lineage reused a row whose head is not an ancestor of HEAD" \
                                  || ok "AC5 lineage reuses nothing from a sibling's rows"
check_lin_control AC5
ru_done

# AC7: an impure leg runs under lineage, and the run still stamps over the two legs it reused.
build_lin_repo
sed 's#"guard": \["ga/"\]}#"guard": ["ga/"], "impure": "reads a remote"}#' "$RU_T/${PFX}gate-legs.json" > "$tmp/ru.legs" \
  && cp "$tmp/ru.legs" "$RU_T/${PFX}gate-legs.json"
( cd "$RU_T" && git add -A && git commit -qm impure && git update-ref refs/remotes/origin/main HEAD ) >/dev/null 2>&1
write_lin_fix; ru_run GATE_FULL=1 >/dev/null; rm -f "$RU_GD/gate-full-green"
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 >/dev/null
grep -q '^GATE ok    pa$' "$REC_OUT" && grep -q '^GATE reuse pb  ' "$REC_OUT" && grep -q '^GATE reuse pu  ' "$REC_OUT" \
  && [ "$(read_lin_stamp)" = 2 ] \
  && ok "AC7 lineage runs the impure pa, reuses pb and pu, and stamps reused 2" \
  || { nope "AC7 lineage over an impure leg did not run it and stamp reused 2 (stamp '$(read_lin_stamp)')"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
ru_done

# P1 TO P5 (TOOL-aLoweredFloor-7 AC8): AN UNGUARDED LEG KEYED ON ITS PROVEN PATHS. The lineage scratch
# plus the proof module and the three siblings it imports, and the stub leg `pp`: `python fx/reader.py`,
# which imports `fx/helper.py`, reads `gp/f`, lists `gp/` and exits 1 when `gp/f` says broken. Its row
# declares `reads.paths` as `fx/` and `gp/` and carries no guard, and `--prove-paths` writes its proof
# row before the earning bars. ONE scratch, five states in the order P1, P5, P2, P3, P4, after a plain
# bar, which writes the env mode's cache entries, and a full bar, which writes the lineage mode's
# `full` 1 rows; P5's bar is not full, so it writes no row P2 to P4 read.
# THE CONTROLS: P2 and P3 execute `pp` in the modes P1 reused it in, so P1's reuse is the key holding
# and not a mode that reuses everything; P4 and P5 each read `pa` beside `pp`, reused in the lineage
# run and guard-skipped in the scoped one, so the mode and the guard pass were both live there.
# RED against a `derive_key_fields` that no longer fills the key spec from a proven set: `pp` then keeps the
# whole-tree fingerprint and executes after the commit outside its paths, which is P1.
# WHAT THIS DOES NOT CHECK: a real leg's set, which the proving verb decides when the main loop runs it.
write_pp_commit() { ( cd "$RU_T" && git add -A && git commit -qm "$1" ) >/dev/null 2>&1; }
# write_pp_reader [lines] — the stub reader, the lines (each ending in a newline) ahead of its own read.
write_pp_reader() {
  printf 'import os, sys\nimport helper\n%stext = open("gp/f").read()\nos.listdir("gp")\nsys.exit(1 if "broken" in text else 0)\n' \
    "${1-}" > "$RU_T/fx/reader.py"
}
run_pp_prove() { ( cd "$RU_T" && env -u GATE_LEGS GOV_NODE=f "$DC_PY" $KIT_REL/py_reads.py --prove-paths pp 2>&1 | tr -d '\r'; exit "${PIPESTATUS[0]}" ); }
# build_pp_repo — the lineage scratch, the proof module and its three siblings, the reader, the helper,
# gp/f, the rows pa and pp, and pp's proof row committed; the proving run's output in pp_out.
build_pp_repo() {
  build_lin_repo || return 1
  write_lin_fix
  cp "$ROOT/${PFX}${KIT}/py_reads.py" "$ROOT/${PFX}${KIT}/held_halves.py" "$ROOT/${PFX}${KIT}/measure_legs.py" \
     "$ROOT/${PFX}${KIT}/profile_bar.py" "$RU_T/${PFX}${KIT}/" \
    || { echo "evidence-test: cannot copy the proof module and its siblings for the path arms"; return 1; }
  mkdir -p "$RU_T/gp"
  write_pp_reader
  printf 'x = 1\n' > "$RU_T/fx/helper.py"
  echo fine > "$RU_T/gp/f"; printf '__pycache__/\n' > "$RU_T/.gitignore"
  write_ru_legs '{"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"]}' \
          '{"name": "pp", "argv": ["python", "fx/reader.py"], "ceiling": 60, "reads": {"paths": ["fx/", "gp/"]}}'
  pp_out=$(run_pp_prove)
  write_pp_commit "the proof row"
}
build_pp_repo || { echo "evidence-test: cannot build the path-proof scratch"; exit 2; }
[[ $'\n'$pp_out == *$'\n''prove-paths: PROVEN pp '* ]] && [ "$(grep -c "^pp	" "$RU_T/${PFX}${KIT}/paths-proof.txt" 2>/dev/null)" = 1 ] \
  && ok "aLF7-AC8 fixture: --prove-paths proves the stub leg and the record gains its row" \
  || nope "aLF7-AC8 fixture: the stub leg was not proven, so the arms below prove nothing: $pp_out"
ru_run >/dev/null
ru_run GATE_FULL=1 >/dev/null; rm -f "$RU_GD/gate-full-green"
# P1: a commit outside the declared paths. Both modes reuse pp.
echo o2 > "$RU_T/other"; write_pp_commit other
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 >/dev/null
grep -q '^GATE reuse pp  ' "$REC_OUT" \
  && ok "P1 lineage: after a commit outside its declared paths the unguarded pp is reused" \
  || { nope "P1 lineage: pp executed after a commit outside its declared paths"; grep -E '^GATE |paths —' "$REC_OUT" | sed 's/^/      /'; }
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE reuse pp  ' "$REC_OUT" \
  && ok "P1 env: the cache mode reuses pp after the same commit" \
  || { nope "P1 env: pp executed after a commit outside its declared paths"; grep -E '^GATE |paths —' "$REC_OUT" | sed 's/^/      /'; }
# P5: the paths never scope a run. A scoped bar whose diff is `other` alone skips the guarded pa and not pp.
# It sits here, on P1's fresh proof, because only a proven pp has key specs a guard pass could misread:
# RED against a guard pass reading `keyspecs` in place of `guards`, which skips pp on its proven paths.
# Its control fails the arm whenever pp is on the whole-tree fallback (TOOL-aLoweredFloor-10 S1).
ru_run GATE_BASE="$(cd "$RU_T" && git rev-parse HEAD~1)" >/dev/null
grep -q '^GATE skip  pa' "$REC_OUT" && ! grep -q '^GATE skip  pp' "$REC_OUT" \
  && ok "P5 a scoped bar over a diff outside both skips the guarded pa and never pp" \
  || { nope "P5 the scoped bar skipped pp on its paths, or skipped nothing"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
! grep -q '^run-gates: paths — pp is keyed on the whole tree' "$REC_OUT" \
  && ok "P5 control: pp's proof was fresh in that run, so its paths were there to be misread" \
  || { nope "P5 control: pp was on the whole-tree fallback, so P5 proves nothing"; grep 'paths —' "$REC_OUT" | sed 's/^/      /'; }
# P2: a line added under a declared path. pp executes, green.
echo more >> "$RU_T/gp/f"; write_pp_commit "a line in gp/f"
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 >/dev/null
grep -q '^GATE ok    pp$' "$REC_OUT" \
  && ok "P2 a line committed to gp/f, a declared path, executes pp" \
  || { nope "P2 pp did not execute after a declared path moved"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
# P3: a planted violation in a declared input reds in both modes, through the absence of a hit.
echo broken > "$RU_T/gp/f"; write_pp_commit "gp/f broken"
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 >/dev/null
grep -q '^GATE FAIL  pp  ' "$REC_OUT" && ! grep -q '^GATE reuse pp  ' "$REC_OUT" \
  && ok "P3 lineage: gp/f set to broken fails pp" \
  || { nope "P3 lineage carried a red declared input green"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE FAIL  pp  ' "$REC_OUT" && ! grep -q '^GATE reuse pp  ' "$REC_OUT" \
  && ok "P3 env: the cache mode fails pp on the broken file" \
  || { nope "P3 env carried a red declared input green"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
# P4: a byte added to a traced module stales the proof. Re-earned on the whole tree, pp then executes
# after a commit outside its paths and the runner says why, while pa is reused in that run.
echo fine > "$RU_T/gp/f"; printf '#\n' >> "$RU_T/fx/reader.py"; write_pp_commit "a byte in the reader"
ru_run >/dev/null
ru_run GATE_FULL=1 >/dev/null; rm -f "$RU_GD/gate-full-green"
echo o3 > "$RU_T/other"; write_pp_commit "other again"
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 >/dev/null
grep -q '^GATE ok    pp$' "$REC_OUT" && grep -q '^GATE reuse pa  ' "$REC_OUT" \
  && ok "P4 a stale proof executes pp after a commit outside its paths, with pa reused in that run" \
  || { nope "P4 pp was reused on a stale proof, or the run reused nothing"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
grep -q '^run-gates: paths — pp is keyed on the whole tree: proof stale$' "$REC_OUT" \
  && ok "P4 ...and the runner names the fallback and its reason on stderr" \
  || { nope "P4 the fallback to the whole tree was silent"; grep 'paths —' "$REC_OUT" | sed 's/^/      /'; }
# N1 TO N5 (TOOL-aLoweredFloor-10 S6): ONE ARM PER REASON THE READ LOOP PRINTS that P1 to P5 leave
# unreached, on the same scratch after P4, each after a commit outside the leg's paths.
# N1 `not plain`: pn declares fx/ and `g p/`, and its proof row is written by the module's own functions,
# since the row is the precondition and not the subject. The loop grades the proven set not plain, so
# pn keeps the whole-tree key and executes. RED against a loop that drops the `not plain` assignment.
pa_row='{"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"]}'
write_ru_legs "$pa_row" '{"name": "pp", "argv": ["python", "fx/reader.py"], "ceiling": 60, "reads": {"paths": ["fx/", "gp/"]}}' \
        '{"name": "pn", "argv": ["python", "fx/reader.py"], "ceiling": 60, "reads": {"paths": ["fx/", "g p/"]}}'
( cd "$RU_T" && "$DC_PY" -c 'import json, sys
sys.path.insert(0, sys.argv[1])
import py_reads as m
row = next(r for r in json.load(open(sys.argv[2], encoding="utf-8")) if r["name"] == "pn")
rec = m.read_paths_record(sys.argv[1])
rec["pn"] = ["pn", m.derive_paths_digest(row, ["fx/reader.py"], "."), "fx/reader.py", "1", "f", "2026-12-03"]
m.write_paths_record(rec, sys.argv[1])' "${PFX}${KIT}" "${PFX}gate-legs.json" ) >/dev/null 2>&1
write_pp_commit "pn's proof row"
pp_out=$( cd "$RU_T" && "$DC_PY" $KIT_REL/py_reads.py --paths-check 2>&1 | tr -d '\r' )
[[ $'\n'$pp_out$'\n' == *$'\n''paths: pn · proven'$'\n'* ]] \
  && ok "N1 control: --paths-check reads pn's planted row proven, so the run below grades a proven set" \
  || nope "N1 control: pn's planted row does not read proven: $pp_out"
ru_run >/dev/null
ru_run GATE_FULL=1 >/dev/null; rm -f "$RU_GD/gate-full-green"
echo o4 > "$RU_T/other"; write_pp_commit "other, for N1"
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 >/dev/null
grep -q '^run-gates: paths — pn is keyed on the whole tree: not plain$' "$REC_OUT" \
  && ok "N1 a proven set holding a non-plain path is named not plain on stderr" \
  || { nope "N1 the non-plain set was not named on stderr"; grep 'paths —' "$REC_OUT" | sed 's/^/      /'; }
grep -q '^GATE ok    pn$' "$REC_OUT" && ! grep -q '^GATE reuse pn  ' "$REC_OUT" && grep -q '^GATE reuse pa  ' "$REC_OUT" \
  && ok "N1 ...and pn executes after a commit outside its paths, with pa reused in that run" \
  || { nope "N1 pn was reused on a non-plain set, or the run reused nothing"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
# N2 `no proof reader`: py_reads.py deleted from the scratch kit, as an adopter's tree holds it. The bar
# still exits 0 and pp executes under the reason. RED against a manifest program whose import re-raises.
( cd "$RU_T" && git rm -q "${PFX}${KIT}/py_reads.py" ) >/dev/null 2>&1
echo o5 > "$RU_T/other"; write_pp_commit "no proof reader"
pp_rc=$(ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1)
[ "$pp_rc" = 0 ] && grep -q '^run-gates: paths — pp is keyed on the whole tree: no proof reader$' "$REC_OUT" \
  && grep -q '^GATE ok    pp$' "$REC_OUT" \
  && ok "N2 with no proof module the bar exits 0, names no proof reader for pp and executes it" \
  || { nope "N2 a missing proof module stopped the bar or went unnamed (exit $pp_rc)"; grep -E '^GATE |paths —' "$REC_OUT" | sed 's/^/      /'; }
# N3 `no proof row`: the module back and pp's row deleted from the record. RED against a read_path_proofs
# that answers proven for a missing row.
cp "$ROOT/${PFX}${KIT}/py_reads.py" "$RU_T/${PFX}${KIT}/"
grep -v "^pp	" "$RU_T/${PFX}${KIT}/paths-proof.txt" > "$tmp/pp-record"; cp "$tmp/pp-record" "$RU_T/${PFX}${KIT}/paths-proof.txt"
echo o6 > "$RU_T/other"; write_pp_commit "no proof row"
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 >/dev/null
grep -q '^run-gates: paths — pp is keyed on the whole tree: no proof row$' "$REC_OUT" && grep -q '^GATE ok    pp$' "$REC_OUT" \
  && ok "N3 a deleted proof row is named no proof row on stderr, and pp executes" \
  || { nope "N3 the deleted proof row went unnamed, or pp did not execute"; grep -E '^GATE |paths —' "$REC_OUT" | sed 's/^/      /'; }
# N4 `guarded`: pg declares fx/ and gp/ and carries the guard gg/, so it keeps its guard's key and the
# runner says so. The two commits discriminate: a key on the paths moves on gp/ and holds on gg/, a key
# on the guard does the opposite. The gp/ commit writes another word, since the reader reds only on
# `broken`. RED against a loop printing the whole-tree line for every reason.
mkdir -p "$RU_T/gg"; echo g > "$RU_T/gg/f"
write_ru_legs "$pa_row" \
        '{"name": "pg", "argv": ["python", "fx/reader.py"], "ceiling": 60, "guard": ["gg/"], "reads": {"paths": ["fx/", "gp/"]}}'
ru_run >/dev/null
grep -q "^run-gates: paths — pg keeps its guard's key: its reads.paths is not used$" "$REC_OUT" \
  && ! grep -q '^run-gates: paths — pg is keyed on the whole tree' "$REC_OUT" \
  && ok "N4 a guarded row declaring paths is named as keeping its guard's key, not the whole tree" \
  || { nope "N4 the guarded row's stderr line names the wrong key"; grep 'paths —' "$REC_OUT" | sed 's/^/      /'; }
echo moved > "$RU_T/gp/f"; write_pp_commit "a word in gp/f"
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE reuse pg  ' "$REC_OUT" \
  && ok "N4 ...a commit under its declared gp/ alone leaves pg reused" \
  || { nope "N4 pg's key moved on its unused paths"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
echo g2 > "$RU_T/gg/f"; write_pp_commit "gg moves"
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE ok    pg$' "$REC_OUT" \
  && ok "N4 ...and a commit under its guard gg/ executes it" \
  || { nope "N4 pg's key held when its guard moved"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
# N5 a non-plain argv word: pd runs `fx/a b.sh` under the guard gd/, so its key specs carry a file word
# that is not plain, its key is a dash and it is never reused; pa reused in that run is the control.
# RED against a build_input_keys that loses its dash branch.
mkdir -p "$RU_T/gd"; echo d > "$RU_T/gd/f"; printf '#!/usr/bin/env bash\nexit 0\n' > "$RU_T/fx/a b.sh"
write_ru_legs "$pa_row" '{"name": "pd", "argv": ["bash", "fx/a b.sh"], "guard": ["gd/"]}'
ru_run >/dev/null
echo o7 > "$RU_T/other"; write_pp_commit "other, for N5"
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE ok    pd$' "$REC_OUT" && ! grep -q '^GATE reuse pd  ' "$REC_OUT" && grep -q '^GATE reuse pa  ' "$REC_OUT" \
  && ok "N5 a leg whose argv names a non-plain file executes under GATE_REUSE, with pa reused in that run" \
  || { nope "N5 the non-plain argv leg was reused, or the run reused nothing"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
unset pp_out pp_rc pa_row
ru_done

# R1 TO R9 (TOOL-aLoweredFloor-9 AC8): THE PROVING VERB'S REFUSING SIDE, over a fresh `pp` scratch. R1 to
# R6 each commit one change to the proven state, run the verb, and want exit 1, the UNPROVEN line, the
# named gap and no `pp` row after the committed one; `git reset --hard HEAD~1` restores the proven state
# for the next. R7 proves a reader that opens `GATE_LEGS` when it is set, unset and then exported, and
# wants an UNPROVEN line or the first run's PROVEN line. R8 and R9 read `--paths-check` on the restored
# state and then on a stale proof and on a deleted row.
# RED against a `run_prove_paths` that writes the row whatever its gaps (R1 to R6), one that hands the leg
# the caller's environment (R7), and a `read_path_proofs` that reads every row proven (R8, R9).
# WHAT THIS DOES NOT CHECK: a read outside the root or under the git dir, and a fork, which the module's
# selftest plants carry, since no fixed out-of-root path exists on every node and this node has no fork.
build_pp_repo || { echo "evidence-test: cannot build the path-proof scratch for R1 to R9"; exit 2; }
# check_pp_refusal <arm label> <a line the output must hold> — after the arm committed its one change.
check_pp_refusal() {
  local had out rc
  had=$(git -C "$RU_T" show "HEAD:${PFX}${KIT}/paths-proof.txt" 2>/dev/null | grep -c "^pp	")
  out=$(run_pp_prove); rc=$?
  [ "$had" = 1 ] && [ "$rc" = 1 ] && [[ $'\n'$out == *$'\n''prove-paths: UNPROVEN pp '* ]] \
    && [[ $out == *"$2"* ]] && ! grep -q "^pp	" "$RU_T/${PFX}${KIT}/paths-proof.txt" 2>/dev/null \
    && ok "$1" || { nope "$1 (committed rows $had, exit $rc)"; printf '      %s\n' "${out//$'\n'/$'\n'      }"; }
  ( cd "$RU_T" && git reset -q --hard HEAD~1 ) >/dev/null 2>&1
}
write_pp_reader $'open("gb/f").read()\n'; write_pp_commit R1
check_pp_refusal "R1 a reader that also opens gb/f ends unproven on its read gap" 'prove-paths: gap · read · gb/f'
write_pp_reader $'os.listdir(".")\n'; write_pp_commit R2
check_pp_refusal "R2 a reader that also lists the root ends unproven on its list gap" 'prove-paths: gap · list · .'
write_pp_reader $'import subprocess\nsubprocess.run(["git", "ls-files"], stdout=subprocess.DEVNULL)\n'; write_pp_commit R3
check_pp_refusal "R3 a reader spawning git ls-files with no pathspec ends unproven on its spawn gap" \
  'prove-paths: gap · spawn · git ls-files'
write_pp_reader $'import subprocess\nsubprocess.run(["bash", "-c", "true"])\n'; write_pp_commit R4
check_pp_refusal "R4 a reader spawning bash ends unproven on its spawn gap" 'prove-paths: gap · spawn · bash'
write_ru_legs '{"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"]}' \
        '{"name": "pp", "argv": ["python", "fx/reader.py"], "ceiling": 60, "reads": {"paths": ["fx/", "gp/", "unused/"]}}'
check_pp_refusal "R5 a row also declaring unused/ ends unproven on its dead path" 'prove-paths: gap · dead path · unused/'
echo broken > "$RU_T/gp/f"; write_pp_commit R6
check_pp_refusal "R6 a leg exiting 1 ends unproven on its exit" 'prove-paths: UNPROVEN pp · the leg exited 1'
# R7: GATE_LEGS never reaches the traced leg, so the exported run reads gp/f as the unset one did.
printf 'import os, sys\nimport helper\ntext = open(os.environ.get("GATE_LEGS") or "gp/f").read()\nos.listdir("gp")\nsys.exit(1 if "broken" in text else 0)\n' \
  > "$RU_T/fx/reader.py"; write_pp_commit R7; echo fine > "$tmp/pp-legs"
pp_bare=$(run_pp_prove | grep '^prove-paths: \(UN\)\{0,1\}PROVEN pp')
pp_set=$( ( cd "$RU_T" && GATE_LEGS="$tmp/pp-legs" GOV_NODE=f "$DC_PY" $KIT_REL/py_reads.py --prove-paths pp 2>&1 | tr -d '\r' ) \
  | grep '^prove-paths: \(UN\)\{0,1\}PROVEN pp')
if [ "${pp_bare#prove-paths: PROVEN pp }" != "$pp_bare" ] \
   && { [ "$pp_set" = "$pp_bare" ] || [ "${pp_set#prove-paths: UNPROVEN pp }" != "$pp_set" ]; }; then
  ok "R7 a GATE_LEGS export moves no proven read of the traced leg"
else
  nope "R7 the unset run did not prove, or the exported GATE_LEGS moved the proof: '$pp_set' against '$pp_bare'"
fi
( cd "$RU_T" && git reset -q --hard HEAD~1 ) >/dev/null 2>&1
unset pp_bare pp_set
read_pp_check() { ( cd "$RU_T" && "$DC_PY" $KIT_REL/py_reads.py --paths-check 2>&1 | tr -d '\r' ); }
# R8: a byte in the reader stales the proof. R9: a deleted row reads as no proof row.
pp_was=$(read_pp_check); printf '#\n' >> "$RU_T/fx/reader.py"; write_pp_commit R8
pp_now=$(read_pp_check)
[ "$pp_was" = "paths: pp · proven" ] && [ "$pp_now" = "paths: pp · unproven · proof stale" ] \
  && ok "R8 --paths-check reads the proven row proven, then a byte in the reader stale" \
  || nope "R8 --paths-check read '$pp_was', then '$pp_now'"
( cd "$RU_T" && git reset -q --hard HEAD~1 ) >/dev/null 2>&1
pp_was=$(read_pp_check)
grep -v "^pp	" "$RU_T/${PFX}${KIT}/paths-proof.txt" > "$tmp/pp-record"; cp "$tmp/pp-record" "$RU_T/${PFX}${KIT}/paths-proof.txt"
pp_now=$(read_pp_check)
[ "$pp_was" = "paths: pp · proven" ] && [ "$pp_now" = "paths: pp · unproven · no proof row" ] \
  && ok "R9 --paths-check reads the proven row proven, then the deleted row as no proof row" \
  || nope "R9 --paths-check read '$pp_was', then '$pp_now'"
unset pp_was pp_now pp_out
ru_done

# TOOL-aFrugalTurnstile-14: a FULL run on a clean tree whose leg `pu` edits tracked `m` mid-bar (once,
# while the git-dir flag exists) writes no `full` 1 row, and a lineage run on the restored tree reuses
# none of its rows and so stamps no full green from reuse.
build_lin_repo
echo m > "$RU_T/m"; echo fixed > "$RU_T/gb/f"
printf '#!/usr/bin/env bash\nif [ -f .git/move-once ]; then rm -f .git/move-once; echo moved >> m; fi\n' > "$RU_T/fx/u.sh"
( cd "$RU_T" && git add -A && git commit -qm moving && git update-ref refs/remotes/origin/main HEAD ) >/dev/null 2>&1
touch "$RU_GD/move-once"; ru_run GATE_FULL=1 >/dev/null
[ -n "$(cd "$RU_T" && git status --porcelain -- m)" ] || nope "AC1 fixture: pu did not edit m, so the tree never moved"
[ "$(grep -c . "$RU_GD/gate-ledger.tsv" 2>/dev/null)" = 3 ] && [ -z "$(awk -F'\t' '$7 != ""' "$RU_GD/gate-ledger.tsv" 2>/dev/null)" ] \
  && ok "AC1 (TOOL-14) a full run whose tree moved mid-bar writes every row with an empty full" \
  || { nope "AC1 (TOOL-14) a full run whose tree moved wrote a row with full set"; cat -A "$RU_GD/gate-ledger.tsv" 2>/dev/null | sed 's/^/      /'; }
( cd "$RU_T" && git checkout -q -- m ) >/dev/null 2>&1; rm -f "$RU_GD/gate-full-green"
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 >/dev/null
! grep -q '^GATE reuse ' "$REC_OUT" && [ "$(read_lin_stamp)" != 1 ] && [ "$(read_lin_stamp)" != 2 ] && [ "$(read_lin_stamp)" != 3 ] \
  && ok "AC2 (TOOL-14) lineage on the restored tree reuses none of the moved run's rows and stamps no reuse" \
  || { nope "AC2 (TOOL-14) lineage reused a moved run's row (stamp '$(read_lin_stamp)')"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
ru_done

# THE TWO REUSE DESIGNS, COMPOSED (TOOL-aSparedSpawn-32 AC9 AC10 AC12). The reconcile kept origin's
# lineage and this build's cache side by side, and the naive merge disabled one with the other: origin's
# `unset GATE_REUSE` ran before the cache's mode block read it, so the env mode never fired. One read
# site, one mode per run. The earning bar is ru_repo's plain run, which writes a cache entry per leg and
# ledger rows with an empty `full`, so the cache has what a lineage run must NOT take.
ru_repo
ru_run >/dev/null
ru_run GATE_REUSE=1 >/dev/null
grep -q '^GATE reuse pa  ' "$REC_OUT" && [ "$(read_lin_header reuse)" = env ] \
  && ok "AC9 GATE_REUSE=1 survives the lineage read site: pa is reused and the header records reuse env" \
  || { nope "AC9 GATE_REUSE=1 did not reuse pa, or the header reuse reads '$(read_lin_header reuse)'"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
ru_run GATE_FULL=1 GATE_REUSE_LINEAGE=1 >/dev/null
grep -q '^GATE ok    pa$' "$REC_OUT" && ! grep -q '^GATE reuse ' "$REC_OUT" && [ "$(read_lin_header reuse)" = lineage ] \
  && ok "AC10 a lineage run over a cached ok whose row is not lineage-qualified executes pa and records reuse lineage" \
  || { nope "AC10 the lineage run took the cache's entry, or the header reuse reads '$(read_lin_header reuse)'"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
ru_run GATE_FULL=1 GATE_REUSE=1 GATE_REUSE_LINEAGE=1 >/dev/null
[ "$(read_lin_header reuse)" = lineage ] && grep -q 'not used: GATE_REUSE$' "$REC_OUT" \
  && ok "AC12 under the full flag both knobs take lineage, and GATE_REUSE is named as not used" \
  || { nope "AC12 the full run with both knobs took '$(read_lin_header reuse)' or named nothing"; grep 'reuse' "$REC_OUT" | sed 's/^/      /'; }
ru_run GATE_REUSE=1 GATE_REUSE_LINEAGE=1 >/dev/null
[ "$(read_lin_header reuse)" = env ] && grep -q 'GATE_REUSE_LINEAGE is not used without GATE_FULL' "$REC_OUT" \
  && ok "AC12 without the full flag both knobs take env, and GATE_REUSE_LINEAGE is named as not used" \
  || { nope "AC12 the plain run with both knobs took '$(read_lin_header reuse)' or named nothing"; grep 'reuse' "$REC_OUT" | sed 's/^/      /'; }
[ "$(grep -c $'^reuse\t' "$RU_GD/gate-run/$(<"$RU_GD/gate-run/current")/header" 2>/dev/null)" = 1 ] \
  && ok "AC12 the header carries one reuse key" || nope "AC12 the header carries the reuse key more than once"
ru_done
rm -f "$tmp/ru.led" "$tmp/ru.legs"

# =================================================================================================
# THE ADMISSION RULE (TOOL-aLeakedHandle-2). `derive-ceilings.py` built its evidence from `ok` rows
# only, so a leg that never finishes inside the retained window acquired no row at all and its
# ceiling was held above nothing — the gate that exists to catch an unsafe ceiling passing green on
# the very bar where that ceiling fired. A failing row is now admitted when its seconds land in the
# CLOSED window `[ceiling, ceiling + CEILING_WINDOW_S]`, and not otherwise.
#
# EVERY ARM RUNS AGAINST A COPY. `--write` writes to the SCRIPT's own directory, so an arm that
# reached the installed file would rewrite the tracked `ceiling-evidence.txt` — a self-test that
# edits the artifact its own merge-bar leg reads.
DC_T=$(mktemp -d)
mkdir -p "$DC_T/${PFX}${KIT}"
cp "$ROOT/${PFX}${KIT}/derive-ceilings.py" "$ROOT/${PFX}${KIT}/ceiling-margin.txt" \
   "$DC_T/${PFX}${KIT}/" || { echo "evidence-test: cannot copy the ceiling kit"; exit 2; }
( cd "$DC_T" && git init -q --template= -b main . ) >/dev/null 2>&1 \
  || { echo "evidence-test: cannot init the ceiling fixture repo"; exit 2; }
DC_SCRIPT="$DC_T/${PFX}${KIT}/derive-ceilings.py"
DC_EV="$DC_T/${PFX}${KIT}/ceiling-evidence.txt"
# EVERY WRITE HERE IS NODE z (TOOL-dWitnessedBar-10 S7): `--write` refuses an unset GOV_NODE, and the
# out-of-band arms below write as z, so the runner rows they are graded beside must be z's own for the
# monotone hold to compare one node's rows. Unset again when this fixture is removed.
export GOV_NODE=z
# Three legs, ONE ceiling, three failing readings: AT it, well BELOW it, and at FOUR TIMES it. The
# third is the class the window's upper edge refuses. It is not decoration — `run-gates.sh` sets
# `bound=0` and runs every leg UNBOUNDED when its CEILINGS_LIVE probe fails, and the `.leg` row
# carries no bound field, so an implementation spelling the predicate `secs >= ceiling` admits a
# leg that failed on its own at 4x its ceiling as though a bound had stopped it. That is the
# failure-duration-as-floor case the `ok`-only filter existed to prevent, and it enters a MONOTONE
# file. This arm gates that CLASS, not the 900.240 s instance the unit was written from.
#
# A FOURTH LEG CARRIES THE KILL-PATH OVERSHOOT AT A REALISTIC MAGNITUDE. `kill-overhead`'s ceiling
# and reading are sized from the elapsed-above-bound figure `run-gates.sh`'s rc=124 block records
# under load — read it THERE; this comment cites the source rather than copying its number, which is
# the defect this same commit removes from `derive-ceilings.py`. Nothing here re-verifies that
# figure: a different one would leave the fixture a valid clamp test, so the citation is provenance
# for the choice and never a parity claim. Two things need this leg and neither is served by the
# existing 100/100.4 pair:
# the window has to actually ADMIT the worst overshoot this repo has measured, and the clamp arm
# below needs a fixture where raw elapsed and the ceiling are far enough apart that reading one for
# the other is unmistakable rather than a rounding argument.
printf '%s\n' '[' \
  '  {"name": "at-ceiling",    "argv": ["true"], "ceiling": 100},' \
  '  {"name": "below-ceiling", "argv": ["true"], "ceiling": 100},' \
  '  {"name": "way-over",      "argv": ["true"], "ceiling": 100},' \
  '  {"name": "kill-overhead", "argv": ["true"], "ceiling": 2}' \
  ']' > "$DC_T/${PFX}gate-legs.json"
mkdir -p "$DC_T/.git/gate-run/r1"
# EVERY RUN ROW IN THIS FIXTURE CARRIES AN EIGHTH FIELD OF `0`, the census's faithful value
# (TOOL-aGraftedHelix-5). A seven-field row is `uncensused` and set aside, so without it every arm
# below would grade the census rather than the rule it names.
{ printf 'at-ceiling\tfail\t124\t100.4\t0\t0\t-\t0\n'
  printf 'below-ceiling\tfail\t1\t40.0\t0\t0\t-\t0\n'
  printf 'way-over\tfail\t137\t400.0\t0\t0\t-\t0\n'
  printf 'kill-overhead\tfail\t124\t12.0\t0\t0\t-\t0\n'; } > "$DC_T/.git/gate-run/r1/1.leg"

dc_out=$("$DC_PY" "$DC_SCRIPT" --report 2>&1)
printf '%s\n' "$dc_out" | awk -F'\t' '$1=="at-ceiling" && $2=="100.0" {f=1} END{exit !f}' \
  && ok "a fail row AT its leg's ceiling is admitted as evidence" \
  || { nope "the row at the ceiling was not admitted — the change is absent"; printf '%s\n' "$dc_out" | sed 's/^/      /'; }
printf '%s\n' "$dc_out" | awk -F'\t' 'NF>=4 && $1=="below-ceiling" {f=1} END{exit !f}' \
  && nope "a fail row BELOW its ceiling was admitted — the ceiling comparison is gone" \
  || ok "a fail row below its ceiling stays excluded"
printf '%s\n' "$dc_out" | awk -F'\t' 'NF>=4 && $1=="way-over" {f=1} END{exit !f}' \
  && nope "a fail row at FOUR TIMES its ceiling was admitted — the window's upper edge is gone, which is the unbounded-run case" \
  || ok "a fail row at four times its ceiling stays excluded (the window is closed at the top)"
# THE CONTROL. A report that printed no table at all satisfies both exclusions above by finding
# nothing, which is the shape those two arms exist to rule out.
printf '%s\n' "$dc_out" | grep -q 'UNBACKED' \
  && printf '%s\n' "$dc_out" | grep 'UNBACKED' | grep -q 'below-ceiling' \
  && printf '%s\n' "$dc_out" | grep 'UNBACKED' | grep -q 'way-over' \
  && ok "control: both excluded legs are NAMED on the UNBACKED line, so the exclusions above are verdicts and not an empty report" \
  || { nope "the UNBACKED line does not name both excluded legs"; printf '%s\n' "$dc_out" | sed 's/^/      /'; }

# --- the WRITE path reads the ceilings too ---------------------------------------------------------
# The defaulted-parameter case, and it is the reason this arm drives `--write` rather than trusting
# the report. Give `read_runs` the ceilings map with a DEFAULT, pass it at `cmd_report` and forget
# `cmd_write`, and the only path that produces the tracked artifact keeps its `ok`-only behaviour
# while every arm above stays green. The merge-bar leg cannot see it either: it runs `--check`,
# which reads the two tracked files and no run file.
"$DC_PY" "$DC_SCRIPT" --write >/dev/null 2>&1
awk -F'\t' '$1=="at-ceiling" && $2=="100.0" {f=1} END{exit !f}' "$DC_EV" 2>/dev/null \
  && ok "--write records the ceiling-reaching leg's FAILING reading" \
  || { nope "--write wrote no row for the ceiling-reaching leg — the write path still filters on ok"; sed 's/^/      /' "$DC_EV" 2>/dev/null; }
awk -F'\t' '$1=="below-ceiling" || $1=="way-over" {f=1} END{exit !f}' "$DC_EV" 2>/dev/null \
  && { nope "--write recorded a row for a leg the window excludes"; sed 's/^/      /' "$DC_EV"; } \
  || ok "--write records neither excluded leg"

# --- AN ADMITTED FAILING ROW IS CLAMPED TO ITS CEILING (TOOL-aLeakedHandle-1 F6) -------------------
# Only the ceiling is a provable lower bound on the work: `timeout` killed the leg there, and the
# elapsed value on that path is the ceiling PLUS kill-path overhead, which `run-gates.sh`'s own
# rc=124 block states. The artifact is MONOTONE, so an entry carrying that overhead never comes back
# down and permanently inflates the headroom `--check` demands above it. An EQUALITY, not a bound:
# `< 12.0` is satisfied by the row being absent, which is the shape the `ok`-only filter this unit
# removed would produce.
awk -F'\t' '$1=="kill-overhead" && $2=="2.0" {f=1} END{exit !f}' "$DC_EV" 2>/dev/null \
  && ok "an admitted rc=124 row enters the artifact at its ceiling (2.0), not at its 12.0 elapsed" \
  || { nope "the admitted rc=124 row did not enter at its ceiling — kill-path teardown is being recorded as work, permanently"; sed 's/^/      /' "$DC_EV" 2>/dev/null; }

# --- the check-time sentence -----------------------------------------------------------------------
# Written by hand rather than chained off the `--write` above, so a defect there cannot make this
# arm fail for a reason that is not its own.
printf 'at-ceiling\t100.4\t1\ta\t2026-09-10\n' > "$DC_EV"
dc_chk=$("$DC_PY" "$DC_SCRIPT" --check 2>&1); dc_rc=$?
if [ "$dc_rc" != 0 ] && printf '%s\n' "$dc_chk" | grep -q 'REACHED in a recorded run'; then
  ok "--check exits non-zero and says the ceiling was REACHED in a recorded run"
else
  nope "--check did not report the reached ceiling (rc=$dc_rc)"; printf '%s\n' "$dc_chk" | sed 's/^/      /'
fi
printf '%s\n' "$dc_chk" | grep -q 'does not clear its evidenced maximum' \
  && nope "a REACHED ceiling still reports the headroom arithmetic, which invites sizing a new ceiling from a lower bound" \
  || ok "a reached ceiling does not report the headroom sentence"

# --- THE TWO READERS OF ONE ARTIFACT AGREE (TOOL-aLeakedHandle-1 F5) -------------------------------
# A PARITY arm, not two per-reader assertions, and the difference is the whole point. `--check` was
# amended to withdraw the headroom sentence from a ceiling-reaching reading; `--report` — the table
# an operator actually sizes a ceiling FROM — was left calling the same reading UNDER and printing a
# `need` target beside it. Two readers of one artifact get one arm that joins them, or the next
# amendment lands on one side again. Graded on the SAME two values both readers derive from.
dc_rep_state=$(printf '%s\n' "$dc_out" | awk -F'\t' '$1=="at-ceiling"{print $7}')
dc_rep_need=$(printf '%s\n' "$dc_out" | awk -F'\t' '$1=="at-ceiling"{print $6}')
if printf '%s\n' "$dc_chk" | grep -q 'REACHED in a recorded run' \
   && [ "$dc_rep_state" = "REACHED" ] && [ "$dc_rep_need" = "-" ]; then
  ok "--report and --check agree on a ceiling-reaching reading: both say REACHED, and the table offers no need target to size a ceiling from"
else
  nope "--report and --check disagree on a ceiling-reaching reading (report state='$dc_rep_state' need='$dc_rep_need') — the human-facing reader is the one still inviting a sizing"
fi
# THE CONTROL for the arm above: the headroom sentence must still exist for the row it was written
# for, or its absence is a default rather than a verdict.
printf 'below-ceiling\t40.0\t1\ta\t2026-09-10\n' > "$DC_EV"
"$DC_PY" "$DC_SCRIPT" --check 2>&1 | grep -q 'does not clear its evidenced maximum' \
  && ok "control: a row BELOW its ceiling still gets the headroom sentence" \
  || nope "no row gets the headroom sentence at all, so the arm above proves nothing"

# --- the admitted failing row must reach the number the gate consumes ------------------------------
# An `ok` reading BELOW the ceiling, alongside the failing one at it: admission that never reaches
# the maximum is admission that changed nothing.
printf 'at-ceiling\tok\t0\t20.0\t0\t0\t-\t0\n' >> "$DC_T/.git/gate-run/r1/1.leg"
dc_out=$("$DC_PY" "$DC_SCRIPT" --report 2>&1)
printf '%s\n' "$dc_out" | awk -F'\t' '$1=="at-ceiling" && $2=="100.0" && $3=="2" {f=1} END{exit !f}' \
  && ok "with an ok row below the ceiling too, the reported max is the FAILING row's seconds over both readings" \
  || { nope "the reported maximum is not the failing row's"; printf '%s\n' "$dc_out" | sed 's/^/      /'; }

# --- `--write --reset <leg>` ACTUALLY LOWERS, WITH THE OFFENDING RUN STILL RETAINED (F4) -----------
# The docstring rests the entire mitigation of the monotone-floor hazard on this escape, so the
# escape is EXERCISED rather than read. `--reset` bypassed the monotone hold and nothing else, which
# is inert for the whole GATE_RUN_KEEP window: `max(vals)` was re-derived from the same retained
# `.leg` rows and the identical value went straight back. That window is the only one an operator
# reaches for it in — the offending run is what put the row there — so the promise was falsifiable
# exactly where it was made and never falsified.
"$DC_PY" "$DC_SCRIPT" --write >/dev/null 2>&1
dc_before=$(awk -F'\t' '$1=="at-ceiling"{print $2}' "$DC_EV" 2>/dev/null)
"$DC_PY" "$DC_SCRIPT" --write --reset at-ceiling >/dev/null 2>&1
dc_after=$(awk -F'\t' '$1=="at-ceiling"{print $2}' "$DC_EV" 2>/dev/null)
# THE CONTROL FIRST: a reset that lowered nothing and a reset with nothing to lower produce the same
# `dc_after`, so the row it has to clear is proved present before the lowering is graded.
# Graded as a PROPERTY (the row is a ceiling-reaching reading) rather than against a literal, so it
# does not silently couple to whatever the block above last wrote into the evidence file.
awk -v a="$dc_before" 'BEGIN{exit !(a != "" && a+0 >= 100)}' \
  && ok "control: the pre-reset row ($dc_before) is a ceiling-reaching reading, so the reset has something to lower" \
  || nope "the pre-reset row is '$dc_before', below its 100s ceiling — the reset arm below would grade nothing"
if [ -n "$dc_before" ] && [ -n "$dc_after" ] \
   && awk -v a="$dc_before" -v b="$dc_after" 'BEGIN{exit !(b<a)}'; then
  ok "--write --reset LOWERED the row while the run that produced the reading was still retained ($dc_before -> $dc_after)"
else
  nope "--write --reset left the row at '$dc_after' — the documented escape from an admitted killed reading is inert for the whole retention window"
fi
# THE ARM THAT ACTUALLY GRADES THE ESCAPE, and the one the arm above cannot be (TOOL-aLeakedHandle-1
# D1). A reset that lowers the row for exactly ONE invocation satisfies every assertion up to here:
# the second revision of this escape filtered the killed reading per-process and left it sitting in
# the retention window, so the next ordinary `--write` re-admitted it, `max(vals)` handed the cleared
# value back, and the summary said `1 raised`. 100.0 -> 20.0 -> 100.0, all three greens. What
# separates a discard from a filter is therefore what the row READS one ordinary write later, and
# nothing shorter than that write can ask it.
"$DC_PY" "$DC_SCRIPT" --write >/dev/null 2>&1
dc_later=$(awk -F'\t' '$1=="at-ceiling"{print $2}' "$DC_EV" 2>/dev/null)
if [ -n "$dc_later" ] \
   && awk -v a="$dc_after" -v b="$dc_later" 'BEGIN{exit !(a != "" && b+0 == a+0)}'; then
  ok "the reset value ($dc_after) SURVIVES the next ordinary --write, with the run that produced the killed reading still retained"
else
  nope "an ordinary --write put the row back to '$dc_later' from the same retained killed reading — the reset lasted one invocation, not the retention window"
fi
# THE SUMMARY LINE IS GRADED TOO, because it is the only feedback `--write` gives and it was
# reporting the opposite of what happened (D4). A reset re-deriving the value already stored was
# forced out of the monotone hold by its own `name not in reset` clause and counted as a RAISE.
# TWO RESETS BACK TO BACK, deliberately: the equal-value case is only reachable on the SECOND, and
# re-running the reset is exactly the gesture an operator makes when the first appeared not to
# stick. Graded on the COUNTER against the row's own movement, not on the row alone — the row is
# unchanged either way, which is what made this invisible.
"$DC_PY" "$DC_SCRIPT" --write --reset at-ceiling >/dev/null 2>&1
dc_noop_pre=$(awk -F'\t' '$1=="at-ceiling"{print $2}' "$DC_EV" 2>/dev/null)
dc_noop=$("$DC_PY" "$DC_SCRIPT" --write --reset at-ceiling 2>&1)
dc_noop_row=$(awk -F'\t' '$1=="at-ceiling"{print $2}' "$DC_EV" 2>/dev/null)
dc_raised=$(printf '%s\n' "$dc_noop" | grep -o '[0-9]* raised' | head -1 | cut -d' ' -f1)
if awk -v r="$dc_noop_row" -v p="$dc_noop_pre" 'BEGIN{exit !(r != "" && p != "" && r+0 == p+0)}' \
   && [ "$dc_raised" = 0 ]; then
  ok "a repeated reset re-derives the identical value ($dc_noop_pre -> $dc_noop_row) and reports no movement (raised=$dc_raised)"
else
  nope "a repeated reset left the row at '$dc_noop_row' from '$dc_noop_pre' and printed '$dc_raised raised' — a count of work nobody did, in the only line --write prints"
fi

# AND WHEN NOTHING SURVIVES THE RESET, THE ROW GOES. `kill-overhead` has only the killed reading, so
# a reset leaves it nothing to re-derive from. Carrying the previous row forward there would hand
# back the exact value the operator asked to clear while printing that the reset ran, which is worse
# than doing nothing because it looks like it worked. UNBACKED is `--check`'s reported, non-failing
# state, and the next ordinary `--write` re-derives the leg once a finished run is in the window.
"$DC_PY" "$DC_SCRIPT" --write >/dev/null 2>&1
awk -F'\t' '$1=="kill-overhead"{f=1} END{exit !f}' "$DC_EV" 2>/dev/null \
  && ok "control: the ordinary write restored kill-overhead's row, so its absence below is the reset's doing" \
  || nope "kill-overhead has no row before the drop arm, so that arm would pass by finding nothing"
"$DC_PY" "$DC_SCRIPT" --write --reset kill-overhead >/dev/null 2>&1
awk -F'\t' '$1=="kill-overhead"{f=1} END{exit !f}' "$DC_EV" 2>/dev/null \
  && { nope "a reset leg with no surviving reading kept its old row — the reset silently restored the value it was asked to clear"; sed 's/^/      /' "$DC_EV" 2>/dev/null; } \
  || ok "a reset leg with no surviving reading loses its row rather than carrying the cleared value forward"
awk -F'\t' '$1=="at-ceiling"{f=1} END{exit !f}' "$DC_EV" 2>/dev/null \
  && ok "control: the untouched leg kept its row on that same write, so the drop above is a verdict and not an emptied file" \
  || nope "no row survived that write at all — the drop arm above proves nothing"
# THE DROP HAS THE IDENTICAL LIFETIME QUESTION, so it gets the identical arm. A dropped row whose
# killed reading is still retained comes straight back on the next ordinary write, at the value the
# operator cleared, and the absence asserted above would have been true for one invocation only.
"$DC_PY" "$DC_SCRIPT" --write >/dev/null 2>&1
dc_ko_later=$(awk -F'\t' '$1=="kill-overhead"{print $2}' "$DC_EV" 2>/dev/null)
dc_ac_later=$(awk -F'\t' '$1=="at-ceiling"{print $2}' "$DC_EV" 2>/dev/null)
# ITS OWN CONTROL, because the arm below grades an ABSENCE and an absence is what an empty file, a
# failed write and a working drop all look like. The untouched leg proves this write produced rows.
[ -n "$dc_ac_later" ] \
  && ok "control: the untouched leg still reads $dc_ac_later after that write, so the absence graded below is a verdict and not an empty file" \
  || nope "no row at all survived the write before the drop-lifetime arm, so that arm would pass by finding nothing"
[ -z "$dc_ko_later" ] \
  && ok "the dropped row STAYS dropped across the next ordinary --write, rather than being re-derived from the killed reading it was cleared of" \
  || nope "an ordinary --write re-derived kill-overhead at '$dc_ko_later' from the reading the reset discarded — the drop lasted one invocation"

# --- THE RESET LEG IS THE ONLY LEG WITH A READING (TOOL-aLeakedHandle-1 D3) ------------------------
# The state the DEAD-PROBE return was preempting: `cmd_write` asked "what survives the reset" and
# printed the answer to "was anything measured at all", so a reset naming the only leg with a
# retained reading exited 2 saying nothing was measured — of readings it had just excluded itself —
# and the stale row it was asked to clear survived. Reachable without contrivance: GATE_LEGS
# produces a one-leg bar, guards scope a run to a handful, and resetting every leg that currently
# has a retained reading is the plain case. The fixture above cannot see it, because `at-ceiling`
# keeps an `ok` row there and `runs` is never empty.
printf 'at-ceiling\tfail\t124\t100.4\t0\t0\t-\t0\n' > "$DC_T/.git/gate-run/r1/1.leg"
"$DC_PY" "$DC_SCRIPT" --write >/dev/null 2>&1
dc_lonely_pre=$(awk -F'\t' '$1=="at-ceiling"{print $2}' "$DC_EV" 2>/dev/null)
awk -v a="$dc_lonely_pre" 'BEGIN{exit !(a != "" && a+0 >= 100)}' \
  && ok "control: the sole-reading leg holds a ceiling-reaching row ($dc_lonely_pre) before the reset, so the arm below has something to clear" \
  || nope "the sole-reading leg reads '$dc_lonely_pre' before the reset — the arm below would grade an absence"
dc_lonely=$("$DC_PY" "$DC_SCRIPT" --write --reset at-ceiling 2>&1); dc_lonely_rc=$?
dc_lonely_row=$(awk -F'\t' '$1=="at-ceiling"{print $2}' "$DC_EV" 2>/dev/null)
if [ "$dc_lonely_rc" = 0 ] && [ -z "$dc_lonely_row" ] \
   && ! printf '%s\n' "$dc_lonely" | grep -q 'DEAD PROBE'; then
  ok "resetting the only leg with a reading runs the drop path: exit 0, the row gone, and no DEAD PROBE misdiagnosis"
else
  nope "resetting the only leg with a reading exited $dc_lonely_rc leaving the row at '$dc_lonely_row' — the liveness return fired above the drop path it was supposed to let through"
  printf '%s\n' "$dc_lonely" | sed 's/^/      /'
fi
# THE LIVENESS CONTROL FOR THAT SPLIT. Asking the emptiness question without the reset filter must
# not stop it being asked: with the run record genuinely empty, DEAD PROBE still fires, or the arm
# above is satisfied by a check that was deleted rather than moved.
rm -f "$DC_T/.git/gate-run/r1/1.leg"
dc_dead=$("$DC_PY" "$DC_SCRIPT" --write 2>&1); dc_dead_rc=$?
if [ "$dc_dead_rc" = 2 ] && printf '%s\n' "$dc_dead" | grep -q 'DEAD PROBE'; then
  ok "control: with no retained reading at all, --write still exits 2 with DEAD PROBE"
else
  nope "control: an empty run record no longer reports DEAD PROBE (rc=$dc_dead_rc) — the liveness assertion was removed, not relocated"
fi

# --- the docstring is the only written statement of any of this ------------------------------------
# §5 rests the whole mitigation of the monotone-floor hazard on it, so it is OBSERVED rather than
# assumed. The substrings are named by the criterion, not chosen here, so the arm grades content
# rather than a builder's choice of grep.
dc_doc=$("$DC_PY" -c 'import ast,sys
for n in ast.parse(open(sys.argv[1],encoding="utf-8").read()).body:
    if isinstance(n, ast.FunctionDef) and n.name == "read_runs":
        print(ast.get_docstring(n) or "")' "$DC_SCRIPT" 2>&1)
dc_miss=""
for dc_w in ceiling slow contended hung; do
  printf '%s\n' "$dc_doc" | grep -q -- "$dc_w" || dc_miss="$dc_miss $dc_w"
done
[ -z "$dc_miss" ] \
  && ok "read_runs's docstring states the ceiling comparison and names slow, contended and hung as the causes it cannot tell apart" \
  || nope "read_runs's docstring omits:$dc_miss — a rule with no written statement, or a statement of what it cannot distinguish that omits it"
printf '%s\n' "$dc_doc" | grep -q -- '--reset' \
  && ok "read_runs's docstring names the --write --reset <leg> escape, which is the half a reader ACTS on" \
  || nope "read_runs's docstring omits --reset, so the entire mitigation of the monotone-floor hazard ships undocumented"

# --- A READING TAKEN OUTSIDE THE RUNNER (TOOL-cMendedVintage-17) -----------------------------------
# The circularity the flag breaks: a ceiling is raised from the evidence of a COMPLETED run, a leg
# killed at its ceiling completes none, and its killed reading enters the monotone file AT that
# ceiling — so the declared mechanism cannot reach exactly the legs whose bounds fire. Two healthy
# legs were raised by hand from quiet re-runs during the build that filed this row, and the hand-edit
# is what these arms grade the replacement of.
#
# THE RUN RECORD IS EMPTY HERE, left that way by the DEAD-PROBE control above, and that is the
# fixture rather than an accident: the state this flag exists for is one where nothing admissible
# was recorded for the leg being raised, and an implementation whose liveness return fires above the
# flag refuses the only case it was built for. That return has already been repaired once for this
# exact shape one section up.
dc_obs=$(GOV_NODE=z "$DC_PY" "$DC_SCRIPT" --write --observed 'at-ceiling=853' \
           --how 'quiet re-run, nothing else on the box' 2>&1); dc_obs_rc=$?
dc_obs_row=$(awk -F'\t' '$1=="at-ceiling"{print $2}' "$DC_EV" 2>/dev/null)
if [ "$dc_obs_rc" = 0 ] && awk -v v="$dc_obs_row" 'BEGIN{exit !(v != "" && v+0 == 853)}'; then
  ok "--write --observed admits a reading taken outside the runner with the run record EMPTY ($dc_obs_row), which is the state a leg killed at its ceiling is in"
else
  nope "--write --observed exited $dc_obs_rc leaving the row at '$dc_obs_row' — the out-of-band reading was refused in the one state it exists for"
  printf '%s\n' "$dc_obs" | sed 's/^/      /'
fi
# DISTINGUISHABLE OR IT IS WORTHLESS. An out-of-band number that reads like an in-band one is how a
# ceiling becomes a number nobody chose, which is the failure the margin file's header already names.
# Both halves the ruling requires are graded here: the NODE it was taken on and HOW it was taken.
awk -F'\t' '$1=="at-ceiling" && $4=="z" && $6=="quiet re-run, nothing else on the box" {f=1} END{exit !f}' "$DC_EV" 2>/dev/null \
  && ok "the out-of-band row carries the node it was taken on and the operator's account of how, in the artifact itself" \
  || { nope "the out-of-band row does not carry its node and conditions — the reading is indistinguishable from one the runner produced"; sed 's/^/      /' "$DC_EV" 2>/dev/null; }
# THE CONTROL, and the arm above is a claim about nothing without it: a source column that said the
# same thing on every row would satisfy that grep and tell two kinds of reading apart for nobody.
printf 'below-ceiling\tok\t0\t30.0\t0\t0\t-\t0\n' > "$DC_T/.git/gate-run/r1/1.leg"
"$DC_PY" "$DC_SCRIPT" --write >/dev/null 2>&1
awk -F'\t' '$1=="below-ceiling" && $6=="runner" {f=1} END{exit !f}' "$DC_EV" 2>/dev/null \
  && ok "control: a row this tool derived from the run record spells a different source, so the column separates the two kinds" \
  || { nope "a runner-derived row does not spell its own source — the column cannot tell the two kinds apart"; sed 's/^/      /' "$DC_EV" 2>/dev/null; }
# AND IT SURVIVES AN ORDINARY WRITE, provenance included. A source that reverted to the runner's on
# the next refresh would relabel a typed number as an observed one, silently, one command later.
awk -F'\t' '$1=="at-ceiling" && $2=="853.0" && $6=="quiet re-run, nothing else on the box" {f=1} END{exit !f}' "$DC_EV" 2>/dev/null \
  && ok "the out-of-band row and its stated provenance SURVIVE an ordinary --write that measured nothing for that leg" \
  || { nope "an ordinary --write lost the out-of-band row or relabelled its source — a typed number would be read as an observed one"; sed 's/^/      /' "$DC_EV" 2>/dev/null; }
# AND AGAIN WITH THE KILLED READING BACK IN THE WINDOW, which is a DIFFERENT code path and the only
# one the real case takes. Above, the leg had no retained reading at all and its row was carried by
# the carry-forward for legs this run measured nothing for. A leg raised out-of-band because its
# bound fired still HAS its killed reading in the retention window — that is what put the row there
# — so the row is carried by the monotone hold instead, which is where a rebuilt tuple can quietly
# relabel a typed number as a runner's. Staging exactly that relabel left every arm here green until
# this fixture line existed, which is the could-not-fail shape one level up.
printf 'at-ceiling\tfail\t124\t100.4\t0\t0\t-\t0\n' >> "$DC_T/.git/gate-run/r1/1.leg"
"$DC_PY" "$DC_SCRIPT" --write >/dev/null 2>&1
awk -F'\t' '$1=="at-ceiling" && $2=="853.0" && $6=="quiet re-run, nothing else on the box" {f=1} END{exit !f}' "$DC_EV" 2>/dev/null \
  && ok "the out-of-band row outranks the leg's own killed reading and keeps its source through the monotone hold" \
  || { nope "the killed reading displaced the out-of-band row or relabelled its source — the ceiling is held above the bound that fired again"; sed 's/^/      /' "$DC_EV" 2>/dev/null; }
# A READING THAT RAISES NOTHING IS REFUSED, not absorbed. The file is monotone, so admitting a lower
# number writes a fresh row and moves no value — the operator's gesture answered by a report of work
# that did not happen, which is the shape this whole artifact is arranged against.
dc_lo=$(GOV_NODE=z "$DC_PY" "$DC_SCRIPT" --write --observed 'at-ceiling=100' --how 'quiet' 2>&1); dc_lo_rc=$?
dc_lo_row=$(awk -F'\t' '$1=="at-ceiling"{print $2}' "$DC_EV" 2>/dev/null)
if [ "$dc_lo_rc" != 0 ] && awk -v v="$dc_lo_row" 'BEGIN{exit !(v+0 == 853)}'; then
  ok "an --observed reading at or under the recorded maximum is REFUSED and writes nothing (row still $dc_lo_row)"
else
  nope "a non-raising --observed reading exited $dc_lo_rc leaving the row at '$dc_lo_row' — a silent no-op reported as a write"
fi
# EVERY MISSING HALF OF THE CLAIM IS A REFUSAL. A reading with no stated conditions, one naming a leg
# that does not exist, and one whose node was defaulted rather than stated are all the hand-edit this
# flag replaces wearing a command's clothes; the fourth is the gesture made on a read-only verb,
# where accepting the ordinary output back would read as acceptance of a reading stored nowhere.
dc_ref_i=0
while [ "$dc_ref_i" -lt 4 ]; do
  case "$dc_ref_i" in
    0) dc_ref_out=$(GOV_NODE=z "$DC_PY" "$DC_SCRIPT" --write --observed 'at-ceiling=9999' 2>&1)
       dc_ref_rc=$?; dc_ref_what="a reading with no --how account of the conditions" ;;
    1) dc_ref_out=$(GOV_NODE=z "$DC_PY" "$DC_SCRIPT" --write --observed 'no-such-leg=9999' --how 'quiet' 2>&1)
       dc_ref_rc=$?; dc_ref_what="a reading for a leg the manifest does not carry" ;;
    2) dc_ref_out=$(GOV_NODE="" "$DC_PY" "$DC_SCRIPT" --write --observed 'at-ceiling=9999' --how 'quiet' 2>&1)
       dc_ref_rc=$?; dc_ref_what="a reading whose node would have to be defaulted" ;;
    # `--report` RATHER THAN `--check`, and the choice is the difference between an arm and a
    # decoration: this fixture's ceilings fail, so `--check` exits non-zero with the guard gone as
    # readily as with it there, and the arm would pass over a deleted refusal. `--report` exits 0
    # on the same fixture, so only the refusal can make this case non-zero.
    3) dc_ref_out=$(GOV_NODE=z "$DC_PY" "$DC_SCRIPT" --report --observed 'at-ceiling=9999' --how 'quiet' 2>&1)
       dc_ref_rc=$?; dc_ref_what="a reading handed to a read-only verb" ;;
  esac
  dc_ref_row=$(awk -F'\t' '$1=="at-ceiling"{print $2}' "$DC_EV" 2>/dev/null)
  if [ "$dc_ref_rc" != 0 ] && awk -v v="$dc_ref_row" 'BEGIN{exit !(v+0 == 853)}'; then
    ok "REFUSED: $dc_ref_what (rc=$dc_ref_rc, row untouched at $dc_ref_row)"
  else
    nope "$dc_ref_what exited $dc_ref_rc and left the row at '$dc_ref_row' — it was admitted, or admitted quietly"
    printf '%s\n' "$dc_ref_out" | sed 's/^/      /'
  fi
  dc_ref_i=$((dc_ref_i+1))
done
# THE SECOND HALF OF THE RULING. `--check` called an unbacked ceiling REPORTED-and-not-a-failure, so
# a never-measured bound and a trusted one read the same to anyone scanning the output. UNBACKED is
# left alone — a leg that has never run still has nothing to be measured against, and a way to type a
# reading in does not change that. What changed is the word "backed", which now covers a duration
# this tool watched the runner produce AND one an operator measured elsewhere. The second kind is
# named, with the node and the conditions it was taken under.
dc_chk=$("$DC_PY" "$DC_SCRIPT" --check 2>&1)
printf '%s\n' "$dc_chk" | grep -q 'OUTSIDE the' \
  && printf '%s\n' "$dc_chk" | grep 'OUTSIDE the' | grep -q 'at-ceiling' \
  && printf '%s\n' "$dc_chk" | grep 'OUTSIDE the' | grep -q 'quiet re-run, nothing else on the box' \
  && ok "--check names the out-of-band-backed leg with its node and stated conditions, rather than counting it as backed and saying nothing" \
  || { nope "--check does not separate an out-of-band-backed ceiling from one the runner measured"; printf '%s\n' "$dc_chk" | sed 's/^/      /'; }
printf '%s\n' "$dc_chk" | grep 'OUTSIDE the' | grep -q 'below-ceiling' \
  && nope "--check named a runner-derived leg on its out-of-band line — the line reports every backed leg and separates nothing" \
  || ok "control: the runner-derived leg is absent from that line, so naming above is a verdict and not a roll-call"
# THE REACHED SENTENCE IS A CLAIM ABOUT PROVENANCE, and it is false over an out-of-band row. It says
# the reading is a LOWER BOUND on the work and that no new ceiling may be sized from it, which holds
# of a duration `timeout` cut short and of nothing else. Said over a quiet measurement an operator
# took to completion, it withdraws the invitation in the exact case this flag exists to extend it.
# The failing verdict is unchanged either way — the ceiling is under the evidenced maximum — so what
# is graded here is which sentence the operator is handed, and whether it carries the floor.
dc_reach=$(printf '%s\n' "$dc_chk" | grep 'at-ceiling' | grep 'REACHED')
[ -z "$dc_reach" ] \
  && ok "an out-of-band reading above its ceiling is NOT called a reached bound, because nothing killed it" \
  || { nope "an out-of-band reading is reported as a reached ceiling and a lower bound on the work — the operator is told not to size a ceiling from the one reading this flag exists to let them size one from"; printf '%s\n' "$dc_reach" | sed 's/^/      /'; }
printf '%s\n' "$dc_chk" | grep 'at-ceiling' | grep -q 'does not clear its evidenced maximum' \
  && ok "it gets the headroom sentence instead, which states the floor such a ceiling has to clear" \
  || { nope "an out-of-band reading above its ceiling produced neither sentence — the row fails with no target to raise the ceiling to"; printf '%s\n' "$dc_chk" | sed 's/^/      /'; }
rm -rf "$DC_T"; unset GOV_NODE

# --- ONLY A CENSUSED-CLEAN READING ARGUES A CEILING (TOOL-aGraftedHelix-5) -------------------------
# A fixture of its own, for the reason the one above gives: `--write` writes beside the script. One
# run holds four `ok` readings of L, one per census state — 10 s at foreign 0, 50 s at 2, 60 s at
# `unknown`, 70 s as a seven-field row — and one of M at foreign 1, so every count below is PINNED.
CN_T=$(mktemp -d)
mkdir -p "$CN_T/${PFX}${KIT}" "$CN_T/.git/gate-run/r1"
cp "$ROOT/${PFX}${KIT}/derive-ceilings.py" "$ROOT/${PFX}${KIT}/ceiling-margin.txt" "$CN_T/${PFX}${KIT}/" \
  || { echo "evidence-test: cannot copy the ceiling kit for the census arms"; exit 2; }
( cd "$CN_T" && git init -q --template= -b main . ) >/dev/null 2>&1
CN_SCRIPT="$CN_T/${PFX}${KIT}/derive-ceilings.py"; CN_EV="$CN_T/${PFX}${KIT}/ceiling-evidence.txt"
# The planted rows below are node a's, and the runner writes here are node a's too, so the hold this
# fixture grades compares one node's rows (TOOL-dWitnessedBar-10 S7). Unset when the fixture goes.
export GOV_NODE=a
printf '%s\n' '[' '  {"name": "L", "argv": ["true"], "ceiling": 100},' '  {"name": "M", "argv": ["true"], "ceiling": 100}' ']' \
  > "$CN_T/${PFX}gate-legs.json"
{ printf 'L\tok\t0\t10.0\t0\t0\t-\t0\n'
  printf 'L\tok\t0\t50.0\t0\t0\t-\t2\n'
  printf 'L\tok\t0\t60.0\t0\t0\t-\tunknown\n'
  printf 'L\tok\t0\t70.0\t0\t0\t-\n'
  printf 'M\tok\t0\t30.0\t0\t0\t-\t1\n'; } > "$CN_T/.git/gate-run/r1/1.leg"
cn_rep=$( cd "$CN_T" && "$DC_PY" "$CN_SCRIPT" --report 2>&1 )
# AC7. The `aside` column is LAST, so a reason a later unit inserts leaves it where it is read.
printf '%s\n' "$cn_rep" | awk -F'\t' '$1 == "L" && $2 == "10.0" && $3 == "1" && $NF == "3" { f = 1 } END { exit !f }' \
  && ok "AC7 L argues from its one faithful reading, max 10.0, with 3 readings set aside" \
  || { nope "AC7 L's row admits a contended or uncensused reading"; printf '%s\n' "$cn_rep" | sed 's/^/      /'; }
# The two counts asserted APART, so a reason inserted between them leaves this arm standing.
cn_set=$(printf '%s\n' "$cn_rep" | grep '^# set aside:')
printf '%s' "$cn_set" | grep -q '[^0-9]2 contended' && printf '%s' "$cn_set" | grep -q '[^0-9]2 uncensused' \
  && ok "AC7 the set-aside line names 2 contended and 2 uncensused" \
  || { nope "AC7 the set-aside line reads '$cn_set'"; printf '%s\n' "$cn_rep" | sed 's/^/      /'; }
printf '%s\n' "$cn_rep" | grep 'SET ASIDE' | grep -qw M && ! printf '%s\n' "$cn_rep" | grep 'UNBACKED' | grep -qw M \
  && ok "AC7 M, every reading set aside, is named on its own line and not as UNBACKED" \
  || { nope "AC7 M is reported as UNBACKED, or not at all"; printf '%s\n' "$cn_rep" | sed 's/^/      /'; }
# AC8. A set-aside reading moves no row, and the summary line counts it.
printf '# hdr\nL\t40.0\t1\ta\t2026-09-10\trunner\nM\t25.0\t1\ta\t2026-09-10\trunner\n' > "$CN_EV"
cn_w=$( cd "$CN_T" && "$DC_PY" "$CN_SCRIPT" --write 2>&1 )
awk -F'\t' '$1 == "L" && $2 == "40.0" { f = 1 } END { exit !f }' "$CN_EV" 2>/dev/null \
  && printf '%s' "$cn_w" | grep -q '[^0-9]2 contended' && printf '%s' "$cn_w" | grep -q '[^0-9]2 uncensused' \
  && ok "AC8 L's row holds at 40.0 and the summary names 2 contended and 2 uncensused" \
  || { nope "AC8 a set-aside reading moved L's row, or the summary does not count them"; printf '%s\n' "$cn_w" | sed 's/^/      /'; sed 's/^/      /' "$CN_EV"; }
# AC9 reads the header that write rendered: the tracked artifact's must be the same bytes.
[ "$(grep '^#' "$CN_EV")" = "$(grep '^#' "$ROOT/${PFX}${KIT}/ceiling-evidence.txt")" ] \
  && ok "AC9 the tracked evidence file carries the header --write renders" \
  || nope "AC9 the tracked ceiling-evidence.txt header differs from the one --write renders — re-render it"
awk '/^## The run record/ { s = 1; next } /^## / { s = 0 } s && /foreign/ && /key · foreign/ { f = 1 } END { exit !f }' "$ROOT/${PFX}${KIT}/README.md" \
  && ok "AC9 the README's run-record section lists the eighth field, foreign" \
  || nope "AC9 the README's run-record section does not list foreign among the .leg fields"
printf 'M\tok\t0\t30.0\t0\t0\t-\t1\n' > "$CN_T/.git/gate-run/r1/1.leg"
cn_rows=$(grep -v '^#' "$CN_EV"); cn_w=$( cd "$CN_T" && "$DC_PY" "$CN_SCRIPT" --write 2>&1 ); cn_rc=$?
[ "$cn_rc" = 0 ] && ! printf '%s' "$cn_w" | grep -q 'DEAD PROBE' && [ "$(grep -v '^#' "$CN_EV")" = "$cn_rows" ] \
  && ok "AC8 with every reading set aside --write exits 0, says no DEAD PROBE, and holds every row" \
  || { nope "AC8 a record of set-aside readings read as DEAD PROBE or moved a row (rc=$cn_rc)"; printf '%s\n' "$cn_w" | sed 's/^/      /'; }
# AC13. The manual route stays admitted, and the header it renders says it is uncensused.
cn_w=$( cd "$CN_T" && GOV_NODE=z "$DC_PY" "$CN_SCRIPT" --write --observed 'L=55' --how 'quiet host, no other session' 2>&1 ); cn_rc=$?
[ "$cn_rc" = 0 ] && awk -F'\t' '$1 == "L" && $2 == "55.0" && $6 == "quiet host, no other session" { f = 1 } END { exit !f }' "$CN_EV" 2>/dev/null \
  && grep '^#' "$CN_EV" | grep -q 'admitted uncensused' \
  && ok "AC13 --observed still writes L from its reading, and the rendered header says that route is admitted uncensused" \
  || { nope "AC13 the manual route was refused, or no header line says it is uncensused (rc=$cn_rc)"; printf '%s\n' "$cn_w" | sed 's/^/      /'; }
awk '/^## Every leg may declare a `ceiling`/ { s = 1; next } /^## / { s = 0 } s && /TOOL-cMendedVintage-17/ && /uncensused/ { f = 1 } END { exit !f }' "$ROOT/${PFX}${KIT}/README.md" \
  && ok "AC13 the README's ceiling section names the --observed route uncensused under TOOL-cMendedVintage-17" \
  || nope "AC13 the README's ceiling section does not say the --observed route is uncensused"
# THE LIVENESS CONTROL: a record holding no reading at all is still a DEAD PROBE.
rm -f "$CN_T/.git/gate-run/r1/1.leg"
cn_w=$( cd "$CN_T" && "$DC_PY" "$CN_SCRIPT" --write 2>&1 ); cn_rc=$?
[ "$cn_rc" = 2 ] && printf '%s' "$cn_w" | grep -q 'DEAD PROBE' \
  && ok "AC8 control: a record holding no reading still exits 2 with DEAD PROBE" \
  || nope "AC8 control: an empty record no longer reports DEAD PROBE (rc=$cn_rc)"
rm -rf "$CN_T"; unset GOV_NODE

# --- EVIDENCE KEYED BY LEG AND NODE, AND THE WALL RECORD (TOOL-dWitnessedBar-10 AC7, AC8, AC10) -----
# A fixture of its own: the ceiling script and the profiler beside a planted margin of floor 1 s and
# fraction 0.5, so a ceiling of 16 s clears L's node-a 10.0 (needs 15) and does NOT clear a 12.0 (needs
# 18). Node b's run record holds 12.0. A `--write` that overwrote node a's row, or a `--check` reading
# one row per leg, reds an arm below; so does a write under a defaulted node. The profiler records the
# last record of a planted log as node b's wall row, and refuses a `--scoped` last record.
NK_T=$(mktemp -d)
mkdir -p "$NK_T/${PFX}${KIT}" "$NK_T/.git/gate-run/r1"
cp "$ROOT/${PFX}${KIT}/derive-ceilings.py" "$ROOT/${PFX}${KIT}/profile_bar.py" "$NK_T/${PFX}${KIT}/" \
  || { echo "evidence-test: cannot copy the ceiling kit for the node arms"; exit 2; }
( cd "$NK_T" && git init -q --template= -b main . ) >/dev/null 2>&1
printf '1\t0.5\n' > "$NK_T/${PFX}${KIT}/ceiling-margin.txt"
printf '%s\n' '[' '  {"name": "L", "argv": ["true"], "ceiling": 16}' ']' > "$NK_T/${PFX}gate-legs.json"
NK_EV="$NK_T/${PFX}${KIT}/ceiling-evidence.txt"
printf '# hdr\nL\t10.0\t1\ta\t2026-09-10\trunner\n' > "$NK_EV"
printf 'L\tok\t0\t12.0\t0\t0\t-\t0\n' > "$NK_T/.git/gate-run/r1/1.leg"
nk_a=$(awk -F'\t' '$1=="L" && $4=="a"' "$NK_EV")
nk_before=$(<"$NK_EV")
# AC8 first, so the file it must leave untouched is the planted one.
nk_w=$( cd "$NK_T" && unset GOV_NODE && "$DC_PY" "$NK_T/${PFX}${KIT}/derive-ceilings.py" --write 2>&1 ); nk_rc=$?
[ "$nk_rc" = 1 ] && [[ $nk_w == *GOV_NODE* ]] && [ "$(<"$NK_EV")" = "$nk_before" ] \
  && ok "AC8 --write with GOV_NODE unset exits 1 naming GOV_NODE, and the evidence bytes are unchanged" \
  || { nope "AC8 --write with GOV_NODE unset wrote, or did not refuse naming GOV_NODE (rc=$nk_rc)"; printf '%s\n' "$nk_w" | sed 's/^/      /'; }
nk_w=$( cd "$NK_T" && GOV_NODE=b "$DC_PY" "$NK_T/${PFX}${KIT}/derive-ceilings.py" --write 2>&1 ); nk_rc=$?
[ "$nk_rc" = 0 ] && [ "$(awk -F'\t' '$1=="L" && $4=="a"' "$NK_EV")" = "$nk_a" ] \
  && awk -F'\t' '$1=="L" && $2=="12.0" && $4=="b" {f=1} END{exit !f}' "$NK_EV" \
  && ok "AC7 GOV_NODE=b --write adds L's node-b row at 12.0 and carries node a's 10.0 row byte-identical" \
  || { nope "AC7 node b's write overwrote node a's row, or wrote no node-b row (rc=$nk_rc)"; sed 's/^/      /' "$NK_EV"; }
nk_c=$( cd "$NK_T" && "$DC_PY" "$NK_T/${PFX}${KIT}/derive-ceilings.py" --check 2>&1 ); nk_rc=$?
[ "$nk_rc" = 1 ] && [[ $'\n'$nk_c == *$'\n''CEILING-EVIDENCE FAILED — L: ceiling 16s does not clear its evidenced maximum 12.0s'* ]] \
  && ok "AC7 --check grades L's ceiling against 12.0, the largest reading across nodes, and reds it" \
  || { nope "AC7 --check did not grade L against the node-b maximum (rc=$nk_rc)"; printf '%s\n' "$nk_c" | sed 's/^/      /'; }
[[ $'\n'$nk_c$'\n' == *$'\n''ceiling-evidence: 0 of 1 legs evidenced on one node only'$'\n'* ]] \
  && ok "AC9 --check prints the one-node line, 0 of 1 once L carries rows for a and b" \
  || { nope "AC9 --check printed no one-node line, or a wrong count"; printf '%s\n' "$nk_c" | sed 's/^/      /'; }
NK_WALL="$NK_T/${PFX}${KIT}/bar-wall-evidence.txt"; NK_LOG="$NK_T/profile.jsonl"
printf '%s\n' '{"at": "2026-11-20T10:00:00+02:00", "sha": "1234abcd", "full": true, "wall": 812.34, "width": 6, "legs": [{"verdict": "ok"}, {"verdict": "skip"}]}' > "$NK_LOG"
nk_p=$( cd "$NK_T" && GOV_NODE=b "$DC_PY" "$NK_T/${PFX}${KIT}/profile_bar.py" --record --out "$NK_LOG" 2>&1 ); nk_rc=$?
[ "$nk_rc" = 0 ] && [ "$(grep -v '^#' "$NK_WALL" 2>/dev/null)" = $'b\t2026-11-20\t1234abcd\t812.3\t1\t6' ] \
  && ok "AC10 --record writes one node-b row carrying the full record's wall seconds" \
  || { nope "AC10 --record wrote no node-b row, or not the record's wall (rc=$nk_rc)"; printf '%s\n' "$nk_p" | sed 's/^/      /'; }
nk_before=$(<"$NK_WALL")
printf '%s\n' '{"at": "2026-11-21T10:00:00+02:00", "sha": "99999999", "full": false, "wall": 5.0, "width": 6, "legs": []}' >> "$NK_LOG"
nk_p=$( cd "$NK_T" && GOV_NODE=b "$DC_PY" "$NK_T/${PFX}${KIT}/profile_bar.py" --record --out "$NK_LOG" 2>&1 ); nk_rc=$?
[ "$nk_rc" = 1 ] && [ "$(<"$NK_WALL")" = "$nk_before" ] \
  && ok "AC10 a --scoped last record is refused with exit 1 and nothing written" \
  || { nope "AC10 a guarded run was recorded as a whole-bar wall (rc=$nk_rc)"; printf '%s\n' "$nk_p" | sed 's/^/      /'; }
rm -rf "$NK_T"

# --- A READING TAKEN DURING A MEMORY PAUSE ARGUES NO CEILING (TOOL-aGraftedHelix-7 AC10) -----------
# One run, one `pauses` episode from epoch 1000 to 1010, and three `ok` readings of L at foreign 0:
# 10 s from 995 to 1005 (inside the episode), 20 s from 1020 to 1040 (after it), 30 s from 970 to 1000
# (it TOUCHES the episode's start, which is the instant a held leg dispatched). Every count PINNED.
PZ_T=$(mktemp -d)
mkdir -p "$PZ_T/${PFX}${KIT}" "$PZ_T/.git/gate-run/r1"
cp "$ROOT/${PFX}${KIT}/derive-ceilings.py" "$ROOT/${PFX}${KIT}/ceiling-margin.txt" "$PZ_T/${PFX}${KIT}/" \
  || { echo "evidence-test: cannot copy the ceiling kit for the pause arms"; exit 2; }
( cd "$PZ_T" && git init -q --template= -b main . ) >/dev/null 2>&1
printf '%s\n' '[' '  {"name": "L", "argv": ["true"], "ceiling": 300}' ']' > "$PZ_T/${PFX}gate-legs.json"
# The row is the runner's seven-field shape, held by `spawn` (TOOL-aSparedSpawn-2): a reader that takes
# exactly six fields sets nothing aside, and a spawn-held episode is contention like a memory-held one.
printf '1000\t1010\t10\t0\t90\tfell\tspawn\n' > "$PZ_T/.git/gate-run/r1/pauses"
{ printf 'L\tok\t0\t10.0\t995000000000\t1005000000000\t-\t0\n'
  printf 'L\tok\t0\t20.0\t1020000000000\t1040000000000\t-\t0\n'
  printf 'L\tok\t0\t30.0\t970000000000\t1000000000000\t-\t0\n'; } > "$PZ_T/.git/gate-run/r1/1.leg"
pz_rep=$( cd "$PZ_T" && "$DC_PY" "$PZ_T/${PFX}${KIT}/derive-ceilings.py" --report 2>&1 )
printf '%s\n' "$pz_rep" | awk -F'\t' '$1 == "L" && $2 == "30.0" && $3 == "2" && $NF == "1" { f = 1 } END { exit !f }' \
  && ok "AC10 L reads a max of 30.0 from 2 readings with 1 set aside: the overlapping one, not the one touching the edge" \
  || { nope "AC10 L's row admits the reading taken during the pause, or sets aside the one touching its start"; printf '%s\n' "$pz_rep" | sed 's/^/      /'; }
printf '%s\n' "$pz_rep" | grep '^# set aside:' | grep -q '[^0-9]1 paused' \
  && ok "AC10 the set-aside line names 1 paused" \
  || { nope "AC10 the set-aside line does not name 1 paused"; printf '%s\n' "$pz_rep" | sed 's/^/      /'; }
rm -rf "$PZ_T"

# --- THE PASS-BUDGET GATE (TOOL-aNimbleMend-3 AC2 to AC8) -------------------------------------------
# `pass_legs.py --budget` grades the rows carrying `pass_leg` against the budget, the limit and the
# cap, and `derive-ceilings.py --check` carries it. A fixture of its own: the kit's two scripts and
# the margin, one hand-written cost file, and one planted manifest per finding, each named by
# GATE_LEGS. Every leg is `chunk` product with a ceiling of 1000 unless its manifest says otherwise.
# The sums are PINNED to the owner's 600 and 690; the cap is read from `--figures`, never typed.
# NO pass-leg evidence file exists here, so the predicate answers `no-red` for every product leg and
# the two cost findings are reachable only by asking the cost row directly.
# WHAT THIS DOES NOT CHECK: the last-seconds half of the cap finding, which needs an evidence file,
# and the exit-2 refusals, which need the constants edited.
PB_T=$(mktemp -d); PB_K="$PB_T/${PFX}${KIT}"
mkdir -p "$PB_K"
cp "$ROOT/${PFX}${KIT}/pass_legs.py" "$ROOT/${PFX}${KIT}/derive-ceilings.py" "$ROOT/${PFX}${KIT}/ceiling-margin.txt" "$PB_K/" \
  || { echo "evidence-test: cannot copy the ceiling kit for the pass-budget arms"; exit 2; }
( cd "$PB_T" && git init -q --template= -b main . ) >/dev/null 2>&1
PB_CAP=$("$DC_PY" "$PB_K/pass_legs.py" --figures 2>/dev/null | tr -d '\r' | cut -f3)
case "$PB_CAP" in ''|*[!0-9]*) echo "evidence-test: pass_legs.py --figures printed no cap"; exit 2 ;; esac
write_pb_legs() { # manifest name · count · leg prefix -> <count> declared product legs
  local i rows=""
  for ((i = 1; i <= $2; i++)); do
    rows="$rows${rows:+,}"$'\n'"  {\"name\": \"$3$i\", \"pass_leg\": true, \"argv\": [\"true\"], \"chunk\": \"product\", \"ceiling\": 1000}"
  done
  printf '[%s\n]\n' "$rows" > "$PB_T/$1.json"
}
write_pb_cost() { printf '%s\t%s\t1\ta\t2026-11-12\trunner\n' "$1" "$2" >> "$PB_K/ceiling-evidence.txt"; }   # leg · seconds
run_pb() { # manifest name · script · verb -> PB_RC, and both streams in PB_OUT
  PB_OUT=$( cd "$PB_T" && GATE_LEGS="$PB_T/$1.json" "$DC_PY" "$PB_K/${2:-pass_legs.py}" "${3:---budget}" 2>&1 | tr -d '\r'; exit "${PIPESTATUS[0]}" ); PB_RC=$?
}
print_pb_out() { printf '%s\n' "$PB_OUT" | sed 's/^/      /'; }
write_pb_legs green 6 g; write_pb_legs band 7 b; write_pb_legs over 7 o
write_pb_legs cap 1 capleg; write_pb_legs bare 1 bareleg
printf '%s\n' '[' '  {"name": "plain", "argv": ["true"], "chunk": "product", "ceiling": 1000}' ']' > "$PB_T/none.json"
printf '%s\n' '[' \
  '  {"name": "c-self", "pass_leg": true, "argv": ["true"], "chunk": "selftests", "ceiling": 1000},' \
  '  {"name": "c-e2e", "pass_leg": true, "argv": ["true"], "chunk": "e2e", "ceiling": 1000},' \
  '  {"name": "c-unat", "pass_leg": true, "argv": ["bash", "x/check-unattended.sh"], "chunk": "product", "ceiling": 1000},' \
  '  {"name": "c-kit", "pass_leg": true, "argv": ["true"], "chunk": "product", "subject": "kit", "ceiling": 1000}' \
  ']' > "$PB_T/class.json"
printf '# hdr\n' > "$PB_K/ceiling-evidence.txt"
for pb_i in 1 2 3 4 5 6 7; do
  [ "$pb_i" = 7 ] || write_pb_cost "g$pb_i" 100.0
  write_pb_cost "b$pb_i" 95.0; write_pb_cost "o$pb_i" 100.0
done
write_pb_cost capleg1 "$((PB_CAP + 1)).0"; write_pb_cost plain 1.0
for pb_i in c-self c-e2e c-unat c-kit; do write_pb_cost "$pb_i" 1.0; done
pb_sum="pass-budget: 6 leg(s) declared, 600.0s against a 600s budget and a 690s limit, cap ${PB_CAP}s"

# AC2. A list at exactly the budget is clean, and an empty list says it graded nothing.
run_pb green
[ "$PB_RC" = 0 ] && [ "$(printf '%s\n' "$PB_OUT" | tail -n 1)" = "$pb_sum" ] && ! printf '%s\n' "$PB_OUT" | grep -q 'WARN' \
  && ok "AC2 six legs summing to exactly the budget exit 0 on the summary line, with no warning" \
  || { nope "AC2 a list at exactly the budget did not read clean (rc=$PB_RC)"; print_pb_out; }
run_pb none
[ "$PB_RC" = 0 ] && [ "$(printf '%s\n' "$PB_OUT" | tail -n 1)" = "pass-budget: 0 leg(s) declared" ] && ! printf '%s\n' "$PB_OUT" | grep -q 'WARN' \
  && ok "AC2 a manifest with no declared row exits 0 on the zero line" \
  || { nope "AC2 an empty declared list did not print the zero line (rc=$PB_RC)"; print_pb_out; }
# AC3. The band between the budget and the limit warns and is no finding.
run_pb band
[ "$PB_RC" = 0 ] && [ "$(printf '%s\n' "$PB_OUT" | grep -c '^pass-budget: WARN')" = 1 ] \
  && printf '%s\n' "$PB_OUT" | grep '^pass-budget: WARN' | grep -q '665' \
  && printf '%s\n' "$PB_OUT" | tail -n 1 | grep -q '^pass-budget: 7 leg(s) declared' \
  && ok "AC3 seven legs summing to 665 exit 0 with one WARN line ahead of the summary" \
  || { nope "AC3 the tolerance band is a finding, or passes with no line (rc=$PB_RC)"; print_pb_out; }
# AC4. Past the limit is the finding, and it names the sum and the limit.
run_pb over
[ "$PB_RC" = 1 ] && [ "$(printf '%s\n' "$PB_OUT" | grep -c '^PASS-BUDGET FAILED')" = 1 ] \
  && printf '%s\n' "$PB_OUT" | grep '^PASS-BUDGET FAILED' | grep '700' | grep -q '690s limit' \
  && ok "AC4 seven legs summing to 700 exit 1 on one failure line naming 700 and the 690s limit" \
  || { nope "AC4 a list over the limit did not red (rc=$PB_RC)"; print_pb_out; }
# AC5. The cost is asked directly: no evidence file is here, so the predicate alone answers `no-red`.
run_pb cap
[ ! -e "$PB_K/pass-leg-evidence.txt" ] && [ "$PB_RC" = 1 ] \
  && printf '%s\n' "$PB_OUT" | grep '^PASS-BUDGET FAILED' | grep 'capleg1' | grep -q "over the ${PB_CAP}s cap" \
  && ok "AC5 a leg costing one second over the cap exits 1 and is named, with no pass-leg evidence file" \
  || { nope "AC5 a leg over the cap was not named (rc=$PB_RC)"; print_pb_out; }
run_pb bare
[ ! -e "$PB_K/pass-leg-evidence.txt" ] && [ "$PB_RC" = 1 ] \
  && printf '%s\n' "$PB_OUT" | grep '^PASS-BUDGET FAILED' | grep 'bareleg1' | grep -q 'no cost row' \
  && ok "AC5 a declared leg with no cost row exits 1 and is named" \
  || { nope "AC5 a leg with no cost row was not named (rc=$PB_RC)"; print_pb_out; }
# AC6. One failure line per leg: three excluded classes, and the kit-subject leg the runner would hold.
run_pb class
pb_ok=1
[ "$PB_RC" = 1 ] && [ "$(printf '%s\n' "$PB_OUT" | grep -c '^PASS-BUDGET FAILED')" = 4 ] || pb_ok=0
for pb_i in 'c-self: .*`selftest`' 'c-e2e: .*`e2e`' 'c-unat: .*`unattended-gate`' 'c-kit: .*runner would hold'; do
  [ "$(printf '%s\n' "$PB_OUT" | grep -c "^PASS-BUDGET FAILED — $pb_i")" = 1 ] || pb_ok=0
done
[ "$pb_ok" = 1 ] \
  && ok "AC6 four failure lines, one per leg: selftest, e2e, unattended-gate, and the kit-subject leg as held by the runner" \
  || { nope "AC6 the class manifest did not red once per leg (rc=$PB_RC)"; print_pb_out; }
# AC7. The ceiling check carries the arm, red and green.
run_pb over derive-ceilings.py --check
[ "$PB_RC" = 1 ] && printf '%s\n' "$PB_OUT" | grep '^PASS-BUDGET FAILED' | grep '700' | grep -q '690s limit' \
  && ok "AC7 derive-ceilings.py --check exits 1 over the over-limit manifest and prints the limit finding" \
  || { nope "AC7 the ceiling check did not carry the budget finding (rc=$PB_RC)"; print_pb_out; }
run_pb green derive-ceilings.py --check
[ "$PB_RC" = 0 ] && printf '%s\n' "$PB_OUT" | grep -q '^ceiling-evidence: ' && printf '%s\n' "$PB_OUT" | grep -qxF "$pb_sum" \
  && ok "AC7 over the green manifest it exits 0 with the ceiling-evidence summary and the pass-budget summary" \
  || { nope "AC7 the ceiling check over a green list did not print both summaries (rc=$PB_RC)"; print_pb_out; }
# TOOL-aNimbleMend-13 AC3 AC4. The rule answers `kit-subject` for a row the runner would hold, ahead
# of `no-red`. The evidence file is planted HERE, after the arms above that need it absent. `k-kit`
# and `k-plain` hold the same red row and the same cost row and differ in `subject` alone, so
# `k-plain` reading `selected` is the liveness half: a fixture whose evidence nobody read would
# leave both rows undeclared and prove nothing about the clause.
printf '# window\t1\t-\t-\ta\t2026-11-12\nk-kit\t3\t1.0\nk-plain\t3\t1.0\n' > "$PB_K/pass-leg-evidence.txt"
write_pb_cost k-kit 1.0; write_pb_cost k-plain 1.0
printf '%s\n' '[' '  {' '    "name": "k-kit",' '    "argv": ["true"], "chunk": "product", "subject": "kit", "ceiling": 1000' '  },' \
  '  {' '    "name": "k-plain",' '    "argv": ["true"], "chunk": "product", "ceiling": 1000' '  }' ']' > "$PB_T/kit13.json"
run_pb kit13 pass_legs.py --report
[ "$PB_RC" = 0 ] && [ "$(printf '%s\n' "$PB_OUT" | grep -c "^kit-subject"$'\t'".*"$'\t'"k-kit$")" = 1 ] \
  && [ "$(printf '%s\n' "$PB_OUT" | grep -c "^selected"$'\t'".*"$'\t'"k-plain$")" = 1 ] \
  && ok "13-AC3 --report reads the kit-subject row kit-subject and its twin without the subject selected" \
  || { nope "13-AC3 a kit-subject row holding a red row and a cost row is not excluded as kit-subject (rc=$PB_RC)"; print_pb_out; }
run_pb kit13 pass_legs.py --apply
[ "$PB_RC" = 0 ] && [ "$(grep -c '"pass_leg": true' "$PB_T/kit13.json")" = 1 ] \
  && [ "$(grep -A1 '"name": "k-plain"' "$PB_T/kit13.json" | grep -c '"pass_leg": true')" = 1 ] \
  && ok "13-AC3 --apply declares the twin and leaves the kit-subject row undeclared" \
  || { nope "13-AC3 --apply declared the kit-subject row, or declared nothing (rc=$PB_RC)"; print_pb_out; }
printf '%s\n' '[' '  {"name": "k-kit", "pass_leg": true, "argv": ["true"], "chunk": "product", "subject": "kit", "ceiling": 1000}' ']' > "$PB_T/kit13d.json"
run_pb kit13d
[ "$PB_RC" = 1 ] && [ "$(printf '%s\n' "$PB_OUT" | grep -c '^PASS-BUDGET FAILED — k-kit: .*runner would hold')" = 1 ] \
  && ok "13-AC4 a hand-declared kit-subject row holding a red row is still the budget gate's held finding" \
  || { nope "13-AC4 a declared kit-subject row with a red row drew no held finding (rc=$PB_RC)"; print_pb_out; }
rm -f "$PB_K/pass-leg-evidence.txt"
# AC8. Without its sibling the check says the budget was not graded, and its own verdict stands.
rm -rf "$PB_K/pass_legs.py" "$PB_K/__pycache__"
run_pb over derive-ceilings.py --check
[ "$PB_RC" = 0 ] && printf '%s\n' "$PB_OUT" | grep -q '^pass-budget: not graded' && ! printf '%s\n' "$PB_OUT" | grep -q 'Traceback' \
  && ok "AC8 with pass_legs.py removed the ceiling check exits 0 on a not-graded line" \
  || { nope "AC8 a missing pass_legs.py broke the ceiling check (rc=$PB_RC)"; print_pb_out; }
rm -rf "$PB_T"

# --- THE PASS-LEG RULE AND ITS VERBS (TOOL-aNimbleMend-15 S8, with S2 and S3) -----------------------
# `--write`, `--report`, `--check` and `--apply` of `pass_legs.py` over TOOL-aNimbleMend-2's fixtures
# F and B, as code: a scratch repository holding a copy of the module, a hand-written manifest named
# by GATE_LEGS, a cost file beside the module, and a planted run log and gate ledger under its git
# directory. F's legs, with the cap at 120: `a-cheap` and `b-mid` are selected; `c-stale` is over the
# cap by its ledger seconds alone; `d-self`, `e-unatt` and `g-e2e` are of an excluded class;
# `f-nomeas` has no cost row; `h-quiet` has no red; `i-scoped` carries `scope_of` naming `a-cheap`.
# The run log holds nine bars, one PASS-LEG line whose fail fields name `h-quiet` and `a-cheap`, and
# one line that is no `ev=once`: neither may move a count or the window (S2).
# WHAT THIS DOES NOT CHECK: the ledger read from a second git directory, the later-row-wins half of
# the last seconds, a failing name the manifest no longer carries, and the Refusal of
# `render_pass_field` on an edit that would change more than the field.
PW_T=$(mktemp -d); PW_K="$PW_T/${PFX}${KIT}"; PW_M="$PW_T/legs.json"; PW_GD="$PW_T/.git"
mkdir -p "$PW_K"
cp "$ROOT/${PFX}${KIT}/pass_legs.py" "$PW_K/" \
  || { echo "evidence-test: cannot copy pass_legs.py for the pass-leg rule arms"; exit 2; }
( cd "$PW_T" && git init -q --template= -b main . ) >/dev/null 2>&1
mkdir -p "$PW_GD/runlog"
run_pw() { # node tag, or - for GOV_NODE unset · verb -> PW_RC, and both streams in PW_OUT
  PW_OUT=$( cd "$PW_T" && if [ "$1" = - ]; then unset GOV_NODE; else export GOV_NODE="$1"; fi
            GATE_LEGS="$PW_M" "$DC_PY" "$PW_K/pass_legs.py" "$2" 2>&1 | tr -d '\r'; exit "${PIPESTATUS[0]}" ); PW_RC=$?
}
print_pw_out() { printf '%s\n' "$PW_OUT" | sed 's/^/      /'; }
write_pw_row() { # name · chunk · argv body · extra keys, or "" · "," unless it is the last row
  printf '  {\n    "name": "%s",\n    "argv": [%s], "chunk": "%s"%s\n  }%s\n' "$1" "$3" "$2" "$4" "$5"
}
write_pw_cost() { printf '%s\t%s\t1\tf\t2026-11-12\trunner\n' "$1" "$2" >> "$PW_K/ceiling-evidence.txt"; }   # leg · seconds
write_pw_last() { printf '%s\t%s\tok\t-\t100\n' "$1" "$2" >> "$PW_GD/gate-ledger.tsv"; }                     # leg · seconds
write_pw_log() { # "<leg>:<reds> ..." -> nine bars, bar k failing every leg whose reds are k or more
  local k pair line f
  : > "$PW_GD/runlog/gates.log"
  for k in 1 2 3 4 5 6 7 8 9; do
    line="p=gates"$'\t'"ev=once"$'\t'"run=bar$k"$'\t'"started=s$k"; f=0
    for pair in $1; do
      if [ "${pair#*:}" -ge "$k" ]; then f=$((f + 1)); line="$line"$'\t'"fail.$f=${pair%:*}"; fi
    done
    printf '%s\n' "$line" >> "$PW_GD/runlog/gates.log"
  done
}
{
  printf '[\n'
  write_pw_row a-cheap product '"true"' '' ,
  write_pw_row b-mid declarations '"true"' '' ,
  write_pw_row c-stale declarations '"true"' '' ,
  write_pw_row d-self selftests '"true"' '' ,
  write_pw_row e-unatt declarations '"bash", "x/check-unattended.sh"' '' ,
  write_pw_row f-nomeas product '"true"' '' ,
  write_pw_row g-e2e e2e '"true"' '' ,
  write_pw_row h-quiet product '"true"' '' ,
  write_pw_row i-scoped product '"true"' ', "scope_of": "a-cheap"' ''
  printf ']\n'
} > "$PW_M"
printf '# hdr\n' > "$PW_K/ceiling-evidence.txt"; : > "$PW_GD/gate-ledger.tsv"
write_pw_cost a-cheap 2.0; write_pw_cost b-mid 100.0; write_pw_cost c-stale 90.0; write_pw_cost d-self 1.0
write_pw_cost e-unatt 3.0; write_pw_cost g-e2e 5.0; write_pw_cost h-quiet 1.0
write_pw_last a-cheap 2.0; write_pw_last b-mid 90.0; write_pw_last c-stale 300.0; write_pw_last d-self 1.0
write_pw_last e-unatt 3.0; write_pw_last f-nomeas 5.0; write_pw_last g-e2e 5.0; write_pw_last h-quiet 1.0
write_pw_log "a-cheap:4 b-mid:5 c-stale:6 d-self:9 e-unatt:9 f-nomeas:7 g-e2e:3 i-scoped:1"
printf 'p=gates\tev=once\trun=pass-20261112T000000Z\tstarted=s10\tfail.1=h-quiet\tfail.2=a-cheap\n' >> "$PW_GD/runlog/gates.log"
printf 'p=gates\tev=start\trun=bar9\tstarted=s11\tfail.1=h-quiet\n' >> "$PW_GD/runlog/gates.log"

# GOV_NODE unset refuses before a byte is written, and names the variable.
run_pw - --write
[ "$PW_RC" = 2 ] && printf '%s\n' "$PW_OUT" | grep -q '^pass-legs: REFUSED — --write needs GOV_NODE set' \
  && [ ! -e "$PW_K/pass-leg-evidence.txt" ] && ! grep -q '"pass_leg"' "$PW_M" \
  && ok "S8 --write with GOV_NODE unset exits 2 naming GOV_NODE, and writes neither the evidence nor a field" \
  || { nope "S8 --write with GOV_NODE unset did not refuse, or wrote something (rc=$PW_RC)"; print_pw_out; }
# --write distils the log: reds per leg from the bars, last seconds from the ledger.
run_pw f --write
pw_rows=$(grep -v '^#' "$PW_K/pass-leg-evidence.txt" 2>/dev/null | tr -d '\r')
pw_want=$(printf '%s\t%s\t%s\n' a-cheap 4 2.0 b-mid 5 90.0 c-stale 6 300.0 d-self 9 1.0 e-unatt 9 3.0 f-nomeas 7 5.0 g-e2e 3 5.0 i-scoped 5 -)
[ "$PW_RC" = 0 ] && [ "$pw_rows" = "$pw_want" ] \
  && ok "S8 --write under GOV_NODE=f writes one row per leg with a red: its reds and its last seconds, and none for h-quiet" \
  || { nope "S8 --write did not write the evidence rows the run log and the ledger hold (rc=$PW_RC)"; print_pw_out; printf '%s\n' "$pw_rows" | sed 's/^/      | /'; }
printf '%s\n' "$pw_rows" | grep -qx "i-scoped"$'\t'"5"$'\t'"-" && printf '%s\n' "$pw_rows" | grep -qx "a-cheap"$'\t'"4"$'\t'"2.0" \
  && ok "S8 the scope_of credit: i-scoped holds its own red plus a-cheap's four, and a-cheap keeps four" \
  || nope "S8 a row carrying scope_of was not credited its parent's reds, or the credit moved the parent's"
# S2. The pass-leg line and the line that is no bar moved neither the bars, the reds nor the window.
grep -q "^# window"$'\t'"9"$'\t'"s1"$'\t'"s9"$'\t'"f"$'\t' "$PW_K/pass-leg-evidence.txt" \
  && ! printf '%s\n' "$pw_rows" | grep -q '^h-quiet' && printf '%s\n' "$PW_OUT" | grep -q 'from 9 bar(s)' \
  && ok "S2 a run-log line whose run id opens pass- is no bar: nine bars, the window ends at s9, and its fail fields add no red" \
  || { nope "S2 a pass-leg run was counted as a bar, or its fail fields as reds"; grep '^# window' "$PW_K/pass-leg-evidence.txt" | sed 's/^/      | /'; }
[ "$(grep -c '"pass_leg": true' "$PW_M")" = 2 ] \
  && [ "$(grep -A1 -E '"name": "(a-cheap|b-mid)"' "$PW_M" | grep -c '"pass_leg": true')" = 2 ] \
  && ok "S8 --write applies the field: exactly a-cheap and b-mid carry it" \
  || { nope "S8 --write left the field on other rows than a-cheap and b-mid"; grep -B1 '"pass_leg"' "$PW_M" | sed 's/^/      | /'; }
# --report: one row per verdict, the ranked legs first in fill order, then the excluded in manifest order.
run_pw f --report
pw_got=$(printf '%s\n' "$PW_OUT" | grep -v '^#' | sed 1d | cut -f1,5)
pw_want=$(printf '%s\t%s\n' selected a-cheap selected b-mid over-cap c-stale selftest d-self unattended-gate e-unatt \
  unevidenced f-nomeas e2e g-e2e no-red h-quiet unevidenced i-scoped)
[ "$PW_RC" = 0 ] && [ "$pw_got" = "$pw_want" ] \
  && ok "S8 --report gives each leg its verdict: the selected two by score, then the excluded in manifest order" \
  || { nope "S8 --report's verdicts or their order moved (rc=$PW_RC)"; print_pw_out; }
# --check: green on what --apply wrote, red on a typed field, on a removed one, and on a moved line.
run_pw f --check
[ "$PW_RC" = 0 ] && [ "$PW_OUT" = "pass-legs: 2 declared, 102.0s of 600s" ] \
  && ok "S8 --check over the applied manifest exits 0 on the declared count and sum" \
  || { nope "S8 --check is not green over what --apply wrote (rc=$PW_RC)"; print_pw_out; }
cp "$PW_M" "$PW_T/good.json"
sed 's/^    "name": "h-quiet",$/&\n    "pass_leg": true,/' "$PW_T/good.json" > "$PW_M"
run_pw f --check
[ "$PW_RC" = 1 ] && printf '%s\n' "$PW_OUT" | grep -qxF 'pass-legs: `h-quiet` carries a pass_leg field the rule does not give it' \
  && printf '%s\n' "$PW_OUT" | grep -qxF 'pass-legs: the field is derived, never typed — run `pass_legs.py --apply`' \
  && ok "S8 --check exits 1 naming a row whose field was typed by hand, with the remedy line" \
  || { nope "S8 a hand-typed pass_leg field did not red --check (rc=$PW_RC)"; print_pw_out; }
sed '/^    "name": "a-cheap",$/{n;d;}' "$PW_T/good.json" > "$PW_M"
run_pw f --check
[ "$PW_RC" = 1 ] && printf '%s\n' "$PW_OUT" | grep -qxF 'pass-legs: `a-cheap` is selected and carries no pass_leg field' \
  && ok "S8 --check exits 1 naming a selected row whose field was removed" \
  || { nope "S8 a removed pass_leg field did not red --check (rc=$PW_RC)"; print_pw_out; }
sed 's/^    "pass_leg": true,$/      "pass_leg": true,/' "$PW_T/good.json" > "$PW_M"
run_pw f --check
[ "$PW_RC" = 1 ] && printf '%s\n' "$PW_OUT" | grep -qxF "pass-legs: the manifest's bytes differ from what --apply writes" \
  && ok "S8 --check exits 1 on the right rows carrying the field at another indent, which is a real difference of text" \
  || { nope "S8 a pass_leg line --apply would not write did not red --check (rc=$PW_RC)"; print_pw_out; }
# S3. A CRLF checkout of the same manifest is no difference, and a real one keeps the file's line ending.
sed 's/$/\r/' "$PW_T/good.json" > "$PW_M"; pw_sum=$(cksum < "$PW_M")
run_pw f --check
[ "$PW_RC" = 0 ] && [ "$PW_OUT" = "pass-legs: 2 declared, 102.0s of 600s" ] \
  && ok "S3 --check over a CRLF copy of the applied manifest exits 0" \
  || { nope "S3 --check compared the rendered text with the raw CRLF bytes (rc=$PW_RC)"; print_pw_out; }
run_pw f --apply
[ "$PW_RC" = 0 ] && [ "$(cksum < "$PW_M")" = "$pw_sum" ] \
  && ok "S3 --apply over that CRLF copy writes nothing: its bytes are unchanged" \
  || { nope "S3 --apply rewrote a CRLF manifest that held no real difference (rc=$PW_RC)"; print_pw_out; }
sed '/^    "name": "a-cheap",$/{n;d;}' "$PW_T/good.json" | sed 's/$/\r/' > "$PW_M"
run_pw f --apply
[ "$PW_RC" = 0 ] && [ "$(cksum < "$PW_M")" = "$pw_sum" ] \
  && ok "S3 --apply over a CRLF manifest missing a field writes it back and keeps CRLF on every line" \
  || { nope "S3 --apply did not restore the field, or changed the file's line ending (rc=$PW_RC)"; print_pw_out; }
cp "$PW_T/good.json" "$PW_M"
# A scope_of naming no row refuses before the log is read; a run log gone is a DEAD PROBE, nothing written.
sed 's/"scope_of": "a-cheap"/"scope_of": "no-such-leg"/' "$PW_T/good.json" > "$PW_M"; pw_sum=$(cksum < "$PW_K/pass-leg-evidence.txt")
run_pw f --write
[ "$PW_RC" = 2 ] && printf '%s\n' "$PW_OUT" | grep -qF 'pass-legs: REFUSED — `i-scoped` carries scope_of `no-such-leg`, a name no manifest row carries' \
  && [ "$(cksum < "$PW_K/pass-leg-evidence.txt")" = "$pw_sum" ] \
  && ok "S8 --write refuses a scope_of naming no manifest row with exit 2, and leaves the evidence unmoved" \
  || { nope "S8 an unknown scope_of parent did not refuse --write (rc=$PW_RC)"; print_pw_out; }
cp "$PW_T/good.json" "$PW_M"; pw_m_sum=$(cksum < "$PW_M")
mv "$PW_GD/runlog/gates.log" "$PW_T/gates.log.aside"
run_pw f --write
[ "$PW_RC" = 1 ] && printf '%s\n' "$PW_OUT" | grep -q '^pass-legs: DEAD PROBE — .* is absent or holds no bar line, so there is no red history to rank by. Nothing was written.$' \
  && [ "$(cksum < "$PW_K/pass-leg-evidence.txt")" = "$pw_sum" ] && [ "$(cksum < "$PW_M")" = "$pw_m_sum" ] \
  && ok "S8 --write with no run log exits 1 on DEAD PROBE, and the evidence and the manifest are unmoved" \
  || { nope "S8 an absent run log was read as zero reds, or --write did not exit 1 (rc=$PW_RC)"; print_pw_out; }
# Fixture B: seven legs of one cost. The fill takes six at exactly the budget and reads the seventh over.
{
  printf '[\n'
  for pw_i in 1 2 3 4 5 6; do write_pw_row "p$pw_i" product '"true"' '' ,; done
  write_pw_row p7 product '"true"' '' ''
  printf ']\n'
} > "$PW_M"
printf '# hdr\n' > "$PW_K/ceiling-evidence.txt"; : > "$PW_GD/gate-ledger.tsv"
for pw_i in 1 2 3 4 5 6 7; do write_pw_cost "p$pw_i" 100.0; done
write_pw_log "p1:7 p2:6 p3:5 p4:4 p5:3 p6:2 p7:1"
run_pw f --write
run_pw f --report
pw_got=$(printf '%s\n' "$PW_OUT" | grep -v '^#' | sed 1d | cut -f1,5)
pw_want=$(printf '%s\t%s\n' selected p1 selected p2 selected p3 selected p4 selected p5 selected p6 over-budget p7)
[ "$PW_RC" = 0 ] && [ "$pw_got" = "$pw_want" ] \
  && ok "S8 over fixture B the fill selects p1 to p6 at exactly the budget and reads p7 over-budget" \
  || { nope "S8 the fill walk moved: p1 to p6 are not the selected six, or p7 is not over-budget (rc=$PW_RC)"; print_pw_out; }
run_pw f --check
[ "$PW_RC" = 0 ] && [ "$PW_OUT" = "pass-legs: 6 declared, 600.0s of 600s" ] \
  && ok "S8 --check over fixture B prints six declared legs at 600.0s of 600s" \
  || { nope "S8 --check over fixture B is not green on six legs at the budget (rc=$PW_RC)"; print_pw_out; }
# A FRESH INSTALL HOLDS NO MANIFEST BESIDE THE KIT, and this kit's staged row runs --check there in
# every bar's preflight: green and said. GATE_LEGS is unset here, as the leg shim leaves it, and the
# fixture kit's sibling manifest was never written. A path GATE_LEGS names and that is absent refuses.
PW_OUT=$( cd "$PW_T" && unset GATE_LEGS; "$DC_PY" "$PW_K/pass_legs.py" --check 2>&1 | tr -d '\r'; exit "${PIPESTATUS[0]}" ); PW_RC=$?
[ "$PW_RC" = 0 ] && [ ! -e "$PW_K/../gate-legs.json" ] && printf '%s\n' "$PW_OUT" | grep -q '^pass-legs: not derived, no leg manifest at ' \
  && ok "--check with no manifest beside the kit and GATE_LEGS unset exits 0 on a not-derived line" \
  || { nope "--check refused a fresh install that holds no manifest beside the kit (rc=$PW_RC)"; print_pw_out; }
# A MANIFEST THE DEPLOY FILE NAMES (TOOL-dHomeGraded-1 S6): an adopter whose bar is its own keeps gov's
# legs in the file `[gate_runner].file` names, and with GATE_LEGS unset that file is read, not the sibling.
mkdir -p "$PW_T/.governance"
printf '[gate_runner]\nkind = "manifest"\nfile = "legs.json"\n' > "$PW_T/.governance/deploy.toml"
PW_OUT=$( cd "$PW_T" && unset GATE_LEGS; GOV_NODE=f "$DC_PY" "$PW_K/pass_legs.py" --check 2>&1 | tr -d '\r'; exit "${PIPESTATUS[0]}" ); PW_RC=$?
[ "$PW_RC" = 0 ] && [ "$PW_OUT" = "pass-legs: 6 declared, 600.0s of 600s" ] \
  && ok "--check with GATE_LEGS unset reads the manifest [gate_runner].file names" \
  || { nope "--check did not read the manifest the deploy file names (rc=$PW_RC)"; print_pw_out; }
rm -rf "$PW_T/.governance"
rm -f "$PW_M"
run_pw f --check
[ "$PW_RC" = 2 ] && printf '%s\n' "$PW_OUT" | grep -q '^pass-legs: REFUSED — the leg manifest .* does not read as JSON' \
  && ok "--check still refuses with exit 2 when the manifest GATE_LEGS names is absent" \
  || { nope "--check read an absent manifest GATE_LEGS names as not derived (rc=$PW_RC)"; print_pw_out; }
rm -rf "$PW_T"

# --- THE WORKER'S BUILTINS KEEP TODAY'S BYTES (TOOL-aSparedSpawn-4 AC1 to AC4, AC6, AC7) -----------
# The worker reads its clock, its output, its log name and its key with builtins where it spawned. Each
# arm grades the cut runner against what the spawning spelling produced, computed here by that spelling,
# and then against a copy with each builtin swapped back for a variant that loses the byte it pins,
# which must red. The copies sit OUTSIDE the scratch tree, so a copy's own bytes are no input of a key.
# WHAT THIS DOES NOT CHECK: a mode where the host ignores `chmod`, announced as a skip; and the spawn
# count itself, which the run-log suite's SPAWNS arm holds.
SB_T=$(mktemp -d); SB_K=$(mktemp -d)
build_sb_kit() { # name · runner file -> $SB_K/<name>/run-gates.sh beside its three siblings
  mkdir -p "$SB_K/$1" && cp "$2" "$SB_K/$1/run-gates.sh" \
    && cp "$ROOT/${PFX}${KIT}/gate-fingerprint.sh" "$ROOT/${PFX}${KIT}/gate-profiles.txt" "$ROOT/${PFX}${KIT}/pass_legs.py" "$SB_K/$1/"
}
run_sb_bar() { # tree · kit name · manifest · VAR=value… -> its rc, its output in $SB_K/<kit>.out
  local t=$1 k=$2 m=$3; shift 3
  ( cd "$t" && env -u GATE_BASE -u GATE_FULL -u GATE_REUSE -u GATE_JOBS -u GATE_PROFILES -u GATE_DOCS_BASE \
      GATE_TURNSTILE=0 GATE_WALL=0 GATE_LEGS="$m" LC_ALL=C.UTF-8 "$@" bash "$SB_K/$k/run-gates.sh" > "$SB_K/$k.out" 2>&1; echo $? )
}
read_sb_run() { local c=""; IFS= read -r c < "$1/.git/gate-run/current" 2>/dev/null; SB_RUN="$1/.git/gate-run/$c"; }   # -> SB_RUN
( cd "$SB_T" && git init -q --template= -b main . \
    && mkdir -p ga/sub gb && printf 'one\n' > ga/one.txt && printf 'two\n' > ga/sub/two.txt \
    && printf 'f\n' > gb/f.txt && printf 'g\n' > gb/g.txt && git add -A && git commit -qm seed \
    && git remote add origin ../origin.git && git update-ref refs/remotes/origin/main HEAD \
    && git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main ) >/dev/null 2>&1
# A dirty tree: an edited tracked file, an untracked one under a guard, a staged edit.
printf 'edited\n' >> "$SB_T/ga/one.txt"; printf 'new\n' > "$SB_T/ga/sub/new.txt"
printf 'staged\n' >> "$SB_T/gb/g.txt"; git -C "$SB_T" add gb/g.txt
# The output legs, as names and `bash -c` programs, and the key legs, each guarded as a different shape:
# a directory, a nested directory, two files, a glob that takes the per-leg path, a path that is absent.
SB_NAMES=("trail" "nul" "crlf" "none" "url" "nourl" "sp é/x y" "sleeper")
SB_CMDS=("printf 'a\n\n\n'" "printf 'x\0y\r\nz\n'" "printf 'l1\r\nl2\r\n\r\r\n'" "exit 0"
  "echo fetch https://u:p@host/x; printf 'c\r\n'" "echo see https://host/x and a@b; printf 'd\r\n'" "echo multi" "sleep 1")
"$DC_PY" -c '
import json, sys
a = sys.argv[2:]; h = len(a) // 2
rows = [{"name": n, "argv": ["bash", "-c", c]} for n, c in zip(a[:h], a[h:])]
for name, guard in (("ga", ["ga/"]), ("gsub", ["ga/sub"]), ("gfiles", ["gb/f.txt", "ga/one.txt"]),
                    ("gglob", ["gb/*.txt"]), ("gnone", ["nosuch/"])):
    rows.append({"name": name, "argv": ["bash", "-c", "exit 0"], "guard": guard})
open(sys.argv[1], "w", encoding="utf-8", newline="\n").write(json.dumps(rows))
' "$SB_K/sb.json" "${SB_NAMES[@]}" "${SB_CMDS[@]}"
build_sb_kit cut "$RUNNER"
# THE BROKEN COPY, one variant per criterion: the end stamp loses its scale, the trailing-newline strip
# is gone, the log name is mapped in the caller locale, the redaction guard never matches, the mask is
# never set, and the union listing sorts backwards.
sed -e 's/^  if \[ -n "\${EPOCHREALTIME:-}" \]; then e=\${EPOCHREALTIME\/\[.,\]\/}000;/  if [ -n "${EPOCHREALTIME:-}" ]; then e=${EPOCHREALTIME\/[.,]\/};/' \
    -e "s/^  while \[\[ \$out == \*\$'\\\\n' \]\]; do /  while false; do /" \
    -e 's/^  local LC_ALL=C$/  local LC_UNUSED=C/' \
    -e "s/^    \*:\/\/\*@\*|\*\\\$'\\\\r\\\\n'\*) printf/    *:\/\/*@@@*|*\$'\\\\r'@@@*) printf/" \
    -e 's/^  umask 077$/  : umask 077/' -e 's/| LC_ALL=C sort > "\$WORK\/keys.listing"/| LC_ALL=C sort -r > "$WORK\/keys.listing"/' \
    "$RUNNER" > "$SB_K/broken.sh"
sb_moved=$(diff "$RUNNER" "$SB_K/broken.sh" | grep -c '^>')
[ "$sb_moved" = 6 ] && ok "S2 the broken copy carries all six variants" \
  || nope "S2 the broken copy carries $sb_moved of six variants: a sed no longer matches the runner"
build_sb_kit broken "$SB_K/broken.sh"
# THE PER-LEG REFERENCE: every leg keyed by `input_key`, the definition the precompute must reproduce.
sed 's/^    plain=1$/    plain=0/' "$RUNNER" > "$SB_K/perleg.sh"
[ "$(diff "$RUNNER" "$SB_K/perleg.sh" | grep -c '^>')" = 1 ] && ok "S5 the per-leg copy keys every leg through input_key" \
  || nope "S5 the per-leg copy did not take its one variant"
build_sb_kit perleg "$SB_K/perleg.sh"
sb_rc=$(run_sb_bar "$SB_T" perleg "$SB_K/sb.json" GATE_FULL=1 GATE_JOBS=2); read_sb_run "$SB_T"; cp -r "$SB_RUN" "$SB_K/perleg.run"
rm -rf "$SB_T/.git/gate-logs"   # the runner never clears it, so broken.logs would carry the per-leg bar's names too
sb_rc=$(run_sb_bar "$SB_T" broken "$SB_K/sb.json" GATE_FULL=1 GATE_JOBS=2); read_sb_run "$SB_T"; cp -r "$SB_RUN" "$SB_K/broken.run"
cp -r "$SB_T/.git/gate-logs" "$SB_K/broken.logs"; rm -rf "$SB_T/.git/gate-logs"
sb_rc=$(run_sb_bar "$SB_T" cut "$SB_K/sb.json" GATE_FULL=1 GATE_JOBS=2); read_sb_run "$SB_T"
[ "$sb_rc" = 0 ] && ok "S2 the cut runner's bar over the output and key legs is green" || nope "S2 the cut runner's bar exited $sb_rc"
# AC1: three decimals of a second that really passed.
check_sb_secs() { awk -F'\t' 'NR == 1 { exit !($4 ~ /^[0-9]+\.[0-9][0-9][0-9]$/ && $4 + 0 >= 1.0) }' "$1" 2>/dev/null; }
check_sb_secs "$SB_RUN/7.leg" && ok "AC1 a one-second leg's seconds read $(cut -f4 "$SB_RUN/7.leg") from EPOCHREALTIME" \
  || nope "AC1 a one-second leg's seconds field reads '$(cut -f4 "$SB_RUN/7.leg" 2>/dev/null)'"
check_sb_secs "$SB_K/broken.run/7.leg" && nope "AC1 an end stamp that lost its scale still read as seconds" \
  || ok "AC1 an end stamp that lost its scale reds: '$(cut -f4 "$SB_K/broken.run/7.leg" 2>/dev/null)'"
# AC2 to AC4: each output leg's two copies against the spawning spelling's, and its log by today's name.
sb_bad=0; sb_brk=0; sb_name_brk=0
for ((sb_i=0; sb_i<${#SB_NAMES[@]}; sb_i++)); do
  sb_x=$(bash -c "${SB_CMDS[$sb_i]}" 2>&1); sb_xr=$?
  { printf '# run-gates | leg %s | exit %s\n' "${SB_NAMES[$sb_i]}" "$sb_xr"; printf '%s\n' "$sb_x"; } \
    | sed -E 's#://[^/@[:space:]]+:[^/@[:space:]]+@#://***:***@#g' > "$SB_K/want.$sb_i" 2>/dev/null
  printf '%s' "${SB_NAMES[$sb_i]}" > "$SB_K/name.$sb_i"
  sb_log="$(tr -c 'A-Za-z0-9._-' '_' < "$SB_K/name.$sb_i").log"
  cmp -s "$SB_K/want.$sb_i" "$SB_RUN/$sb_i.out" && cmp -s "$SB_K/want.$sb_i" "$SB_T/.git/gate-logs/$sb_log" \
    || { sb_bad=$((sb_bad + 1)); echo "      leg ${SB_NAMES[$sb_i]}: a copy differs from the spawning spelling's, or no log at $sb_log"; }
  cmp -s "$SB_K/want.$sb_i" "$SB_K/broken.run/$sb_i.out" || sb_brk=$((sb_brk + 1))
  [ -f "$SB_K/broken.logs/$sb_log" ] || sb_name_brk=$((sb_name_brk + 1))
done 2>/dev/null
[ "$sb_bad" = 0 ] && ok "AC2 every output leg's run-record copy and gate-logs copy equal the \$(cat) capture's bytes, NUL, CRLF and trailing newlines included" \
  || nope "AC2 $sb_bad output leg(s) differ from the spawning spelling's bytes"
[ "$sb_brk" -ge 2 ] && ok "AC2 a strip that keeps the trailing newlines, or a guard that never redacts, moves $sb_brk copies" \
  || nope "AC2 the broken copy moved only $sb_brk copies: the arm cannot see a lost byte"
[ -f "$SB_T/.git/gate-logs/sp____x_y.log" ] && ok "AC3 a name with a space, a slash and a two-byte character maps one underscore per byte" \
  || nope "AC3 no log at sp____x_y.log: $(ls "$SB_T/.git/gate-logs" | tr '\n' ' ')"
if [ "$(LC_ALL=C.UTF-8 bash -c 'x="é"; echo ${#x}')" = 1 ]; then
  [ "$sb_name_brk" -ge 1 ] && ok "AC3 the mapping in the caller's UTF-8 locale names a different log" \
    || nope "AC3 the mapping without the C locale still named today's log"
else
  skipped "AC3 the locale-dropped variant: this host has no C.UTF-8 locale, so a multibyte character is two bytes either way"
fi
grep -q '://\*\*\*:\*\*\*@host/x' "$SB_RUN/4.out" && ! grep -q 'u:p@' "$SB_RUN/4.out" \
  && ok "AC4 a credential URL is masked in the run-record copy" || nope "AC4 a credential survived into the run-record copy"
grep -q 'u:p@' "$SB_K/broken.run/4.out" && ok "AC4 a guard that never matches leaks the credential, so the arm can see it" \
  || nope "AC4 the never-matching guard still masked the credential: the arm cannot see a skipped redaction"
: > "$SB_RUN/mode.probe"; chmod 600 "$SB_RUN/mode.probe"; sb_mode=$(ls -l "$SB_RUN/mode.probe" | cut -c1-10)
if [ "$sb_mode" = -rw------- ]; then
  [ "$(ls -l "$SB_RUN/4.out" | cut -c1-10)|$(ls -l "$SB_T/.git/gate-logs/url.log" | cut -c1-10)" = "$sb_mode|$sb_mode" ] \
    && ok "AC4 both copies carry the mode chmod 600 gives" || nope "AC4 a copy is not owner-only"
  [ "$(ls -l "$SB_K/broken.run/4.out" | cut -c1-10)" != "$sb_mode" ] && ok "AC4 a worker with no mask writes a wider copy" \
    || nope "AC4 the unmasked worker still wrote owner-only"
else
  skipped "AC4 the mode: chmod 600 gives $sb_mode on this host, so no mask can be observed"; skipped "AC4 the unmasked variant, for the same reason"
fi
# AC6: every ledger key equals the per-leg definition's, and a backwards union reds the guarded ones.
sb_same=0; sb_moved=0
for ((sb_i=0; sb_i<13; sb_i++)); do
  sb_k=$(cut -f7 "$SB_RUN/$sb_i.leg" 2>/dev/null); sb_p=$(cut -f7 "$SB_K/perleg.run/$sb_i.leg" 2>/dev/null)
  { [ -n "$sb_k" ] && [ "$sb_k" != - ] && [ "$sb_k" = "$sb_p" ]; } && sb_same=$((sb_same + 1))
  [ "$(cut -f7 "$SB_K/broken.run/$sb_i.leg" 2>/dev/null)" = "$sb_k" ] || sb_moved=$((sb_moved + 1))
done
[ "$sb_same" = 13 ] && ok "AC6 all 13 ledger keys equal input_key's, the glob and the absent guard included" \
  || nope "AC6 only $sb_same of 13 ledger keys equal input_key's"
[ "$sb_moved" -ge 1 ] && ok "AC6 a union listing sorted backwards moves $sb_moved key(s)" \
  || nope "AC6 a backwards union moved no key: the arm cannot see the slice order"
# The reuse half reads the cache (TOOL-aSparedSpawn-13), which a run on this DIRTY tree never writes
# and under GATE_FULL never reads, so an earning bar with GATE_FULL's place taken by an unresolvable
# base (every guard runs, and GATE_BASE is no input of a key) has its keys planted as `ok` entries.
sb_keep=$SB_RUN
sb_rc=$(run_sb_bar "$SB_T" cut "$SB_K/sb.json" GATE_BASE=no-such-base GATE_JOBS=2); read_sb_run "$SB_T"
seed_cache_ok "$SB_T/.git" "$SB_RUN"
sb_rc=$(run_sb_bar "$SB_T" cut "$SB_K/sb.json" GATE_BASE=no-such-base GATE_JOBS=2 GATE_REUSE=1 GATE_REUSE_SAMPLE=0)
[ "$(grep -c '^GATE reuse' "$SB_K/cut.out")" = 13 ] && ok "AC6 a GATE_REUSE bar reuses all 13 legs on the precomputed keys" \
  || nope "AC6 a GATE_REUSE bar reused $(grep -c '^GATE reuse' "$SB_K/cut.out") of 13 legs"
SB_RUN=$sb_keep
# AC7: the header's head and worktree, and the log dir, from a primary tree, a linked worktree and an
# unborn branch, against what git answers there; an unborn HEAD reads empty, never the word HEAD.
mk_legs "$tmp/sb1.json" '{"name":"one","argv":["bash","-c","exit 0"]}'
git -C "$SB_T" worktree add -q "$SB_K/wt" >/dev/null 2>&1
SB_U=$(mktemp -d); ( cd "$SB_U" && git init -q --template= -b main . && printf 'x\n' > x.txt ) >/dev/null 2>&1
sed 's/^    printf '"'"'head\\t%s\\n'"'"' "\$RG_HEAD"$/    printf '"'"'head\\t%s\\n'"'"' "$(git rev-parse HEAD 2>\/dev\/null)"/' "$RUNNER" > "$SB_K/oldhead.sh"
build_sb_kit oldhead "$SB_K/oldhead.sh"
for sb_t in "$SB_T" "$SB_K/wt" "$SB_U"; do
  run_sb_bar "$sb_t" cut "$tmp/sb1.json" >/dev/null
  sb_gd=$(git -C "$sb_t" rev-parse --absolute-git-dir); sb_c=""; IFS= read -r sb_c < "$sb_gd/gate-run/current"
  sb_h="$sb_gd/gate-run/$sb_c/header"
  sb_got="$(awk -F'\t' '$1 == "head" { print $2 }' "$sb_h")|$(awk -F'\t' '$1 == "worktree" { print $2 }' "$sb_h")|$([ -f "$sb_gd/gate-logs/one.log" ] && echo logged)"
  sb_want="$(git -C "$sb_t" rev-parse --verify -q HEAD)|$(unset GIT_DIR GIT_WORK_TREE; git -C "$sb_t" rev-parse --show-toplevel)|logged"
  [ "$sb_got" = "$sb_want" ] && ok "AC7 ${sb_t##*/}: head, worktree and the log dir are what git answers there" \
    || nope "AC7 ${sb_t##*/}: the header and log dir read '$sb_got', git answers '$sb_want'"
done
run_sb_bar "$SB_U" oldhead "$tmp/sb1.json" >/dev/null
sb_c=""; IFS= read -r sb_c < "$SB_U/.git/gate-run/current"
[ "$(awk -F'\t' '$1 == "head" { print $2 }' "$SB_U/.git/gate-run/$sb_c/header")" = HEAD ] \
  && ok "AC7 a bare rev-parse HEAD on an unborn branch reads the word, so the arm can see it" \
  || nope "AC7 the bare-rev-parse variant did not read HEAD: the unborn arm proves nothing"
git -C "$SB_T" worktree remove --force "$SB_K/wt" >/dev/null 2>&1
rm -rf "$SB_T" "$SB_K" "$SB_U"

# --- THE POST-MERGE BAR (TOOL-aFrugalTurnstile-6 AC1-AC10) -----------------------------------------
# A bare remote and a clone carrying this kit's runner, its post-merge script and a one-leg manifest
# whose leg reads `verdict.txt`. c1 is green, c2 red, c3 green, each a child of the one before, all
# landed. Remotes are named through variables; the turnstile is this suite's own, exported above.
# >>> post-merge arms
PM_T=$(mktemp -d); PM_B="$PM_T/b.git"; PM_B2="$PM_T/b2.git"; PM_C="$PM_T/c"; PM_K="${PFX}${KIT}"
PM_R=up; PM_R2=second; PM_OUT="$PM_T/out"; PM_PROBE="$PM_T/probe"; PM_REF=refs/gov/bar-red
mkdir -p "$PM_C/$PM_K"
cp "$ROOT/$PM_K/run-gates.sh" "$ROOT/$PM_K/gate-fingerprint.sh" "$ROOT/$PM_K/gate-profiles.txt" \
   "$ROOT/$PM_K/lib-attribute.sh" "$ROOT/$PM_K/post-merge.sh" "$PM_C/$PM_K/" \
  || { echo "evidence-test: cannot copy the kit for the post-merge arms"; exit 2; }
git init -q --bare -b main "$PM_B" && git init -q --bare -b main "$PM_B2" \
  || { echo "evidence-test: cannot make the post-merge remotes"; exit 2; }
# `core.autocrlf false`: the scratch worktree is a fresh CHECKOUT, and a host-wide autocrlf would hand
# the bar CRLF scripts the fixture never wrote (measured on node a: every bar red on a `\r`).
( cd "$PM_C" && git init -q -b main . && git config user.email pm@test.invalid && git config user.name pm-test \
    && git config core.autocrlf false && git remote add "$PM_R" "$PM_B" ) >/dev/null 2>&1 \
  || { echo "evidence-test: cannot make the post-merge clone"; exit 2; }
printf '%s\n' '[' '  {"name": "verdict", "argv": ["bash", "-c", "cat verdict.txt; grep -qx green verdict.txt"]}' ']' \
  > "$PM_C/${PFX}gate-legs.json"
printf '#!/usr/bin/env bash\n{ env; git rev-parse HEAD; pwd; } > "$PM_PROBE"\n' > "$PM_C/bar.sh"
build_pm_commit() { # verdict word · [gate-env text, printf-interpreted] -> prints the new sha, landed on main
  printf '%s\n' "$1" > "$PM_C/verdict.txt"
  mkdir -p "$PM_C/.githooks"
  if [ -n "${2:-}" ]; then printf "$2" > "$PM_C/.githooks/gate-env.sh"; else rm -f "$PM_C/.githooks/gate-env.sh"; fi
  ( cd "$PM_C" && git add -A && git commit -qm "$1" && git push -q "$PM_R" HEAD:main \
      && git symbolic-ref "refs/remotes/$PM_R/HEAD" "refs/remotes/$PM_R/main" && git rev-parse HEAD ) 2>/dev/null
}
run_pm() { ( cd "$PM_C" && env -u GATE_FULL -u GATE_JOBS -u GATE_PROFILES -u GOV_REMOTE PM_PROBE="$PM_PROBE" ${PM_X:-} \
               bash "$PM_K/post-merge.sh" "$@" >"$PM_OUT" 2>&1; echo $? ); }
read_pm_key() { awk -F'\t' -v k="$2" '$1 == k { print $2; exit }' "$1" 2>/dev/null; }
read_pm_red() { git ls-remote "${1:-$PM_B}" "$PM_REF" 2>/dev/null | cut -f1; }
print_pm_out() { sed 's/^/      /' "$PM_OUT"; }
PM_GD="$PM_C/.git"; PM_REC="$PM_GD/gate-post-merge"
pm_c1=$(build_pm_commit green); pm_c2=$(build_pm_commit red); pm_c3=$(build_pm_commit green)
[ -n "$pm_c1" ] && [ -n "$pm_c2" ] && [ -n "$pm_c3" ] || { echo "evidence-test: cannot land the post-merge commits"; exit 2; }

# AC1 — a red landing publishes the ref, records RED pushed, and its run record survives the worktree.
pm_rc=$(run_pm "$pm_c2"); pm_id=$(read_pm_key "$PM_REC" run_id)
[ "$pm_rc" = 1 ] && [ "$(read_pm_red)" = "$pm_c2" ] && [ "$(read_pm_key "$PM_REC" verdict)" = RED ] && [ "$(read_pm_key "$PM_REC" published)" = pushed ] \
  && ok "AC1 a red post-merge exits 1, refs/gov/bar-red names c2, and gate-post-merge reads verdict RED, published pushed" \
  || { nope "AC1 a red post-merge did not publish (rc=$pm_rc, ref=$(read_pm_red))"; print_pm_out; }
[ -n "$pm_id" ] && grep -rqx red "$PM_GD/gate-run/$pm_id" 2>/dev/null && ! git -C "$PM_C" worktree list | grep -q 'gate-pm\.' \
  && ok "AC1 gate-run/<run_id>/ in the common dir holds the failing leg's output after the scratch worktree is gone" \
  || { nope "AC1 the run record went with the worktree, or the worktree survived (id=$pm_id)"; git -C "$PM_C" worktree list | sed 's/^/      /'; }

# AC2 — a green descendant clears it, and the runner's per-tree verdict of c3's tree is the record:
# post-merge writes none of its own (TOOL-dWitnessedBar-4 S4).
pm_rc=$(run_pm "$pm_c3"); git ls-remote --exit-code "$PM_B" "$PM_REF" >/dev/null 2>&1; pm_lr=$?
[ "$pm_rc" = 0 ] && [ "$pm_lr" = 2 ] \
  && ok "AC2 a green descendant exits 0 and git ls-remote --exit-code of refs/gov/bar-red exits 2" \
  || { nope "AC2 the green did not clear the ref (rc=$pm_rc, ls-remote rc=$pm_lr)"; print_pm_out; }
PM_BG="$PM_GD/gate-bar-green.shared"; PM_TV="$PM_GD/gate-verdict/$(git -C "$PM_C" rev-parse "$pm_c3^{tree}")"
[ ! -e "$PM_BG" ] && [ "$(read_pm_key "$PM_TV" verdict)|$(read_pm_key "$PM_TV" kind)|$(read_pm_key "$PM_TV" by)|$(read_pm_key "$PM_TV" sha)" = "GREEN|full|runner|$pm_c3" ] \
  && ok "AC2 the common dir's gate-verdict/<c3 tree> reads GREEN, kind full, by runner, sha c3, and no gate-bar-green.shared is written" \
  || { nope "AC2 the runner's per-tree verdict of c3 is missing or wrong, or a hand-written record appeared"; sed 's/^/      /' "$PM_TV" "$PM_BG" 2>/dev/null; }
[ -f "$PM_GD/gate-full-green.shared" ] && ! git -C "$PM_C" worktree list | grep -q 'gate-pm\.' \
  && ok "AC2 the runner's gate-full-green.shared is present and no gate-pm. worktree is left" \
  || nope "AC2 gate-full-green.shared is absent, or a gate-pm. worktree survived"

# AC3 — a green that does not descend from the red keeps it.
git -C "$PM_C" push -q "$PM_R" "$pm_c2:$PM_REF" 2>/dev/null
pm_rc=$(run_pm "$pm_c1")
[ "$pm_rc" = 0 ] && [ "$(read_pm_red)" = "$pm_c2" ] && [ "$(read_pm_key "$PM_REC" published)" = kept ] \
  && ok "AC3 a green on c2's parent exits 0, the ref still names c2, and the record reads published kept" \
  || { nope "AC3 a non-descendant green moved the ref (rc=$pm_rc, ref=$(read_pm_red))"; print_pm_out; }

# AC4 — a red never moves the ref backwards.
git -C "$PM_C" push -q -f "$PM_R" "$pm_c3:$PM_REF" 2>/dev/null
pm_rc=$(run_pm "$pm_c2")
[ "$pm_rc" = 1 ] && [ "$(read_pm_red)" = "$pm_c3" ] && [ "$(read_pm_key "$PM_REC" published)" = kept ] \
  && ok "AC4 a red on c2 with the ref at c3 exits 1, keeps c3, and reads published kept" \
  || { nope "AC4 the ref moved backwards (rc=$pm_rc, ref=$(read_pm_red))"; print_pm_out; }
git -C "$PM_C" push -q "$PM_R" ":$PM_REF" 2>/dev/null

# AC5 — a declared bar runs inside the hold verb, full, in the scratch worktree, with no reuse.
pm_c4=$(build_pm_commit green 'GOV_GATE_CMD="bash bar.sh"\n'); rm -f "$PM_PROBE"
pm_rc=$(PM_X="GATE_REUSE=lineage" run_pm "$pm_c4")
[ "$pm_rc" = 0 ] && grep -qx 'GATE_FULL=1' "$PM_PROBE" 2>/dev/null && grep -q '^GATE_TURNSTILE_HOLDER=.' "$PM_PROBE" \
  && ! grep -q '^GATE_REUSE=' "$PM_PROBE" && grep -qx "$pm_c4" "$PM_PROBE" && grep -q 'gate-pm\.[0-9]*$' "$PM_PROBE" \
  && ok "AC5 the declared bar saw GATE_FULL=1, a holder, no GATE_REUSE, HEAD at the sha and a gate-pm. cwd" \
  || { nope "AC5 the declared bar ran outside the hold verb, unfull, with reuse, or elsewhere (rc=$pm_rc)"; print_pm_out; }
# TOOL-dWitnessedBar-60 AC3 — a caller's GATE_SELECTION and GATE_BASE_FROM never reach the bar post-merge
# records as green: the first would hold legs by the caller's file, the second skip a scoped verdict.
rm -f "$PM_PROBE"
pm_rc=$(PM_X="GATE_SELECTION=$PM_T/planted-selection GATE_BASE_FROM=inherited" run_pm "$pm_c4")
[ "$pm_rc" = 0 ] && [ -f "$PM_PROBE" ] && [ "$(grep -c '^GATE_SELECTION=\|^GATE_BASE_FROM=' "$PM_PROBE")" = 0 ] \
  && grep -q 'not honoured from the environment:.* GATE_BASE_FROM' "$PM_OUT" \
  && ok "TOOL-dWitnessedBar-60 AC3 an inherited GATE_SELECTION and GATE_BASE_FROM are named as not honoured and the declared bar sees neither" \
  || { nope "TOOL-dWitnessedBar-60 AC3 post-merge's bar inherited GATE_SELECTION or GATE_BASE_FROM, or ran no bar (rc=$pm_rc)"; print_pm_out; }

# TOOL-aTetheredBrood-5 AC4 — with --owner the script registers itself as a DETACHED owner and its bar
# inherits the chain; a stub `tether.py` logs its call and prints the inherited chain with one element
# more. With no --owner nothing is called, and --owner with one value is refused. Red with the option
# dropped from the start, which leaves the log absent, or with --detached not passed. WHAT THIS DOES NOT
# CHECK: the real kit's record, or that the lander passes the option, which the lander's own suite reads.
printf '%s\n' 'import os' \
  'import sys' \
  'argv = sys.argv[1:]' \
  'with open(os.environ["PM_LO"], "a", encoding="utf-8") as fh:' \
  '    fh.write(" ".join(argv) + "\n")' \
  'print("%s;%s:%s:7" % (os.environ["PROCMON_OWNERS"], argv[argv.index("--launcher") + 1], argv[argv.index("--pid") + 1]))' > "$PM_T/tether.py"
rm -f "$PM_PROBE"; pm_py=$(type -P "$DC_PY")
pm_rc=$(PM_X="PROCMON_OWNERS=call:4:5 PM_LO=$PM_T/lo" run_pm "$pm_c4" --owner "$pm_py" "$PM_T/tether.py")
[ "$pm_rc" = 0 ] && grep -qE '^PROCMON_OWNERS=call:4:5;post-merge:[0-9]+:7$' "$PM_PROBE" 2>/dev/null \
  && [ "$(grep -c . "$PM_T/lo" 2>/dev/null)" = 1 ] && grep -q ' --launcher post-merge --pid [0-9]* --detached$' "$PM_T/lo" \
  && ok "TOOL-aTetheredBrood-5 AC4 --owner registers a detached post-merge owner once, and the bar inherits the chain" \
  || { nope "TOOL-aTetheredBrood-5 AC4 the post-merge bar was not registered or did not inherit it (rc=$pm_rc, log $PM_T/lo)"; print_pm_out; }
rm -f "$PM_PROBE" "$PM_T/lo"
pm_rc=$(PM_X="PROCMON_OWNERS=call:4:5 PM_LO=$PM_T/lo" run_pm "$pm_c4")
[ "$pm_rc" = 0 ] && grep -qx 'PROCMON_OWNERS=call:4:5' "$PM_PROBE" 2>/dev/null && [ ! -e "$PM_T/lo" ] \
  && ok "TOOL-aTetheredBrood-5 AC4 with no --owner nothing is registered and the bar inherits the chain it was handed" \
  || { nope "TOOL-aTetheredBrood-5 AC4 a start with no --owner registered, or moved the chain (rc=$pm_rc)"; print_pm_out; }
pm_rc=$(run_pm "$pm_c4" --owner "$pm_py")
[ "$pm_rc" = 2 ] && grep -q 'REFUSING — --owner needs' "$PM_OUT" && grep -q 'post-merge: usage:' "$PM_OUT" \
  && ok "TOOL-aTetheredBrood-5 AC4 --owner with one value exits 2 with a usage line" \
  || { nope "TOOL-aTetheredBrood-5 AC4 --owner with one value did not refuse (rc=$pm_rc)"; print_pm_out; }

# TOOL-cFencedWalk-2 AC3 — no GOV_GATE_CMD, and `.unattended.conf` declares a tracked bar: that bar
# runs, the pre-push hook's default; a conf line naming GATE_CMD in another shape is refused, since
# the hook sources that file and this script never does.
printf 'GATE_CMD="bash bar.sh"\n' > "$PM_C/.unattended.conf"
pm_c4b=$(build_pm_commit green); rm -f "$PM_PROBE"
pm_rc=$(run_pm "$pm_c4b")
[ "$pm_rc" = 0 ] && grep -qx "$pm_c4b" "$PM_PROBE" 2>/dev/null && [ "$(read_pm_key "$PM_BG" bar)" = "bash bar.sh" ] \
  && grep -qF "so the bar is the GATE_CMD .unattended.conf declares there: 'bash bar.sh'" "$PM_OUT" \
  && ok "cFencedWalk-2 AC3 with no GOV_GATE_CMD the GATE_CMD .unattended.conf declares is the bar, and it says so" \
  || { nope "cFencedWalk-2 AC3 the declared GATE_CMD was not post-merge's default (rc=$pm_rc)"; print_pm_out; }
printf 'export GATE_CMD="bash bar.sh"\n' > "$PM_C/.unattended.conf"
pm_c4c=$(build_pm_commit green)
pm_rc=$(run_pm "$pm_c4c")
[ "$pm_rc" = 2 ] && grep -qF "is in a shape this reader does not apply" "$PM_OUT" \
  && ok "cFencedWalk-2 AC3 a .unattended.conf line naming GATE_CMD in another shape is a refusal" \
  || { nope "cFencedWalk-2 AC3 an exported GATE_CMD was not refused (rc=$pm_rc)"; print_pm_out; }
# TOOL-cFencedWalk-7 AC3 — the hook's own parser reads the declaration here, so the shapes sourcing
# would read differently are refused, by the same message, and a commented declaration still runs.
for _fw7 in 'GATE_CMD=bash bar.sh' 'GATE_CMD= "bash bar.sh"' '. ./gate.conf'; do
  printf '%s\n' "$_fw7" > "$PM_C/.unattended.conf"
  pm_c4d=$(build_pm_commit green)
  pm_rc=$(run_pm "$pm_c4d")
  [ "$pm_rc" = 2 ] && grep -qF -- "$_fw7" "$PM_OUT" && grep -qF "does not apply" "$PM_OUT" \
    && ok "cFencedWalk-7 AC3 post-merge refuses the conf line '$_fw7' and names it" \
    || { nope "cFencedWalk-7 AC3 post-merge did not refuse '$_fw7' (rc=$pm_rc)"; print_pm_out; }
done
printf 'GATE_CMD="bash bar.sh" # the bar\n' > "$PM_C/.unattended.conf"
pm_c4e=$(build_pm_commit green); rm -f "$PM_PROBE"
pm_rc=$(run_pm "$pm_c4e")
[ "$pm_rc" = 0 ] && grep -qx "$pm_c4e" "$PM_PROBE" 2>/dev/null \
  && ok "cFencedWalk-7 AC3 a declaration with a trailing comment is read, and that bar runs" \
  || { nope "cFencedWalk-7 AC3 a commented declaration did not run its bar (rc=$pm_rc)"; print_pm_out; }
# TOOL-cFencedWalk-10 AC3 — a conf naming the kit's own runner, the shipped example's shape, is no other bar.
printf 'GATE_CMD="bash %s/run-gates.sh"\n' "$PM_K" > "$PM_C/.unattended.conf"
pm_c4f=$(build_pm_commit green); rm -f "$PM_PROBE"
pm_rc=$(run_pm "$pm_c4f")
[ "$pm_rc" = 0 ] && [ ! -e "$PM_PROBE" ] && ! grep -qF "so the bar is the GATE_CMD" "$PM_OUT" \
  && [ "$(read_pm_key "$PM_GD/gate-verdict/$(git -C "$PM_C" rev-parse "$pm_c4f^{tree}")" by)" = runner ] \
  && ok "cFencedWalk-10 AC3 a conf naming the runner leaves post-merge on its default bar" \
  || { nope "cFencedWalk-10 AC3 a conf naming the runner was read as another bar (rc=$pm_rc)"; print_pm_out; }
rm -f "$PM_C/.unattended.conf"

# AC6 — a remote that rejects the ref fails the publication, loudly, and the record still lands.
printf '#!/bin/sh\nwhile read o n r; do case "$r" in refs/gov/*) echo "no gov refs here"; exit 1 ;; esac; done\nexit 0\n' \
  > "$PM_B/hooks/pre-receive"; chmod +x "$PM_B/hooks/pre-receive"; rm -f "$PM_REC"
git -C "$PM_B" update-ref -d "$PM_REF" 2>/dev/null
pm_rc=$(run_pm "$pm_c2")
[ "$pm_rc" = 1 ] && grep -q 'post-merge: publish FAILED — .*rejected' "$PM_OUT" && [ "$(read_pm_key "$PM_REC" published)" = failed ] \
  && [ -n "$(read_pm_key "$PM_REC" why)" ] \
  && ok "AC6 a rejected publication exits 1, prints publish FAILED naming the rejection, and records published failed with a why" \
  || { nope "AC6 a rejected publication was not reported or not recorded (rc=$pm_rc)"; print_pm_out; }
rm -f "$PM_B/hooks/pre-receive"

# AC7 — a commit that never landed is refused before any bar.
( cd "$PM_C" && git checkout -q -b feat && printf 'x\n' > feat.txt && git add feat.txt && git commit -qm feat ) >/dev/null 2>&1
pm_c5=$(git -C "$PM_C" rev-parse HEAD); git -C "$PM_C" checkout -q main 2>/dev/null; rm -f "$PM_PROBE"
git -C "$PM_B" update-ref -d "$PM_REF" 2>/dev/null
pm_rc=$(run_pm "$pm_c5")
[ "$pm_rc" = 2 ] && grep -q 'post-merge: REFUSING' "$PM_OUT" && [ ! -f "$PM_PROBE" ] && [ -z "$(read_pm_red)" ] \
  && ok "AC7 an unlanded commit exits 2 with REFUSING, no bar ran and no ref was pushed" \
  || { nope "AC7 an unlanded commit was not refused before the bar (rc=$pm_rc)"; print_pm_out; }

# AC8 — the export form is refused; the hook's accepted forms all run bash bar.sh, whose probe file and
# the bar line are the witness now that post-merge writes no record naming the bar (TOOL-dWitnessedBar-4 S4).
pm_c6=$(build_pm_commit green 'export GOV_GATE_CMD="bash bar.sh"\n'); rm -f "$PM_PROBE"
pm_rc=$(run_pm "$pm_c6")
[ "$pm_rc" = 2 ] && grep -q 'export GOV_GATE_CMD' "$PM_OUT" && [ ! -f "$PM_PROBE" ] \
  && ok "AC8 export GOV_GATE_CMD= exits 2 naming the line, and no bar ran" \
  || { nope "AC8 the export form was not refused (rc=$pm_rc)"; print_pm_out; }
for pm_form in "GOV_GATE_CMD='bash bar.sh'\\n" 'GOV_GATE_CMD="bash bar.sh" # the bar\n' 'GOV_GATE_CMD="bash bar.sh"\r\n' \
               'GOV_GATE_CMD=bash nothing.sh\nGOV_GATE_CMD="bash bar.sh"\n'; do
  pm_c=$(build_pm_commit green "$pm_form"); rm -f "$PM_PROBE"
  pm_rc=$(run_pm "$pm_c")
  [ "$pm_rc" = 0 ] && [ -f "$PM_PROBE" ] && grep -q 'bar: bash bar.sh' "$PM_OUT" \
    && ok "AC8 the accepted form $(printf '%q' "$pm_form") resolves to bash bar.sh" \
    || { nope "AC8 the accepted form $(printf '%q' "$pm_form") did not run bash bar.sh (rc=$pm_rc)"; print_pm_out; }
done

# TOOL-aFrugalTurnstile-17 AC2-AC3 — a runner's exit 0 without verdict GREEN is RED, and a bar that
# moves the worktree's HEAD is refused. AC1, a dirtied tree's declined record, left with post-merge's
# own writer (TOOL-dWitnessedBar-4 S4).
git -C "$PM_B" update-ref -d "$PM_REF" 2>/dev/null
git -C "$PM_C" push -q -f "$PM_R" "$pm_c1:$PM_REF" 2>/dev/null
cp "$PM_C/$PM_K/run-gates.sh" "$PM_T/run-gates.real"
printf '#!/usr/bin/env bash\nd=$(git rev-parse --absolute-git-dir)/gate-run/$GATE_RUN_ID; mkdir -p "$d"; printf "verdict\\tRED\\n" > "$d/verdict"\nexit 0\n' \
  > "$PM_C/$PM_K/run-gates.sh"
pm_c=$(build_pm_commit green); cp "$PM_T/run-gates.real" "$PM_C/$PM_K/run-gates.sh"; rm -f "$PM_BG"
pm_rc=$(run_pm "$pm_c")
[ "$pm_rc" = 1 ] && [ -n "$(read_pm_red)" ] && [ ! -f "$PM_BG" ] && grep -q 'does not read verdict GREEN — treating it as RED' "$PM_OUT" \
  && ok "TOOL-17 AC2 a runner exiting 0 with verdict RED exits 1, refs/gov/bar-red stays, and no green record is written" \
  || { nope "TOOL-17 AC2 a runner's exit 0 without verdict GREEN read as green (rc=$pm_rc, ref=$(read_pm_red))"; print_pm_out; }
git -C "$PM_C" push -q "$PM_R" ":$PM_REF" 2>/dev/null
printf '#!/usr/bin/env bash\ngit checkout -q --detach HEAD~1\n' > "$PM_C/mover.sh"
pm_c=$(build_pm_commit green 'GOV_GATE_CMD="bash mover.sh"\n'); rm -f "$PM_BG"
pm_rc=$(run_pm "$pm_c")
[ "$pm_rc" = 2 ] && grep -q 'post-merge: REFUSING' "$PM_OUT" && [ "$(read_pm_key "$PM_REC" verdict)" = REFUSED ] && [ ! -f "$PM_BG" ] \
  && ok "TOOL-17 AC3 a bar that moves the worktree's HEAD exits 2 with REFUSED and writes no green record" \
  || { nope "TOOL-17 AC3 a bar that moved HEAD was not refused (rc=$pm_rc)"; print_pm_out; }

# AC9 — two remotes and a detached HEAD: refused unless named, and --remote publishes there alone.
git -C "$PM_B" update-ref -d "$PM_REF" 2>/dev/null
( cd "$PM_C" && git remote add "$PM_R2" "$PM_B2" && git push -q "$PM_R2" main \
    && git symbolic-ref "refs/remotes/$PM_R2/HEAD" "refs/remotes/$PM_R2/main" && git checkout -q --detach ) >/dev/null 2>&1
pm_rc=$(run_pm "$pm_c2")
[ "$pm_rc" = 2 ] && grep -q GOV_REMOTE "$PM_OUT" \
  && ok "AC9 two remotes, a detached HEAD and no GOV_REMOTE exit 2 naming GOV_REMOTE" \
  || { nope "AC9 the script chose a remote nobody named (rc=$pm_rc)"; print_pm_out; }
pm_rc=$(run_pm "$pm_c2" --remote "$PM_R2")
[ "$pm_rc" = 1 ] && [ "$(read_pm_red "$PM_B2")" = "$pm_c2" ] && [ -z "$(read_pm_red)" ] \
  && ok "AC9 --remote second publishes the red on the second remote and the first shows none" \
  || { nope "AC9 --remote did not publish on the named remote alone (rc=$pm_rc)"; print_pm_out; }
git -C "$PM_C" checkout -q main 2>/dev/null

# AC10 — no argument, or a sha that names nothing, is a usage refusal and runs no bar.
pm_rc=$(run_pm)
[ "$pm_rc" = 2 ] && grep -q 'post-merge: usage:' "$PM_OUT" && ! grep -q 'gate queue' "$PM_OUT" \
  && ok "AC10 no argument exits 2 with a usage line and no bar" || { nope "AC10 no argument did not refuse (rc=$pm_rc)"; print_pm_out; }
pm_rc=$(run_pm 0123456789abcdef0123456789abcdef01234567)
[ "$pm_rc" = 2 ] && grep -q 'post-merge: usage:' "$PM_OUT" && ! grep -q 'gate queue' "$PM_OUT" \
  && ok "AC10 a sha naming no commit exits 2 with a usage line and no bar" || { nope "AC10 an unknown sha did not refuse (rc=$pm_rc)"; print_pm_out; }
rm -rf "$PM_T"
# <<< post-merge arms

# --- TOOL-dWitnessedBar-51 AC32: A DECLARATIVE KEY RELEASES NO QUARANTINE (S36, S48) ---------------------
# The runner hashes a row less its DECLARATIVE_LEG_KEYS, read from its sibling held_halves.py, so a reuse
# quarantine planted at `pa`'s row hash holds across a `purpose` reworded and is released by an `argv`
# changed. The fixture's kit dir carries the sibling, as an install does. RED when the whole row is hashed:
# the reworded purpose moves the hash and the quarantine line never prints.
ru_repo
cp "$ROOT/${PFX}${KIT}/held_halves.py" "$ROOT/${PFX}${KIT}/profile_bar.py" "$RU_T/${PFX}${KIT}/"
write_ru_legs '{"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"], "purpose": "one"}' \
        '{"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"]}'
ru_run >/dev/null
dk_q=$("$DC_PY" -c 'import hashlib, json, sys
sys.path.insert(0, sys.argv[1])
from held_halves import DECLARATIVE_LEG_KEYS as K
r = next(l for l in json.load(open(sys.argv[2], encoding="utf-8")) if l["name"] == "pa")
print(hashlib.sha1(json.dumps({k: v for k, v in r.items() if k not in K}, sort_keys=True).encode()).hexdigest(),
      hashlib.sha1(b"pa").hexdigest()[:16])' "$RU_T/${PFX}${KIT}" "$RU_T/${PFX}gate-legs.json" | tr -d '\r')
mkdir -p "$RU_GD/gate-cache" && printf '%s' "${dk_q% *}" > "$RU_GD/gate-cache/quarantine.${dk_q#* }"
ru_run GATE_REUSE=1 >/dev/null
grep -q 'pa is quarantined until its manifest row changes' "$REC_OUT" \
  && ok "51-AC32 precondition: the quarantine planted at pa's row hash holds" \
  || nope "51-AC32 the planted quarantine did not hold, so the arms below prove nothing"
write_ru_legs '{"name": "pa", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"], "purpose": "two"}' \
        '{"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"]}'
ru_run GATE_REUSE=1 >/dev/null
grep -q 'pa is quarantined until its manifest row changes' "$REC_OUT" && ! grep -q '^GATE reuse pa' "$REC_OUT" \
  && ok "51-AC32 a reworded purpose leaves pa quarantined" || nope "51-AC32 a declarative key released the quarantine"
write_ru_legs '{"name": "pa", "argv": ["bash", "fx/a.sh", "moved"], "guard": ["ga/"], "purpose": "two"}' \
        '{"name": "pb", "argv": ["bash", "fx/b.sh"], "guard": ["gb/"]}'
ru_run GATE_REUSE=1 >/dev/null
grep -q 'pa is quarantined until its manifest row changes' "$REC_OUT" \
  && nope "51-AC32 an argv changed did not release the quarantine" || ok "51-AC32 an argv changed releases it"
ru_done

# --- TOOL-dWitnessedBar-51 AC24: THE VERDICT PRUNE KEEPS ANOTHER WORKTREE'S LIVE VERDICT (S28) -----------
# Worktree B's retained run record names tree T1; T1's verdict and an unnamed T2's are 31 days old. A run in
# worktree A keeps T1 and removes T2. RED when the prune reads only its own worktree's runs (T1 goes) or
# never prunes (T2 stays).
ru_repo
vp_b="$RU_T.wb"; git -C "$RU_T" worktree add -q "$vp_b" -b vp-b >/dev/null 2>&1
vp_t1=1111111111111111111111111111111111111111; vp_t2=2222222222222222222222222222222222222222
mkdir -p "$RU_GD/gate-verdict" "$RU_GD/worktrees/${vp_b##*/}/gate-run/vp-1"
printf 'tree\t%s\n' "$vp_t1" > "$RU_GD/worktrees/${vp_b##*/}/gate-run/vp-1/verdict"
printf 'verdict\tGREEN\n' > "$RU_GD/gate-verdict/$vp_t1"; printf 'verdict\tGREEN\n' > "$RU_GD/gate-verdict/$vp_t2"
"$DC_PY" -c 'import os, sys, time
t = time.time() - 31 * 86400
for p in sys.argv[1:]:
    os.utime(p, (t, t))' "$RU_GD/gate-verdict/$vp_t1" "$RU_GD/gate-verdict/$vp_t2"
ru_run >/dev/null
[ -f "$RU_GD/gate-verdict/$vp_t1" ] && [ ! -e "$RU_GD/gate-verdict/$vp_t2" ] \
  && ok "51-AC24 a run in worktree A keeps the verdict B's run names and prunes the unnamed 31-day one" \
  || { nope "51-AC24 the prune removed B's live verdict or kept the unnamed old one"; ls "$RU_GD/gate-verdict" | sed 's/^/      /'; }
git -C "$RU_T" worktree remove --force "$vp_b" >/dev/null 2>&1; rm -rf "$vp_b"
ru_done

# --- TOOL-dWitnessedBar-51 AC30 (§8 F9): keep_tails.py --selftest, its fence and its character cut ------
# The keep verb's self-test holds a tail opening three backticks, carrying a `**Hash:**` line and cut at the
# last whole character within 8192 bytes: a longer fence, the fields read once, the hash the stored bytes'.
# RED with a fixed three-backtick fence: the tail's own line closes it.
kt_out=$("$DC_PY" "$ROOT/${PFX}${KIT}/keep_tails.py" --selftest 2>&1); kt_rc=$?
[ "$kt_rc" = 0 ] && grep -q 'case fenced: ok' <<<"$kt_out" \
  && ok "51-AC30 keep_tails.py --selftest holds the fence, the fields and the cut" \
  || { nope "51-AC30 keep_tails.py --selftest exited $kt_rc"; printf '%s\n' "$kt_out" | sed 's/^/      /'; }

# --- TOOL-dWitnessedBar-63 AC16 (S17, S19, S24): the runner's record reader, cut from the runner ---------
# `read_record_keys`, cut by its awk range and sourced alone, reads `note<TAB>a<TAB>` with the empty last
# field kept, and leaves a bare `reused` line unset, as `read_tag_lines` reads one. RED against the
# `IFS=$'\t'` split, which strips the trailing TAB and sets `reused` empty. WHAT THIS DOES NOT CHECK: the
# awk readers of run records, whose keys the runner writes as one scalar after the key.
rk_fn=$(awk '/^read_record_keys\(\)/,/^}/' "$RUNNER")
printf 'note\ta\t\nreused\n' > "$tmp/rk-record"
rk_out=$( eval "$rk_fn"; unset rk_note rk_reused; read_record_keys "$tmp/rk-record" rk_ note reused
  printf 'note=[%s] reused=%s' "${rk_note-unset}" "${rk_reused+set}" )
[ -n "$rk_fn" ] && [ "${rk_out% reused=*}" = "note=[a"$'\t'"]" ] \
  && ok "63-AC16 read_record_keys keeps an empty last field's TAB in note" \
  || nope "63-AC16 read_record_keys read note<TAB>a<TAB> as '${rk_out% reused=*}', or did not cut from the runner"
[ -n "$rk_fn" ] && [ "${rk_out##* reused=}" = "" ] \
  && ok "63-AC16 read_record_keys leaves a no-TAB reused line unset" \
  || nope "63-AC16 read_record_keys set reused from a line with no TAB: $rk_out"
# TOOL-dWitnessedBar-65 AC11 (S14): the same cut over `verdict<TAB>GREEN<CR>`, `note<TAB>a<TAB>`, then
# `head<TAB>x` and `head<TAB>y` reads `verdict` as GREEN with its CR stripped, `note` as `a<TAB>`, and
# `head` as y, the last of a repeated key. RED against a reader dropping the CR strip, or keeping the
# first of a repeated key.
printf 'verdict\tGREEN\r\nnote\ta\t\nhead\tx\nhead\ty\n' > "$tmp/rk-record-65"
rk_out=$( eval "$rk_fn"; unset rk_verdict rk_note rk_head; read_record_keys "$tmp/rk-record-65" rk_ verdict note head
  printf 'verdict=[%s] note=[%s] head=[%s]' "${rk_verdict-unset}" "${rk_note-unset}" "${rk_head-unset}" )
[ -n "$rk_fn" ] && [ "$rk_out" = "verdict=[GREEN] note=[a"$'\t'"] head=[y]" ] \
  && ok "65-AC11 read_record_keys strips one CR from verdict and keeps note's last TAB" \
  || nope "65-AC11 read_record_keys read verdict<TAB>GREEN<CR> and note<TAB>a<TAB> as: ${rk_out//$'\r'/<CR>}"
[ -n "$rk_fn" ] && [ "${rk_out##* head=}" = "[y]" ] \
  && ok "65-AC11 read_record_keys keeps the last of a repeated head key" \
  || nope "65-AC11 read_record_keys read head<TAB>x then head<TAB>y as ${rk_out##* head=}"
# TOOL-dWitnessedBar-67 AC9 (S11): the same cut over a record whose last line, `head<TAB>z`, carries no
# trailing LF reads `head` as z. RED against the loop without its `|| [ -n "$_rk_l" ]` guard, which drops
# the unterminated line and leaves `head` unset.
printf 'verdict\tGREEN\nhead\tz' > "$tmp/rk-record-67"
rk_out=$( eval "$rk_fn"; unset rk_head; read_record_keys "$tmp/rk-record-67" rk_ head; printf 'head=[%s]' "${rk_head-unset}" )
[ -n "$rk_fn" ] && [ "$rk_out" = "head=[z]" ] \
  && ok "67-AC9 read_record_keys reads an unterminated last line head<TAB>z as z" \
  || nope "67-AC9 read_record_keys read an unterminated last line head<TAB>z as ${rk_out#head=}, or did not cut from the runner"

# ---- TOOL-aLoweredFloor-6 AC2 AC3 AC4 AC5: THE SCOPE PROOF, the proving verb and the check ----------
# `pass_legs.py --scope-prove` runs a `scope_of` pair's declared cases in scratch clones and writes
# the pair's proof row only when every case holds, and `--scope-check` reads a pair proven only
# while that row carries the digest of the two manifest rows, the case entry and both entry scripts.
# A fixture of its own: the proof module and the four siblings it imports, the manifest as the kit
# dir's sibling, and a stub pair. `big` prints `ROW <name>` per file under `bad/` and reds on any;
# `kid`, carrying `scope_of` naming `big`, does the same for `bad/one` alone.
# WHAT THIS DOES NOT CHECK: the runner's use of the proof, which is the runner suite's arm 15, and
# the three real pairs, which the proving verb decides when the main loop runs it.
SP_T=$(mktemp -d); SP_REL="${PFX}${KIT}"; SP_K="$SP_T/$SP_REL"
mkdir -p "$SP_K" "$SP_T/fx"
cp "$ROOT/$SP_REL/pass_legs.py" "$ROOT/$SP_REL/held_halves.py" "$ROOT/$SP_REL/measure_legs.py" "$ROOT/$SP_REL/profile_bar.py" "$ROOT/$SP_REL/regen.py" "$SP_K/" \
  || { echo "evidence-test: cannot copy the proof module and its siblings for the scope arms"; exit 2; }
SP_M="$SP_T/${PFX}gate-legs.json"; SP_C="$SP_K/scope-cases.json"; SP_P="$SP_K/scope-proof.txt"
SP_CASE='{"name": "two-bad", "subject": "case", "plant": {"bad/one": "x", "bad/two": "x"}, "expect": ["ROW one"]}'
write_sp_big() { printf '#!/usr/bin/env bash\nrc=0\nfor f in bad/*; do [ -e "$f" ] && { echo "ROW ${f##*/}"; rc=1; }; done\n%bexit %s\n' "${2-}" "$1" > "$SP_T/fx/big.sh"; }   # its exit · a line ahead of it
write_sp_kid() { printf '#!/usr/bin/env bash\n%b[ -e bad/one ] && { echo "ROW one"; exit 1; }\nexit 0\n' "$1" > "$SP_T/fx/kid.sh"; }   # a line ahead of its check
write_sp_legs() { printf '[{"name": "kid", "purpose": "%s", "argv": ["bash", "fx/kid.sh"%s], "scope_of": "big", "ceiling": %s},\n {"name": "big", "argv": ["bash", "fx/big.sh"%s], "ceiling": %s}]\n' "$1" "$2" "${4-60}" "$3" "${5-60}" > "$SP_M"; }   # purpose · a word for kid · a word for big · kid's ceiling · big's
write_sp_cases() { printf '{"kid": {"rows": "^ROW ", "cases": [%s]}}\n' "$1" > "$SP_C"; }
write_sp_commit() { ( cd "$SP_T" && git add -A && git commit -q --allow-empty -m "$1" ) >/dev/null 2>&1; }
run_sp() { # the verb and its operand -> SP_RC, and both streams in SP_OUT; GOV_NODE is `f` unless SP_NODE holds words for `env` instead
  SP_OUT=$( cd "$SP_T" && env -u GATE_LEGS ${SP_NODE-GOV_NODE=f} "$DC_PY" "$SP_REL/pass_legs.py" "$@" 2>&1 | tr -d '\r'; exit "${PIPESTATUS[0]}" ); SP_RC=$?
}
write_sp_big '$rc'; write_sp_kid ''; write_sp_legs p '' ''; write_sp_cases "$SP_CASE"
printf '__pycache__/\n' > "$SP_T/.gitignore"
( cd "$SP_T" && git init -q --template= -b main . ) >/dev/null 2>&1; write_sp_commit "the stub pair"
# AC2: the verb proves the pair, the record gains its row, and the check reads the digest the verb wrote.
run_sp --scope-prove kid
{ [ "$SP_RC" = 0 ] && [[ $'\n'$SP_OUT == *$'\n''scope-prove: PROVEN kid under big '* ]]; } \
  && ok "aLF6-AC2 --scope-prove over a pair whose cases hold exits 0 on its PROVEN line" \
  || nope "aLF6-AC2 --scope-prove did not prove the stub pair (exit $SP_RC): $SP_OUT"
[ "$(grep -c "^kid	big	" "$SP_P" 2>/dev/null)" = 1 ] \
  && ok "aLF6-AC2 ...and the record gains one row for the pair" \
  || nope "aLF6-AC2 the proof record holds no single row for kid under big"
run_sp --scope-check
[ "$SP_OUT" = "scope: kid · proven under big" ] \
  && ok "aLF6-AC2 ...which --scope-check reads as proven" \
  || nope "aLF6-AC2 --scope-check did not read the proven pair: $SP_OUT"
# AC3: each of the five declared inputs, moved alone, stales the proof; a reworded purpose does not.
check_sp_stale() { # label -> one counted assertion that the pair now reads stale
  run_sp --scope-check
  [ "$SP_OUT" = "scope: kid · unproven · proof stale" ] \
    && ok "aLF6-AC3 $1 stales the proof" \
    || nope "aLF6-AC3 $1 left the pair reading: $SP_OUT"
}
write_sp_legs p ', "w"' '';  check_sp_stale "a word added to the child's argv"
write_sp_legs p '' ', "w"';  check_sp_stale "a word added to the parent's argv"
write_sp_legs p '' ''
printf '#\n' >> "$SP_T/fx/kid.sh"; check_sp_stale "a byte added to the child's script"; write_sp_kid ''
printf '#\n' >> "$SP_T/fx/big.sh"; check_sp_stale "a byte added to the parent's script"; write_sp_big '$rc'
write_sp_cases "$SP_CASE, {\"name\": \"second\"}"; check_sp_stale "a second case added to the entry"; write_sp_cases "$SP_CASE"
write_sp_legs reworded '' ''; run_sp --scope-check
[ "$SP_OUT" = "scope: kid · proven under big" ] \
  && ok "aLF6-AC3 a reworded purpose, a declarative key, leaves the pair proven" \
  || nope "aLF6-AC3 a reworded purpose moved the proof: $SP_OUT"
write_sp_legs p '' ''
# AC5: a tree the clone would not read, and no node, each refuse and leave the record as it was.
cp "$SP_P" "$SP_T.proof"
printf '#\n' >> "$SP_T/fx/kid.sh"; run_sp --scope-prove kid; write_sp_kid ''
{ [ "$SP_RC" = 2 ] && [[ $SP_OUT =~ REFUSED\ —\ [^$'\n']*differs\ from\ HEAD ]]; } \
  && ok "aLF6-AC5 an entry script edited and not committed refuses the proof, exit 2" \
  || nope "aLF6-AC5 a dirty entry script was not refused (exit $SP_RC): $SP_OUT"
SP_NODE='-u GOV_NODE' run_sp --scope-prove kid
{ [ "$SP_RC" = 2 ] && [[ $SP_OUT =~ REFUSED\ —\ [^$'\n']*GOV_NODE ]]; } \
  && ok "aLF6-AC5 GOV_NODE unset refuses the proof, exit 2" \
  || nope "aLF6-AC5 an unset GOV_NODE was not refused (exit $SP_RC): $SP_OUT"
cmp -s "$SP_P" "$SP_T.proof" \
  && ok "aLF6-AC5 ...and both refusals leave the proof record byte-identical" \
  || nope "aLF6-AC5 a refused proof moved the record"
rm -f "$SP_T.proof"
# AC4: a child row the parent lacks, a case that plants nothing the child reports, and a parent
# green under a red child each end UNPROVEN, and the first removes the row the pair held.
write_sp_kid 'echo "ROW extra"\n'; write_sp_commit "the child prints a row of its own"
run_sp --scope-prove kid
{ [ "$SP_RC" = 1 ] && [[ $'\n'$SP_OUT == *$'\n''scope-prove: UNPROVEN kid '* && $SP_OUT$'\n' == *'missing: ROW extra'$'\n'* ]]; } \
  && ok "aLF6-AC4 a child row the parent lacks ends UNPROVEN naming the row, exit 1" \
  || nope "aLF6-AC4 a child row the parent lacks was not refused (exit $SP_RC): $SP_OUT"
[ "$(grep -c "^kid	" "$SP_P" 2>/dev/null)" = 0 ] \
  && ok "aLF6-AC4 ...and the record no longer holds the pair's row" \
  || nope "aLF6-AC4 an UNPROVEN pair kept its proof row"
write_sp_kid ''; write_sp_cases "${SP_CASE/ROW one/ROW nine}"; write_sp_commit "a case expecting a row nothing prints"
run_sp --scope-prove kid
{ [ "$SP_RC" = 1 ] && [[ $SP_OUT == *'UNPROVEN kid · case two-bad: it plants nothing the child reports'* ]]; } \
  && ok "aLF6-AC4 a vacuous case ends UNPROVEN naming the case, exit 1" \
  || nope "aLF6-AC4 a vacuous case was not refused (exit $SP_RC): $SP_OUT"
write_sp_cases "$SP_CASE"; write_sp_big 0; write_sp_commit "the parent exits 0"
run_sp --scope-prove kid
{ [ "$SP_RC" = 1 ] && [[ $SP_OUT == *'UNPROVEN kid · case two-bad: the parent is green under a red child'* ]]; } \
  && ok "aLF6-AC4 a parent green under a red child ends UNPROVEN, exit 1" \
  || nope "aLF6-AC4 a green parent under a red child was not refused (exit $SP_RC): $SP_OUT"

# ---- TOOL-aLoweredFloor-8 AC1 to AC5: THE SCOPE VERB RUNS ITS CLONE CLEAN, BOUNDED AND CONTAINED ----
# Review items M1, M5, M8 and L1, over the stub pair above. M1: with GIT_DIR exported to the fixture's
# git dir the verb still proves the pair and leaves the fixture's HEAD, index and subject as they were.
# M5: a leg past its ceiling fails the case on a word naming the leg, never as a red exit. M8: a
# parent leaving a sleeping child behind does not hold the verb past its ceiling. L1: a `.git`
# component in another case or with a trailing dot is refused, and a direct case planting `.git/x`
# or appending beside the clone raises before it writes.
# Staged RED by restoring the 18ba23293 run_leg, its pipe and 124, and the plant checks of that blob.
# WHAT THIS DOES NOT CHECK: the process-group half of the tree kill off Windows, a descendant the
# kill misses, and an NTFS short alias of `.git`, since 8.3 names may be off on the fixture's volume.
write_sp_big '$rc'; write_sp_commit "the parent reds again"
sp_gd=$(cd "$SP_T" && git rev-parse --absolute-git-dir)
( cd "$SP_T" && git rev-parse HEAD && git ls-files --stage && git log -1 --format=%s ) > "$SP_T.before" 2>&1
SP_NODE="GOV_NODE=f GIT_DIR=$sp_gd" run_sp --scope-prove kid
( cd "$SP_T" && git rev-parse HEAD && git ls-files --stage && git log -1 --format=%s ) > "$SP_T.after" 2>&1
[ "$SP_RC" = 0 ] && [[ "$SP_OUT" == *"scope-prove: PROVEN kid under big "* ]] \
  && ok "aLF8-AC1 --scope-prove with GIT_DIR exported to the fixture's git dir proves the pair, exit 0" \
  || nope "aLF8-AC1 --scope-prove under an exported GIT_DIR did not prove the pair (exit $SP_RC): $SP_OUT"
[ -n "$sp_gd" ] && cmp -s "$SP_T.before" "$SP_T.after" \
  && ok "aLF8-AC1 ...and the fixture's HEAD, index and last subject are unmoved, never the case's" \
  || nope "aLF8-AC1 an exported GIT_DIR let the verb move the fixture: $(diff "$SP_T.before" "$SP_T.after")"
rm -f "$SP_T.before" "$SP_T.after"
write_sp_big '$rc' 'sleep 4\n'; write_sp_legs p '' '' 60 1; write_sp_commit "the parent outlives its ceiling"
run_sp --scope-prove kid
[ "$SP_RC" = 1 ] && [[ "$SP_OUT" == *"parent exit timeout"* ]] \
  && [[ "$SP_OUT" == *"scope-prove: UNPROVEN kid · case two-bad: the parent ran past its ceiling"* ]] \
  && ok "aLF8-AC2 a parent past its 1 s ceiling ends UNPROVEN on the parent's timeout word, exit 1" \
  || nope "aLF8-AC2 a parent past its ceiling did not read as timed out (exit $SP_RC): $SP_OUT"
write_sp_big '$rc'; write_sp_kid 'sleep 4\n'; write_sp_legs p '' '' 1 60; write_sp_commit "the child outlives its ceiling"
run_sp --scope-prove kid
[ "$SP_RC" = 1 ] && [[ "$SP_OUT" == *"scope-prove: UNPROVEN kid · case two-bad: the child ran past its ceiling"* ]] \
  && ok "aLF8-AC2 a child past its 1 s ceiling ends UNPROVEN on the child's timeout word, exit 1" \
  || nope "aLF8-AC2 a child past its ceiling did not read as timed out (exit $SP_RC): $SP_OUT"
write_sp_kid ''; write_sp_big '$rc' 'sleep 30 & wait\n'; write_sp_legs p '' '' 60 2; write_sp_commit "the parent leaves a child behind"
sp_t0=$SECONDS; run_sp --scope-prove kid; sp_dt=$((SECONDS - sp_t0))
[ "$sp_dt" -le 12 ] && [[ "$SP_OUT" == *"scope-prove: UNPROVEN kid · case two-bad: the parent ran past its ceiling"* ]] \
  && ok "aLF8-AC3 a parent leaving a sleeping child past its 2 s ceiling returns within 12 s, timed out" \
  || nope "aLF8-AC3 a parent leaving a sleeping child held the verb ${sp_dt} s or was not timed out (exit $SP_RC): $SP_OUT"
write_sp_big '$rc'; write_sp_legs p '' ''; write_sp_commit "the pair as it was"
cp "$SP_P" "$SP_T.proof"
write_sp_cases "${SP_CASE/bad\/two/.GIT/x}"; run_sp --scope-prove kid
[ "$SP_RC" = 2 ] && [[ "$SP_OUT" == *"REFUSED — "*'`.GIT/x`'* ]] \
  && ok "aLF8-AC4 a plant of .GIT/x is refused, exit 2" \
  || nope "aLF8-AC4 a plant of .GIT/x was not refused (exit $SP_RC): $SP_OUT"
write_sp_cases "${SP_CASE/bad\/two/sub/.git./x}"; run_sp --scope-prove kid; write_sp_cases "$SP_CASE"
[ "$SP_RC" = 2 ] && [[ "$SP_OUT" == *"REFUSED — "*'`sub/.git./x`'* ]] && cmp -s "$SP_P" "$SP_T.proof" \
  && ok "aLF8-AC4 a plant of sub/.git./x is refused, exit 2, and both leave the record byte-identical" \
  || nope "aLF8-AC4 a plant of sub/.git./x was not refused or the record moved (exit $SP_RC): $SP_OUT"
rm -f "$SP_T.proof"
sp_probe="scp-probe-$RANDOM$RANDOM"
SP_OUT=$( cd "$SP_T" && "$DC_PY" -c '
import os, re, subprocess, sys, tempfile
sys.path.insert(0, sys.argv[1])
import pass_legs
head = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
hits = 0
for case in ({"name": "g", "plant": {".git/x": "x"}}, {"name": "a", "append": {"../" + sys.argv[2]: "x"}}):
    try:
        pass_legs.run_scope_case(case, os.getcwd(), head, [[], []], [None, None], re.compile("^ROW "), None)
    except pass_legs.Refusal:
        hits += 1
print("refused", hits, "present" if os.path.exists(os.path.join(tempfile.gettempdir(), sys.argv[2])) else "absent")
' "$SP_REL" "$sp_probe" 2>&1 ); SP_RC=$?
[ "$SP_RC" = 0 ] && [ "${SP_OUT%$'\r'}" = "refused 2 absent" ] \
  && ok "aLF8-AC5 run_scope_case called directly refuses a .git/x plant and an append beside the clone, writing neither" \
  || nope "aLF8-AC5 a direct run_scope_case wrote into .git or beside the clone (exit $SP_RC): $SP_OUT"
rm -rf "$SP_T" 2>/dev/null || true

# ---- TOOL-aLoweredFloor-6 fix, review item H1: A SAMPLED CHILD IS NEVER SCOPED ---------------------
# The reuse fixture, with the proof module beside the runner and the stub pair above, proven by the
# verb: `kid` guarded on `ga/`, `big` on `gb/`, so the proof row's commit moves neither key. A plain
# bar earns both cache entries; the parent's is erased, so under GATE_REUSE=1 at sample rate 1 the
# parent executes and the child is drawn against its cached `ok`. Before the fix the scope pass wrote
# `scoped` over the drawn child, and the sample block ran it once, printed `nondeterministic · kid`
# and quarantined it.
# WHAT THIS DOES NOT CHECK: an `.aged` child, which the scope pass tests beside `.sampled`, and a
# drawn leg holding any other word, which the sample block passes over by the same `case`.
ru_repo || { echo "evidence-test: cannot build a reuse scratch for the sampled-child arm"; exit 2; }
cp "$ROOT/$SP_REL/pass_legs.py" "$ROOT/$SP_REL/held_halves.py" "$ROOT/$SP_REL/measure_legs.py" "$ROOT/$SP_REL/profile_bar.py" "$ROOT/$SP_REL/regen.py" "$RU_T/$SP_REL/" \
  || { echo "evidence-test: cannot copy the proof module for the sampled-child arm"; exit 2; }
printf '__pycache__/\n' > "$RU_T/.gitignore"
printf '{"kid": {"rows": "^ROW ", "cases": [%s]}}\n' "$SP_CASE" > "$RU_T/$SP_REL/scope-cases.json"
printf '#!/usr/bin/env bash\nrc=0\nfor f in bad/*; do [ -e "$f" ] && { echo "ROW ${f##*/}"; rc=1; }; done\nexit $rc\n' > "$RU_T/fx/big.sh"
printf '#!/usr/bin/env bash\n[ -e bad/one ] && { echo "ROW one"; exit 1; }\nexit 0\n' > "$RU_T/fx/kid.sh"
write_ru_legs '{"name": "kid", "argv": ["bash", "fx/kid.sh"], "scope_of": "big", "guard": ["ga/"], "ceiling": 60}' \
        '{"name": "big", "argv": ["bash", "fx/big.sh"], "guard": ["gb/"], "ceiling": 60}'
ru_run >/dev/null; ru_kk=$(read_ru_key kid); ru_bk=$(read_ru_key big)
ru_sp=$( cd "$RU_T" && env -u GATE_LEGS GOV_NODE=f "$DC_PY" "$SP_REL/pass_legs.py" --scope-prove kid 2>&1 | tr -d '\r' )
( cd "$RU_T" && git add -A && git commit -qm proof ) >/dev/null 2>&1
[ "${#ru_bk}" -ge 3 ] && rm -f "$RU_GD/gate-cache/${ru_bk:0:2}/$ru_bk"
{ [[ $'\n'$ru_sp == *$'\n''scope-prove: PROVEN kid under big '* ]] && [ "${#ru_kk}" -ge 3 ] && [ -f "$RU_GD/gate-cache/${ru_kk:0:2}/$ru_kk" ]; } \
  && ok "aLF6-H1 precondition: the pair is proven and the child's key holds a cached ok" \
  || nope "aLF6-H1 the pair is unproven or the child's key '$ru_kk' holds no entry, so the arm below proves nothing: $ru_sp"
ru_rc=$(ru_run GATE_REUSE=1 GATE_REUSE_SAMPLE=1)
{ [ "$ru_rc" = 0 ] && grep -qx 'GATE ok    big' "$REC_OUT"; } \
  && ok "aLF6-H1 control: the parent executes and the run is green" \
  || { nope "aLF6-H1 the parent did not execute, or the run was not green (rc=$ru_rc)"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
grep -qxF 'GATE ok    kid  (sampled against a cached ok)' "$REC_OUT" \
  && ok "aLF6-H1 a child the sample drew executes as a sampled leg while its parent executes" \
  || { nope "aLF6-H1 the drawn child did not execute as a sampled leg"; grep '^GATE ' "$REC_OUT" | sed 's/^/      /'; }
grep -q '^GATE skip  kid  (scoped: ' "$REC_OUT" \
  && nope "aLF6-H1 the drawn child was scoped" \
  || ok "aLF6-H1 ...and no GATE skip line scopes it"
grep -qE '^(nondeterministic · kid$|cache disagreement · kid · )' "$REC_OUT" \
  && nope "aLF6-H1 a line calls the drawn child nondeterministic or a cache disagreement" \
  || ok "aLF6-H1 ...and no nondeterministic or cache disagreement line names it"
ls "$RU_GD/gate-cache"/quarantine.* >/dev/null 2>&1 \
  && nope "aLF6-H1 a quarantine file was written: $(ls "$RU_GD/gate-cache"/quarantine.* 2>/dev/null | tr '\n' ' ')" \
  || ok "aLF6-H1 ...and no quarantine file is written"
ru_done

echo
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "run-gates evidence: executed $n assertions, below the pinned floor $FLOOR_ASSERTIONS"; bad=1; }
[ "$bad" = 0 ] && echo "PASS ($n assertions)"
[ "$bad" = 0 ] || echo "FAIL (run-gates evidence durability, $n assertions)"
exit "$bad"
