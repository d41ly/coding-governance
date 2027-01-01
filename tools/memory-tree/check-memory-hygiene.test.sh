#!/usr/bin/env bash
# Fixture self-test for check-memory-hygiene.sh — checks 3, 4, 5, 7 and 12 plus the empty-population
# guard. Builds a scratch git repo with conforming + violating fixtures and asserts each class fires
# (red) or stays silent (green), plus the disabled-when-blank conf contracts. Only the asserted
# checks' lines are read — the scratch repo intentionally reds others and that noise is ignored.
# Four more scratch trees at the bottom: half-migrated and young (the empty-population guard's two
# states), one carrying a .codebase-map.conf (the only place check 7's MAP_SUB branch is reachable),
# and one built by adopt-memory-tree.sh --scaffold itself, so the scaffolder is asserted against the
# GATE rather than against a second description of the scaffolder.
#   bash <kit>/check-memory-hygiene.test.sh    # "PASS" + exit 0 = good
#
# The tree is FLAT (kit 1.5): builds/<slug>/, backlog/<FAMILY>.md, one root DECISIONS.md. The
# discipline is a value in the spec status header, not a directory.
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
check_suite_grant "${0##*/}" "the memory-hygiene self-test leg"
unset CLAUDECODE
HERE="$(cd "$(dirname "$0")" && pwd)"
SCRIPT="$HERE/check-memory-hygiene.sh"
# THIS SUITE'S OWN DIRECTORY, DERIVED (TOOL-aRepatriatedFork-18 S2). It ships beside its gate, so a
# spelled default resolved only at gov's prefix and nothing ever set it (TOOL-dRetiredFork-39). The
# block is byte-identical to the canonical copy named on its marker line, gated by the parity table
# in the resolve-python self-test.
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "FAIL this suite is not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
case "$KIT_REL" in */*) PFX="${KIT_REL%/*}/" ;; *) PFX="" ;; esac
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
# The resolver, INLINE. This kit is copy-installed as a standalone directory, so `../lib/` does not
# exist in an adopting repo. The block below is byte-identical to <prefix>/lib/resolve-python.sh and
# <prefix>/lib/resolve-python.test.sh reds if any copy drifts.
#
# This file invoked `python3` BARE — the shape a ban keyed on `command -v` cannot see, which is how
# it survived the V5 migration. On a python3-only host it happened to work; on a host where the
# MS-Store stub answers for python3 it renders nothing and the young-tree arm below reds for a
# reason that has nothing to do with hygiene.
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
_PY=$(resolve_python) || { echo "check-memory-hygiene.test: no usable python"; exit 2; }
# TOOL-aRepatriatedFork-46: a kit is named by the name its directory has in THIS install, never
# as a literal segment: this suite's own from where it sits, a sibling's through the resolver,
# which reads the install receipt first. A fixture mirrors that layout by the resolved NAME.
KIT="${KIT_REL##*/}"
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
# PLAY-dOrderedCharter-17 S10: the codebase map is a declared slot. Where it does not resolve, the map
# arms below skip with the slot line, their assertions counted, where this suite used to exit 2.
CODEBASE_MAP_DIR=$(resolve_kit_dir "$_PY" codebase-map gen_map.py "$HERE" 2>/dev/null) || CODEBASE_MAP_DIR=""
CODEBASE_MAP="${CODEBASE_MAP_DIR##*/}"
# Fixture identity and line endings for every git below, through the environment and not per repo
# (TOOL-aSparedSpawn-9 S1): no spawn, and command scope outranks a node's global autocrlf=true.
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t.test GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t.test
# The initial branch is PINNED too (TOOL-dGroundRules-9). Checks 6 and 7 obey the policy kit's size
# switch, read at the landed revision, which in a repository with no remote is local main: a plain
# `git init` here lands on master, so no fixture has a landed revision, every check-6/7 breach refuses
# as before whatever the node's own init.defaultBranch says, and the switch's own warn and refuse
# cases are the policy kit's `budgets-cap-` fixtures. A fixture that names main itself is unaffected.
export GIT_CONFIG_COUNT=2 GIT_CONFIG_KEY_0=core.autocrlf GIT_CONFIG_VALUE_0=false
export GIT_CONFIG_KEY_1=init.defaultBranch GIT_CONFIG_VALUE_1=master
cd "$TMP" || exit 2
git init -q --template= .
# STREAMS_CUTOFF sits between the two fixture eras: the 2026-08-01 specs are grandfathered, the
# 2026-08-10 ones must carry `streams`. That is the arm the REAL corpus cannot exercise, because the
# cutoff is deliberately set ahead of every landed spec — so it is exercised here or nowhere.
printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nSTREAMS_CUTOFF="2026-08-05"\nSPEC_WITNESS_CUTOFF="2026-08-08"\nTOMBSTONE_ROOTS="docs"\nACCEPTANCE_LEDGER_CUTOFF="2026-08-10"\nACCEPTANCE_LEDGER_GRANDFATHER="ARCH-tFixture-73"\nFORK_MARK_CUTOFF="2026-08-05"\nREVIEW_VERDICT_CUTOFF="2026-08-05"\nSPEC10_EVIDENCE_CUTOFF="2026-08-24"\nREV_SCOPE_CUTOFF="2026-08-20"\nSCOPE_JOIN_CUTOFF="2026-08-20"\nSPEC_FAILURE_MODE_CUTOFF="2026-08-20"\nSPEC_EDGES_CUTOFF="2026-08-20"\nREADINESS_ROWS="security|observability|risks"\nREADINESS_ROWS_CUTOFF="2026-08-20"\nBASE_RESOLVE_CUTOFF="2026-08-26"\nLEDGER_LABEL_CUTOFF="2026-08-20"\nLEDGER_TOKEN_CUTOFF="2026-08-20"\n' > .memory-tree.conf

D=memory/builds/tFixture
mkdir -p "$D/spec/subspecs" "$D/build" memory/backlog
printf 'sentinel\n' > memory/HYGIENE.md

good() { cat <<'EOF'
# ARCH-tFixture-1 — fixture

**Status:** SPECCED · rev-1 · 2026-08-01 · node a · Tier-2 · base 0123abcd

## 1. Goal

A goal.

## 2. Scope (IN)

- S1 something.

## 3. Non-goals (OUT)

- Nothing else.

## 4. Design

The design.

## 5. Production-readiness checklist

- security: N/A — fixture.

## 6. Acceptance criteria

- AC1 When run, `check-memory-hygiene.sh` passes.

## 7. Gates

- memory hygiene.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-08-01 · initial draft.
EOF
}
# The ten-section canon plus a post-SPEC10_CUTOFF date — the era the streams arms live in.
good10() { good | sed 's/2026-08-01/2026-08-10/g'; printf '\n## 10. Reuse audit\n\nNo existing seam fits.\n'; }

good > "$D/spec/2026-08-01-spec-tFixture-1.md"                                   # conforming -> silent
good | sed 's/$/\r/' > "$D/spec/2026-08-01-spec-tFixture-2.md"                   # CRLF twin -> silent
printf '# nested\nno header here\n## Wrong\nbody\n' > "$D/spec/subspecs/2026-08-01-spec-tFixture-3.md"  # nested+headerless -> red
good | sed 's/^## 4\. Design$/## 4. Blueprint/' > "$D/spec/2026-08-01-spec-tFixture-4.md"               # wrong canon -> red
printf '# t1\n\n**Status:** OPEN · rev-1 · 2026-08-01 · node a · Tier-1 · base 0123abcd\n\n## Whatever\n\nfree-form body

## 9. Revision log

- rev-1 · first\n' \
  > "$D/spec/2026-08-01-spec-tFixture-5.md"                                      # Tier-1 light profile -> silent
good | sed 's/^A goal\.$/Ship on YYYY-MM-DD./' > "$D/spec/2026-08-01-spec-tFixture-6.md"                # placeholder -> red
good | sed 's/^A goal\.$/<fill: the goal>/' > "$D/spec/2026-08-01-spec-tFixture-222.md"             # --new-spec fill slot -> red
good | sed '/^The design\.$/d' > "$D/spec/2026-08-01-spec-tFixture-7.md"          # empty section body -> red
good | sed 's/rev-1 · 2026-08-01 · node/rev-2 · 2026-08-01 · node/' > "$D/spec/2026-08-01-spec-tFixture-8.md"  # header rev not in §9 -> red
good | sed 's/^\*\*Status:\*\* SPECCED/**Status:** WONTDO/' > "$D/spec/2026-08-01-spec-tFixture-9.md"   # bare WONTDO tail -> red
good | sed 's/^\*\*Status:\*\* SPECCED/**Status:** CLOSED/; s/^none$/- still deciding something/' \
  > "$D/spec/2026-08-01-spec-tFixture-10.md"                                     # terminal + open §8 -> red
printf '# old era\nfreeform, no header\n## Anything\n' > "$D/spec/2026-07-10-spec-tFixture-11.md"       # pre-cutoff -> silent
{ good; printf '\n```text\n~~~\n## bogus heading inside fence\n```\n'; } > "$D/spec/2026-08-01-spec-tFixture-12.md"  # fence torture -> silent
good > "$D/spec/2026-08-01-spec-tFixture-13.md"                                  # deleted after commit -> red
good | sed 's/^A goal\.$/Ship on YYYY-MM-DD./; /^The design\.$/d' \
  > "$D/spec/2026-08-01-spec-tFixture-14.md"                                     # TWO findings in ONE file -> red
good | sed 's/SPECCED/CLOSED/' > "$D/spec/2026-08-01-spec-tFixture-15.md"        # terminal + §8 `none` -> silent
# ---- §8's SECOND documented exit. TEMPLATE-SPEC promises a terminal spec may EITHER read `none`
# ---- OR have every question RESOLVED in place; only `none` was implemented, so a fully-resolved
# ---- spec could not go CLOSED. Fixture 15 above tests `none` (its comment used to claim RESOLVED
# ---- and did not test it), so these two arm the other exit and its boundary: ALL bullets resolved
# ---- is silent, ONE unresolved among resolved ones still reds.
good | sed 's/SPECCED/CLOSED/' \
  | sed 's/^none$/- **RESOLVED (owner, 2026-08-01): the only fork.** picked A/' \
  > "$D/spec/2026-08-01-spec-tFixture-43.md"                                     # terminal + all RESOLVED -> silent
# Derived from `good`, NOT hand-built like fixture 16: check 12 reports one finding per file, so a
# minimal spec fails the section canon first and never reaches the §8 branch at all — which is why
# fixture 16 carries a `miss` for this very message. A fixture that cannot reach the branch it names
# is the arm-passes-by-finding-nothing class. The second bullet is appended with `sed a\` because a
# newline in a sed REPLACEMENT does not expand portably, and a collapsed pair is one line containing
# RESOLVED — silent, and testing nothing.
good | sed 's/SPECCED/CLOSED/' \
  | sed 's/^none$/- **RESOLVED (owner, 2026-08-01): fork one.** picked A/' \
  | sed '/^- \*\*RESOLVED/a\- fork two, still open' \
  > "$D/spec/2026-08-01-spec-tFixture-44.md"                                     # one unresolved among resolved -> red
# ---- ...and the SAME PAIR in the OTHER sanctioned shape. TEMPLATE-SPEC says "One fork per bullet or
# ---- ### sub-head", and only the bullet was ever counted — so a spec using sub-heads scored zero
# ---- items, could never satisfy `items == resolved`, and could never go terminal however completely
# ---- its forks were answered. 45 is the arm that proves sub-heads are graded at all; 46 is the one
# ---- that proves they are still graded STRICTLY, because 45 alone would also pass if the branch
# ---- simply counted every sub-head as resolved.
good | sed 's/SPECCED/CLOSED/'   | sed 's/^none$/### F1 — the only fork · RESOLVED (owner, 2026-08-01): picked A/'   > "$D/spec/2026-08-01-spec-tFixture-45.md"                                     # sub-head + RESOLVED -> silent
good | sed 's/SPECCED/CLOSED/'   | sed 's/^none$/### F1 — fork one · RESOLVED (owner, 2026-08-01): picked A/'   | sed '/^### F1 /a\### F2 — fork two, still open'   > "$D/spec/2026-08-01-spec-tFixture-46.md"                                     # one sub-head unresolved -> red
# TRAILING BLANK LINES with §8 as the last section (TOOL-aBatchedLintel-1). Check 12 reproduces
# `sed "1d;\$d"`, whose deletes act on the CONCATENATED range output — so the range's last line, and
# therefore which line `\$d` removes, depends on whether the body still carries its trailing blanks.
# The pre-batch body lived in a command substitution, which DROPS them, so this file is SILENT on the
# terminal-§8 arm. A body array that retains them makes `- unresolved` the survivor and reds it.
printf '# t\n\n**Status:** CLOSED · rev-1 · 2026-08-01 · node a · Tier-2 · base 0123abcd\n\n## 8. Open questions\n\n- unresolved\n\n\n' \
  > "$D/spec/2026-08-01-spec-tFixture-16.md"
good | sed 's/^## /## X/' > "$D/spec/2026-08-01-spec-tFixture-17.md"             # every heading wrong -> long diff

# ---- STREAMS (kit 1.5). The discipline moved from the PATH into the header, so these four arms are
# ---- the only place the enum is exercised: on the real corpus the cutoff is set ahead of every
# ---- landed spec, which is what keeps the migration from retroactively redding history — and what
# ---- leaves the REQUIRED arm with no data. Upstream shipped exactly this arm vacuous once.
good10 | sed 's/base 0123abcd/base 0123abcd · streams architecture/' > "$D/spec/2026-08-10-spec-tFixture-18.md"  # post-cutoff WITH streams -> silent
good10 > "$D/spec/2026-08-10-spec-tFixture-19.md"                                # post-cutoff WITHOUT streams -> red
good | sed 's/base 0123abcd/base 0123abcd · streams bogus/' > "$D/spec/2026-08-01-spec-tFixture-20.md"   # illegal value, any date -> red
good | sed 's/base 0123abcd/base 0123abcd · streams architecture/' > "$D/spec/2026-08-01-spec-tFixture-21.md"  # pre-cutoff WITH streams -> silent
printf '# t22\n\n**Status:** OPEN · rev-1 · 2026-08-10 · node a · Tier-1 · base 0123abcd\n\n## Whatever\n\nbody\n' \
  > "$D/spec/2026-08-10-spec-tFixture-22.md"                                     # TIER-1 post-cutoff, no streams -> red

# ---- acceptance-witness arms. SPEC_WITNESS_CUTOFF sits between the eras exactly as
# ---- STREAMS_CUTOFF does, so the 2026-08-01 specs are grandfathered and the 2026-08-10 ones must
# ---- carry a witness. The real corpus cannot exercise this either: the cutoff is set ahead of
# ---- every landed spec. Every fixture below carries streams, or it would red for the STREAMS
# ---- reason instead and the arm would pass whether or not the branch it names exists.
wit() { good10 | sed "s/base 0123abcd/base 0123abcd · streams architecture/"; }
nowit() { sed 's|- AC1 When run, `check-memory-hygiene.sh` passes.|- **AC1** When run, it passes with nothing named.|'; }
unbold() { sed 's|- AC1 When run, `check-memory-hygiene.sh` passes.|- AC1. When run, it passes with nothing named.|'; }

wit | nowit  > "$D/spec/2026-08-10-spec-tFixture-50.md"   # post-cutoff, bolded, no witness -> red
wit          > "$D/spec/2026-08-10-spec-tFixture-51.md"   # post-cutoff, witness present    -> silent
good | sed "s/base 0123abcd/base 0123abcd · streams architecture/" | nowit \
             > "$D/spec/2026-08-01-spec-tFixture-52.md"   # PRE-cutoff, same bullet         -> silent
# the UNBOLDED label. A bold-requiring selector measured blind to 159 of 774 real bullets across 19
# specs, which made opting out of this rule two asterisks wide. This is the arm for that.
wit | unbold > "$D/spec/2026-08-10-spec-tFixture-53.md"   # post-cutoff, UNBOLDED, no witness -> red
# TIER-1, post-cutoff, witnessless. S3 says the rule runs on both tiers, and narrowing the branch
# guard to Tier-2 left this harness byte-identical until this fixture existed.
printf '# t54\n\n**Status:** OPEN · rev-1 · 2026-08-10 · node a · Tier-1 · base 0123abcd · streams architecture\n\n## 6. Acceptance criteria\n\n- **AC1** When run, it passes with nothing named.\n' \
  > "$D/spec/2026-08-10-spec-tFixture-54.md"
# ---- §10 EVIDENCE arms (TOOL-aProvenReuse-1). SPEC10_EVIDENCE_CUTOFF is declared at 2026-08-24,
# ---- AHEAD of every fixture above, so none of them changes and the eras are separable here exactly
# ---- as STREAMS_CUTOFF and SPEC_WITNESS_CUTOFF separate theirs. The real corpus cannot exercise
# ---- either arm: the live cutoff is 2026-09-01, set ahead of every dated spec on every branch, so
# ---- these fixtures ARE the coverage. Note `good10` yields a §10 reading "No existing seam fits.",
# ---- which satisfies the PROBE arm and not the TERMS arm — that is fixture 70 and it is why the
# ---- two arms need separate fixtures rather than one.
build_ev_spec()      { good10 | sed "s/2026-08-10/2026-08-25/g; s/base 0123abcd/base 0123abcd · streams architecture/"; }
derive_ev_terms() { sed 's|^No existing seam fits\.$|No existing seam fits. Recall terms used: alpha beta gamma delta.|'; }
# The terms VALUE deliberately carries `reuse-first` and `reuse_lookup`. That is the F4 class from
# the closing diff review: a terms list is 8-14 words of this corpus's jargon and those words
# routinely include a probe token, so a single-blob scan let the terms line buy the probe half and
# the probe arm could not fail. Both specs of the build that added this arm did exactly that. If the
# probe blob ever stops excluding the terms value, THIS fixture goes silent and the arm below reds.
derive_ev_only_terms() { sed 's|^No existing seam fits\.$|Recall terms used: reuse-first reuse_lookup seam recall probe terms alpha beta.|'; }
# The COPYABLE SKELETON's own section 10, which must NOT satisfy either arm. F3: the first cut put
# the instructional prose inside the skeleton, and every word that satisfies this predicate is a word
# such prose must contain -- so an author who filled sections 1-9 and left section 10 boilerplate
# scored both arms and was never told. The rules now live above the fence; this fixture is what stops
# them moving back.
derive_ev_skeleton()  { sed 's|^No existing seam fits\.$|REPLACE both bullets. Delete this paragraph.|'; }
# A terms list that WRAPS, with a probe token on the CONTINUATION line. The first cut of the probe
# blob cut per LINE, so a continuation carried no marker, was scanned whole, and a token there bought
# the probe half -- reproduced against the shipped awk, and every spec in the build that wrote it
# wraps its terms. The blob is now truncated at the first terms marker over the whole SECTION, so
# this fixture reds; if that ever reverts to a per-line cut, this goes silent and the arm below reds.
# Built by DELETING the one-line finding and APPENDING two lines, rather than by a sed whose
# replacement carries an embedded newline: that spelling is fragile across sed builds, and authoring
# it through a shell heredoc silently turned the escape into a real byte twice in one session.
# The continuation's token is `no seam fits`, which counts on either side of the lookup cutoff: this
# fixture tree never held the lookup, so every spec here is past that cutoff and the lookup's own
# name would red the spec whatever the cut did (TOOL-dLinkedLibrary-3 S2).
derive_ev_wrapped()  { sed 's|^No existing seam fits\.$||'
            printf 'Recall terms used: alpha beta gamma delta epsilon zeta\nno seam fits eta theta iota.\n'; }

build_ev_spec | derive_ev_only_terms > "$D/spec/2026-08-25-spec-tFixture-80.md"  # post-cutoff, terms only, no probe -> red
build_ev_spec           > "$D/spec/2026-08-25-spec-tFixture-81.md"  # post-cutoff, probe only, no terms -> red
build_ev_spec | derive_ev_terms > "$D/spec/2026-08-25-spec-tFixture-82.md"  # post-cutoff, BOTH arms            -> silent
build_ev_spec | derive_ev_skeleton  > "$D/spec/2026-08-25-spec-tFixture-85.md"  # post-cutoff, SKELETON boilerplate -> red
build_ev_spec | derive_ev_wrapped  > "$D/spec/2026-08-25-spec-tFixture-86.md"  # post-cutoff, WRAPPED terms, probe on line 2 -> red
# PRE-cutoff twin of 70+71 combined: a §10 with neither fact, dated before the cutoff. This is the
# grandfathering arm, and without it "no landed spec goes retroactively red" is an untested claim.
good10 | sed "s/base 0123abcd/base 0123abcd · streams architecture/" \
       | sed 's|^No existing seam fits\.$|Nothing here.|' \
             > "$D/spec/2026-08-10-spec-tFixture-83.md"  # PRE-cutoff, neither fact          -> silent
# TIER-1, post-cutoff, neither fact. N4 scopes the arm to Tier-2 by riding the existing
# `if (hdr ~ /Tier-1/) next` cut, and without this fixture that scoping is asserted, not observed.
printf '# t84\n\n**Status:** OPEN · rev-1 · 2026-08-25 · node a · Tier-1 · base 0123abcd · streams architecture\n\n## 9. Revision log\n\n- rev-1 · 2026-08-25 · fixture.\n\n## 10. Reuse audit\n\nNothing here.\n' \
  > "$D/spec/2026-08-25-spec-tFixture-84.md"

# ---- TOOL-aJoinedCanon-1: the §9 rev-SCOPE arms. REV_SCOPE_CUTOFF is declared at 2026-08-20 in the
# ---- conf above, between the two fixture eras, exactly as STREAMS_CUTOFF and SPEC_WITNESS_CUTOFF
# ---- separate theirs. The real corpus cannot exercise this arm at all — the shipped cutoff sits
# ---- strictly ahead of every dated spec on every branch, which is the ratified state and the reason
# ---- the engine prints a zero-population notice — so these five fixtures are its ENTIRE coverage.
# ---- Tier-1 throughout, deliberately: the arm sits above the Tier-1 cut and a Tier-1 fixture keeps
# ---- the section canon out of the way, so a red here can only be this arm.
write_rev_spec() { # $1 = fixture number, $2 = filename date, $3.. = the §9 entry lines
  local num="$1" date="$2"; shift 2
  { printf '# t%s\n\n**Status:** OPEN · rev-%s · %s · node a · Tier-1 · base 0123abcd · streams architecture\n\n## 9. Revision log\n\n' \
      "$num" "$([ $# -gt 1 ] && echo 2 || echo 1)" "$date"
    printf '%s\n' "$@"
    printf '\n## 10. Reuse audit\n\nNothing here.\n'
  } > "$D/spec/$date-spec-tFixture-$num.md"
}
# 90 — post-cutoff, a rev-2 entry naming no section, scope id or acceptance id -> RED
write_rev_spec 90 2026-08-25 '- rev-1 · 2026-08-25 · initial draft.' '- rev-2 · 2026-08-25 · folded the review corrections.'
# 91 — the same entry once it gains a section token -> silent
write_rev_spec 91 2026-08-25 '- rev-1 · 2026-08-25 · initial draft.' '- rev-2 · 2026-08-25 · §4 · folded the review corrections.'
# 92 — PRE-cutoff twin of 90. Without it "no landed spec goes retroactively red" is an untested claim.
write_rev_spec 92 2026-08-10 '- rev-1 · 2026-08-10 · initial draft.' '- rev-2 · 2026-08-10 · folded the review corrections.'
# 93 — post-cutoff, rev-1 ONLY. A first draft moved the whole document, so it is exempt; without this
#      fixture the exemption is asserted rather than observed, and it is 488 entries of the corpus.
write_rev_spec 93 2026-08-25 '- rev-1 · 2026-08-25 · initial draft.'
# 94 — post-cutoff, the token on a WRAPPED continuation line rather than the head. This is the whole
#      reason the arm accumulates per ENTRY: per LINE it marks about 30% of the corpus and reds half
#      the specs that already do the right thing, because this house style wraps at ~100 columns.
write_rev_spec 94 2026-08-25 '- rev-1 · 2026-08-25 · initial draft.' '- rev-2 · 2026-08-25 · folded the review
  corrections, which moved §4 and the acceptance criteria beneath it.'
# 95 — post-cutoff, a section named in WORDS (PLAY-dOrderedCharter-64) -> silent
write_rev_spec 95 2026-08-25 '- rev-1 · 2026-08-25 · initial draft.' '- rev-2 · 2026-08-25 · section 7 · folded the review corrections.'
# 96 — the words form capitalised, its digit on the wrapped continuation line -> silent
write_rev_spec 96 2026-08-25 '- rev-1 · 2026-08-25 · initial draft.' '- rev-2 · 2026-08-25 · folded the review corrections, which moved Section
  10 and nothing else.'
# 97 — the plural with no digit names no section -> RED
write_rev_spec 97 2026-08-25 '- rev-1 · 2026-08-25 · initial draft.' '- rev-2 · 2026-08-25 · folded the review corrections across several sections.'

# ---- TOOL-aJoinedCanon-3: the §2 scope-JOIN arms. SCOPE_JOIN_CUTOFF is declared at 2026-08-20 in
# ---- the conf above, between the fixture eras. The shipped cutoff sits ahead of every dated spec on
# ---- every branch, so the real corpus grades nothing and these six fixtures are the whole coverage.
# ---- Tier-1 throughout: the arm is both-tiers by placement above the Tier-1 cut, and a Tier-1
# ---- fixture keeps the section canon out of the way so a red here can only be this arm.
write_join_spec() { # $1 = num, $2 = date, $3 = the §2 body, $4 = the §6 body (empty string = NO §6 heading)
  { printf '# t%s\n\n**Status:** OPEN · rev-1 · %s · node a · Tier-1 · base 0123abcd · streams architecture\n\n## 2. Scope (IN)\n\n%s\n\n' "$1" "$2" "$3"
    [ -n "$4" ] && printf '## 6. Acceptance criteria\n\n%s\n\n' "$4"
    printf '## 9. Revision log\n\n- rev-1 · %s · initial draft.\n\n## 10. Reuse audit\n\nNothing here.\n' "$2"
  } > "$D/spec/$2-spec-tFixture-$1.md"; }
# 110 — post-cutoff, an item naming neither an AC label nor the escape -> RED, named by its S label
write_join_spec 110 2026-08-25 '- **S1** — the thing this unit builds.' '- **AC1** — `token` — the observation.'
# 111 — the same item once it names AC1 -> silent
write_join_spec 111 2026-08-25 '- **S1** — the thing this unit builds. Observed by AC1.' '- **AC1** — `token` — the observation.'
# 112 — PRE-cutoff twin of 110. Without it "no landed spec goes retroactively red" is untested.
write_join_spec 112 2026-08-10 '- **S1** — the thing this unit builds.' '- **AC1** — `token` — the observation.'
# 113 — the escape, with its reason -> silent. The prose spelling is NOT the escape; 114 pins that.
write_join_spec 113 2026-08-25 '- **S1** — the thing this unit builds. NOT OBSERVED — it ships no observable.' '- **AC1** — `token` — the observation.'
# 114 — the same sentence in ordinary lower case is NOT the escape and still reds. One spelling, and
#       the corpus measured 0 of 3,207 items carrying it, so nothing landed is caught by the case.
write_join_spec 114 2026-08-25 '- **S2** — the thing this unit builds. not observed in this build.' '- **AC1** — `token` — the observation.'
# 115 — a Scope heading and NO Acceptance heading -> silent. This is dUnstalledConvoy M13: two closed
#       Tier-1 specs number their criteria under §5 and carry Gates at §6, so an ordinal-keyed
#       population reds a spec that is legal under the format.
write_join_spec 115 2026-08-25 '- **S1** — the thing this unit builds.' ''
# 116 — the item enumerates its criteria as SUB-bullets, which are continuations of the one item.
{ printf '# t116\n\n**Status:** OPEN · rev-1 · 2026-08-25 · node a · Tier-1 · base 0123abcd · streams architecture\n\n## 2. Scope (IN)\n\n'
  printf -- '- **S1** — the thing this unit builds.\n  - observed by AC1 for the arm\n  - and by AC2 for the render\n\n'
  printf '## 6. Acceptance criteria\n\n- **AC1** — `token` — the observation.\n\n## 9. Revision log\n\n- rev-1 · 2026-08-25 · initial draft.\n\n## 10. Reuse audit\n\nNothing here.\n'
} > "$D/spec/2026-08-25-spec-tFixture-116.md"

# ---- TOOL-aJoinedCanon-4: the §6 failure-MODE arms. SPEC_FAILURE_MODE_CUTOFF is declared at
# ---- 2026-08-20 in the shared conf above, between the fixture eras. The shipped cutoff sits ahead
# ---- of every dated spec on every branch, so these six fixtures are the arm's whole coverage.
# ---- 125 is deliberately NOT here: it needs the witness key ABSENT and so takes its own scratch
# ---- tree and its own conf, further down, which is what makes AC7 a real observation of the hoist.
write_failmode_spec() { # $1 = num, $2 = date, $3 = tier, $4.. = the §6 bullet lines
  local num="$1" date="$2" tier="$3"; shift 3
  { printf '# t%s

**Status:** OPEN · rev-1 · %s · node a · Tier-%s · base 0123abcd · streams architecture

## 6. Acceptance criteria

' "$num" "$date" "$tier"
    printf '%s
' "$@"
    printf '
## 9. Revision log

- rev-1 · %s · initial draft.

## 10. Reuse audit

Nothing here.
' "$date"
  } > "$D/spec/$date-spec-tFixture-$num.md"; }
# 120 — post-cutoff, a bullet with no Red when: clause -> RED, named by its AC label
write_failmode_spec 120 2026-08-25 2 '- **AC1** — When `check-memory-hygiene.sh` runs, it names `tFixture-120`.'
# 121 — the same bullet once it gains the clause -> silent
write_failmode_spec 121 2026-08-25 2 '- **AC1** — When `check-memory-hygiene.sh` runs, it names `tFixture-121`. Red when: the arm stays silent.'
# 122 — PRE-cutoff twin of 120, dated strictly inside [SPEC_FORMAT_CUTOFF, SPEC_FAILURE_MODE_CUTOFF)
write_failmode_spec 122 2026-08-10 2 '- **AC1** — When `check-memory-hygiene.sh` runs, it names `tFixture-122`.'
# 123 — the clause on a CONTINUATION line rather than the opening line -> silent. This is the arm
#       reading the ACCUMULATED bullet and not the head line, which is this corpus's wrap style.
write_failmode_spec 123 2026-08-25 2 '- **AC1** — When `check-memory-hygiene.sh` runs, it names `tFixture-123`.
  Red when: the test is applied to the opening line instead of to the accumulated bullet.'
# 124 — TIER-1, post-cutoff, no clause -> still RED. The arm sits above the `hdr ~ /Tier-1/ next`
#       cut, so a Tier-1 spec is exempt from the canon and not from meaning what it writes.
write_failmode_spec 124 2026-08-25 1 '- **AC1** — When `check-memory-hygiene.sh` runs, it names `tFixture-124`.'
# 125 — the SIXTH, for AC7. It rides the same tree, but its assertion runs under a conf that arms
#       THIS key and no other check-12 rule cutoff, further down. That run is the only thing in
#       either spec that can tell a shared -v binding from two independent ones.
write_failmode_spec 125 2026-08-25 2 '- **AC1** — When `check-memory-hygiene.sh` runs, it names `tFixture-125`.'

# ---- TOOL-cSettledDocket-3: Tier-1 twins for the two assertions HOISTED above the Tier-1 cut.
# ---- Before the hoist every one of these was silent, because `next` cut the record first.
printf '# t60

**Status:** CLOSED · rev-1 · 2026-08-10 · node a · Tier-1 · base 0123abcd · streams architecture

## 8. Open questions

**RESOLVED: prose, which the gate does not count as an item.**

## 9. Revision log

- rev-1 · first
' \
  > "$D/spec/2026-08-10-spec-tFixture-60.md"                                   # Tier-1 terminal, unresolved -> REDS
printf '# t61

**Status:** CLOSED · rev-1 · 2026-08-10 · node a · Tier-1 · base 0123abcd · streams architecture

## 8. Open questions

### Q — a question · RESOLVED (owner, 2026-08-10): settled at authoring

body

## 9. Revision log

- rev-1 · first
' \
  > "$D/spec/2026-08-10-spec-tFixture-61.md"                                   # Tier-1 terminal, resolved -> silent
printf '# t62

**Status:** CLOSED · rev-2 · 2026-08-10 · node a · Tier-1 · base 0123abcd · streams architecture

## 8. Open questions

none

## 9. Revision log

- rev-1 · only this one
' \
  > "$D/spec/2026-08-10-spec-tFixture-62.md"                                   # Tier-1, header rev-2 unlogged -> REDS
printf '# t63

**Status:** CLOSED · rev-1 · 2026-08-10 · node a · Tier-1 · base 0123abcd · streams architecture

## 7. Open questions

**RESOLVED: prose, numbered 7 because Tier-1 is canon-exempt.**

## 9. Revision log

- rev-1 · first
' \
  > "$D/spec/2026-08-10-spec-tFixture-63.md"                                   # §8 at ## 7. -> REDS only if keyed on TITLE
# PAST the cutoff, WITH items, one marked and one not: the per-item message, which no prose-only
# fixture can reach. The marked item carries its mark on a CONTINUATION line, which is where this
# corpus actually puts it — a fixture marking the opening line would pass under the loose reader too
# and would prove nothing about the tightening.
printf '# t65

**Status:** CLOSED · rev-1 · 2026-08-10 · node a · Tier-1 · base 0123abcd · streams architecture

## 8. Open questions

none - the forks below are RESOLVED in place.

- **F1 — answered?** options and a recommendation.
  RESOLVED (owner, 2026-08-10): picked A.

- **F2 — answered?** options, and nobody signed it.

## 9. Revision log

- rev-1 · first
'   > "$D/spec/2026-08-10-spec-tFixture-65.md"                                   # the PARKED gap: a fork below a `none` line, undetectable
printf '# t64

**Status:** CLOSED · rev-1 · 2026-08-10 · node a · Tier-1 · base 0123abcd · streams architecture

## 1. Goal

no open-questions section at all

## 9. Revision log

- rev-1 · first
' \
  > "$D/spec/2026-08-10-spec-tFixture-64.md"                                   # no such section -> must SAY SO, not pass
# The witness sits on a CONTINUATION line. The accumulator that folds continuations into their
# bullet had no fixture: deleting it left this harness unchanged while the real gate went red.
wit | sed 's|- AC1 When run, `check-memory-hygiene.sh` passes.|- **AC1** When run, the gate named below passes:\n  `bash '"${PFX}${KIT}/check-memory-hygiene.sh"'`|' \
  > "$D/spec/2026-08-10-spec-tFixture-55.md"   # witness on a continuation -> silent
# A hard-wrapped continuation that OPENS with a cross-reference to other ACs. The first selector
# read this as a new bullet head: it closed the real bullet early and invented a phantom label, so
# a spec whose every criterion carried a witness could red naming a label the file does not hold.
wit | sed 's|- AC1 When run, `check-memory-hygiene.sh` passes.|- **AC1** When the guard is removed, `run-gates.sh` reds and\n  AC1-AC3 all go with it.|' \
  > "$D/spec/2026-08-10-spec-tFixture-56.md"   # INDENTED continuation opens with an AC ref -> silent

# ---- CHECK 5: the optional FAMILY qualifier. It exists so one slug shared by two families survives
# ---- the merge into a single folder. The alternation is the CLOSED one from FAMILIES — a generic
# ---- [A-Z]+ would admit a family that does not exist and make the rejection arm vacuous.
# Both carry the UNBOUND binding line. Check 21 grades every record, and these two exist to exercise
# check 5's family alternation rather than the binding — without a line they would red check 21 and
# the global `miss` arm below would fire on a fixture that is doing exactly its job.
c5f='# f\n\n**Serves:** none — a check-5 fixture, exercising the family qualifier and not the binding\n'
printf "$c5f" > "$D/build/2026-08-01-build-ARCH-tFixture-1.md"                   # legal qualifier -> silent
printf "$c5f" > "$D/build/2026-08-01-build-XXXX-tFixture-2.md"                   # unknown family -> red

# ---- THE §9 REV RANGE, both sub-paths. The high-water scan used to run from `## 9.` to the end of
# ---- the body, so a rev-N in §10 satisfied the header rev. The branch has TWO conditions and the
# ---- range change makes BOTH newly reachable, so each gets its own fixture: one where §9 logs a
# ---- SMALLER rev, and one where §9 logs NONE at all. With only the first, an implementation that
# ---- closes the range for the maximum but leaves `seen` set below §9 passes while the masking
# ---- survives — which is the case the unit exists to fix.
good10 | sed 's/base 0123abcd/base 0123abcd · streams architecture/; s/^\*\*Status:\*\* SPECCED · rev-1/**Status:** SPECCED · rev-2/; s/^## 10\. Reuse audit$/## 10. Reuse audit\n\n- rev-99 · 2026-08-10 · a later section carrying a bigger number./' \
  > "$D/spec/2026-08-10-spec-tFixture-40.md"          # §9 logs rev-1, header rev-2, §10 has rev-99 -> RED
good10 | sed 's/base 0123abcd/base 0123abcd · streams architecture/; s/^- rev-1 · 2026-08-10 · initial draft\.$/- initial draft, with no rev token at all./; s/^## 10\. Reuse audit$/## 10. Reuse audit\n\n- rev-99 · 2026-08-10 · a later section carrying a bigger number./' \
  > "$D/spec/2026-08-10-spec-tFixture-41.md"          # §9 has NO rev token, §10 has rev-99 -> RED
good10 | sed 's/base 0123abcd/base 0123abcd · streams architecture/; s/^## 10\. Reuse audit$/## 10. Reuse audit\n\n- rev-99 · 2026-08-10 · a later section carrying a bigger number./' \
  > "$D/spec/2026-08-10-spec-tFixture-42.md"          # §9 logs rev-1, header rev-1 -> silent

# ---- CHECK 5 AT DEPTH. A recording one level deeper used to be governed by NOTHING: check 5 saw
# ---- only direct children, and check 12's population is files that already match the dated name, so
# ---- a free-named nested file was outside both by construction.
mkdir -p "$D/spec/units"
good > "$D/spec/units/2026-08-01-spec-tFixture-30-u1-nested-ok.md"   # conforming nested -> silent
printf 'x\n' > "$D/spec/units/scratch-notes.md"                      # free-named nested   -> RED
# A nested name carrying the unit tail — the shape that made the drafted grammar a red merge bar on
# 14 real files. Silent only because check 5's name ERE and check 12's selector now share one tail.
printf 'x\n' > "$D/spec/units/2026-08-01-spec-tFixture-31-u2-tail-ok.md"
mkdir -p memory/project memory/guides
# ---- CHECK 3: `project/` holds the waiver registries and NOTHING else — no catch-all. The
# ---- `.md` on the stray is load-bearing rather than decoration: a stray `.txt`, an extensionless
# ---- file or a subdirectory already fell through to the reporting `*)` arm on the PRE-tightening
# ---- engine, so only a `.md` tells the two engines apart. These three are also the population the
# ---- selector-integrity guard measures — the half-migrated tree below is the same guard's red half.
# ---- `id-orphan-waiver.txt` and `corpus-path-unresolved.txt` are NOT written: each arms checks 13-15
# ---- by being present (TOOL-dWitnessedBar-17 S4), and this tree keeps them off as its blank pins did.
printf '# legacy\n' > memory/project/legacy-files.txt
printf '# debt\n' > memory/project/curation-debt.txt
printf '# unarmed branches\n' > memory/project/unarmed-branches.txt
printf '# stray\n' > memory/project/tstray.md          # a .md under project/ -> RED

# ---- CHECK 4: the folder is named for its SLUG alone. A date or FAMILY prefix is the pre-flatten
# ---- shape and must be rejected, or a half-migrated tree passes.
mkdir -p memory/builds/2026-08-01-ARCH-tBadFolder/spec
printf 'x\n' > memory/builds/2026-08-01-ARCH-tBadFolder/spec/2026-08-01-spec-tBadFolder-1.md

# ---- CHECK 3: backlog/ holds ONLY <FAMILY>.md. A stray name there is a backlog no status-vocabulary
# ---- check will ever read.
printf '# stray\n' > memory/backlog/notes.md

# ---- CHECK 7 fixture. The check had NO coverage here, and its per-file `_unfenced | awk` pair is
# ---- now one batched awk, so the exemptions and — above all — the line NUMBERING are what a
# ---- regression silently moves. The offending row sits at UNFENCED line 5 and RAW line 8; only a
# ---- counter over the unfenced stream reports 5. The 300/301 pair pins the threshold from both
# ---- sides, ASCII on purpose so bytes and characters agree on any awk build.
# ---- CHECK 1: a prompt-kind file belongs under builds/<slug>/prompts/ or archive/. The green
# ---- half is not decoration — the selector is a grep PAIR, and deleting the second grep is silent
# ---- unless something asserts that a correctly-placed prompt stays OUT of the report.
mkdir -p "$D/prompts"
printf 'x\n' > "$D/prompts/2026-08-01-prompt-tFixture-1.md"      # correctly placed -> silent
printf 'x\n' > memory/guides/kickoff-prompt.md                   # loose in the tree -> RED
# `guides/` because check 3 no longer admits a stray `.md` under `project/` — parking it there would
# make this fixture satisfy check 3 as well, and check 1's arm would no longer be its own evidence.
# `guides/` contents are unconstrained by check 3, and check 1 exempts only builds/*/prompts/ and
# archive/, so the arm still fires.

# ---- CHECK 2: link integrity, both states in ONE file. A resolver that stopped resolving anything
# ---- would still satisfy a red-only arm, so the live link is asserted absent from check 2's slice.
# ---- It moves WITH its live target: the resolving half is relative, so splitting the pair across
# ---- two directories would break the green arm for a reason that has nothing to do with check 2.
printf '# links\n\n[alive](kickoff-prompt.md)\n[dead](no-such-file.md)\n' > memory/guides/links.md

# ---- CHECK 10: a rotated archive is announced in the PREAMBLE of the index it was cut from —
# ---- everything above that index's first row, and never fewer than its first three lines. Two
# ---- archives, one index, one mention — the referenced one is the control.
mkdir -p memory/archive
printf '# Decisions\n\nRotated: DECISIONS.2026-08-02.md\n\n- ARCH-tFixture-1 · a decision\n' > memory/DECISIONS.md
printf '# rotated\n' > memory/archive/DECISIONS.2026-08-01.md    # unreferenced   -> RED
printf '# rotated\n' > memory/archive/DECISIONS.2026-08-02.md    # named in the preamble -> silent

# ---- CHECK 6: the index byte/line cap. `guides/*.md` is in INDEX_SET — a guide is mandatory reading
# ---- the charter points a session at, and check 16 refuses a charter-cited file nothing caps — and
# ---- this file carries no other assertion, so growing it past 250 lines trips exactly one branch and
# ---- nothing else. It is entry-budget exempt (check 7), which the codebase-map tree below pins from
# ---- the other side: that exemption is the alternative the MAP_SUB branch used to overwrite.
{ printf '# tfixture guide\n'; i=1; while [ "$i" -le 1210 ]; do printf -- '- row %d\n' "$i"; i=$((i+1)); done; } \
  > memory/guides/tfixture.md
# ---- ...and its GREEN counterpart, which is the arm that proves the guide cap actually widened.
# ---- 400 lines is OVER the row-document cap of 250 and UNDER the guide cap of 1200, so it is named
# ---- by neither. Without this file the widening is unobservable: `tfixture.md` above would red at
# ---- 1210 lines whether the guide cap were 1200 or the original 250.
{ printf '# twide guide\n'; i=1; while [ "$i" -le 400 ]; do printf -- '- row %d\n' "$i"; i=$((i+1)); done; } \
  > memory/guides/twide.md

# ---- CHECK 11: the tombstone root, set in the conf above and BLANK in the two disabled-when-blank
# ---- runs further down — which is this branch's green half.
mkdir -p docs
printf '# resurrected\n' > docs/legacy-note.md

C7L=$(printf 'x%.0s' $(seq 1 340))
{ printf '# Backlog\n'
  printf '\n```text\n%s\n```\n' "$C7L"                             # >300 inside a fence  -> silent
  printf '# %s\n' "$C7L"                                           # >300 comment line    -> silent
  printf '|%s|\n' "$(printf -- '-%.0s' $(seq 1 340))"              # >300 table separator -> silent
  printf -- '- ARCH-tFixture-1 · OPEN · %s\n' "$C7L"               # >300 entry row       -> RED at :5
  printf '%s\n' "$(printf 'z%.0s' $(seq 1 300))"                   # exactly 300          -> silent
  printf '%s\n' "$(printf 'w%.0s' $(seq 1 301))"                   # exactly 301          -> RED at :7
  # CHECK 8 rides the same file, BELOW every line the check-7 arms number by hand. Two status
  # tokens in one row -> RED at :8; the one-token row at :5 above is the green control.
  printf -- '- ARCH-tFixture-9 · OPEN · CLOSED · two status tokens in one row\n'
} > memory/backlog/ARCH.md

# ---- RUN.md (2.3): the unattended run-state file, admitted at a build-folder root. Two hosts,
# ---- because every one of these contracts is silent-by-absence on its own.
# ---- tRunBig carries the size contracts, and TOOL-cMendedVintage-13 SPLIT them by class: the LIVE
# ---- record is over cap and check 6 must NOT name it, while the RETIRED record beside it is over
# ---- the same cap and check 6 must. Both in one build folder, because an exemption asserted where
# ---- nothing was capped anyway is satisfied by a checker that caps nothing at all. Check 7 must
# ---- stay silent on the retired one (the ex7 exemption, asserted on the very file check 6 named,
# ---- so it cannot be satisfied by a record that never joined the population). tRunBig/RUN.md also
# ---- files its dash-row anchor under the owning build folder for check 13.
# ---- tRunOk is the under-cap control AND the check-13 control: it cites the same id INLINE IN
# ---- PROSE, which anchors nothing, so the collision arm is not merely "check 13 said something".
# ---- RUNSTATE.md is AC1's negative: a name matching NEITHER the whitelist NOR the dated-recording
# ---- grammar. Check 4 also admits `YYYY-MM-DD-<kind>[-<FAMILY>]-<slug>-<seq>.md` at a build root,
# ---- so an arbitrary dated name would red for the wrong reason and prove nothing.
runreadme() { printf -- '---\nslug: %s\nnode: a\nopened: 2026-08-01\nstreams: architecture\nroster: ARCH\nids: ARCH-%s-1\n---\n\n# %s\n' "$1" "$1" "$1"; }
mkdir -p memory/builds/tRunOk memory/builds/tRunBig
runreadme tRunOk  > memory/builds/tRunOk/README.md
runreadme tRunBig > memory/builds/tRunBig/README.md
printf '# run\n\nThe mandate names ARCH-tFixture-1 inline, in prose, so nothing anchors here.\n' \
  > memory/builds/tRunOk/RUN.md                                     # under cap, no anchor -> silent
printf '# not the run-state file\n' > memory/builds/tRunOk/RUNSTATE.md   # neither name nor grammar -> RED on 4
# ---- The ARCHIVED run-state file of kit 2.18. Check 4 admits it by GRAMMAR, not by equality — a
# ---- build gets more than one unattended run by ROTATING the finished record to this name, so the
# ---- family is unbounded and cannot be whitelisted the way RUN.md is. The NEAR-MISSES beside it
# ---- are what pin the grammar rather than merely the amendment: a loose spelling would pass the
# ---- admit arm while opening the build-folder grammar to anything at all, forever.
printf '# retired run\n\nNothing anchors here.\n' > memory/builds/tRunOk/RUN.ABORTED.a1b2c3d4.md
printf '# retired run\n' > memory/builds/tRunOk/RUN.notes.md              # no hash at all -> RED on 4
printf '# retired run\n' > memory/builds/tRunOk/RUN.ABORTED.a1b2c3.md    # 6 hex, not 8 -> RED on 4
printf '# retired run\n' > memory/builds/tRunOk/RUN.ABORTED.g1b2c3d4.md  # 'g' is not hex -> RED on 4
# ---- TWO further near-misses were WRITTEN AND REMOVED rather than left passing, because neither
# ---- tests the grammar on this fleet. A lowercase `RUN.aborted.<hash>.md` is the SAME PATH as the
# ---- admitted one on a case-insensitive filesystem — measured, only one file survives `git add`.
# ---- And a `.md.bak` tail never reaches the gate at all: this node's global excludesfile carries
# ---- `*.bak`, so `git ls-files` never sees it and check 4's population is the index. An arm that
# ---- passes because its fixture was never staged is this repo's fixture-passes-by-finding-nothing
# ---- class, and it would have read as coverage of an anchor it does not test.
# ---- BOTH tRunBig records are over cap on BYTES, not lines, and they are byte-identical in shape
# ---- so the ONLY thing separating the verdicts is the name. That is the whole claim of
# ---- TOOL-cMendedVintage-13: the live record is append-only by construction and can reach no
# ---- compliant state, the retired one is frozen and its size is a finished fact.
# ---- THREE contracts are asserted THROUGH check 6 naming the retired record: that the retired form
# ---- enters index_set at all, that check 7 EXEMPTS it, and the per-class scoping control (at 265
# ---- lines it sits over the row-document line cap and well under the guide cap, so it proves the
# ---- guide widening did not leak into the row documents). Letting it fall silent would vacate all
# ---- three while every arm still passed.
RP=$(printf 'p%.0s' $(seq 1 80))
RUNBODY=$(printf '%s\n' "$C7L"
  i=1; while [ "$i" -le 260 ]; do printf -- '- note %d %s\n' "$i" "$RP"; i=$((i+1)); done)
printf '# run\n\n- ARCH-tFixture-1 · parked, and this dash row ANCHORS the id\n\n%s\n' "$RUNBODY" \
  > memory/builds/tRunBig/RUN.md                                    # ~24 KB -> SILENT on 6 (live: exempt by class)
printf '# retired run\n\n%s\n' "$RUNBODY" \
  > memory/builds/tRunBig/RUN.LANDED.b2c3d4e5.md                    # ~24 KB -> RED on 6 (BYTES); 340-char row -> silent on 7


# ---- acceptance-ledger fixtures (TOOL-dUnstalledConvoy-12). The cutoff sits between the eras, so the
# ---- same tree carries specs that owe a ledger and specs that cannot.
ledspec() {   # file · status · tier · heading · body
  { printf '# ARCH-tFixture-%s — a unit\n\n' "$1"
    printf '**Status:** %s · rev-1 · 2026-08-%s · node a · Tier-%s · base 1234abcd · streams architecture\n\n' "$2" "$3" "$4"
    printf '## 1. Goal\n\nA unit.\n\n## 2. Scope (IN)\n\n- S1 — a thing.\n\n## 3. Non-goals (OUT)\n\nnone.\n\n'
    printf '## 4. Design\n\nA mechanism.\n\n## 5. Production-readiness checklist\n\n- security — N/A.\n\n'
    printf '## %s\n\n%s\n\n' "$5" "$6"
    printf '## 7. Gates\n\nthe bar.\n\n## 8. Open questions\n\nnone\n\n## 9. Revision log\n\n- rev-1 · 2026-08-%s · initial draft.\n\n' "$3"
    printf '## 10. Reuse audit\n\nno existing seam fits.\n'
  } > "$D/spec/2026-08-$3-spec-tFixture-$1.md"
}
# 70: CLOSED Tier-2 after the cutoff, two criteria, ONE evidenced — the missing one is the whole check
ledspec 70 CLOSED 20 2 '6. Acceptance criteria' '- **AC1** — a thing, observed by `x`.
- **AC2** — another thing, observed by `y`.'
# 71: CLOSED Tier-2 after the cutoff whose acceptance section numbers NO criterion
ledspec 71 CLOSED 20 2 '6. Acceptance criteria' 'The unit works well.'
# 72: CLOSED Tier-2 whose ledger line is in NEITHER form
ledspec 72 CLOSED 20 2 '6. Acceptance criteria' '- **AC1** — a thing, observed by `x`.'
# 73: CLOSED Tier-2 after the cutoff, GRANDFATHERED by id
ledspec 73 CLOSED 20 2 '6. Acceptance criteria' '- **AC1** — a thing, observed by `x`.'
# 74: WONTDO owes nothing — a retired unit built nothing
ledspec 74 WONTDO 20 2 '6. Acceptance criteria' '- **AC1** — a thing, observed by `x`.'
# 75: CLOSED Tier-1 whose section 6 is GATES, which the format permits. Reading section 6 by NUMBER
#     rather than by heading text would red a spec that is legal under the format this gate enforces.
ledspec 75 CLOSED 20 1 '6. Gates' 'the bar.'
# 76: CLOSED Tier-2 dated BEFORE the cutoff — excluded, and it carries no ledger
ledspec 76 CLOSED 01 2 '6. Acceptance criteria' '- **AC1** — a thing, observed by `x`.'
sed -i 's/^- rev-1 · 2026-08-01 · initial draft.$/- rev-1 · 2026-08-01 · initial draft./' "$D/spec/2026-08-01-spec-tFixture-76.md"
mkdir -p "$D/build"
{ printf '# ledger\n\n**Serves:** journal ARCH-tFixture-70 ARCH-tFixture-72 ARCH-tFixture-73\n\n'
  # THE BOLD SPELLING, deliberately. The spec-side extractor accepts `- **AC1**` and the ledger
  # flattener accepted only `- AC1`, so one legal label was two labels depending on which half read
  # it — and the half nobody consults while writing a ledger was the strict one. Writing the fixture
  # in the bold form makes the `miss 'ARCH-tFixture-70/AC1'` arm below the pin for that.
  printf '**Evidences:** ARCH-tFixture-70\n- **AC1** — `x` — observed.\n\n'
  printf '**Evidences:** ARCH-tFixture-72\n- AC1 — it just works.\n\n'
  printf '**Evidences:** ARCH-tFixture-73\n- AC1 — `x` — observed.\n'
} > "$D/build/2026-08-20-build-ARCH-tFixture-70-1-ledger.md"
# ---- TOOL-dTotalRecall-18 S7: the ledger set is read by kind through the alias. 150 is evidenced by a
# ---- `log` record, its AC1 answered and its AC2 in neither form; 151 by a `journal` record, the
# ---- kind's read-only alias, its AC1 answered. A ledger read matching `journal` alone leaves 150's
# ---- AC1 unevidenced, so the miss on it is the arm.
ledspec 150 CLOSED 20 2 '6. Acceptance criteria' '- **AC1** — a thing, observed by `x`.
- **AC2** — another thing, observed by `y`.'
ledspec 151 CLOSED 20 2 '6. Acceptance criteria' '- **AC1** — a thing, observed by `x`.'
{ printf '# ledger\n\n**Serves:** log ARCH-tFixture-150\n\n'
  printf '**Evidences:** ARCH-tFixture-150\n- AC1 — `x` — observed.\n- AC2 — it just works.\n'
} > "$D/build/2026-08-20-build-ARCH-tFixture-150-1-ledger.md"
{ printf '# ledger\n\n**Serves:** journal ARCH-tFixture-151\n\n'
  printf '**Evidences:** ARCH-tFixture-151\n- AC1 — `x` — observed.\n'
} > "$D/build/2026-08-20-build-ARCH-tFixture-151-1-ledger.md"

# ---- TOOL-aJoinedCanon-6: the two ledger-JOIN arms. LEDGER_LABEL_CUTOFF and LEDGER_TOKEN_CUTOFF are
# ---- both 2026-08-20 in the shared conf, so these four specs are in the graded era; what each
# ---- fixture varies is the LEDGER side, which is the side no arm walked before this unit.
ledspec 140 CLOSED 20 2 '6. Acceptance criteria' '- **AC1** — a thing, observed by `alpha.sh`.'
ledspec 142 CLOSED 20 2 '6. Acceptance criteria' '- **AC1** — a thing, observed by `alpha.sh`.'
ledspec 143 CLOSED 20 2 '6. Acceptance criteria' '- **AC1** — a thing, observed by `alpha.sh`.'
ledspec 145 CLOSED 20 2 '6. Acceptance criteria' '- **AC1** — a thing that works.'
ledspec 144 CLOSED 20 2 '6. Acceptance criteria' '- **AC1** — a thing, observed by `alpha.sh`.'
# 146 — AC4's SPEC-side half: the CRITERION's only token sits on its own continuation line.
#       `form` does not reach the spec side at all, so this one needs no head token.
ledspec 146 CLOSED 20 2 '6. Acceptance criteria' '- **AC1** — a thing, observed at length
  by `alpha.sh`, which is named only here.'
# 147 — PLAY-dOrderedCharter-77 S16: the CRITERION's backticked command opens on its head line and closes
#       on its wrap, and its answer names the path it closes on. Read per line, the closing backtick
#       paired with the next span's opener and the criterion shared nothing with its answer: red.
#       Joined, the command is one token holding the path: silent. 148 is its control, an answer
#       sharing nothing, red either way.
ledspec 147 CLOSED 20 2 '6. Acceptance criteria' '- **AC1** — when `bash alpha.sh
  --list etc/beta.toml` runs, `gamma` prints nothing.'
ledspec 148 CLOSED 20 2 '6. Acceptance criteria' '- **AC1** — when `bash alpha.sh
  --list etc/beta.toml` runs, `gamma` prints nothing.'
# 149 — TOOL-dWitnessedBar-7 S8 (AC5): the answer shares nothing with its criterion, and the seen-red line
#       after it names the criterion's token. The line closes the answer, so the answer still reds; read
#       as the answer's continuation, its `alpha.sh` would join the two and silence it.
ledspec 149 CLOSED 20 2 '6. Acceptance criteria' '- **AC1** — a thing, observed by `alpha.sh`.'

# ---- TOOL-aJoinedCanon-8: the four §3 EDGE arms. SPEC_EDGES_CUTOFF is 2026-08-20 in the shared
# ---- conf. These are Tier-2 by construction: the arm sits BELOW the `hdr ~ /Tier-1/ next` cut,
# ---- because declaring edges is a Tier-2 obligation and the light profile is exempt from it.
write_edge_spec() {   # $1 num · $2 date-day · $3 order · $4 edges body (empty = NO Edges block)
  { printf '# ARCH-tFixture-%s — a unit

' "$1"
    printf '**Status:** OPEN · rev-1 · 2026-08-%s · node a · Tier-2 · base 1234abcd · streams architecture · order %s

' "$2" "$3"
    printf '## 3. Non-goals (OUT)

none.

'
    [ -n "$4" ] && printf '### Edges

%s

' "$4"
    printf '## 9. Revision log

- rev-1 · 2026-08-%s · initial draft.
' "$2"
  } > "$D/spec/2026-08-$2-spec-tFixture-$1.md"
}
# 160 — no Edges block at all. The SHAPE arm, which under --staged grades only the staged specs.
write_edge_spec 160 25 1 ''
# 161 — a declared `none`. Silent: an absent declaration and a declared absence are different bytes.
write_edge_spec 161 25 2 'none'
# 162 <-> 163 — a mutual pair, both directions declared. Silent.
write_edge_spec 162 25 3 '- **hands-off** `ARCH-tFixture-163` — the second half.'
write_edge_spec 163 25 4 '- **consumes-from** `ARCH-tFixture-162` — the first half.'
# 164 -> 165 — one end declared and the other silent. RECIPROCITY.
write_edge_spec 164 25 5 '- **hands-off** `ARCH-tFixture-165` — the second half.'
write_edge_spec 165 25 6 'none'
# 166 <-> 167 — mutual, and pointing the wrong way through the build order. ORDER, both directions.
write_edge_spec 166 25 7 '- **consumes-from** `ARCH-tFixture-167` — taken.'
write_edge_spec 167 25 8 '- **hands-off** `ARCH-tFixture-166` — given.'
# 168 — a bullet whose head is the cut third verb. SHAPE again, and it names the offending head.
write_edge_spec 168 25 9 '- **depends-on** `ARCH-tFixture-161` — the verb this format does not have.'
# 169 — PRE-cutoff, no Edges block. Nothing landed goes retroactively red.
write_edge_spec 169 10 10 ''
# 170 — an `external` payload. Legal, and joined to nothing.
write_edge_spec 170 25 11 '- **consumes-from** external — a precondition nobody in this build builds.'
# 171 — a bullet with a legal verb and NO payload. The third join arm.
write_edge_spec 171 25 12 '- **hands-off** — something, somewhere.'
# 172 — an `external` payload whose PROSE names a sibling in this build. A joinable edge written
#       as an unjoinable one, which both joins would otherwise skip in silence.
write_edge_spec 172 25 13 '- **consumes-from** external — in practice the work `ARCH-tFixture-161` does.'
# 177 — TOOL-dIndexedDesign-38 AC8: a payload that is a path no two write sets meet on, a root, a `..` and a glob, each red;
#       174's two-segment path is its control. RED-first, staged at the close: any payload that is not empty admitted.
write_edge_spec 177 25 18 '- **overlaps** `src/` — a root.
- **overlaps** `src/../a.sh` — a climb.
- **overlaps** `src/*.sh` — a glob.
- **overlaps** `.memory-tree.conf` — a root file, which two write sets do meet on.'
# 173, 174, 175, 176 — TOOL-dIndexedDesign-2 AC7: the acknowledgement verb. A unit of another build, and a sibling
#       with no mirror, pass; a misspelled head and a bullet with no payload each red. RED-first, staged at the
#       close: an `E` record written for the verb, which demands 174's mirror.
write_edge_spec 173 25 14 '- **overlaps** `ARCH-tOther-4` — both write one table.'
write_edge_spec 174 25 15 '- **overlaps** `ARCH-tFixture-161` — a sibling, no mirror owed.
- **overlaps** `src/a.sh` — every live design touching it.'
write_edge_spec 175 25 16 '- **overlap** `ARCH-tOther-4` — a misspelled head.'
write_edge_spec 176 25 17 '- **overlaps** — nothing named.'

# ---- TOOL-aJoinedCanon-9: the §5 declared-row arm. The scratch conf declares a THREE-row set, not
# ---- gov's eight, so the fixtures stay short and the arm is sized against the declaration rather
# ---- than against a literal that would have to be kept in step with the conf.
write_rows_spec() {    # $1 num · $2 date-day · $3 the §5 body
  { printf '# ARCH-tFixture-%s — a unit

' "$1"
    printf '**Status:** OPEN · rev-1 · 2026-08-%s · node a · Tier-2 · base 1234abcd · streams architecture

' "$2"
    printf '## 5. Production-readiness checklist

%s

' "$3"
    printf '## 9. Revision log

- rev-1 · 2026-08-%s · initial draft.
' "$2"
  } > "$D/spec/2026-08-$2-spec-tFixture-$1.md"
}
# 180 — a declared row missing from §5. RED, and it NAMES the row rather than the file alone.
write_rows_spec 180 25 '- security
- observability'
# 181 — every declared row present. Silent.
write_rows_spec 181 25 '- security
- observability
- risks'
# 182 — PRE-cutoff twin of 180. Nothing landed goes retroactively red.
write_rows_spec 182 10 '- security
- observability'
{ printf '# ledger two

**Serves:** journal ARCH-tFixture-140 ARCH-tFixture-142 ARCH-tFixture-143 ARCH-tFixture-144 ARCH-tFixture-145 ARCH-tFixture-146

'
  # 140 — an answer labelled AC9 on a unit whose §6 stops at AC1. It satisfies nothing, blocks
  # nothing, and before ARM A nothing walked the ledger side to notice.
  printf '**Evidences:** ARCH-tFixture-140
- AC1 — `alpha.sh` — observed.
- AC9 — `alpha.sh` — observed a criterion nobody numbered.

'
  # 142 — the labels agree and the CONTENT does not. This is the defect on a CLOSED, green unit.
  printf '**Evidences:** ARCH-tFixture-142
- AC1 — `zulu.py` — observed something else entirely.

'
  # 143 — the shared token is on the answer CONTINUATION line, which is why the ledger emitter had to
  # become bullet-scoped: this corpus wraps and puts the naming half in the wrap.
  printf '**Evidences:** ARCH-tFixture-143
- AC1 — `notes.md` — observed something, described at length,
  and the thing observed was `alpha.sh`.

'
  # 144 — the SAME shape with the continuation token deleted. Its head token still makes it a legal
  # OBSERVED line, so `form` is happy and only arm B can red it: this is the pair that proves the
  # continuation accumulation is load-bearing rather than decorative.
  printf '**Evidences:** ARCH-tFixture-144
- AC1 — `notes.md` — observed something, described at length,
  and the thing observed is not named here.

'
  # 145 — the CRITERION carries no token. That is check 12's acceptance-witness arm, not this one,
  # and reporting it here would double-count a finding another arm already owns.
  printf '**Evidences:** ARCH-tFixture-145
- AC1 — `zulu.py` — observed.

'
  # 146 — the criterion names its token in ITS wrap and the answer names it on the head line.
  printf '**Evidences:** ARCH-tFixture-146
- AC1 — `alpha.sh` — observed.
'
} > "$D/build/2026-08-20-build-ARCH-tFixture-140-1-ledger.md"
# PLAY-dOrderedCharter-77 S16: 147's answer names the path its criterion's wrapped command closes on; 148's
# names nothing the criterion holds.
printf '# ledger three

**Serves:** journal ARCH-tFixture-147 ARCH-tFixture-148 ARCH-tFixture-149

**Evidences:** ARCH-tFixture-147
- AC1 — `etc/beta.toml` — observed.

**Evidences:** ARCH-tFixture-148
- AC1 — `zulu.py` — observed.

**Evidences:** ARCH-tFixture-149
- AC1 — `zulu.py` — observed.
- seen-red — `alpha.sh` — red `3f2b31b5` — green `3f2b31b5` — the suite with its assertion inverted
' > "$D/build/2026-08-20-build-ARCH-tFixture-147-1-ledger.md"
# CHECK 22's FIXTURES SIT ABOVE THE COMMIT, and that is load-bearing rather than tidy: the hygiene
# engine selects its population with `git ls-files`, so a fixture written after this commit is
# UNTRACKED and invisible to it. Written below, all six were ignored, check 22 graded nothing, and
# the four arms over them failed — which is how this suite went red at HEAD.
mkdir -p "$D/reviews"
# CHECK 22, four red fixtures plus a conforming control and a grandfather. Each differs from the
# control ONLY in its verdict token: a fixture that also moved the filename or the binding line could
# red for a reason that has nothing to do with the verdict, and would still look like coverage.
printf '**Serves:** spec-audit ARCH-tFixture-1\n\n## Verdict: CLEAN\n\nbody\n' \
  > "$D/reviews/2026-08-10-review-ARCH-tFixture-1-1.md"            # conforming -> silent
printf '**Serves:** spec-audit ARCH-tFixture-1\n\nbody with no verdict at all\n' \
  > "$D/reviews/2026-08-10-review-ARCH-tFixture-1-2.md"            # no verdict -> red
printf '**Serves:** spec-audit ARCH-tFixture-1\n\n## Verdict: SHIP WITH FIXES\n\nbody\n' \
  > "$D/reviews/2026-08-10-review-ARCH-tFixture-1-3.md"            # off-set token -> red
printf '**Serves:** spec-audit ARCH-tFixture-1\n\n## Verdict: BLOCKED\n\nb\n\n## Verdict: CLEAN\n' \
  > "$D/reviews/2026-08-10-review-ARCH-tFixture-1-4.md"            # two verdicts -> red
printf '**Serves:** spec-audit ARCH-tFixture-1\n\n## Verdict: BLOCKED - 2 blockers, 1 high\n\nb\n' \
  > "$D/reviews/2026-08-10-review-ARCH-tFixture-1-5.md"            # token plus a tally -> red
printf '**Serves:** spec-audit ARCH-tFixture-1\n\nno verdict, and dated BEFORE the cutoff\n' \
  > "$D/reviews/2026-08-01-review-ARCH-tFixture-1-6.md"            # grandfathered -> silent

# ---- TOOL-aJoinedCanon-11: the `base` sha resolves to a real commit. BASE_RESOLVE_CUTOFF is
# ---- 2026-08-26 in the shared conf, one day past the newest fixture filename date in this file, so
# ---- every pre-existing `base 0123abcd` fixture is grandfathered and only these are graded.
write_base_spec() {   # $1 num · $2 date-day · $3 status · $4 tier · $5 base sha
  printf '# ARCH-tFixture-%s — a unit

**Status:** %s · rev-1 · 2026-08-%s · node a · Tier-%s · base %s · streams architecture

## 9. Revision log

- rev-1 · 2026-08-%s · initial draft.
'     "$1" "$3" "$2" "$4" "$5" "$2" > "$D/spec/2026-08-$2-spec-tFixture-$1.md"
}
# 190 — LIVE, TIER-1, a base that resolves to nothing. Tier-1 deliberately: the arm sits ABOVE the
#       `hdr ~ /Tier-1/ next` cut, and below it this fixture goes silent while the key reads armed.
write_base_spec 190 26 OPEN 1 0123abcd
# 192 — CLOSED with the same dead base. Silent: a landed record is frozen and is not rewritten to
#       clear a hit, so the population is the specs a build can still change.
write_base_spec 192 26 CLOSED 2 0123abcd
# 193 — PRE-cutoff twin of 190. Nothing landed goes retroactively red.
write_base_spec 193 10 OPEN 2 0123abcd

# ---- TOOL-dGatedProse-1: CHECK 25's fixtures, from tFixture-200 upward. Every one is
# ---- Tier-1, dated 2026-08-25 and carries NO acceptance heading: past every check-12 rule cutoff the
# ---- shared conf declares and before BASE_RESOLVE_CUTOFF, with check 12's scope-join arm silent on
# ---- each by construction, so a red here can only be check 25. All LIVE except 210, the CLOSED twin
# ---- of 200, the later ones the closing review's reds included, and all carry the section-8 none a terminal status needs. They sit ABOVE the commit for
# ---- the reason check 22's do: the engine selects by `git ls-files`, so an untracked fixture is graded
# ---- by nothing. The assertions are one block further down, after the conf-shaped observations.
write_readers_spec() { # $1 = num, $2 = status, $3 = the section-2 body
  { printf '# t%s\n\n**Status:** %s · rev-1 · 2026-08-25 · node a · Tier-1 · base 0123abcd · streams architecture\n\n## 2. Scope (IN)\n\n%s\n\n' "$1" "$2" "$3"
    printf '## 8. Open questions\n\nnone\n\n## 9. Revision log\n\n- rev-1 · 2026-08-25 · initial draft.\n\n## 10. Reuse audit\n\nNothing here.\n'
  } > "$D/spec/2026-08-25-spec-tFixture-$1.md"; }
# The READER the green fixtures resolve against: a guide is a reader by class. Nothing else in this
# tree spells either of its two tokens, and its path is what 201 names by identity, with a line tail.
printf '# treaders guide\n\nThe shard reader is `count_shard_rows`, which compares a row count against the pin.\nThis guide is the one file in the tree that spells `tSpelledInGuide`.\nIts last line spells `tRerunAll` and the flag `--dry-run`, and nothing shorter.\n' > memory/guides/treaders.md
# 200 -- a retirement verb and an underscore identifier, no clause -> RED, named by its S label
write_readers_spec 200 SPECCED '- **S1** — retire the `shard_arity` pin and the rows it carried.'
# 201 -- a conforming clause: a tracked path cited with a line tail and a symbol written with a call
#        suffix both resolve, and a backticked `:12` and `()` standing alone are prose -> silent
write_readers_spec 201 SPECCED '- **S1** — retire the `shard_arity` pin and the rows it carried.
  - **Readers:** by name: `memory/guides/treaders.md:3` reads the pin and `count_shard_rows()` spells
    it, where `:12` and `()` alone are prose. by value: `count_shard_rows` compares against it.'
# 202 -- the by-value escape WITH a reason -> silent
write_readers_spec 202 SPECCED '- **S1** — retire the `shard_arity` pin.
  - **Readers:** by name: `count_shard_rows` spells it. by value: NO VALUE READERS — the pin was
    only ever printed, never compared.'
# 203 -- the bare escape with nothing after it answers nothing -> RED
write_readers_spec 203 SPECCED '- **S1** — retire the `shard_arity` pin.
  - **Readers:** by name: `count_shard_rows` spells it. by value: NO VALUE READERS'
# 204 -- the only tokens are bare words and no kind noun is near -> silent
write_readers_spec 204 SPECCED '- **S1** — retire the `phase` and `commit` columns from the report.'
# 205 -- a family-slug-seq id and an elided `-24` are never identifiers -> silent
write_readers_spec 205 SPECCED '- **S1** — retire what `TOOL-dLoggedFlight-21` and `-24` recorded.'
# 206 -- a clause with a by-name half and no by-value marker at all -> RED, naming the missing half
write_readers_spec 206 SPECCED '- **S1** — retire the `shard_arity` pin.
  - **Readers:** by name: `count_shard_rows` spells it.'
# 207 -- a bare word beside a declared kind noun is the sixth shape -> RED
write_readers_spec 207 SPECCED '- **S1** — retire the `drafted` status value from the lifecycle.'
# 208 -- a by-name token no reader spells and no tracked path is -> RED, printing the escape spelling
write_readers_spec 208 SPECCED '- **S1** — retire the `shard_arity` pin.
  - **Readers:** by name: `tAbsentReader` spells it. by value: `count_shard_rows` compares against it.'
# 209 -- the same token under READER NOT IN TREE and a reason -> silent, and the covered name PRINTED
write_readers_spec 209 SPECCED '- **S1** — retire the `shard_arity` pin.
  - **Readers:** by name: `tAbsentReader` spells it, READER NOT IN TREE because it lives in an adopter
    tree. by value: `count_shard_rows` compares against it.'
# 210 -- 200 under a CLOSED header: a frozen record is not graded -> silent
write_readers_spec 210 CLOSED '- **S1** — retire the `shard_arity` pin and the rows it carried.'
# 211 -- the only candidate token carries a space, a code fragment and not a name -> silent
write_readers_spec 211 SPECCED '- **S1** — retire the `body=$(_unfenced "$f")` line from the loop.'
# 212 -- the owner's O6: a markdown path with a slash, and a bare markdown name behind a line tail
write_readers_spec 212 SPECCED '- **S1** — remove the paragraph `notes/ledger.md` carried.
- **S2** — drop the table `WIRE-NOTES.md:14` held.'
# 213 -- a clause on an item the trigger does NOT fire on is graded all the same -> RED
write_readers_spec 213 SPECCED '- **S1** — build the `shard_arity` report.
  - **Readers:** by name: `count_shard_rows` spells it. by value: nothing reads it.'
# 214 -- the case ruling: a strict phrase in capitals, and a stem opening an imperative
write_readers_spec 214 SPECCED '- **S1** — the report DROPS the `shard_arity` column.
- **S2** — Retire the `shardArity` alias.'
# 215 -- the owner's O5: each past form alone, and a slug that holds one only as a substring
write_readers_spec 215 SPECCED '- **S1** — the `shard_arity` pin is RETIRED.
- **S2** — the `shard_arity` pin was replaced last week.
- **S3** — the `shard_arity` pin was removed from the conf.
- **S4** — the `shard_arity` pin was deleted outright.
- **S5** — the `shard_arity` pin was dropped quietly.
- **S6** — the `shard_arity` pin is described in `dRetiredFork-9`.'
# 216 -- the reader corpus against every record class: six names only a RECORD spells, one a guide
#        spells, and the bare filename of a tracked file that nothing spells
write_readers_spec 216 SPECCED '- **S1** — retire the `shard_arity` pin.
  - **Readers:** by name: `tQuotedInReview`, `tQuotedInArchive`, `tQuotedInDecisions`,
    `tQuotedInBacklog`, `tQuotedInGotcha`, `tQuotedInWaiver`, `tSpelledInGuide` and
    `DECISIONS.2026-08-01.md`. by value: `count_shard_rows` compares against it.'
# ...and the six records, each legal under checks 3 and 5 and each the one place its name is spelled:
# a conforming review, the referenced archive, the decision log, the backlog shard below its numbered
# rows, a gotcha note with its index rendered, and a waiver registry, as a comment line.
mkdir -p "$D/reviews" memory/gotchas
printf '**Serves:** spec-audit ARCH-tFixture-1\n\n## Verdict: CLEAN\n\nQuoted here and nowhere else: `tQuotedInReview`.\n' \
  > "$D/reviews/2026-08-10-review-ARCH-tFixture-1-7.md"
printf '\nQuoted here and nowhere else: `tQuotedInArchive`.\n' >> memory/archive/DECISIONS.2026-08-02.md
printf '\nQuoted here and nowhere else: `tQuotedInDecisions`.\n' >> memory/DECISIONS.md
printf '\nQuoted here and nowhere else: `tQuotedInBacklog`.\n' >> memory/backlog/ARCH.md
printf -- '---\nname: treader-quote\ndescription: a fixture class that quotes one name\nkind: class\n---\n\nQuoted here and nowhere else: `tQuotedInGotcha`.\n\nNo machine gate.\n' \
  > memory/gotchas/treader-quote.md
printf '# quoted here and nowhere else: tQuotedInWaiver\n' >> memory/project/unarmed-branches.txt
"$_PY" "$HERE/gotchas.py" --write >/dev/null 2>&1
# 217 -- a strict phrase and a kind noun, each wrapped across a line inside one item
write_readers_spec 217 SPECCED '- **S1** — the `shard_arity` pin no longer
  exists anywhere a reader looks.
- **S2** — the report retires `drafted`, the vocabulary
  member nobody uses.'
# 218 -- the closing review's R2: a name a reader spells only INSIDE a longer identifier does not
#        resolve, so a deleted helper whose longer sibling survives still reds -> RED
write_readers_spec 218 SPECCED '- **S1** — retire the `shard_arity` pin.
  - **Readers:** by name: `count_shard` spells it. by value: `count_shard_rows` compares against it.'
# 219 -- ...and the same after the call-suffix strip, where the short name is the whole risk -> RED
write_readers_spec 219 SPECCED '- **S1** — retire the `shard_arity` pin.
  - **Readers:** by name: `tRerun()` spells it. by value: `count_shard_rows` compares against it.'
# 220 -- round 2's F4: the LEADING boundary, a name the reader spells only as the tail of a longer
#        identifier -> RED. 218 and 219 fail on the trailing byte, so neither can see this half.
write_readers_spec 220 SPECCED '- **S1** — retire the `shard_arity` pin.
  - **Readers:** by name: `shard_rows` spells it. by value: `count_shard_rows` compares against it.'
# 221 -- round 2's F2: a hyphenated name counts the hyphen as a word character, so a flag the reader
#        spells only inside a longer flag does not resolve -> RED
write_readers_spec 221 SPECCED '- **S1** — retire the `shard_arity` pin.
  - **Readers:** by name: `--dry` spells it. by value: `count_shard_rows` compares against it.'

git add -A && git commit -q -m fixtures --no-verify
# 191 — the green twin, and it can only be written HERE: its base must name a commit that exists,
#       which is not true of any sha until the fixtures commit above has been made. It commits
#       BEFORE the rm below: `git add -A` would otherwise stage tFixture-13's deletion and
#       destroy the tracked-but-absent state the very next arm grades.
write_base_spec 191 26 OPEN 2 "$(git rev-parse --short=8 HEAD)"
git add -A && git commit -q -m base-green --no-verify
rm -f "$D/spec/2026-08-01-spec-tFixture-13.md"   # tracked-but-absent only exists after the commit

out=$(bash "$SCRIPT" 2>/dev/null); mainrc=$?
st=0; n=0
hit()  { n=$((n+1)); grep -qF -- "$1" <<<"$out" || { echo "FAIL missing: $1"; st=1; }; }
miss() { n=$((n+1)); if grep -qF -- "$1" <<<"$out"; then echo "FAIL unexpected: $1"; st=1; fi; }
hitl() { n=$((n+1)); grep -qxF "$1" <<<"$out" || { echo "FAIL missing exact line: $1"; st=1; }; }
lineno()  { grep -nF "$1" <<<"$out" | head -1 | cut -d: -f1; }
before()  { local a b; n=$((n+1)); a=$(lineno "$1"); b=$(lineno "$2")
            { [ -n "$a" ] && [ -n "$b" ] && [ "$a" -lt "$b" ]; } \
              || { echo "FAIL expected [$1] before [$2] (got '$a' vs '$b')"; st=1; }; }
# NO PYTHON LAUNCHER (TOOL-dGroundRules-25 S35): the checker stops at its resolver with exit 2 and its
# own line, never a pass over nothing. Every launcher name on PATH answers as the Microsoft Store stub
# does, exit 9009, and no override is set. The line is asserted by its TEXT: an exit 2 is no `fail`
# call, so `check-arms.py --report` lists no branch for it and this arm is its one witness.
mkdir -p "$TMP/nopy"
for _np in python3 python py; do printf '#!/usr/bin/env bash\nexit 9009\n' > "$TMP/nopy/$_np"; chmod +x "$TMP/nopy/$_np"; done
_npout=$(env -u GOV_PYTHON PATH="$TMP/nopy:$PATH" bash "$SCRIPT" 2>&1); _nprc=$?
n=$((n+1)); [ "$_nprc" = 2 ] || { echo "FAIL no python launcher: the checker exited $_nprc, not 2"; st=1; }
n=$((n+1)); grep -qF "HYGIENE — no usable python" <<<"$_npout" \
  || { echo "FAIL no python launcher: the checker never printed 'HYGIENE — no usable python': $_npout"; st=1; }
# ONE SCOPED RUN, its liveness asserted (TOOL-aSparedSpawn-7 S8). Leaves the output in `sout` and the
# exit in `src`, never in `out`, which the main block's arms read. Counts one assertion per requested
# id named among what RAN, plus one for the unreached-guard refusal being absent: a scoped arm reading
# no liveness line would pass on silence, since a check that never ran prints what a clean one prints.
run_scoped() { # comma selection
  local _rs_l _rs_i
  sout=$(bash "$SCRIPT" --only "$1" 2>/dev/null); src=$?
  _rs_l=$(grep "^HYGIENE --only $1 ran checks " <<<"$sout" || true)
  for _rs_i in ${1//,/ }; do
    n=$((n+1))
    case " ${_rs_l#*ran checks} " in
      *" $_rs_i "*) ;;
      *) echo "FAIL run_scoped $1: no liveness line naming check $_rs_i among the checks that ran"; st=1 ;;
    esac
  done
  n=$((n+1)); grep -qF 'was requested and no guard for it ran' <<<"$sout" && { echo "FAIL run_scoped $1: a requested check's guard never ran"; st=1; }
  return 0
}

hit  'tFixture-3.md (missing/invalid'
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${st:-0}" = 0 ] && echo "PASS (${n:-1} assertions)" || echo "FAIL (${n:-1} assertions)"; [ "${st:-0}" = 0 ] && exit 0; exit 1; fi
hit  'tFixture-4.md (## sections differ'
hit  'tFixture-6.md (unfilled skeleton placeholder'
hit  'tFixture-222.md (unfilled skeleton placeholder'
hit  'tFixture-7.md (section with an empty body'
hit  'tFixture-8.md (header rev-2 not logged'
hit  'tFixture-9.md (WONTDO needs'
hit  'tFixture-10.md (terminal Status'
miss 'tFixture-1.md ('
miss 'tFixture-2.md ('
miss 'tFixture-5.md ('
miss 'tFixture-11.md ('
miss 'tFixture-12.md ('
# ---- --offenders: the SIGNATURE the merge bar grades this leg with (TOOL-dDerivedDocket-23 S3). Over
# this same red tree: its exit is the default mode's, and its stdout is `check <n><TAB><key>` rows and
# nothing else — no prose, no line locator, since the bar compares two trees' key SETS and a locator
# moves when an unrelated edit lands above an inherited offender.
offout=$(bash "$SCRIPT" --offenders 2>/dev/null); offrc=$?
n=$((n+1)); [ "$offrc" = "$mainrc" ] || { echo "FAIL --offenders exited $offrc where the default mode exited $mainrc"; st=1; }
n=$((n+1)); [ -n "$offout" ] || { echo "FAIL --offenders printed no key over a red fixture"; st=1; }
n=$((n+1)); printf '%s\n' "$offout" | awk -F'\t' 'NF != 2 || $1 !~ /^check [^ ]+$/ { bad = 1 } END { exit bad }' \
  || { echo "FAIL --offenders printed a line that is not one check<TAB>key row"; st=1; }
n=$((n+1)); printf '%s\n' "$offout" | grep -qE ':[0-9]+(:|[[:space:]]|$)' && { echo "FAIL --offenders keyed an offender with its line locator"; st=1; }
n=$((n+1)); printf '%s\n' "$offout" | grep -qF 'tFixture-3.md' || { echo "FAIL --offenders did not key the known check-12 offender tFixture-3.md"; st=1; }
n=$((n+1)); printf '%s\n' "$offout" | grep -qF 'HYGIENE check' && { echo "FAIL --offenders let the default mode's prose through"; st=1; }
# ---- TOOL-aSparedSpawn-7: `--only N[,M]`, over this same red tree. Every arm reads `sout`, never `out`.
# ---- AC6: `--only 12` runs check 12's block, which grades check 25 too, and says so on one line.
run_scoped 12
n=$((n+1)); grep -qxF 'HYGIENE --only 12 ran checks 12 25' <<<"$sout" || { echo "FAIL --only 12 printed no exact liveness line naming 12 and 25"; st=1; }
n=$((n+1)); grep -qF 'tFixture-3.md (missing/invalid' <<<"$sout" || { echo "FAIL --only 12 did not report the known check-12 offender tFixture-3.md"; st=1; }
n=$((n+1)); grep -qE '^HYGIENE check (1|2|3|4|5|6|7|8|9|10|11|21|22|23) FAILED' <<<"$sout" && { echo "FAIL --only 12 printed a verdict of a check it did not select"; st=1; }
# ...and with that block's guard staged two ways it exits 2 naming check 12: OUT of the file, so no
# call carries 12 and the selector is refused before any check runs, and SHADOWED, so the call stays
# and records nothing, which is the guard the selected path never registered.
_hs_k=$(mktemp -d); cp -r "$HERE"/. "$_hs_k"/
sed -i 's/^if check_selected 12 25; then$/if :; then/' "$_hs_k/check-memory-hygiene.sh"
_hs_o=$(bash "$_hs_k/check-memory-hygiene.sh" --only 12 2>/dev/null); _hs_rc=$?
n=$((n+1)); [ "$_hs_rc" = 2 ] || { echo "FAIL --only 12 with its guard staged out exited $_hs_rc, not 2"; st=1; }
n=$((n+1)); grep -qF -- '--only names check 12, which no check_selected call in this script carries' <<<"$_hs_o" || { echo "FAIL --only 12 with its guard staged out did not name check 12"; st=1; }
cp "$SCRIPT" "$_hs_k/check-memory-hygiene.sh"
sed -i 's/^if check_selected 12 25; then$/check_selected() { return 1; }\nif check_selected 12 25; then/' "$_hs_k/check-memory-hygiene.sh"
_hs_o=$(bash "$_hs_k/check-memory-hygiene.sh" --only 12 2>/dev/null); _hs_rc=$?
n=$((n+1)); [ "$_hs_rc" = 2 ] || { echo "FAIL --only 12 with its guard shadowed exited $_hs_rc, not 2"; st=1; }
n=$((n+1)); grep -qxF 'HYGIENE --only: check 12 was requested and no guard for it ran, so its verdict would be silence' <<<"$_hs_o" || { echo "FAIL --only 12 with its guard shadowed did not name check 12 as unreached"; st=1; }
rm -rf "$_hs_k"
# ---- AC7: `--only` beside any other argument, or naming an id no call carries, exits 2 and grades nothing.
for _hs_a in "--only 12 --staged" "--staged --only 12" "--offenders --only 12" "--only 12 --print-index-set" "--only 99" "--only 12,x"; do
  _hs_o=$(bash "$SCRIPT" $_hs_a 2>/dev/null); _hs_rc=$?
  n=$((n+1)); [ "$_hs_rc" = 2 ] || { echo "FAIL [$_hs_a] exited $_hs_rc, not 2"; st=1; }
  n=$((n+1)); grep -qF 'HYGIENE check' <<<"$_hs_o" && { echo "FAIL [$_hs_a] graded a check"; st=1; }
done
# ---- TOOL-aTrimmedWait-2: `--only 12 --spec <path>` and `--only 12 --build <slug>` grade check 12's
# ---- block over one spec or one build, untracked specs included, with the `base` resolve arm the
# ---- unscoped run runs. Its own tree: tOne holds a clean spec, a red one, a LIVE one whose `base`
# ---- resolves to nothing, an untracked red one and an untracked pre-cutoff one; tTwo holds a red one.
# ---- Staged breaks: the scope run as STAGED=1 skips the `base` arm, so the tOne-3 arms red; FILES
# ---- left tracked-only drops tOne-4, so its arms red.
SC=$TMP/scoped12; _sc_s=memory/builds/tOne/spec; mkdir -p "$SC"
( cd "$SC" && git init -q --template= .
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nBASE_RESOLVE_CUTOFF="2026-08-26"\nSPEC_EDGES_CUTOFF="2026-09-08"\n' > .memory-tree.conf
  mkdir -p "$_sc_s" memory/builds/tTwo/spec memory/builds/tThree/spec
  good | sed 's/tFixture-1/tOne-1/' > "$_sc_s/2026-08-01-spec-tOne-1.md"
  good | sed 's/tFixture-1/tOne-2/; /^## 7\. Gates$/d' > "$_sc_s/2026-08-01-spec-tOne-2.md"
  good | sed 's/tFixture-1/tOne-3/; s/2026-08-01/2026-08-26/g' > "$_sc_s/2026-08-26-spec-tOne-3.md"
  good | sed 's/tFixture-1/tTwo-1/; /^## 7\. Gates$/d' > memory/builds/tTwo/spec/2026-08-01-spec-tTwo-1.md
  # TOOL-aTrimmedWait-8 S5: tThree, dated at the edge cutoff. tThree-1 declares an edge tThree-2 does
  # not declare back, and tThree-3 carries a bullet with no payload.
  good10 | sed 's/tFixture-1/tThree-1/; s/2026-08-10/2026-09-08/g; s/^- Nothing else\.$/&\n\n### Edges\n\n- **hands-off** `ARCH-tThree-2` — the second half./' \
    > memory/builds/tThree/spec/2026-09-08-spec-tThree-1.md
  good10 | sed 's/tFixture-1/tThree-2/; s/2026-08-10/2026-09-08/g; s/^- Nothing else\.$/&\n\n### Edges\n\nnone/' \
    > memory/builds/tThree/spec/2026-09-08-spec-tThree-2.md
  good10 | sed 's/tFixture-1/tThree-3/; s/2026-08-10/2026-09-08/g; s/^- Nothing else\.$/&\n\n### Edges\n\n- **hands-off** — something, somewhere./' \
    > memory/builds/tThree/spec/2026-09-08-spec-tThree-3.md
  git add -A && git commit -q -m scoped12 --no-verify
  good | sed 's/tFixture-1/tOne-4/; /^## 7\. Gates$/d' > "$_sc_s/2026-08-01-spec-tOne-4.md"
  good | sed 's/tFixture-1/tOne-5/; s/2026-08-01/2026-07-01/g' > "$_sc_s/2026-07-01-spec-tOne-5.md"
  printf 'notes\n' > "$_sc_s/notes.md" )
_sc_base='tOne-3.md (status header `base 0123abcd` resolves to no commit'
_sc_full=$(cd "$SC" && bash "$SCRIPT" --only 12 2>/dev/null); _sc_rc=$?
n=$((n+1)); [ "$_sc_rc" = 1 ] && grep -qF 'tOne-2.md (' <<<"$_sc_full" && grep -qF 'tTwo-1.md (' <<<"$_sc_full" && grep -qF "$_sc_base" <<<"$_sc_full" \
  || { echo "FAIL scoped: the unscoped --only 12 over the scope tree exited $_sc_rc or missed a tracked plant"; st=1; }
n=$((n+1)); grep -qF 'tOne-4.md (' <<<"$_sc_full" && { echo "FAIL scoped: the unscoped --only 12 graded the untracked tOne-4"; st=1; }
# TOOL-aTrimmedWait-10 fix: an unscoped --only that leaves out check 12 never assigns `c12_sel`, so its
# liveness line must not read it. Staged break: the `P`-line count hoisted out of the scoped branch,
# as 49cdded06 had it, ends the run on `c12_sel: unbound variable` before the liveness line.
_sc_o=$(cd "$SC" && bash "$SCRIPT" --only 2 2>&1); _sc_rc=$?
n=$((n+1)); [ "$_sc_rc" = 0 ] && grep -qxF 'HYGIENE --only 2 ran checks 2' <<<"$_sc_o" && ! grep -qF 'unbound variable' <<<"$_sc_o" \
  || { echo "FAIL unscoped: --only 2 exited $_sc_rc, printed no liveness line or read an unbound variable"; st=1; }
_sc_o=$(cd "$SC" && bash "$SCRIPT" --only 12 --spec "$_sc_s/2026-08-01-spec-tOne-2.md" 2>/dev/null); _sc_rc=$?
n=$((n+1)); [ "$_sc_rc" = 1 ] && [ "$(grep -F 'tOne-2.md (' <<<"$_sc_o")" = "$(grep -F 'tOne-2.md (' <<<"$_sc_full")" ] \
  || { echo "FAIL scoped: --spec tOne-2 exited $_sc_rc or its findings differ from the unscoped run's"; st=1; }
n=$((n+1)); grep -qF 'tTwo-1.md (' <<<"$_sc_o" && { echo "FAIL scoped: --spec tOne-2 graded the other build's tTwo-1"; st=1; }
n=$((n+1)); grep -qxF "HYGIENE --only 12 ran checks 12 25 over 1 spec(s) of $_sc_s/2026-08-01-spec-tOne-2.md" <<<"$_sc_o" \
  || { echo "FAIL scoped: --spec tOne-2 printed no liveness line naming one spec and its path"; st=1; }
_sc_o=$(cd "$SC" && bash "$SCRIPT" --only 12 --spec "$_sc_s/2026-08-26-spec-tOne-3.md" 2>/dev/null); _sc_rc=$?
n=$((n+1)); [ "$_sc_rc" = 1 ] && [ "$(grep -F "$_sc_base" <<<"$_sc_o")" = "$(grep -F "$_sc_base" <<<"$_sc_full")" ] \
  || { echo "FAIL scoped: --spec tOne-3 exited $_sc_rc or skipped the base resolve arm the unscoped run reds"; st=1; }
_sc_o=$(cd "$SC" && bash "$SCRIPT" --only 12 --spec "$_sc_s/2026-08-01-spec-tOne-1.md" 2>/dev/null); _sc_rc=$?
n=$((n+1)); [ "$_sc_rc" = 0 ] && grep -qxF "HYGIENE --only 12 ran checks 12 25 over 1 spec(s) of $_sc_s/2026-08-01-spec-tOne-1.md" <<<"$_sc_o" \
  || { echo "FAIL scoped: --spec on the clean tOne-1 exited $_sc_rc or printed no liveness line"; st=1; }
_sc_o=$(cd "$SC" && bash "$SCRIPT" --only 12 --spec "$_sc_s/2026-08-01-spec-tOne-4.md" 2>/dev/null); _sc_rc=$?
n=$((n+1)); [ "$_sc_rc" = 1 ] && grep -qF 'tOne-4.md (## sections differ' <<<"$_sc_o" \
  || { echo "FAIL scoped: --spec on the untracked red tOne-4 exited $_sc_rc or did not name it"; st=1; }
_sc_o=$(cd "$SC" && bash "$SCRIPT" --only 12 --build tOne 2>/dev/null); _sc_rc=$?
n=$((n+1)); [ "$_sc_rc" = 1 ] && grep -qF 'tOne-2.md (' <<<"$_sc_o" && grep -qF "$_sc_base" <<<"$_sc_o" && grep -qF 'tOne-4.md (' <<<"$_sc_o" \
  || { echo "FAIL scoped: --build tOne exited $_sc_rc or missed tOne-2, tOne-3's base or the untracked tOne-4"; st=1; }
n=$((n+1)); grep -qF 'tTwo-1.md (' <<<"$_sc_o" && { echo "FAIL scoped: --build tOne graded the other build's tTwo-1"; st=1; }
n=$((n+1)); grep -qxF 'HYGIENE --only 12 ran checks 12 25 over 4 spec(s) of tOne' <<<"$_sc_o" \
  || { echo "FAIL scoped: --build tOne printed no liveness line naming its four graded specs"; st=1; }
# ---- TOOL-aTrimmedWait-8 AC8: the scoped EDGE reading. --spec tThree-1 grades it as `P` and reads its
# ---- build's other specs as `J` siblings: the reciprocity finding is tThree-1's own and prints as the
# ---- unscoped run prints it; tThree-3's payload finding is a sibling's, which the unscoped run prints
# ---- and the scoped one keeps out. Staged breaks: `|| SCOPED` dropped from the sibling tagging, and
# ---- `| SCOPED` dropped from the edge awk's `stg`.
_sc_recip='declares no matching **consumes-from**'
_sc_line=$(grep -F "$_sc_recip" <<<"$_sc_full" | grep -F 'tThree-1.md (')
n=$((n+1)); [ -n "$_sc_line" ] && grep -qF '2026-09-08-spec-tThree-3.md (§3 `### Edges` bullet with no payload' <<<"$_sc_full" \
  || { echo "FAIL scoped: the unscoped --only 12 printed no tThree-1 reciprocity line or no tThree-3 payload line"; st=1; }
_sc_o=$(cd "$SC" && bash "$SCRIPT" --only 12 --spec memory/builds/tThree/spec/2026-09-08-spec-tThree-1.md 2>/dev/null); _sc_rc=$?
n=$((n+1)); [ "$_sc_rc" = 1 ] && [ "$(grep -F "$_sc_recip" <<<"$_sc_o" | grep -F 'tThree-1.md (')" = "$_sc_line" ] \
  || { echo "FAIL scoped: --spec tThree-1 exited $_sc_rc or its reciprocity line differs from the unscoped run's"; st=1; }
n=$((n+1)); grep -qF '2026-09-08-spec-tThree-3.md' <<<"$_sc_o" && { echo "FAIL scoped: --spec tThree-1 printed its J sibling tThree-3"; st=1; }
# ---- AC9: every cutoff key a SCOPED branch of the producer tests is armed by this tree's conf, at a
# ---- date on or before a committed spec's. The key set is DERIVED from $SCRIPT each run, and an empty
# ---- set reds, so the arm cannot pass over a producer whose SCOPED lines it no longer reads.
_sc_last=$(cd "$SC" && git ls-files -- memory/builds | grep -oE '/spec/[0-9]{4}-[0-9]{2}-[0-9]{2}-spec-' | cut -c7-16 | sort | tail -n1)
_sc_nk=0
while read -r _sc_k; do
  _sc_nk=$((_sc_nk+1))
  _sc_v=$(sed -n "s/^$_sc_k=\"\([0-9]\{4\}-[0-9]\{2\}-[0-9]\{2\}\)\"\$/\1/p" "$SC/.memory-tree.conf")
  n=$((n+1)); [ -n "$_sc_v" ] && ! [ "$_sc_last" \< "$_sc_v" ] \
    || { echo "FAIL scoped: the scope tree's conf leaves $_sc_k unarmed: '$_sc_v' is not a date on or before its last committed spec's, '$_sc_last'"; st=1; }
done < <(grep -E '"\$SCOPED" = 1|\| SCOPED' "$SCRIPT" | grep -oE '[A-Z0-9_]+_CUTOFF' | sort -u)
n=$((n+1)); [ "$_sc_nk" -gt 0 ] || { echo "FAIL scoped: no *_CUTOFF key derived from the producer's SCOPED lines"; st=1; }
# S1's refusals: each exits 2 on one `cannot run` line and grades nothing.
for _sc_a in "--spec $_sc_s/2026-08-01-spec-tOne-2.md" "--only 9 --spec $_sc_s/2026-08-01-spec-tOne-2.md" \
  "--only 12 --spec $_sc_s/2026-08-01-spec-tOne-2.md --staged" "--only 12 --spec $_sc_s/notes.md" \
  "--only 12 --spec $_sc_s/2026-08-01-spec-tOne-404.md" "--only 12 --spec $_sc_s/2026-07-01-spec-tOne-5.md" \
  "--only 12 --spec memory/builds/tTwo/../tOne/spec/2026-08-01-spec-tOne-2.md" "--only 12 --build nope" "--only 12 --build ../tOne"; do
  _sc_o=$(cd "$SC" && bash "$SCRIPT" $_sc_a 2>/dev/null); _sc_rc=$?
  n=$((n+1)); [ "$_sc_rc" = 2 ] || { echo "FAIL scoped [$_sc_a] exited $_sc_rc, not 2"; st=1; }
  n=$((n+1)); [ "$(grep -c '^HYGIENE — cannot run' <<<"$_sc_o")" = 1 ] || { echo "FAIL scoped [$_sc_a] printed no single cannot-run line"; st=1; }
  n=$((n+1)); grep -qF 'HYGIENE check' <<<"$_sc_o" && { echo "FAIL scoped [$_sc_a] graded a check"; st=1; }
done
rm -rf "$SC"
# ---- AC8: the PARTITION. Over this red tree the SET of lines the unscoped run printed (`out`, above)
# ---- equals the union of the scoped runs' lines, liveness lines set aside, over one selection per
# ---- `check_selected` call, named by its first id. The list is this suite's pin of the population.
extract_hs_lines() { printf '%s\n' "$1" | grep . | sed -E -e '/^memory-hygiene: check 26 cache recomputed /d' -e 's/^(memory-hygiene: check 26 transitions examined .* cache hits )[0-9]+/\1<n>/' | sort -u; }
_hs_union=""
for _hs_s in 1 2 3 4 5 6 9 10 11 12 13 17 20 21 22 23 24 26 27 28 29 30 31 32; do
  run_scoped "$_hs_s"
  _hs_union+=$(grep -v '^HYGIENE --only ' <<<"$sout" || true)$'\n'
done
# TOOL-aTrimmedWait-11: check 26's cache-hit count and its `cache recomputed` lines are what the
# cache's state moves (the unscoped run reads it cold, the scoped one warm), so both sides set them aside.
n=$((n+1)); [ "$(extract_hs_lines "$_hs_union")" = "$(extract_hs_lines "$out")" ] \
  || { echo "FAIL the scoped runs do not partition the unscoped run's lines:"; diff <(extract_hs_lines "$out") <(extract_hs_lines "$_hs_union") | head -20; st=1; }
n=$((n+1)); grep -qF 'HYGIENE --only' <<<"$out" && { echo "FAIL the unscoped run printed a liveness line"; st=1; }
# ---- TOOL-aTrimmedWait-11: the set-aside, over lines the producer itself renders.
mapfile -t _hs_c26 < <("$_PY" -I -c 'import sys; sys.path.insert(0, sys.argv[1]); import transition_audit as t
r = lambda m, h: t.render_liveness({"registry": [], "transitions": ["a"] * 4, "merges": m, "hits": h}, True)
print(r(9, 0)); print(r(9, 4)); print(r(8, 4)); t.print_recomputed({"recomputed": {"foreign inputs": 1}})' "$HERE")
_hs_cr=$'\r'; _hs_c26=("${_hs_c26[@]%"$_hs_cr"}")
n=$((n+1)); [ "$(extract_hs_lines "${_hs_c26[0]-}")" = "$(extract_hs_lines "${_hs_c26[1]-}")" ] \
  || { echo "FAIL check 26's cold and warm liveness lines compare unequal through extract_hs_lines"; st=1; }
n=$((n+1)); [ "$(extract_hs_lines "${_hs_c26[0]-}")" != "$(extract_hs_lines "${_hs_c26[2]-}")" ] \
  || { echo "FAIL check 26's liveness lines differing in merges walked compare equal through extract_hs_lines"; st=1; }
n=$((n+1)); [ "$(extract_hs_lines "${_hs_c26[0]+${_hs_c26[0]/check 26/check 12}}")" != "$(extract_hs_lines "${_hs_c26[1]+${_hs_c26[1]/check 26/check 12}}")" ] \
  || { echo "FAIL a line outside check 26 had its cache-hit count set aside"; st=1; }
n=$((n+1)); [ -n "${_hs_c26[3]-}" ] && [ "$(extract_hs_lines "${_hs_c26[0]-}"$'\n'"${_hs_c26[3]-}")" = "$(extract_hs_lines "${_hs_c26[0]-}")" ] \
  || { echo "FAIL check 26's cache recomputed line was not set aside, or the producer rendered none"; st=1; }
# ---- check 22: the acceptance ledger (TOOL-dUnstalledConvoy-12).
hit  'ARCH-tFixture-70/AC2'                    # numbered, unevidenced — the defect this exists for
miss 'ARCH-tFixture-70/AC1'                    # ...and the evidenced sibling is silent
hit  'ARCH-tFixture-71'                        # a Tier-2 acceptance section numbering no criterion
hit  'ARCH-tFixture-72/AC1'                    # a line in neither legal form
miss 'ARCH-tFixture-73'                        # grandfathered BY ID, with its reason in the conf
miss 'ARCH-tFixture-74'                        # WONTDO owes nothing
miss 'ARCH-tFixture-75'                        # Tier-1 whose section 6 is Gates: legal, and located by HEADING
miss 'ARCH-tFixture-76'                        # dated before the cutoff
hit  'a CLOSED unit numbers an acceptance criterion that no log record evidences, so nothing says which observation answered it and conformance is unreadable'
miss 'ARCH-tFixture-150/AC1'                   # TOOL-dTotalRecall-18: a `log` record is a ledger
hit  'ARCH-tFixture-150/AC2'                   # ...and its line in neither form reds
miss 'ARCH-tFixture-151/AC1'                   # a `journal` record, the alias, is graded as one

# ---- TOOL-aJoinedCanon-6: the two ledger-join arms, and the two `fail 23` branches they add.
hit  'a log record evidences a criterion label its own spec does not number, so the answer satisfies nothing and reads as coverage'
hit  'ARCH-tFixture-140/AC9'                   # the answer labels a criterion §6 does not number
miss 'ARCH-tFixture-140/AC1'                   # ...and its properly-labelled sibling is silent
hit  'a ledger answer shares no backticked token with the criterion it claims to answer, so the two are joined by label alone and may describe different things'
hit  'ARCH-tFixture-142/AC1'                   # labels agree, content shares nothing
miss 'ARCH-tFixture-143/AC1'                   # the shared token is on the answer continuation line
hit  'ARCH-tFixture-144/AC1'                   # ...and deleting that continuation token reds it
miss 'ARCH-tFixture-146/AC1'                   # the CRITERION names its token in its own wrap
miss 'ARCH-tFixture-147/AC1'                   # a wrapped span is one token, joined (PLAY-dOrderedCharter-77 S16)
hit  'ARCH-tFixture-148/AC1'                   # ...and its control, sharing nothing, still reds
hit  'ARCH-tFixture-149/AC1'                   # a seen-red line closes the answer: its tokens join no criterion (TOOL-dWitnessedBar-7 S8)

# ---- TOOL-aJoinedCanon-8: the four §3 edge arms and the three `fail 12` branches the joins add.
hit  'tFixture-160.md (§3 carries no `### Edges` block'
miss 'tFixture-161.md (§3 carries no `### Edges` block'   # a declared `none`
miss 'tFixture-169.md (§3 carries no `### Edges` block'   # PRE-cutoff, grandfathered
hit  'tFixture-168.md (§3 `### Edges` bullets whose head is neither'
hit  '**depends-on**'                                     # ...and it NAMES the offending head
miss 'tFixture-173.md (§3'                                # TOOL-dIndexedDesign-2 AC7: another build's unit, no mirror demanded
miss 'tFixture-174.md (§3'                                # ...nor of a sibling, nor of a path
hit  'tFixture-175.md (§3 `### Edges` bullets whose head is neither'
hit  'tFixture-176.md (§3 `### Edges` bullet **overlaps** with no backticked payload'
hit  'tFixture-177.md (§3 `### Edges` bullet **overlaps** names `src/`, no path of two segments'   # TOOL-dIndexedDesign-38 AC8
hit  'tFixture-177.md (§3 `### Edges` bullet **overlaps** names `src/../a.sh`, no path'
hit  'tFixture-177.md (§3 `### Edges` bullet **overlaps** names `src/*.sh`, no path'
miss 'bullet **overlaps** names `.memory-tree.conf`'
hit  'a §3 edge names a sibling that declares no matching edge back, so one author read the handoff and the other never saw it'
hit  'tFixture-164.md (§3 declares **hands-off** `ARCH-tFixture-165` and that unit declares no matching **consumes-from**'
miss 'tFixture-162.md (§3 declares'                       # the mutual pair is silent both ways
miss 'tFixture-163.md (§3 declares'
hit  'a §3 edge runs against the build order its own status headers declare'
hit  'tFixture-166.md (§3 **consumes-from** `ARCH-tFixture-167`, whose `order` 8 is AFTER this unit at 7)'
hit  'tFixture-167.md (§3 **hands-off** `ARCH-tFixture-166`, whose `order` 7 is BEFORE this unit at 8)'
hit  'a §3 edge bullet carries no payload, so it names no sibling and declares nothing'
hit  'tFixture-171.md (§3 `### Edges` bullet with no payload'
miss 'tFixture-170.md (§3'                                # an `external` payload joins to nothing
hit  'a §3 edge declares an external payload while its own prose names a sibling in this build, so a joinable edge was written as an unjoinable one'
hit  'tFixture-172.md (§3 **consumes-from** external, and its prose names the sibling `ARCH-tFixture-161` in this build'

# ---- TOOL-aJoinedCanon-9: the §5 declared-row arm.
hit  'tFixture-180.md (§5 is missing declared READINESS_ROWS, required at/after READINESS_ROWS_CUTOFF 2026-08-20): risks'
miss 'tFixture-181.md (§5 is missing declared'   # every declared row present
miss 'tFixture-182.md (§5 is missing declared'   # PRE-cutoff, grandfathered

# ---- TOOL-aJoinedCanon-11: the base-resolve arm.
hit  'tFixture-190.md (status header `base 0123abcd` resolves to no commit in this object database'
miss 'tFixture-191.md (status header `base'   # its base names the fixtures commit
miss 'tFixture-192.md (status header `base'   # CLOSED: a frozen record is not graded
miss 'tFixture-193.md (status header `base'   # PRE-cutoff, grandfathered
miss 'ARCH-tFixture-145/AC1'                   # the CRITERION has no token: check 12's arm, not this
hit  'an acceptance-ledger line is in neither legal form, and there is no third: OBSERVED carries a backticked token, AMENDED names the revision, and anything else is a checkbox'
hit  'a CLOSED Tier-2 spec carries an acceptance-criteria section that numbers no criterion, so every claim about its coverage is vacuously true'

hit  'tFixture-13.md (tracked but missing from worktree'
hit  'tFixture-14.md (unfilled skeleton placeholder'
miss 'tFixture-15.md ('
miss 'tFixture-43.md ('                       # every §8 item RESOLVED satisfies a terminal status
# THE CUTOFF BOUNDARY, and these four arms are it. 44 and 46 are dated 2026-08-01, BEFORE the
# fixture cutoff, so they keep the loose first-line wording; 60 and 63 are dated 2026-08-10 and
# get the per-item wording. Same defect, two eras, two messages — which is what proves the gate
# is dated rather than merely strict.
hit  'tFixture-44.md (terminal Status with unresolved §8 Open questions'   # dated BEFORE the cutoff
miss 'tFixture-45.md ('                       # a ### sub-head fork, RESOLVED, satisfies a terminal status
hit  'tFixture-46.md (terminal Status with unresolved §8 Open questions'
hit  'tFixture-60.md (terminal Status and a §8 carrying neither an item nor a none form'   # PAST the cutoff: prose only
miss 'tFixture-61.md ('                      # resolved on Tier-1 is as green as resolved on Tier-2
hit  'tFixture-62.md (header rev-2 not logged in the §9 Revision log)'
# THE ARM THAT SEPARATES the fix from a half-fix: Tier-1 is canon-exempt, so a Tier-1 spec may
# legally number Open questions anything. Keyed on the NUMBER this is silent and the rule stays
# bypassable by doing exactly what the same gate permits; keyed on the TITLE it reds.
hit  'tFixture-63.md (terminal Status and a §8 carrying neither an item nor a none form'   # PAST the cutoff: prose only, §8 titled ## 7.
# ...and a range that never opens must SAY SO: silence and a resolved fork were the same byte.
hit  'tFixture-64.md (terminal Status and no Open questions section found'
# ---- check 22. The GRANDFATHER arm is what proves the cutoff is a date and not a switch, and the
# ---- token-plus-tally arm is what proves the check grades a MEMBER rather than a prefix — without
# ---- it, a predicate anchored on the leading word would pass and 44 corpus records would too.
# the check's own header text, which is what check-arms signs the branch with. The per-file lines
# below say WHICH record; this says the branch fired at all.
hit  'review records at/after REVIEW_VERDICT_CUTOFF whose verdict line is missing, duplicated, or outside the closed set'
hit  'review-ARCH-tFixture-1-2.md (no `## Verdict:` line'
hit  'review-ARCH-tFixture-1-3.md (verdict outside the closed set'
hit  'review-ARCH-tFixture-1-4.md (2 `## Verdict:` lines'
hit  'review-ARCH-tFixture-1-5.md (verdict outside the closed set'
miss 'review-ARCH-tFixture-1-1.md ('
miss 'review-ARCH-tFixture-1-6.md ('
# ---- THE PARKED GAP, PINNED AS A GAP. This fixture opens §8 with a `none` line and then carries two
# ---- option bullets, one marked and one not - an unresolved fork below an honest-looking `none`.
# ---- Neither reader catches it, and this arm says so rather than leaving the case unmentioned.
# ---- The per-item walk that WOULD catch it was withdrawn on measurement: this corpus does not
# ---- distinguish a fork bullet from an option bullet, so a per-item walk called a RESOLVED fork
# ---- unresolved on a live tracked spec, and any label-shape discriminator under-counts instead,
# ---- which is worse. Closing it needs §8 to have a regular shape, which is a scope change.
miss 'tFixture-65.md (terminal Status'
# ...while the canon check STAYS Tier-2-only. tFixture-5's `## Whatever` and its miss arm are that
# control, and it is what the cut still guards.
hit  'tFixture-16.md (## sections differ'
miss 'tFixture-16.md (terminal Status'
# Emission ORDER inside one file: a per-file loop got it for free, one awk over a driver does not.
before 'tFixture-14.md (unfilled skeleton placeholder' 'tFixture-14.md (section with an empty body'

# ---- the §9 range, both sub-paths. tFixture-42 is the silent control; the other two are the two
# ---- conditions of the branch. Each names the branch's OWN message.
hit  'tFixture-40.md (header rev-2 not logged in the §9 Revision log)'
hit  'tFixture-41.md (header rev-1 not logged in the §9 Revision log)'
miss 'tFixture-42.md ('

# ---- CHECK 5 AT DEPTH, three arms. Two of them would be satisfied by ABSENCE if the selector were
# ---- left unwidened — a file that is never selected is also silent — so the legacy arm is TWO-STATE
# ---- and the red arm is attributed inside check 5's OWN output slice. Check 5 prints a bare path and
# ---- checks 2, 9 and 12 all print paths from under spec/ too, so an unattributed `hit '<path>'`
# ---- would be satisfied by the wrong check.
c5block() { awk '/^HYGIENE check 5 FAILED/{g=1} g&&/^HYGIENE check [0-9]+ FAILED/&&!/check 5 FAILED/{g=0} g' <<<"$1"; }
# ...and the same slice for any check number. Attribution is not optional: checks 1, 2, 5, 9 and 12
# all print bare paths, so an unattributed `hit '<path>'` is satisfied by the wrong check's finding.
# A `memory-hygiene: ` REPORT line closes the window too. `fail` is not the only thing this engine
# prints, and a report emitted after the last `fail` of a run left the window open to EOF, swallowing
# every report line into that check's block. Measured at TOOL-cGradedDebt-1: the curation-debt per-row
# report follows its own `fail 6` inside one `if`, and a report line NAMES a path — so a `cnot 6
# '<path>'` was satisfied by the report rather than by the finding, and fired against a correct gate.
# All 15 call sites route through here, so the close belongs here and nowhere else.
cblock() { awk -v n="$2" '
    index($0, "HYGIENE check " n " FAILED") == 1 { g = 1 }   # gov:one-extractor
    g && index($0, "HYGIENE check") == 1 && index($0, "HYGIENE check " n " FAILED") != 1 { g = 0 }
    g && index($0, "memory-hygiene: ") == 1 { g = 0 }
    g' <<<"$1"; }
chit()  { n=$((n+1)); cblock "$out" "$1" | grep -qF "$2" || { echo "FAIL check $1 did not report: $2"; st=1; }; }
cnot()  { n=$((n+1)); cblock "$out" "$1" | grep -qF "$2" && { echo "FAIL check $1 reported: $2"; st=1; }; }
c5hit()  { n=$((n+1)); c5block "$out" | grep -qF "$1" || { echo "FAIL check 5 did not report: $1"; st=1; }; }
c5miss() { n=$((n+1)); c5block "$out" | grep -qF "$1" && { echo "FAIL check 5 reported: $1"; st=1; }; }

c5hit  "$D/spec/units/scratch-notes.md"
c5miss "$D/spec/units/2026-08-01-spec-tFixture-30-u1-nested-ok.md"
c5miss "$D/spec/units/2026-08-01-spec-tFixture-31-u2-tail-ok.md"
# the conforming-nested arm is load-bearing for the KIND derivation: the kind comes from the
# SUBFOLDER (`spec`), not from the file's immediate parent (`units`). Do not delete it as redundant.
n=$((n+1))
grep -qF 'nesting is fine' <<<"$out" || { echo "FAIL the check-5 message does not say depth is allowed"; st=1; }

# ---- streams arms. Each asserts the branch's OWN text, not merely "check 12 fired": a bare
# ---- `check 12` mention is satisfied by any other finding in the same file.
miss 'tFixture-18.md ('
hit  'tFixture-19.md (filename date 2026-08-10 is on/after STREAMS_CUTOFF 2026-08-05'
hit  'tFixture-20.md (streams value(s) outside the enum: bogus'
miss 'tFixture-21.md ('
hit  'tFixture-22.md (filename date 2026-08-10 is on/after STREAMS_CUTOFF 2026-08-05'
# ---- acceptance-witness arms. Each asserts the branch's OWN text: a bare 'tFixture-50.md (' is
# ---- satisfied by any other check-12 finding in the same file.
hit  'tFixture-50.md (acceptance bullets naming no backticked witness'
miss 'tFixture-51.md ('
miss 'tFixture-52.md ('
hit  'tFixture-53.md (acceptance bullets naming no backticked witness'
hit  'tFixture-54.md (acceptance bullets naming no backticked witness'   # TIER-1: S3, both tiers
# ---- §10 evidence. Each arm names WHICH fact is missing, so a red that names the wrong one is a
# ---- failure here rather than a passing red — the two arms share one message and only differ in it.
hit  'tFixture-80.md (§10 Reuse audit does not record the probe result'
hit  'tFixture-81.md (§10 Reuse audit does not record the recall terms used'
miss 'tFixture-82.md (§10 Reuse audit'          # both facts present
miss 'tFixture-83.md (§10 Reuse audit'          # PRE-cutoff, grandfathered
miss 'tFixture-84.md (§10 Reuse audit'          # TIER-1, outside the arm by N4
# F4: the terms value carries `reuse-first` AND `reuse_lookup`, and must still red on the PROBE arm.
hit  'tFixture-80.md (§10 Reuse audit does not record the probe result'
# F3: the skeleton's own boilerplate satisfies NEITHER arm.
hit  'tFixture-85.md (§10 Reuse audit does not record the recall terms used AND the probe result'
# The wrapped-terms leak: the probe token sits on the terms list's CONTINUATION line and must not
# count. This arm is the one that fails if the probe blob ever goes back to a per-line cut.
hit  'tFixture-86.md (§10 Reuse audit does not record the probe result'
miss 'tFixture-84.md (header rev-1 not logged'  # and it reds for no OTHER reason either

# ---- TOOL-aJoinedCanon-1: §9 rev-scope. AC1-AC5.
hit  'tFixture-90.md (revision entries naming no section, scope id or acceptance id'
miss 'tFixture-91.md (revision entries naming no'   # the entry gained a §4 token
miss 'tFixture-92.md (revision entries naming no'   # PRE-cutoff, grandfathered
miss 'tFixture-93.md (revision entries naming no'   # rev-1 only, exempt
miss 'tFixture-94.md (revision entries naming no'   # the token is on a wrapped continuation line
# ---- PLAY-dOrderedCharter-64: a section named in words.
miss 'tFixture-95.md (revision entries naming no'   # section 7, lower case
miss 'tFixture-96.md (revision entries naming no'   # Section, its digit on the wrap
hit  'tFixture-97.md (revision entries naming no section, scope id or acceptance id'   # sections, no digit

# ---- TOOL-aJoinedCanon-3: §2 scope-join. AC1-AC5.
hit  'tFixture-110.md (scope items naming neither an acceptance criterion nor NOT OBSERVED'
miss 'tFixture-111.md (scope items naming neither'   # the item names AC1
miss 'tFixture-112.md (scope items naming neither'   # PRE-cutoff, grandfathered
miss 'tFixture-113.md (scope items naming neither'   # the NOT OBSERVED escape, with its reason
hit  'tFixture-114.md (scope items naming neither'   # lower-case prose is NOT the escape
miss 'tFixture-115.md (scope items naming neither'   # no Acceptance heading, so not graded at all
miss 'tFixture-116.md (scope items naming neither'   # sub-bullets are continuations of the one item

# ---- TOOL-aJoinedCanon-4: §6 failure mode. AC1-AC5.
hit  'tFixture-120.md (acceptance bullets naming no failure mode'
miss 'tFixture-121.md (acceptance bullets naming no failure mode'   # the clause is on the opening line
miss 'tFixture-122.md (acceptance bullets naming no failure mode'   # PRE-cutoff, grandfathered
miss 'tFixture-123.md (acceptance bullets naming no failure mode'   # the clause is on a continuation line
hit  'tFixture-124.md (acceptance bullets naming no failure mode'   # TIER-1 is exempt from the canon, not from this
# the offending LABEL rides the message, and the cutoff with it.
n=$((n+1))
grep -qF 'tFixture-120.md (acceptance bullets naming no failure mode, required at/after SPEC_FAILURE_MODE_CUTOFF 2026-08-20): AC1' <<<"$out" || { echo "FAIL the failure-mode rejection does not name its own cutoff and the offending label"; st=1; }
# AC8 — the HOIST moved no acceptance-witness verdict. Those assertions are untouched above and this
# is the arm that says so: the witness arm still reports exactly the labels it reported before.
n=$((n+1))
grep -qF "required at/after SPEC_WITNESS_CUTOFF): 2026-08-08" <<<"$out" || { echo "FAIL the hoist moved the witness arm off its own cutoff"; st=1; }
# the OFFENDING ITEM rides the message, by its S label where it has one, and the cutoff with it.
n=$((n+1))
grep -qF 'tFixture-110.md (scope items naming neither an acceptance criterion nor NOT OBSERVED, required at/after SCOPE_JOIN_CUTOFF 2026-08-20): S1' <<<"$out" || { echo "FAIL the scope-join rejection does not name its own cutoff and the offending item"; st=1; }
# the OFFENDING REV rides the message, not merely the file — a spec with a long §9 is otherwise a
# search, and the cutoff rides it too, because check 12's own heading names SPEC_FORMAT_CUTOFF.
n=$((n+1))
grep -qF 'tFixture-90.md (revision entries naming no section, scope id or acceptance id, required at/after REV_SCOPE_CUTOFF 2026-08-20): rev-2' <<<"$out" \
  || { echo "FAIL the rev-scope rejection does not name its own cutoff and the offending rev"; st=1; }
# AC16 — no `-v` NAME is bound twice on the one check-12 awk invocation. Every cutoff arm in this
# build binds a key there, it is ONE awk program so a repeated name is last-wins for the whole of it
# SILENTLY, and each arm blanking its own key would then blank a sibling's binding too. Located by
# the literal `bad12_raw=$(printf` rather than by line, because sibling units edit this engine.
# LIVENESS: zero or several matches is a REFUSAL, not a clean zero — a later unit wrapping that
# invocation would otherwise turn this into a check that passes because it looked at nothing.
n=$((n+1))
v12=$(grep -F 'bad12_raw=$(printf' "$SCRIPT")
if [ "$(printf '%s\n' "$v12" | grep -c .)" != 1 ]; then
  echo "FAIL the check-12 awk invocation locator matched $(printf '%s\n' "$v12" | grep -c .) lines, expected exactly 1 — this assertion cannot answer"; st=1
else
  dupv=$(printf '%s\n' "$v12" | grep -o -- ' -v [a-z0-9]*=' | sort | uniq -d)
  [ -z "$dupv" ] || { echo "FAIL a -v name is bound twice on the one check-12 awk invocation:$dupv"; st=1; }
fi
miss 'tFixture-55.md ('   # the witness is on a continuation line and counts for its bullet
miss 'tFixture-56.md ('   # a continuation opening with an AC reference is not a new bullet head
# the cutoff rides the message: check 12's own heading names SPEC_FORMAT_CUTOFF, which is the wrong
# cutoff for this violation and would misdirect the first author who hits it.
n=$((n+1))
grep -qF "required at/after SPEC_WITNESS_CUTOFF): 2026-08-08" <<<"$out" || { echo "FAIL the witness rejection does not name its own cutoff"; st=1; }
# and the offending LABEL, not merely the file
n=$((n+1))
grep -qE "tFixture-5[03][.]md .*AC1" <<<"$out" || { echo "FAIL the witness rejection does not name the bullet label"; st=1; }

# the legal set rides the message — a rejection that does not say what IS legal is a riddle
n=$((n+1))
grep -qF 'legal values: architecture' <<<"$out" || { echo "FAIL the streams rejection does not name the legal set"; st=1; }

# ---- FAMILY qualifier + flat folder naming + backlog shard naming
hit  'HYGIENE check 5 FAILED'
hit  '2026-08-01-build-XXXX-tFixture-2.md'
miss '2026-08-01-build-ARCH-tFixture-1.md'
hit  'memory/builds/2026-08-01-ARCH-tBadFolder (bad folder name'
hit  'memory/backlog/notes.md'

# ---- BRANCH ARMS. Each of these names its branch's OWN failure text, which is what
# ---- `check-arms.py` reads to decide a branch is armed. A bare `check N` mention is not an arm:
# ---- a substring test is satisfied by any other finding that happens to carry the same number, and
# ---- an ABSENCE assertion satisfies it too. Every unarmed branch is listed in
# ---- memory/project/unarmed-branches.txt and that pin is shrink-only.
hit  'unexpected entries (structure)'
# `project/` is defined as named registries, so a stray `.md` there is check 3's finding and
# nobody else's — attributed through the slice, because checks 1, 2, 5, 9 and 12 also print bare paths.
chit 3 'memory/project/tstray.md'
# ...and the selector-integrity guard's GREEN half, on this tree: the three registries sit at exactly
# the depth the path expression expects, so check 3's population is non-empty and the
# empty-population report must NOT name it. Silence from check 3 itself would prove nothing — a
# mis-segmented selector is silent for the same reason a clean one is.
n=$((n+1))
grep -qE '^    check 3: ' <<<"$out" \
  && { echo "FAIL check 3 tripped the empty-population guard on a tree whose registries sit at the expected depth"; st=1; }
hit  'build-folder naming/shape'
hit  'prompt-kind files outside builds/*/prompts/ or archive/'
chit 1 'memory/guides/kickoff-prompt.md'
cnot 1 "$D/prompts/2026-08-01-prompt-tFixture-1.md"
hit  'broken relative .md links'
chit 2 'memory/guides/links.md -> no-such-file.md (MISSING)'
cnot 2 'links.md -> kickoff-prompt.md'
hit  'index files over cap (rotate to archive/<INDEX>.<YYYY-MM-DD>.md; a codebase-map dossier over cap is SPLIT into two dossiers instead — never rotate FOUNDATION.md, the map gate requires it)'
chit 6 'memory/guides/tfixture.md'
cnot 6 'memory/backlog/ARCH.md'
# ---- The guide is the ONE class that still carries a line bound, so its finding must still print
# ---- BOTH figures. The likeliest slip in the per-class message is dropping the line half from the
# ---- shared format for every class, which would name a guide for a LINE breach while printing only a
# ---- byte count under its own byte cap. TOOL-aRelaxedShard-1.
chit 6 '1211L > 98304B/1200L'
# ---- THE TWO HALVES OF THE PER-CLASS CAP. A guide between the row cap and the guide cap is silent;
# ---- a guide past the guide cap is named. Asserting only the second would pass identically under
# ---- one shared 250-line cap, which is the state this change moved away from.
cnot 6 'memory/guides/twide.md'
hit  'backlog rows without exactly one status token (OPEN SPECCED INPROGRESS BLOCKED DEFERRED CLOSED WONTDO)'
chit 8 'memory/backlog/ARCH.md:8'
cnot 8 'memory/backlog/ARCH.md:5'

# ---- RUN.md, the four membership decisions of kit 2.3. Ordered so each one's evidence is visible.
# ---- (a) check 4 ADMITS the name at a build root and still rejects the near-miss.
cnot 4 'memory/builds/tRunOk/RUN.md'
cnot 4 'memory/builds/tRunBig/RUN.md'
chit 4 'memory/builds/tRunOk/RUNSTATE.md'
# ---- ...and the same pair for the ARCHIVED grammar of kit 2.18: admitted, with three near-misses
# ---- still named. The `chit` half is the one that pins the GRAMMAR — the `cnot` alone is satisfied
# ---- by any spelling loose enough to admit everything.
cnot 4 'memory/builds/tRunOk/RUN.ABORTED.a1b2c3d4.md'
chit 4 'memory/builds/tRunOk/RUN.notes.md'
chit 4 'memory/builds/tRunOk/RUN.ABORTED.a1b2c3.md'
chit 4 'memory/builds/tRunOk/RUN.ABORTED.g1b2c3d4.md'
# ---- (b) check 6 CAPS the RETIRED record and EXEMPTS the live one (TOOL-cMendedVintage-13). BOTH
# ----     halves, over the same cap, in the same build folder, differing only in name — the
# ----     exemption must not widen into the class it was carved out of, and the `chit` is what
# ----     proves it did not. A RUN record that never entered index_set is silent here for the same
# ----     reason an exempt one is, so the `cnot` proves nothing without the `chit` beside it.
# ----     The `chit` is ALSO the scoping control for the per-class cap: at 265 lines it sits over
# ----     the ROW document cap and well under the guide cap, so it proves the widening did not leak
# ----     out of `guides/` into the row documents.
chit 6 'memory/builds/tRunBig/RUN.LANDED.b2c3d4e5.md'
cnot 6 'memory/builds/tRunBig/RUN.md'
# ---- ...and the under-cap control for the capped half, so `chit` above is not satisfied by a
# ----     checker that names every retired record whatever its size.
cnot 6 'memory/builds/tRunOk/RUN.ABORTED.a1b2c3d4.md'
# ---- (c) check 7 EXEMPTS the retired record — asserted on the SAME file check 6 just named, so
# ----     membership is already established and only the exemption is under test. The file carries
# ----     a 340-char unfenced row: without the ex7 alternative this line fires. The LIVE record is
# ----     outside INDEX_SET entirely, so the same assertion on it would be vacuous and is not made.
n=$((n+1))
cblock "$out" 7 | grep -qF 'memory/builds/tRunBig/RUN.LANDED.b2c3d4e5.md' \
  && { echo "FAIL check 7 reported the retired run record's 340-char row — it lost its ex7 exemption"; st=1; }
# ---- (d) check 8 does NOT grow a RUN.md population. The run-phase vocabulary is deliberately not
# ----     the seven-token slot vocabulary — no token in it means "built and reviewed, not yet
# ----     landed" — and the unattended leg owns validating it. The dash row asserted on carries an
# ----     id and NO status token, which is exactly the shape check 8 reds on in a backlog shard.
cnot 8 'memory/builds/tRunBig/RUN.md'
# ---- (e) the anchor ban — the reason the authored region cites ids inline in prose — is armed in
# ----     its own scratch tree at the bottom of this file, NOT here. `armed()` in corpus_ids.py
# ----     turns checks 13-15 off outright when both waiver homes are absent, and this tree
# ----     deliberately writes neither, so a check-13 arm placed here would pass by exercising a disabled check. Measured:
# ----     `def_builds` held both slugs and `--check` still returned 0.
# check 9's green half is the freshly-scaffolded tree at the bottom of this file, which renders the
# index and then asserts the WHOLE gate exits 0. This tree never renders it, so it drifts.
hit  'generated build index differs from a fresh render'
hit  'rotated archives not referenced from their live index preamble'
chit 10 'memory/archive/DECISIONS.2026-08-01.md'
cnot 10 'DECISIONS.2026-08-02.md'
hit  '/ is the only sanctioned memory root'
chit 11 'docs/legacy-note.md'
hit  'recording-file names not matching YYYY-MM-DD-<kind>[-<FAMILY>]-<slug>-<seq>.md (and not grandfathered)'
hit  'index entry lines over their declared cap'
hit  'spec files dated >='

# ---- the section-canon DIFF EXCERPT. The batched check 12 emits a sentinel record and rebuilds the
# ---- excerpt afterwards with the original `diff | head -6 | sed`, so BOTH halves need pinning: it
# ---- is a real diff, indented four spaces, capped at six lines, and the sentinel byte itself never
# ---- reaches the output. Without these, deleting the sentinel or shrinking the cap is invisible.
n=$((n+1))
hit  'tFixture-17.md (## sections differ'
hitl '    < ## 4. Design'
hitl '    > ## 4. Blueprint'
hitl '    ---'
case "$out" in *$'\001'*) echo "FAIL the check-12 diff sentinel leaked into the output"; st=1;; esac
n=$((n+1))
n17=$(awk '/tFixture-17\.md \(## sections differ/{g=1; next} g && /^    /{c++; next} g{exit} END{print c+0}' <<<"$out")
[ "$n17" = 6 ] || { echo "FAIL the diff excerpt for a wholly-renamed spec is $n17 lines, expected the head -6 cap"; st=1; }

# ---- CHECK 7: unfenced line NUMBERING and the three exemptions.
n=$((n+1))
hit  'HYGIENE check 7 FAILED'
# The finding now NAMES THE CAP it was measured against. With a per-class width (300 for an index,
# 350 for a build README) "419 chars" alone does not tell an operator whether that is a violation.
# ...and after ` · `, the rule that refused it (TOOL-dGroundRules-9). No fixture here has a landed
# revision, so the policy reader refuses and the rule is budgets.py's READER_REFUSED.
n7=$(grep -cE '^memory/backlog/ARCH\.md:[0-9]+ \([0-9]+ chars > [0-9]+\) · [^[:cntrl:]]+$' <<<"$out")
[ "$n7" = 2 ] || { echo "FAIL check 7 emitted $n7 findings, expected exactly 2 (fence, comment and separator are exempt; the 300-byte row is under the cap)"; st=1; }
n=$((n+1))
hitl 'memory/backlog/ARCH.md:7 (301 chars > 300) · the policy reader refused, so a breach refuses as before'
miss 'memory/backlog/ARCH.md:6 ('
c7line=$(grep -E '^memory/backlog/ARCH\.md:[0-9]+ \([0-9]+ chars > [0-9]+\) · [^[:cntrl:]]+$' <<<"$out" | head -1)
case "$c7line" in 'memory/backlog/ARCH.md:5 ('*) ;;
  *) echo "FAIL check 7 reported '$c7line'; expected the offending row at UNFENCED line 5 (raw line 8)"; st=1;; esac

# ---- --staged: `in_scope` is the ONLY thing deciding selection there, so no full-mode arm above can
# ---- see a scoping regression. A red must be the committer's own file, never another stream's debt.
n=$((n+1))
git reset -q
printf 'x\n' >> "$D/spec/2026-08-01-spec-tFixture-4.md"
git add "$D/spec/2026-08-01-spec-tFixture-4.md"
outs=$(bash "$SCRIPT" --staged 2>/dev/null)
grep -qF 'tFixture-4.md (## sections differ' <<<"$outs" \
  || { echo "FAIL --staged missed the staged file's own finding"; st=1; }
n=$((n+1))
grep -qF 'tFixture-10.md (' <<<"$outs" \
  && { echo "FAIL --staged reported an UNSTAGED file's finding"; st=1; }
# check 7 carries its own `in_scope` filter, and the arm above stages only a SPEC — so an unstaged
# over-cap index file must stay silent. Without this, dropping check 7's in_scope is invisible.
n=$((n+1))
grep -qF 'HYGIENE check 7' <<<"$outs" \
  && { echo "FAIL --staged reported check 7 for an UNSTAGED index file"; st=1; }
# the empty-population guard must NOT fire in --staged mode: an empty staged set is the normal case.
n=$((n+1))
grep -qF 'selected an EMPTY population' <<<"$outs" \
  && { echo "FAIL --staged tripped the empty-population guard, which is the normal staged case"; st=1; }
git reset -q && git checkout -q -- "$D/spec/2026-08-01-spec-tFixture-4.md"
# ...and the other direction: staging the index file DOES surface its own over-cap row.
n=$((n+1))
printf '\n' >> memory/backlog/ARCH.md
git add memory/backlog/ARCH.md
outs7=$(bash "$SCRIPT" --staged 2>/dev/null)
grep -qF 'HYGIENE check 7' <<<"$outs7" \
  || { echo "FAIL --staged missed check 7 on the staged index file"; st=1; }
git reset -q && git checkout -q -- memory/backlog/ARCH.md

# ---- TOOL-aTrimmedHook-2: the NARROWED staged leg. Each pair stages one thing and asserts both halves:
# ---- what the commit can break still reds, and what the narrowing skips announces itself instead of
# ---- reading as a pass. This tree carries committed findings on purpose, which is what makes the
# ---- negative halves able to fail: the whole-tree scans the narrowing removed would report them.
# AC2 — an edit to an existing file stages no new NAME: the name checks say so and report nothing.
n=$((n+1))
git reset -q
printf 'x\n' >> "$D/spec/2026-08-01-spec-tFixture-4.md"
git add "$D/spec/2026-08-01-spec-tFixture-4.md"
outnr=$(bash "$SCRIPT" --staged 2>/dev/null)
grep -qF 'checks 1, 3, 4 and 5 grade path names, and this commit stages no new name' <<<"$outnr" \
  || { echo "FAIL --staged did not announce that the name checks had no new name to grade"; st=1; }
n=$((n+1))
grep -qE 'HYGIENE check (1|3|4|5) FAILED' <<<"$outnr" \
  && { echo "FAIL --staged graded a committed name the commit did not stage"; st=1; }
# AC5 — check 10 is HELD when no archive and no live index is staged, though this tree carries an
# unreferenced archive the full run reds.
n=$((n+1))
grep -qF 'check 10 HELD under --staged' <<<"$outnr" \
  || { echo "FAIL --staged did not announce check 10 held"; st=1; }
n=$((n+1))
grep -qF 'memory/archive/DECISIONS.2026-08-01.md' <<<"$outnr" \
  && { echo "FAIL --staged graded an archive the commit did not stage"; st=1; }
# AC6 — the stale-line guard is HELD when neither list is staged, even with a dead entry on disk.
git reset -q && git checkout -q -- "$D/spec/2026-08-01-spec-tFixture-4.md"
cp memory/project/legacy-files.txt "$TMP/legacy.keep"
printf '# legacy\nmemory/project/gone-forever.md\t1\tabcdef12\tseeded\n' > memory/project/legacy-files.txt
printf 'y\n' >> "$D/spec/2026-08-01-spec-tFixture-4.md"
git add "$D/spec/2026-08-01-spec-tFixture-4.md"
outnl=$(bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF 'legacy/debt stale-line guard is HELD under --staged' <<<"$outnl" \
  || { echo "FAIL --staged did not announce the stale-line guard held"; st=1; }
n=$((n+1))
grep -qF 'gone-forever.md' <<<"$outnl" \
  && { echo "FAIL --staged ran the stale-line guard with neither list staged"; st=1; }
# ...and staged, the list IS graded.
git add memory/project/legacy-files.txt
outnl2=$(bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF 'legacy-files.txt lists paths that no longer exist (stale-line guard)' <<<"$outnl2" \
  || { echo "FAIL --staged skipped the stale-line guard on a STAGED list naming a dead path"; st=1; }
git reset -q && git checkout -q -- "$D/spec/2026-08-01-spec-tFixture-4.md"
cp "$TMP/legacy.keep" memory/project/legacy-files.txt
# AC2 — a NEW recording file with a malformed name is graded and reported.
printf '# x\n' > "$D/spec/badly-named.md"
git add "$D/spec/badly-named.md"
outnn=$(bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -A3 -F 'HYGIENE check 5 FAILED' <<<"$outnn" | grep -qF "$D/spec/badly-named.md" \
  || { echo "FAIL --staged missed check 5 on a NEW badly named recording file"; st=1; }
git rm -q --cached "$D/spec/badly-named.md" && rm -f "$D/spec/badly-named.md"
# AC3 — a staged file's broken relative link still reds check 2.
printf '\n[gone](no-such-file.md)\n' >> "$D/spec/2026-08-01-spec-tFixture-4.md"
git add "$D/spec/2026-08-01-spec-tFixture-4.md"
outnk=$(bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF 'no-such-file.md' <<<"$outnk" \
  || { echo "FAIL --staged missed check 2 on a staged broken link"; st=1; }
git reset -q && git checkout -q -- "$D/spec/2026-08-01-spec-tFixture-4.md"
# AC5 — a staged archive runs check 10 over the WHOLE listing, and the unreferenced one reds.
printf 'z\n' >> memory/archive/DECISIONS.2026-08-01.md
git add memory/archive/DECISIONS.2026-08-01.md
outna=$(bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF 'memory/archive/DECISIONS.2026-08-01.md (not referenced' <<<"$outna" \
  || { echo "FAIL --staged did not run check 10 on a STAGED archive its live index does not reference"; st=1; }
git reset -q && git checkout -q -- memory/archive/DECISIONS.2026-08-01.md

# ---- TOOL-aTrimmedHook-6: the closing review's hygiene-side minors. Each arm commits its fixture,
# ---- stages one change, and resets to the commit before it, so the tree above is untouched.
# A CLONE of the fixture's committed state, so nothing this block does reaches the tree the arms
# below read; the block returns to the fixture root when it ends.
_u6dir="$TMP/u6clone"
git clone -q . "$_u6dir" && cd "$_u6dir" || { echo "FAIL the TOOL-aTrimmedHook-6 block could not clone its fixture"; st=1; }
git config core.autocrlf false; git config user.email t@t.test; git config user.name t
_u6base=$(git rev-parse HEAD)
# AC1 (M1) — dropping a grandfather row is a staged edit that makes a committed name wrong.
printf '# free\n' > "$D/build/free-notes.md"
printf '# legacy\n%s\t1\tabcdef12\tseeded\n' "$D/build/free-notes.md" > memory/project/legacy-files.txt
git add -A >/dev/null 2>&1; git commit -q -m u6legacy --no-verify
printf '# legacy\n' > memory/project/legacy-files.txt
git add memory/project/legacy-files.txt
outu1=$(bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -A3 -F 'HYGIENE check 5 FAILED' <<<"$outu1" | grep -qF "$D/build/free-notes.md" \
  || { echo "FAIL --staged did not grade names when the grandfather list was staged"; st=1; }
n=$((n+1))
grep -qF 'grades the whole tree on this commit' <<<"$outu1" \
  || { echo "FAIL --staged did not announce the whole-tree grading for a staged grandfather list"; st=1; }
git reset -q --hard "$_u6base"
# AC2 (M2) — a rename of a listed file, with the list itself unstaged, runs the stale-line guard.
printf '# old\n' > "$D/build/legacy-old.md"
printf '# legacy\n%s\t1\tabcdef12\tseeded\n' "$D/build/legacy-old.md" > memory/project/legacy-files.txt
git add -A >/dev/null 2>&1; git commit -q -m u6rename --no-verify
git mv "$D/build/legacy-old.md" "$D/build/2026-08-01-build-tFixture-90.md"
outu2=$(bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -A3 -F 'legacy-files.txt lists paths that no longer exist (stale-line guard)' <<<"$outu2" | grep -qF "$D/build/legacy-old.md" \
  || { echo "FAIL --staged held the stale-line guard over a staged rename of a listed path"; st=1; }
git reset -q --hard "$_u6base"
# AC3 (L3) — the check 9 relay: a no-id edit to a non-structural file skips, and says so; a new id renders.
printf '\nno id on this line\n' >> memory/DECISIONS.md
git add memory/DECISIONS.md
outu3=$(bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF 'memory-hygiene: check 9: render SKIPPED under --staged' <<<"$outu3" \
  || { echo "FAIL --staged did not relay check 9's SKIPPED line for a no-id edit"; st=1; }
git reset -q --hard "$_u6base"
printf '\ncites ARCH-tFixture-77 now\n' >> memory/DECISIONS.md
git add memory/DECISIONS.md
outu4=$(bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF 'check 9: render SKIPPED' <<<"$outu4" \
  && { echo "FAIL --staged skipped check 9 on an edit citing a new id"; st=1; }
git reset -q --hard "$_u6base"
# AC4 (L4) — a rename through the three-field parse grades the NEW name. Into ANOTHER build folder, so
# a parse keyed on the old path would narrow to the old folder and never see the new one.
mkdir -p memory/builds/tMoved/spec
git mv "$D/spec/2026-08-01-spec-tFixture-4.md" "memory/builds/tMoved/spec/renamed-badly.md"
outu5=$(bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -A3 -F 'HYGIENE check 5 FAILED' <<<"$outu5" | grep -qF "memory/builds/tMoved/spec/renamed-badly.md" \
  || { echo "FAIL --staged did not grade the NEW name of a staged rename"; st=1; }
git reset -q --hard "$_u6base"
cd "$TMP" || exit 2

# ---- SOURCE-level assertions. These three hazards cannot be reached by any fixture on this
# ---- platform, so they are asserted against the engine's text instead.
#
# 1. Every getline loop strips a trailing CR. On Linux a CRLF worktree delivers the \r into awk and
#    the fence toggle and every compare break. On a Cygwin node the C runtime strips CR BEFORE awk
#    sees a byte — measured through a filename argument, through `getline line < f` AND through a
#    pipe — so the CRLF fixture above passes identically with and without the guard.
n=$((n+1))
ncr=$(awk '
  index($0, "while ((getline line < f) > 0)") { open[++n] = NR; guarded[n] = 0 }
  n > 0 && NR > open[n] && NR <= open[n] + 2 && index($0, "sub(/\\r$/, \"\", line)") { guarded[n] = 1 }
  END { for (i = 1; i <= n; i++) if (!guarded[i]) print "line " open[i]
        if (n < 3) print "only " n " getline loop(s) — expected at least 3" }
' "$SCRIPT")
[ -z "$ncr" ] || { echo "FAIL a getline loop with no trailing-CR strip within 2 lines: $ncr"; st=1; }
# 2. Interval expressions stay spelled out inside the batched awk. On a build that does not honour
#    `{8}` the header regex demands those literal bytes and never matches, so every post-cutoff spec
#    reds with "missing/invalid **Status:** header" — a loud break of a check that works today.
#    The predicate matches `{` followed by a DIGIT, not a bare `{` — every one of these lines ends in
#    the `) {` that opens its own if-block, so a bare-brace ban flags the innocent and passes nothing.
n=$((n+1))
ivl=$(grep -nE 'hdr [!=]~ /' "$SCRIPT" | grep -E '\{[0-9]' || true)
[ -z "$ivl" ] || { echo "FAIL an interval expression survives in a batched-awk regex: $ivl"; st=1; }
# 3. The §9 range CLOSES. `check-arms` cannot help here: check 12's per-spec findings are awk `print`
#    statements funnelled into one `fail 12` that is already armed, so deleting the reset moves no
#    branch, no floor and — measured — no corpus verdict. The fixtures above and this line are the
#    whole of the protection.
n=$((n+1))
r9=$(awk '/in9 = 1/{f=1} f&&/else if \(in9 && L ~ \/\^## \/\) in9 = 0/{ok=1} END{print ok+0}' "$SCRIPT")
[ "$r9" = 1 ] || { echo "FAIL the §9 rev-scan range no longer closes on the next ## heading"; st=1; }
# 4. Check 7 takes NO UNCONDITIONAL locale prefix. `length()` decides its verdict, and its
#    character-versus-byte meaning belongs to the awk build and the ambient locale unless a
#    project has DECLARED otherwise; check 8's `LC_ALL=C xargs` seventeen lines below sorts,
#    it does not measure, and is not the pattern to copy here.
#
#    WIDENED at TOOL-dRetiredFork-15 from "no prefix" to "no prefix the conf cannot switch off".
#    The property this arm protects is that gov does not silently re-decide the cap for an
#    adopter whose awk counts characters today — and a prefix that is EMPTY unless
#    ENTRY_CAP_UNIT is set re-decides nothing. A literal `LC_ALL=C awk` would still red here,
#    which is the case that actually mattered.
#    Comment lines are stripped first: the region carries prose explaining exactly this ban, and a
#    predicate that fires on the comment documenting the fix is the classic self-inflicted red.
n=$((n+1))
lc7=$(awk '/^# 7 — /{f=1} /^# 8 — /{f=0} f && $0 !~ /^[[:space:]]*#/ && /LC_ALL/ && $0 !~ /_c7env/ {print NR ": " $0}' "$SCRIPT")
[ -z "$lc7" ] || { echo "FAIL check 7 carries an UNCONDITIONAL locale prefix — length() must stay locale-dependent unless ENTRY_CAP_UNIT declares otherwise: $lc7"; st=1; }
# ...and the switch must actually DEFAULT to empty, or the exemption above is a hole.
n=$((n+1))
grep -qE '^[[:space:]]*_c7env=""' "$SCRIPT" \
  && echo "ok   check 7 locale switch defaults to empty" \
  || { echo "FAIL check 7 locale switch has no empty default — every adopter would be re-decided"; st=1; }
# 5. THIS SUITE HAS EXACTLY ONE BLOCK EXTRACTOR, and every copy of it is a future copy of one bug.
#    `cblock()` closes a check's block on the next `HYGIENE check` header AND on a `memory-hygiene: `
#    report line. Two inline re-spellings carried only the first close, so a report emitted after the
#    LAST `fail` of a run left the window open to EOF — and a report line NAMES a path, which
#    satisfied a `grep -qF '<path>'` that was asserting the finding ABSENT. Measured: that fired a
#    FAIL against a correct gate, and the same latent hole sat at every one of the helper's call
#    sites. TOOL-cGradedDebt-4, from the round-1 review of TOOL-cGradedDebt-1, finding B2.
#
#    The predicate is the extractor's own SHAPE rather than a count, so it cannot go slack as the
#    suite grows, and the one legitimate instance carries `gov:one-extractor` inside cblock's awk
#    program. Whitespace-tolerant because the two re-spellings differed from the definition only in
#    spacing, which is precisely how a copy escapes a literal search.
n=$((n+1))
respell=$(grep -nE 'index\(\$0, ?"HYGIENE check " ?n ?" FAILED"\) ?== ?1' \
            "$HERE/check-memory-hygiene.test.sh" | grep -v 'gov:one-extractor' || true)
[ -z "$respell" ] \
  && echo "ok   one block extractor, no re-spelling" \
  || { echo "FAIL a block extractor is re-spelled outside cblock() — route it through the helper, which is the only copy that closes on a report line:
$respell"; st=1; }
# 5. Check 7's exemption expression keeps ONE spelling of the guides/ alternative. The MAP_SUB branch
#    used to REBUILD the whole expression, and the rebuild silently omitted `guides/` — so on any repo
#    carrying a .codebase-map.conf every guide entered the entry-budget population and no assertion
#    moved. The fixture below catches today's shape; this catches the RESHAPE that would lose it
#    again, which no fixture can, because the second spelling would still be a valid expression.
n=$((n+1))
ex7asg=$(grep -nE 'ex7=' "$SCRIPT")
ex7g=$(printf '%s\n' "$ex7asg" | grep -cF '/guides/')
[ "$ex7g" = 1 ] || { echo "FAIL the ex7 exemption carries $ex7g spellings of the guides/ alternative, expected exactly 1"; st=1; }
n=$((n+1))
ex7bad=$(printf '%s\n' "$ex7asg" | tail -n +2 | grep -vF '$ex7' || true)
[ -z "$ex7bad" ] || { echo "FAIL an ex7 re-assignment rebuilds the expression instead of appending to \$ex7: $ex7bad"; st=1; }

# disabled-when-blank contracts: same tree, each cutoff removed in turn.
n=$((n+1))
printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSTREAMS_CUTOFF="2026-08-05"\n' > .memory-tree.conf
out2=$(bash "$SCRIPT" 2>/dev/null)
if grep -qF 'HYGIENE check 12' <<<"$out2"; then echo "FAIL: check 12 ran with blank SPEC_FORMAT_CUTOFF"; st=1; fi
n=$((n+1))
if ! grep -qF 'HYGIENE check 12' <<<"$out"; then echo "FAIL: check 12 never fired with cutoff armed"; st=1; fi
n=$((n+1))
printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\n' > .memory-tree.conf
out3=$(bash "$SCRIPT" 2>/dev/null)
if grep -qF 'on/after STREAMS_CUTOFF' <<<"$out3"; then echo "FAIL: the streams requirement fired with a blank STREAMS_CUTOFF"; st=1; fi
n=$((n+1))
if grep -qF 'no backticked witness' <<<"$out3"; then echo "FAIL: the witness requirement fired with a blank SPEC_WITNESS_CUTOFF"; st=1; fi
# TOOL-aJoinedCanon-1 AC6 — the same run has REV_SCOPE_CUTOFF blank while check 12 is armed.
n=$((n+1))
if grep -qF 'revision entries naming no' <<<"$out3"; then echo "FAIL: the rev-scope requirement fired with a blank REV_SCOPE_CUTOFF"; st=1; fi
# TOOL-aJoinedCanon-3 AC12 — the same run has SCOPE_JOIN_CUTOFF blank while check 12 is armed.
n=$((n+1))
if grep -qF 'scope items naming neither' <<<"$out3"; then echo "FAIL: the scope-join requirement fired with a blank SCOPE_JOIN_CUTOFF"; st=1; fi
# TOOL-aJoinedCanon-4 AC6 — the same run has SPEC_FAILURE_MODE_CUTOFF blank while check 12 is armed.
n=$((n+1))
if grep -qF 'acceptance bullets naming no failure mode' <<<"$out3"; then echo "FAIL: the failure-mode requirement fired with a blank SPEC_FAILURE_MODE_CUTOFF"; st=1; fi
# docs/legacy-note.md is still tracked in this run — only the conf key went away.
n=$((n+1))
if grep -qF 'is the only sanctioned memory root' <<<"$out3"; then echo "FAIL: check 11 ran with a blank TOMBSTONE_ROOTS"; st=1; fi
# an ILLEGAL value is still illegal with the cutoff blank — validation and the ratchet are separate
n=$((n+1))
grep -qF 'tFixture-20.md (streams value(s) outside the enum' <<<"$out3" \
  || { echo "FAIL: an illegal streams value went unchecked with a blank STREAMS_CUTOFF"; st=1; }
# TOOL-aJoinedCanon-1 AC15 — INDEPENDENCE. The rev-scope arm has exactly ONE date guard, its own.
# Nested inside the SPEC_WITNESS_CUTOFF block its real population would be the intersection of two
# keys, so blanking an unrelated key would silently disarm it while its own key still read as armed.
# That is round 1's blocker and round 2's blocker, and this run is the only local witness to it:
# in the shipped conf both keys hold dates every graded spec clears, so the nesting is invisible.
n=$((n+1))
printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nREV_SCOPE_CUTOFF="2026-08-20"\n' > .memory-tree.conf
out3r=$(bash "$SCRIPT" 2>/dev/null)
if grep -qF 'no backticked witness' <<<"$out3r"; then echo "FAIL: the witness requirement fired with a blank SPEC_WITNESS_CUTOFF"; st=1; fi
n=$((n+1))
grep -qF 'tFixture-90.md (revision entries naming no' <<<"$out3r" \
  || { echo "FAIL: the rev-scope arm went silent when the UNRELATED SPEC_WITNESS_CUTOFF was blanked"; st=1; }
# TOOL-aJoinedCanon-3 AC11 — the same INDEPENDENCE property for the scope-join arm, which needs its
# own witness because it is a DIFFERENT block: it sits outside the wcut guard and reads only jcut.
# It is also the regression net for TOOL-aJoinedCanon-4's hoist one order step later, since it reds
# if any restructuring of the neighbouring block draws this branch back inside a guard.
n=$((n+1))
printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nSCOPE_JOIN_CUTOFF="2026-08-20"\n' > .memory-tree.conf
out3j=$(bash "$SCRIPT" 2>/dev/null)
if grep -qF 'no backticked witness' <<<"$out3j"; then echo "FAIL: the witness requirement fired with a blank SPEC_WITNESS_CUTOFF"; st=1; fi
n=$((n+1))
grep -qF 'tFixture-110.md (scope items naming neither' <<<"$out3j" || { echo "FAIL: the scope-join arm went silent when the UNRELATED SPEC_WITNESS_CUTOFF was blanked"; st=1; }

# TOOL-aJoinedCanon-4 AC7 — the HOIST, observed. This conf arms SPEC_FAILURE_MODE_CUTOFF and NO
# other check-12 rule cutoff: no SPEC_WITNESS_CUTOFF, no SCOPE_JOIN_CUTOFF, no REV_SCOPE_CUTOFF.
# The break it stages is the accumulator left nested inside the witness guard, where this arm's real
# population is the intersection of two cutoffs. The shipped example conf ships the witness key
# blank, so THIS is the adopter's ordinary state and the one the repo corpus can never exercise.
n=$((n+1))
printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nSPEC_FAILURE_MODE_CUTOFF="2026-08-20"\n' > .memory-tree.conf
out3f=$(bash "$SCRIPT" 2>/dev/null)
if grep -qF 'no backticked witness' <<<"$out3f"; then echo "FAIL: the witness requirement fired with a blank SPEC_WITNESS_CUTOFF"; st=1; fi
n=$((n+1))
grep -qF 'tFixture-125.md (acceptance bullets naming no failure mode' <<<"$out3f" || { echo "FAIL: the failure-mode arm went silent with only its OWN key armed — the accumulator is still nested in the witness guard"; st=1; }

# ---- TOOL-aJoinedCanon-6: the three conf-shaped observations its arms owe. Each writes a conf, runs
# ---- the engine over the SAME fixture tree, and reads one arm against the other.
# AC5 — LEDGER_LABEL_CUTOFF set PAST the fixture spec's filename date: the orphan label stops being
# reported, and the rest of check 23's verdict on that tree is unchanged (140/AC1 stays silent, and
# the criterion-not-evidenced arm still reports 70/AC2).
n=$((n+1))
printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nACCEPTANCE_LEDGER_CUTOFF="2026-08-10"\nACCEPTANCE_LEDGER_GRANDFATHER="ARCH-tFixture-73"\nLEDGER_LABEL_CUTOFF="2026-09-30"\nLEDGER_TOKEN_CUTOFF="2026-08-20"\n' > .memory-tree.conf
out6a=$(bash "$SCRIPT" 2>/dev/null)
if grep -qF 'ARCH-tFixture-140/AC9' <<<"$out6a"; then echo "FAIL: the orphan-label arm fired with LEDGER_LABEL_CUTOFF past the spec date"; st=1; fi
n=$((n+1))
grep -qF 'ARCH-tFixture-70/AC2' <<<"$out6a" || { echo "FAIL: raising LEDGER_LABEL_CUTOFF changed check 23's other verdicts"; st=1; }
# AC6 — one new key BLANK, the other ARMED. The blanked arm's own red fixture goes green while the
# armed arm's still reds. This is the only exercise of each `!= ""` conjunct, and it cannot be done
# over the real tree: with both cutoffs ahead of the fleet a whole-tree run is green either way, so
# a real-tree green cannot fail for the reason this criterion gives.
n=$((n+1))
printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nACCEPTANCE_LEDGER_CUTOFF="2026-08-10"\nACCEPTANCE_LEDGER_GRANDFATHER="ARCH-tFixture-73"\nLEDGER_TOKEN_CUTOFF="2026-08-20"\n' > .memory-tree.conf
out6b=$(bash "$SCRIPT" 2>/dev/null)
if grep -qF 'ARCH-tFixture-140/AC9' <<<"$out6b"; then echo "FAIL: the orphan-label arm fired with LEDGER_LABEL_CUTOFF blank"; st=1; fi
n=$((n+1))
grep -qF 'ARCH-tFixture-142/AC1' <<<"$out6b" || { echo "FAIL: blanking LEDGER_LABEL_CUTOFF also disarmed the TOKEN arm — the two share a binding"; st=1; }
n=$((n+1))
printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nACCEPTANCE_LEDGER_CUTOFF="2026-08-10"\nACCEPTANCE_LEDGER_GRANDFATHER="ARCH-tFixture-73"\nLEDGER_LABEL_CUTOFF="2026-08-20"\n' > .memory-tree.conf
out6c=$(bash "$SCRIPT" 2>/dev/null)
if grep -qF 'ARCH-tFixture-142/AC1' <<<"$out6c"; then echo "FAIL: the token arm fired with LEDGER_TOKEN_CUTOFF blank"; st=1; fi
n=$((n+1))
grep -qF 'ARCH-tFixture-140/AC9' <<<"$out6c" || { echo "FAIL: blanking LEDGER_TOKEN_CUTOFF also disarmed the LABEL arm — the two share a binding"; st=1; }
# AC15 — S9's NESTING, observed. Both new keys armed and ACCEPTANCE_LEDGER_CUTOFF BLANK, which is what
# the shipped example conf gives every adopter: check 23 prints nothing at all and neither arm fires.
n=$((n+1))
printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nLEDGER_LABEL_CUTOFF="2026-08-20"\nLEDGER_TOKEN_CUTOFF="2026-08-20"\n' > .memory-tree.conf
out6d=$(bash "$SCRIPT" 2>/dev/null)
if grep -qE 'ARCH-tFixture-140/AC9|ARCH-tFixture-142/AC1' <<<"$out6d"; then echo "FAIL: a ledger-join arm fired with ACCEPTANCE_LEDGER_CUTOFF blank — the arms are not nested in check 23"; st=1; fi
n=$((n+1))
if grep -qF 'HYGIENE check 23' <<<"$out6d"; then echo "FAIL: check 23 ran at all with a blank ACCEPTANCE_LEDGER_CUTOFF"; st=1; fi

# ---- TOOL-dGatedProse-1: CHECK 25's arms, ONE block, and every assertion in it is a helper call, so
# ---- the FLOOR_ASSERTIONS raise below is the count of hit, miss, hitl, chit and cnot calls between
# ---- this line and the end marker, read rather than guessed. The fixtures are above the commit.
# The branch's own failure text, which is what the harness meta-gate signs it with, and the tag byte,
# which must never reach the output.
hit  '§2 scope items of LIVE specs that retire a named thing, and every **Readers:** clause, must answer by name: with names a reader spells and by value: with a reader or NO VALUE READERS and a reason'
miss $'\004'
# AC1 and AC14: named with its S label and the escape spelling, while check 12's scope-join arm, which
# reads only a spec carrying an Acceptance heading, stays silent on the same file.
hitl "$D"'/spec/2026-08-25-spec-tFixture-200.md (§2 items that retire a named thing carry no **Readers:** clause; write **Readers:** then by name: and the readers that spell the name, then by value: and the readers of its value, or NO VALUE READERS and a reason): S1'
miss 'tFixture-200.md (scope items naming neither'
# AC2, AC3, AC7, AC8, AC9 and AC12: the silent six. Global, because a check-25 finding, a by-name
# finding and a covered-name notice all name the file.
miss 'tFixture-201'
miss 'tFixture-202'
miss 'tFixture-204'
miss 'tFixture-205'
miss 'tFixture-211'
miss 'tFixture-210'
# AC3, AC6, AC23: the halves.
hitl "$D"'/spec/2026-08-25-spec-tFixture-203.md (§2 items whose **Readers:** by value: half names no backticked reader and carries no NO VALUE READERS followed by a reason): S1'
hitl "$D"'/spec/2026-08-25-spec-tFixture-206.md (§2 items whose **Readers:** clause carries no by value: half after its by name:; write by value: and the readers of the value, or NO VALUE READERS and a reason): S1'
hitl "$D"'/spec/2026-08-25-spec-tFixture-213.md (§2 items whose **Readers:** by value: half names no backticked reader and carries no NO VALUE READERS followed by a reason): S1'
# AC11: the sixth shape.
hitl "$D"'/spec/2026-08-25-spec-tFixture-207.md (§2 items that retire a named thing carry no **Readers:** clause; write **Readers:** then by name: and the readers that spell the name, then by value: and the readers of its value, or NO VALUE READERS and a reason): S1'
# AC4 and AC5: an unresolved name reds with its remedy; the same name under the escape is PRINTED.
hitl "$D"'/spec/2026-08-25-spec-tFixture-208.md (§2 item S1: by name: lists `tAbsentReader`, which no reader spells and no tracked path is or ends with; name a reader that spells it, or write READER NOT IN TREE and a reason on that half)'
cnot 25 'tFixture-209'
hitl 'memory-hygiene: check 25 did not grade `tAbsentReader` — READER NOT IN TREE covers it, on '"$D"'/spec/2026-08-25-spec-tFixture-209.md S1'
# AC10, AC24, AC25, AC27: exact LINES, so an extra label reds as surely as a missing one.
hitl "$D"'/spec/2026-08-25-spec-tFixture-212.md (§2 items that retire a named thing carry no **Readers:** clause; write **Readers:** then by name: and the readers that spell the name, then by value: and the readers of its value, or NO VALUE READERS and a reason): S1, S2'
hitl "$D"'/spec/2026-08-25-spec-tFixture-214.md (§2 items that retire a named thing carry no **Readers:** clause; write **Readers:** then by name: and the readers that spell the name, then by value: and the readers of its value, or NO VALUE READERS and a reason): S1, S2'
hitl "$D"'/spec/2026-08-25-spec-tFixture-215.md (§2 items that retire a named thing carry no **Readers:** clause; write **Readers:** then by name: and the readers that spell the name, then by value: and the readers of its value, or NO VALUE READERS and a reason): S1, S2, S3, S4, S5'
hitl "$D"'/spec/2026-08-25-spec-tFixture-217.md (§2 items that retire a named thing carry no **Readers:** clause; write **Readers:** then by name: and the readers that spell the name, then by value: and the readers of its value, or NO VALUE READERS and a reason): S1, S2'
# AC26: six names only a record spells red; the guide's name and the bare filename do not.
chit 25 'tFixture-216.md (§2 item S1: by name: lists `tQuotedInReview`'
chit 25 'tFixture-216.md (§2 item S1: by name: lists `tQuotedInArchive`'
chit 25 'tFixture-216.md (§2 item S1: by name: lists `tQuotedInDecisions`'
chit 25 'tFixture-216.md (§2 item S1: by name: lists `tQuotedInBacklog`'
chit 25 'tFixture-216.md (§2 item S1: by name: lists `tQuotedInGotcha`'
chit 25 'tFixture-216.md (§2 item S1: by name: lists `tQuotedInWaiver`'
cnot 25 'tSpelledInGuide'
cnot 25 'DECISIONS.2026-08-01.md'
# R2 of the closing review: resolution is a WHOLE-WORD spelling at each identifier end, so neither a
# prefix of a longer name nor a short name inside a longer word resolves.
chit 25 'tFixture-218.md (§2 item S1: by name: lists `count_shard`, which no reader spells'
chit 25 'tFixture-219.md (§2 item S1: by name: lists `tRerun`, which no reader spells'
chit 25 'tFixture-220.md (§2 item S1: by name: lists `shard_rows`, which no reader spells'
chit 25 'tFixture-221.md (§2 item S1: by name: lists `--dry`, which no reader spells'
# AC13: the declared dependency is ONE key. Blank SPEC_FORMAT_CUTOFF: nothing is named and exactly one
# line says so, without the failure prefix. Armed, with SCOPE_JOIN_CUTOFF BLANK: 200 is named, which is
# the arm proving check 25 is in the accumulator's union guard, and the disarmed line is gone.
_out25=$out
printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\n' > .memory-tree.conf
out=$(bash "$SCRIPT" 2>/dev/null)
miss 'tFixture-200'
hitl 'memory-hygiene: check 25, the §2 reader-inventory arm, is DISARMED — SPEC_FORMAT_CUTOFF is blank, and check 25 grades check 12'\''s selection, so it graded nothing. Declare SPEC_FORMAT_CUTOFF in .memory-tree.conf to arm it.'
out="lines naming check 25 and the key: $(grep -F 'check 25' <<<"$out" | grep -cF 'SPEC_FORMAT_CUTOFF')"
hitl 'lines naming check 25 and the key: 1'
printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\n' > .memory-tree.conf
out=$(bash "$SCRIPT" 2>/dev/null)
chit 25 'tFixture-200.md ('
miss 'reader-inventory arm, is DISARMED'
# AC16: a tree whose one spec is CLOSED says the arm graded nothing, and exits 0. Its item WOULD red
# were the liveness filter gone, so the notice is not the only thing this tree can show.
RT=$TMP/readersclosed
mkdir -p "$RT"
( cd "$RT" && git init -q --template= .
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\n' > .memory-tree.conf
  mkdir -p memory/backlog memory/project memory/builds/tDone/spec
  printf '# r\n' > memory/README.md
  printf '# ARCH backlog\n' > memory/backlog/ARCH.md
  printf '# stale-header-waiver.txt -- EMPTY is the expected state; the file must exist.\n' > memory/project/stale-header-waiver.txt
  for r in legacy-files.txt curation-debt.txt unarmed-branches.txt method-carriers.txt; do : > "memory/project/$r"; done
  printf -- '---\nslug: tDone\nnode: a\nopened: 2026-08-25\nstreams: architecture\nroster: ARCH\nids: ARCH-tDone-1\n---\n\n# tDone\n' > memory/builds/tDone/README.md
  printf '# ARCH-tDone-1 — a landed unit\n\n**Status:** CLOSED · rev-1 · 2026-08-25 · node a · Tier-1 · base 0123abcd · streams architecture\n\n## 2. Scope (IN)\n\n- **S1** — retire the `shard_arity` pin.\n\n## 8. Open questions\n\nnone\n\n## 9. Revision log\n\n- rev-1 · 2026-08-25 · initial draft.\n' \
    > memory/builds/tDone/spec/2026-08-25-spec-tDone-1.md
  git add -A && "$_PY" "$HERE/gen_build_index.py" --write >/dev/null 2>&1; git add -A
  git commit -q -m readersclosed --no-verify )
out=$(cd "$RT" && bash "$SCRIPT" 2>/dev/null; echo "exit=$?")
hit  'memory-hygiene: the §2 reader-inventory arm, check 25, graded NO spec — no spec in check 12'\''s selection is LIVE by its test, a status header that is not CLOSED|WONTDO.'
cnot 25 'tDone'
hitl 'exit=0'
out=$_out25
# ---- end of TOOL-dGatedProse-1's check-25 arms.
printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nSTREAMS_CUTOFF="2026-08-05"\n' > .memory-tree.conf

# ---- the legacy grandfather, BOTH STATES. Silence alone proves nothing here: an unwidened selector
# ---- is silent for exactly the same file. Listed -> silent; the line removed -> the same file reds.
n=$((n+1))
printf '# legacy\n%s\t1\tabcdef12\tseeded\n' "$D/spec/units/scratch-notes.md" > memory/project/legacy-files.txt
git add -A >/dev/null 2>&1; git commit -q -m legacy --no-verify
outl=$(bash "$SCRIPT" 2>/dev/null)
awk '/^HYGIENE check 5 FAILED/{g=1} g&&/^HYGIENE check [0-9]+ FAILED/&&!/check 5 FAILED/{g=0} g' <<<"$outl" \
  | grep -qF "$D/spec/units/scratch-notes.md" \
  && { echo "FAIL a legacy-listed nested file still reds check 5"; st=1; }
n=$((n+1))
printf '# legacy\n' > memory/project/legacy-files.txt
git add -A >/dev/null 2>&1; git commit -q -m unlegacy --no-verify
outu=$(bash "$SCRIPT" 2>/dev/null)
awk '/^HYGIENE check 5 FAILED/{g=1} g&&/^HYGIENE check [0-9]+ FAILED/&&!/check 5 FAILED/{g=0} g' <<<"$outu" \
  | grep -qF "$D/spec/units/scratch-notes.md" \
  || { echo "FAIL removing the legacy line did not make the nested file red again"; st=1; }

# ---- the GRANDFATHER lists' stale-line guards, both of them. A list naming a path git no longer
# ---- tracks is a permanent silent exemption — the exempted file is gone, so nothing ever reds and
# ---- nothing ever says why. Each list gets a dead line AND a live one in the same run: the live one
# ---- must stay unreported, or the guard is merely "the list is non-empty".
n=$((n+1))
printf '# legacy\n%s\t1\tabcdef12\tseeded\nmemory/project/gone-forever.md\t1\tabcdef12\tseeded\n' "$D/spec/units/scratch-notes.md" > memory/project/legacy-files.txt
printf '# debt\nmemory/backlog/ARCH.md\t1\tabcdef12\tseeded\nmemory/project/also-gone.md\t1\tabcdef12\tseeded\n' > memory/project/curation-debt.txt
git add -A >/dev/null 2>&1; git commit -q -m stale --no-verify
outst=$(bash "$SCRIPT" 2>/dev/null)
grep -qF 'legacy-files.txt lists paths that no longer exist (stale-line guard)' <<<"$outst" \
  || { echo "FAIL the legacy-files stale-line guard did not fire on a dead entry"; st=1; }
n=$((n+1))
grep -qF 'memory/project/gone-forever.md' <<<"$outst" \
  || { echo "FAIL the legacy-files stale-line guard did not name the dead entry"; st=1; }
n=$((n+1))
grep -qF 'curation-debt.txt lists paths that no longer exist (stale-line guard)' <<<"$outst" \
  || { echo "FAIL the curation-debt stale-line guard did not fire on a dead entry"; st=1; }
n=$((n+1))
grep -qF 'memory/project/also-gone.md' <<<"$outst" \
  || { echo "FAIL the curation-debt stale-line guard did not name the dead entry"; st=1; }
# the LIVE debt entry is exempted, not reported: it is the over-cap arm's own file, and check 6
# branch 1 must now stay silent about it. That is the grandfather working and the guard not
# over-firing, in one assertion.
n=$((n+1))
cblock "$outst" 6 \
  | grep -qF 'memory/backlog/ARCH.md (' \
  && { echo "FAIL a curation-debt-listed file was still capped by check 6"; st=1; }
# ---- the curation-debt STALE-ENTRY guard (TOOL-cGradedDebt-1), which is a DIFFERENT question from
# ---- the stale-LINE guard above: that one asks whether the path still exists, this one whether the
# ---- row still hides anything.
# ---- TWO subjects, because a guard with only a positive is indistinguishable from "the registry is
# ---- non-empty". `tRunOk/README.md` is tracked, in the index set, and compliant on all three, so
# ---- listing it buys nothing and must RED. `tRunBig/RUN.LANDED.b2c3d4e5.md` is the file check 6
# ---- already names three hundred lines up (`chit 6`), so listing it buys a real silence and must
# ---- NOT be named. The LIVE `RUN.md` cannot serve here since TOOL-cMendedVintage-13: it is outside
# ---- all three checks, so a row naming it would earn nothing and be the OTHER subject.
# ---- NEITHER subject is `ARCH.md`, deliberately: the assertion above it grades that check 6 stays
# ---- SILENT on a listed ARCH.md, which is equally true of a file earning nothing, so resting this
# ---- arm on it would rest it on a property that arm never established. Measured: it earns none.
n=$((n+1))
printf '# debt\nmemory/builds/tRunBig/RUN.LANDED.b2c3d4e5.md\t1\tabcdef12\tseeded\nmemory/builds/tRunOk/README.md\t1\tabcdef12\tseeded\n' > memory/project/curation-debt.txt
git add -A >/dev/null 2>&1; git commit -q -m stalerow --no-verify
outsr=$(bash "$SCRIPT" 2>/dev/null)
# THE WHOLE LITERAL SIGNATURE, not a readable prefix. `check-arms.py` reads a branch's signature up
# to its first interpolation, and a prefix leaves the branch UNARMED — which reds the `harness arms`
# leg rather than this suite, so the suite would have looked fine while the bar did not.
grep -qF 'curation-debt.txt lists paths that now pass checks 6, 7 and 8 unwaived, so the row hides nothing and the registry has stopped shrinking — delete the row rather than re-justifying it:' <<<"$outsr" \
  || { echo "FAIL the curation-debt stale-ENTRY guard did not fire on a row that hides nothing"; st=1; }
n=$((n+1))
cblock "$outsr" 6 | grep -qF 'memory/builds/tRunOk/README.md' \
  || { echo "FAIL the curation-debt stale-ENTRY guard did not name the row that hides nothing"; st=1; }
n=$((n+1))
cblock "$outsr" 6 | grep -qF 'memory/builds/tRunBig/RUN.LANDED.b2c3d4e5.md' \
  && { echo "FAIL the stale-ENTRY guard named a row that is still earning its listing"; st=1; }
# the PER-ROW report names what the EARNING row earns, which is the half that makes an over-wide
# waiver visible: this row is waived from three checks and buys one.
n=$((n+1))
# BOTH HALVES, and the denominator is the half that shipped wrong. A RETIRED run record is in check
# 6's population, exempt from 7 by `ex7`, and structurally outside 8 — so its applicable set is `6`
# ALONE, and this row's waiver is exactly as wide as its fault. A constant `6 7 8` denominator
# reported it as two checks over-wide, which inverts the signal the report exists to send.
grep -qF 'memory-hygiene: curation-debt.txt — memory/builds/tRunBig/RUN.LANDED.b2c3d4e5.md earns check(s) 6 of the 6 it is waived from' <<<"$outsr" \
  || { echo "FAIL the curation-debt per-row report did not name what the earning row earns, over its APPLICABLE checks"; st=1
       printf '%s\n' "$outsr" | grep -F 'memory-hygiene: curation-debt.txt' | sed 's/^/     DUMP /'; }
# the GRADED-ROW population of check 8. `pop_guard` counts shard FILES, so a waiver over most of the
# rows reported green and printed no number at all; this is the liveness half.
n=$((n+1))
grep -qE '^memory-hygiene: check 8 graded [1-9][0-9]* backlog row\(s\) across [1-9][0-9]* shard\(s\)$' <<<"$outsr" \
  || { echo "FAIL check 8 did not report its graded-row population"; st=1; }
n=$((n+1))
grep -qF '#rows ' <<<"$outsr" \
  && { echo "FAIL check 8's row-count sentinel leaked into the findings"; st=1; }
# ---- TWO ABSENCES, AND NEITHER IS THE STALE-ENTRY GUARD'S QUESTION (TOOL-cGradedDebt-5, from the
# ---- round-1 review's L1). A path still in the INDEX but gone from the WORKTREE records nothing —
# ---- `index_set` and `files8` both end on `[ -f "$f" ]` — so without the worktree test it reads as
# ---- compliant and the guard prints "delete the row" at a waiver that is still load-bearing the
# ---- moment the file returns. This pair is the ONLY thing separating "the row hides nothing" from
# ---- "the file is not there to hide anything", which is the whole distinction the guard rests on.
# ---- The stale-LINE guard must stay silent too: the path IS still tracked, so neither guard owns
# ---- this state and a run that names it under either one is naming the wrong defect.
n=$((n+1))
printf '# debt\nmemory/builds/tRunBig/RUN.LANDED.b2c3d4e5.md\t1\tabcdef12\tseeded\n' > memory/project/curation-debt.txt
git add -A >/dev/null 2>&1; git commit -q -m debtworktree --no-verify
rm memory/builds/tRunBig/RUN.LANDED.b2c3d4e5.md      # NOT `git rm` — still in the index
outwt=$(bash "$SCRIPT" 2>/dev/null)
grep -qF 'curation-debt.txt lists paths that now pass checks 6, 7 and 8 unwaived' <<<"$outwt" \
  && { echo "FAIL the stale-ENTRY guard fired on a listed path that is merely ABSENT from the worktree, so its remedy would drain a load-bearing row"; st=1; }
n=$((n+1))
grep -qF 'curation-debt.txt lists paths that no longer exist' <<<"$outwt" \
  && { echo "FAIL the stale-LINE guard fired on a listed path git still tracks"; st=1; }
git checkout -q -- memory/builds/tRunBig/RUN.LANDED.b2c3d4e5.md
printf '# legacy\n' > memory/project/legacy-files.txt
printf '# debt\n' > memory/project/curation-debt.txt
git add -A >/dev/null 2>&1; git commit -q -m unstale --no-verify

# ---- the EMPTY-POPULATION guard, in two scratch trees, because it has to tell two states apart.
#
# (a) A HALF-MIGRATED tree: the files exist, at the PRE-flatten paths. Every flat selector matches
#     nothing, prints nothing, and is indistinguishable from a passing check. This is the state the
#     guard exists for, and the state a mis-segmented selector would produce on a correct tree.
H=$TMP/halfmigrated
mkdir -p "$H/memory/project" "$H/memory/architecture/project" "$H/memory/architecture/builds/2026-08-01-ARCH-tOld/spec"
( cd "$H" && git init -q --template= .
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\n' > .memory-tree.conf
  printf '# r\n' > memory/README.md
  printf '# old\n' > memory/architecture/builds/2026-08-01-ARCH-tOld/spec/2026-08-01-spec-tOld-1.md
  printf '# b\n' > memory/architecture/BACKLOG.md
  # A registry at the PRE-flatten path. It is the PRECONDITION for check 3's guard and nothing else:
  # the un-segmented count asks "does a registry exist anywhere under the memory root?" and answers
  # yes, while the flat selector `memory/project/*.txt` matches none — which is exactly the
  # mis-segmented shape the guard exists to catch, and is silent without it.
  n=$((n+1))
  printf '# legacy\n' > memory/architecture/project/legacy-files.txt
  git add -A && git commit -q -m half --no-verify )
outh=$(cd "$H" && bash "$SCRIPT" 2>/dev/null); rch=$?
[ "$rch" = 0 ] && { echo "FAIL a half-migrated tree exited 0 — every flat selector matched nothing and the gate was green"; st=1; }
n=$((n+1))
grep -qF 'HYGIENE FAILED — a check selected an EMPTY population. An empty selection prints nothing,' <<<"$outh" || { echo "FAIL no empty-population report on a half-migrated tree"; st=1; }
n=$((n+1))
for c in 3 4 5 8 12; do
  grep -qE "^    check $c: " <<<"$outh" || { echo "FAIL check $c did not report its empty population on a half-migrated tree"; st=1; }
done
n=$((n+1))
grep -qF 'the selector is mis-segmented' <<<"$outh" || { echo "FAIL the empty-population report does not name the cause"; st=1; }
#
# (a2) CHECK 6's OWN mis-segmentation — TOOL-dRetiredFork-1, absorbed from adopter nc `nc carve-out
#      5/20`. Index-class files EXIST (a guide, at a pre-flatten path) while every flat selector
#      `index_set` reads matches nothing, so check 6 walked an empty set, printed nothing and was
#      indistinguishable from a clean tree. Eight sibling checks already carried this guard; 6 did
#      not. The PRECONDITION is what separates this from the scaffolder case in (b): there, no
#      index-class file exists anywhere and silence is correct.
S6=$TMP/missegmented6
mkdir -p "$S6/memory/architecture/guides"
( cd "$S6" && git init -q --template= .
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\n' > .memory-tree.conf
  printf '# a guide, at the PRE-flatten path the flat selector does not reach\n' > memory/architecture/guides/METHOD.md
  git add -A && git commit -q -m missegmented6 --no-verify )
out6=$(cd "$S6" && bash "$SCRIPT" 2>/dev/null); rc6=$?
n=$((n+1))
grep -qE "^    check 6: " <<<"$out6" || { echo "FAIL check 6 did not report its empty population on a mis-segmented tree"; st=1; }
n=$((n+1))
grep -qF 'the selector is mis-segmented' <<<"$out6" || { echo "FAIL check 6's report does not name the cause"; st=1; }
n=$((n+1))
[ "$rc6" = 0 ] && { echo "FAIL a tree whose check-6 selector is mis-segmented exited 0"; st=1; }
#
# (b) A FRESHLY SCAFFOLDED tree: no builds at all, nothing mis-segmented. The guard MUST stay quiet,
#     or `adopt --scaffold` hands every new adopter a red tree on its first run. The precondition is
#     what separates this case from (a), and without this arm the guard's first draft did exactly
#     that — measured, not imagined.
Y=$TMP/young
mkdir -p "$Y/memory/project" "$Y/memory/backlog"
( cd "$Y" && git init -q --template= .
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\n' > .memory-tree.conf
  printf '# r\n' > memory/README.md
  printf '# ARCH backlog\n' > memory/backlog/ARCH.md
  # THE REGISTRIES THE GENERATOR REFUSES TO RUN WITHOUT. This fixture is hand-built and stands
  # in for the scaffolder's output, so every registry the scaffolder gains has to be added here
  # too -- and when `stale-header-waiver.txt` landed, it was not. The arm then failed for the one
  # reason it exists to rule out: a freshly scaffolded tree that is not clean. A replica is a
  # second answer to a question the adopter already answers, and this is the copy that rots.
  # TOOL-dRetiredFork-31: the arm should INVOKE the scaffolder rather than reproduce it, which
  # is the only version of it that can ever catch this class.
  printf '# stale-header-waiver.txt -- EMPTY is the expected state; the file must exist.\n' > memory/project/stale-header-waiver.txt
  # the generator reads `git ls-files`, so stage first, render, then stage the render — the same
  # order `adopt-memory-tree.sh --scaffold` uses, because this arm is standing in for its output
  n=$((n+1))
  git add -A && "$_PY" "$HERE/gen_build_index.py" --write >/dev/null && git add -A
  git commit -q -m young --no-verify )
outy=$(cd "$Y" && bash "$SCRIPT" 2>/dev/null); rcy=$?
grep -qF 'selected an EMPTY population' <<<"$outy" \
  && { echo "FAIL a freshly scaffolded tree tripped the empty-population guard"; st=1; }
# This rc=0 is also the arm for "a tree with no RUN.md anywhere is green and silent" (kit 2.3): the
# run-state file is OPTIONAL, and a whitelist entry that quietly became a requirement would red here
# and in the scaffolder arm below. RUN.md joins no pop_guard population, deliberately — a young tree
# has no run to record, so there is no precondition that could make its absence a mis-segmentation.
n=$((n+1))
[ "$rcy" = 0 ] || { echo "FAIL a freshly scaffolded tree is not clean (rc=$rcy):"; printf '%s\n' "$outy" | sed 's/^/      /'; st=1; }
# TOOL-aRepatriatedFork-9 S6: check 20's capture reaches the operator on a GREEN run. This tree
# seeds no `live-rows` population (registered unseeded, TOOL-dWitnessedBar-17 S2), so row_grammar.py
# announces the unarmed shard inside its green output, and a gate that printed the capture only on
# failure turned that announcement back into silence.
n=$((n+1))
grep -qF 'row-grammar: NOT MEASURED — memory/backlog/ARCH.md: ' <<<"$outy" \
  || { echo "FAIL a green check 20 run swallowed its NOT MEASURED line, so an unarmed live-row population is silent again"; st=1; }
# TOOL-aWitnessedCrash-1: the crash witness. A copy of this kit runs `--only 1` over the young tree
# above, with the shipped defect's own shape injected at the tail, outside every check block: an
# unset map's count, which bash 5.3 reports under `set -u` and runs on past with exit 0. The
# uninjected copy exiting 0 pins the red to the injection. `--only 1` because a full run of a copied
# kit reds check 9 on this tree (its render differs from another directory); the --offenders row is
# read by exact match, so check 9's rows there are not graded.
_wc_k=$TMP/wcrash; mkdir -p "$_wc_k"; cp -r "$HERE"/. "$_wc_k"/
_wc_o=$(cd "$Y" && bash "$_wc_k/check-memory-hygiene.sh" --only 1 2>/dev/null); _wc_rc=$?
n=$((n+1)); [ "$_wc_rc" = 0 ] || { echo "FAIL the uninjected kit copy, --only 1 over the young tree, exited $_wc_rc, not 0"; st=1; }
sed -i 's/^# --- empty-population report/declare -A __wc_probe\n: "${#__wc_probe[@]}"\n&/' "$_wc_k/check-memory-hygiene.sh"
n=$((n+1)); [ "$(grep -c '__wc_probe' "$_wc_k/check-memory-hygiene.sh")" = 2 ] || { echo "FAIL the crash-witness injection did not land as exactly two lines"; st=1; }
_wc_o=$(cd "$Y" && bash "$_wc_k/check-memory-hygiene.sh" --only 1 2>"$TMP/wcrash.err"); _wc_rc=$?
n=$((n+1)); [ "$_wc_rc" = 1 ] || { echo "FAIL a bash runtime error the engine ran past exited $_wc_rc, not 1"; st=1; }
n=$((n+1)); grep -qF "HYGIENE FAILED — bash reported a runtime error on this engine's stderr, so a check may have stopped part-way and its silence is not a pass" <<<"$_wc_o" || { echo "FAIL a bash runtime error the engine ran past printed no HYGIENE FAILED line"; st=1; }
n=$((n+1)); grep -qF '__wc_probe: unbound variable' "$TMP/wcrash.err" || { echo "FAIL the crash witness did not replay the engine's stderr at exit"; st=1; }
_wc_o=$(cd "$Y" && bash "$_wc_k/check-memory-hygiene.sh" --offenders 2>/dev/null 3>&1)
n=$((n+1)); grep -qxF "check crash	check-memory-hygiene.sh: __wc_probe: unbound variable" <<<"$_wc_o" || { echo "FAIL --offenders did not key the bash runtime error as one check crash row without its path or line"; st=1; }
# TOOL-aGraftedHelix-3 S7: checks 17-19's capture reaches the operator on a GREEN run too. A young tree
# holding one invariant whose decision resolves and whose guard is a leg name, with LEG_MANIFEST
# undeclared: gotchas.py announces the guard NOT resolved at exit 0, and an engine that printed the
# capture only on failure turned that announcement back into silence. WHAT THIS DOES NOT CHECK: the
# announcement's wording, which gotchas.py's own self-test owns; only that the green run shows it.
YI=$TMP/young-invariant
mkdir -p "$YI/memory/project" "$YI/memory/backlog" "$YI/memory/gotchas" "$YI/bin"
( cd "$YI" && git init -q --template= .
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\n' > .memory-tree.conf
  printf '# r\n' > memory/README.md
  printf '# ARCH backlog\n' > memory/backlog/ARCH.md
  printf '# stale-header-waiver.txt -- EMPTY is the expected state; the file must exist.\n' > memory/project/stale-header-waiver.txt
  printf '# d\n\n- ARCH-tYoung-1 · a ruling the invariant cites\n' > memory/DECISIONS.md
  printf '#!/usr/bin/env bash\n' > bin/young-gate.sh
  printf -- '---\nname: young-invariant\ndescription: a fixture invariant\nkind: invariant\ndecision: ARCH-tYoung-1\n---\n\n## Looks wrong\nIt looks wrong in `bin/young-gate.sh`.\n\n## Actually\nIt is the ruling.\n\n## Do\nKeep it.\n\n## Do not\nChange it.\n\n## Guarded by\n`young leg`\n' \
    > memory/gotchas/young-invariant.md
  git add -A && "$_PY" "$HERE/gen_build_index.py" --write >/dev/null && "$_PY" "$HERE/gotchas.py" --write >/dev/null && git add -A
  git commit -q -m young-invariant --no-verify )
outyi=$(cd "$YI" && bash "$SCRIPT" 2>/dev/null); rcyi=$?
n=$((n+1))
[ "$rcyi" = 0 ] && grep -qF 'gotchas: memory/gotchas/young-invariant.md guard `young leg` NOT resolved — LEG_MANIFEST is blank' <<<"$outyi" \
  || { echo "FAIL a green checks 17-19 run swallowed gotchas.py's NOT resolved line (rc=$rcyi), so an unresolvable invariant guard is silent again"; st=1; }

# ---- (c) A tree carrying a .codebase-map.conf. This is the ONLY place check 7's MAP_SUB branch is
# ----     reachable: every tree above writes no such conf, so `MAP_SUB` is empty throughout and the
# ----     branch that rebuilt the exemption expression was dormant in this whole file. It went live
# ----     the day this repo adopted codebase-map, and the rebuild had dropped the `guides/`
# ----     alternative — a LOOSENING, which nothing here could have seen: every guide silently
# ----     entered the entry-budget population and the gate stayed green. Three over-cap rows, one
# ----     per exemption state, so the arm cannot be satisfied by a check 7 that reports nothing.
n=$((n+1))
G=$TMP/mapped
mkdir -p "$G/memory/project" "$G/memory/guides" "$G/memory/map/features" "$G/memory/backlog"
( cd "$G" && git init -q --template= .
  # ---- The two cap keys are declared APART here, and that is PART OF THE ARMS rather than setup.
  # ---- Both SHIP at 20,480, so a fixture declaring neither makes the row and dossier bounds ONE
  # ---- number, the band between them empty, and the dossier arm satisfiable by an engine carrying no
  # ---- dossier branch at all. Do not "simplify" these two settings away.
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nINDEX_CAP_BYTES="61440"\nINDEX_CAP_LINES="0"\nDOSSIER_CAP_BYTES="20480"\n' > .memory-tree.conf
  printf 'MAP_ROOT=memory/map\n' > .codebase-map.conf
  printf '# r\n' > memory/README.md
  printf '# ARCH backlog\n' > memory/backlog/ARCH.md
  printf '# stale-header-waiver.txt -- EMPTY is the expected state; the file must exist.\n' > memory/project/stale-header-waiver.txt
  printf '# legacy\n' > memory/project/legacy-files.txt
  L=$(printf 'x%.0s' $(seq 1 340))
  printf '# map index\n\n- %s\n' "$L" > memory/map/README.md          # NOT exempt      -> RED
  printf '# a guide\n\n- %s\n' "$L"  > memory/guides/tguide.md        # exempt (guides) -> silent
  printf '# a dossier\n\n- %s\n' "$L" > memory/map/features/tdoss.md  # exempt (map)    -> silent
  # ---- CHECK 6, the dossier class. ~31 KB sits BETWEEN DOSSIER_CAP_BYTES and INDEX_CAP_BYTES, so
  # ---- this pair is the only observation that tells a dossier class from a row class under a larger
  # ---- bound: the dossier is NAMED and a row document of the SAME SIZE is SILENT. Either one alone
  # ---- is satisfied by an engine with no dossier branch.
  BB=$(printf 'b%.0s' $(seq 1 120))
  { printf '# fat dossier\n'; i=1; while [ "$i" -le 250 ]; do printf -- '- %s\n' "$BB"; i=$((i+1)); done; } \
    > memory/map/features/tfat.md                                    # ~31 KB > 20480 -> RED on 6
  { printf '# fat rows\n'; i=1; while [ "$i" -le 250 ]; do printf -- '- %s\n' "$BB"; i=$((i+1)); done; } \
    > memory/backlog/ZFAT.md                                         # ~31 KB < 61440 -> silent on 6
  git add -A && "$_PY" "$HERE/gen_build_index.py" --write >/dev/null && git add -A
  git commit -q -m mapped --no-verify )
outm=$(cd "$G" && bash "$SCRIPT" 2>/dev/null)
cblock "$outm" 7 | grep -qF 'memory/map/README.md:' \
  || { echo "FAIL check 7 did not report the over-cap row in the map index, which carries no exemption"; st=1; }
n=$((n+1))
cblock "$outm" 7 | grep -qF 'memory/guides/tguide.md' \
  && { echo "FAIL check 7 reported a guide's over-cap row — the MAP_SUB branch dropped the guides/ exemption again"; st=1; }
n=$((n+1))
cblock "$outm" 7 | grep -qF 'memory/map/features/tdoss.md' \
  && { echo "FAIL check 7 reported a codebase-map dossier's over-cap row — dossiers are detail files"; st=1; }
# ---- CHECK 6, THE DOSSIER CLASS (TOOL-aRelaxedShard-1). The pair, and only the pair, discriminates.
n=$((n+1))
cblock "$outm" 6 | grep -qF 'memory/map/features/tfat.md' \
  || { echo "FAIL check 6 did not name a dossier over DOSSIER_CAP_BYTES — the dossier class is not applied"; st=1; }
n=$((n+1))
cblock "$outm" 6 | grep -qF 'memory/backlog/ZFAT.md' \
  && { echo "FAIL check 6 named a row document at the SAME size as the over-cap dossier — the dossier bound leaked onto the row class, which is what an unguarded MAP_SUB prefix does"; st=1; }
# ---- ...and the message for a dossier carries no line figure, because the class has no line bound.
n=$((n+1))
cblock "$outm" 6 | grep -qF '; no line cap for this class' \
  || { echo "FAIL a dossier finding did not carry the no-line-cap message shape"; st=1; }

# ---- (c2) THE EMPTINESS GUARD, in a tree with NO codebase map. `index(f, "")` is 1 for EVERY string,
# ----      so an unguarded dossier selector resolves to a bare prefix and hands the DOSSIER bound to
# ----      the whole tree — silently undoing the row cap. Asserting mere silence in a no-map tree
# ----      proves nothing: without a .codebase-map.conf no dossier path is in check 6's population at
# ----      all, so silence comes from index_set membership one layer ABOVE the branch under test. The
# ----      discriminating form is a ROW document sized BETWEEN the two declared bounds: correct under
# ----      the guard, RED under the degenerate selector.
n=$((n+1))
NG=$TMP/nomap
mkdir -p "$NG/memory/project" "$NG/memory/backlog"
( cd "$NG" && git init -q --template= .
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nINDEX_CAP_BYTES="61440"\nINDEX_CAP_LINES="0"\nDOSSIER_CAP_BYTES="20480"\n' > .memory-tree.conf
  printf '# r\n' > memory/README.md
  printf '# legacy\n' > memory/project/legacy-files.txt
  NB=$(printf 'n%.0s' $(seq 1 120))
  { printf '# fat rows\n'; i=1; while [ "$i" -le 250 ]; do printf -- '- %s\n' "$NB"; i=$((i+1)); done; } \
    > memory/backlog/ARCH.md                                         # ~31 KB: over the dossier bound, under the row bound
  git add -A && git commit -q -m nomap --no-verify )
outn=$(cd "$NG" && bash "$SCRIPT" 2>/dev/null)
cblock "$outn" 6 | grep -qF 'memory/backlog/ARCH.md' \
  && { echo "FAIL check 6 applied the DOSSIER bound to a row document in a tree with no codebase map — the dossier selector is missing its emptiness guard"; st=1; }

# ---- (d) THE RUN.md ANCHOR BAN (kit 2.3), in its OWN tree because `armed()` in corpus_ids.py turns
# ----     checks 13-15 off outright when both waiver homes are absent, and the main fixture writes neither.
# ----     Measured before writing this: on that tree `def_builds` held BOTH slugs and `--check`
# ----     still returned 0 — an arm placed there would have passed against a disabled check.
# ----
# ----     A dash row inside a build folder ANCHORS its id (`- <id> ·` is one of the four anchor
# ----     shapes), so a run-state file opening a parked entry that way makes its own build a second
# ----     claimant of an id another build defines. That is why the authored region cites ids inline
# ----     in PROSE. tRunOk is the control and cites the SAME id that way, so the arm cannot be
# ----     satisfied by a check 13 that merely said something.
# ---- (d2) ROTATION AND CORPUS MEMBERSHIP (TOOL-aRelaxedShard-4, settling TOOL-aRelaxedShard-1 F4).
# ----      cSteadyMetronome recorded that rotating a backlog shard to `archive/` ORPHANS every id the
# ----      moved rows defined, and a rotation was reverted on that report. Rotation between two
# ----      TRACKED paths cannot do that: check 14 is `cites` minus `defs`, a backlog row defines AND
# ----      cites its own id on one line, and `corpus_ids.py` walks `git ls-files` with no `archive/`
# ----      exclusion. Measured on the live corpus, 83 ids are defined only under `archive/` and none
# ----      is an orphan. So an arm that rotates and asserts zero orphans is green by ARITHMETIC.
# ----
# ----      The axis that CAN fail is corpus MEMBERSHIP. `git ls-files` is the corpus, so an archive
# ----      that exists on disk but is not staged contributes no definitions while the live shard's
# ----      copy is already gone — and the citations survive, because the moved ids are cited from
# ----      outside the archive. Both states are built here from the SAME rotation, so the pair
# ----      isolates membership rather than the move.
A=$TMP/rotarchive
mkdir -p "$A/memory/builds/tRot/spec" "$A/memory/archive" "$A/memory/backlog" "$A/memory/project"
( cd "$A" && git init -q --template= .
  # DEPL is declared and has NO live shard, deliberately: the archive below is named for it, so its
  # stem resolves to ZERO live indexes. That branch is the one whose `continue` made check 10 inert
  # for every backlog archive, and until this fixture existed it shipped unobserved.
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH deployer:DEPL"\n' > .memory-tree.conf
  # The two waiver homes, empty, arm checks 13-15 as the two zero pins did (TOOL-dWitnessedBar-17 S4).
  : > memory/project/id-orphan-waiver.txt; : > memory/project/corpus-path-unresolved.txt
  # The PRESENT-tense citation of the moved id. Check 14 grades present-tense files only
  # (TOOL-aRepatriatedFork-39), so the spec's citation below alone would leave the unstaged-archive
  # arm with no citation to orphan and it would pass by finding nothing.
  printf '# r\n\nThe rotated row ARCH-tMoved-1 is cited from here.\n' > memory/README.md
  printf '# legacy\n' > memory/project/legacy-files.txt
  printf -- '---\nslug: tRot\nnode: a\nopened: 2026-08-01\nstreams: architecture\nroster: ARCH\nids: ARCH-tRot-1\n---\n\n# tRot\n' > memory/builds/tRot/README.md
  printf '# ARCH-tRot-1 — the owning unit\n\nIt cites ARCH-tMoved-1 in prose, so the moved id is CITED from outside the archive.\n' > memory/builds/tRot/spec/2026-08-01-spec-tRot-1.md
  # The live shard AFTER the rotation: the moved row is gone from here in both states below.
  # THE ROTATION NOTE SITS ON LINE 4, DELIBERATELY. A `head -3` window cannot see it, so the green
  # control below can only be satisfied by the widened preamble window — which is the whole of what
  # this build changed about that window, and was previously asserted by nothing. The dogfood shard
  # carries its own notes on lines 4 and 5 for the same reason: two rotations plus a preamble line.
  printf '# ARCH backlog\n\n> Mutable. Each row leads with one status token.\n> Rotated 2026-08-01 to [../archive/ARCH.2026-08-01.md](../archive/ARCH.2026-08-01.md).\n> Rotated 2026-08-02 to [../archive/ARCH.2026-08-02b.md](../archive/ARCH.2026-08-02b.md).\n\n- ARCH-tRot-1 · OPEN · the owning unit\n' > memory/backlog/ARCH.md
  printf '# rotated\n\n- ARCH-tMoved-1 · CLOSED · the moved row, which DEFINES its own id on this line\n' > memory/archive/ARCH.2026-08-01.md
  # CHECK 10 rides this tree, because it is the only fixture with a rotated BACKLOG shard — the case
  # the shipped check could not reach at all. ARCH.2026-08-01.md is named in the shard's preamble
  # (line 3) and is the GREEN control; this second archive is named nowhere and is the RED. Before
  # the basename resolution both were invisible: the stem projected onto memory/ARCH.md, which does
  # not exist, and the `[ -f ]` guard skipped them. The RED arm is what fails without the fix; the
  # green control is what fails if the fix over-reaches and reds a shard that DID announce its cut.
  printf '# rotated, and announced by nobody\n' > memory/archive/ARCH.2026-08-03.md
  # A SAME-DAY DISAMBIGUATED name, announced on line 5. Without it the `[a-z0-9]*` in both readers'
  # patterns is dead weight that can be deleted with every arm still green.
  printf '# rotated, second of its day\n' > memory/archive/ARCH.2026-08-02b.md
  printf '# rotated from a family with no live shard\n' > memory/archive/DEPL.2026-08-04.md
  git add -A && "$_PY" "$HERE/gen_build_index.py" --write >/dev/null 2>&1; git add -A
  git commit -q -m rotated --no-verify )
outa=$(cd "$A" && bash "$SCRIPT" 2>/dev/null)
n=$((n+1))
# NOT cblock: check 14 emits a one-line `HYGIENE check 14: id ... is cited but never defined`,
# and cblock keys on the `HYGIENE check <n> FAILED` block header, so it returns nothing here and
# BOTH arms would pass by finding nothing. Measured before trusting either direction.
grep -qF 'ARCH-tMoved-1' <<<"$outa" \
  && { echo "FAIL check 14 called a rotated-and-STAGED id an orphan — rotation between two tracked paths cannot orphan anything, so this is the arithmetic going wrong"; st=1; }
n=$((n+1))
grep -qF 'memory/archive/ARCH.2026-08-03.md' <<<"$outa" \
  || { echo "FAIL check 10 did not reach a rotated BACKLOG archive — its live index is memory/backlog/ARCH.md, one level below the memory root, and resolving the stem at the root skips it in silence"; st=1; }
n=$((n+1))
grep -qF 'memory/archive/ARCH.2026-08-01.md' <<<"$outa" \
  && { echo "FAIL check 10 red an archive its shard DOES announce — memory/backlog/ARCH.md names it on LINE 4, which only the widened preamble window reaches; a head -3 window or an over-reaching resolution fails here"; st=1; }
n=$((n+1))
grep -qF 'memory/archive/ARCH.2026-08-02b.md' <<<"$outa" \
  && { echo "FAIL check 10 red a SAME-DAY DISAMBIGUATED archive its shard announces on line 5 — either the [a-z0-9]* suffix left the filename anchor or the preamble window is short"; st=1; }
# ---- the MISSING-HOME branch, which is the one whose `continue` made this check inert. An archive
# ---- whose stem's declared home is not tracked must be NAMED, and the message must say so, because
# ---- "skipped in silence" and "referenced" printed the same nothing before. The text moved from
# ---- "resolves to 0 live index(es)" when the resolution became the declared home
# ---- (TOOL-dHomedResolver-1); the `homed` block below asserts the home path itself.
n=$((n+1))
grep -qF "declares its live index at memory/backlog/DEPL.md, which is not tracked" <<<"$outa" \
  || { echo "FAIL check 10 SKIPPED an archive whose declared home is not tracked instead of naming it — that silent \`continue\` is exactly how this check graded 1 of 4 archives for a month"; st=1; }
n=$((n+1))
grep -qF 'memory/archive/DEPL.2026-08-04.md' <<<"$outa" \
  || { echo "FAIL check 10's zero-resolution finding does not name the archive it is about"; st=1; }
# ---- ...and now the SAME rotation with the archive unstaged. This is the state cSteadyMetronome saw.
n=$((n+1))
( cd "$A" && git rm -q --cached memory/archive/ARCH.2026-08-01.md >/dev/null 2>&1 \
    && git commit -q -m "archive present but untracked" --no-verify )
outb=$(cd "$A" && bash "$SCRIPT" 2>/dev/null)
grep -qF 'ARCH-tMoved-1' <<<"$outb" \
  || { echo "FAIL check 14 did NOT flag a rotated id whose archive is present-but-unstaged — the corpus is git ls-files, so that id has no definition and this is the one state where rotation really does orphan"; st=1; }
# ---- TOOL-dHomedResolver-2: in the SAME half-staged state check 9's generator refuses, and the
# ---- refusal names the archive and the remedy. At 5a836bf0 it reported drift and offered
# ---- `--write`, which is the one act that renders the moved rows' absence into every README.
n=$((n+1))
c9b=$(cblock "$outb" 9)
{ grep -qF 'memory/archive/ARCH.2026-08-01.md' <<<"$c9b" && grep -qF 'git add' <<<"$c9b"; } \
  || { echo "FAIL check 9 did not name the unstaged archive and its remedy — a build index derived from git ls-files reads every moved row as deleted, and the generator must refuse rather than offer --write"; st=1; }

# ---- TOOL-dHomedResolver-1: check 10 resolves a stem at its DECLARED HOME, never by a basename
# ---- search. Found by adopter ic on 2026-10-09: two build-folder ledgers named DECISIONS.md made
# ---- the stem resolve to three live indexes, and check 10 blamed the ROTATION for a collision it
# ---- did not cause. Core renamed the ledgers to land. Any build file named after a stem did this.
# ----
# ---- One tree, three archives. The DECISIONS and ARCH archives are announced by their homes and
# ---- each has a NAMESAKE in a build folder: those two arms fail at 5a836bf0, where the search
# ---- counted the namesake. The DEPL archive's home is absent, and it is the POSITIVE control —
# ---- without a finding that MUST appear, "check 10 printed nothing about the other two" would
# ---- also be what a check that never ran prints.
HM=$TMP/homed
mkdir -p "$HM/memory/builds/tHome/spec" "$HM/memory/builds/tHome/build/ledger" "$HM/memory/archive" \
         "$HM/memory/backlog" "$HM/memory/project"
( cd "$HM" && git init -q . && git config user.email t@t.test && git config user.name t && git config core.autocrlf false
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH deployer:DEPL"\n' > .memory-tree.conf
  # The two waiver homes, empty, arm checks 13-15 as the two zero pins did (TOOL-dWitnessedBar-17 S4).
  : > memory/project/id-orphan-waiver.txt; : > memory/project/corpus-path-unresolved.txt
  printf '# r\n' > memory/README.md
  printf '# legacy\n' > memory/project/legacy-files.txt
  printf '# decisions\n\n> Rotated 2026-08-01 to [archive/DECISIONS.2026-08-01.md](archive/DECISIONS.2026-08-01.md).\n\n- ARCH-tHome-2 · a live decision\n' > memory/DECISIONS.md
  printf '# rotated\n\n- ARCH-tHome-3 · an archived decision\n' > memory/archive/DECISIONS.2026-08-01.md
  printf '# ARCH backlog\n\n> Rotated 2026-08-01 to [../archive/ARCH.2026-08-01.md](../archive/ARCH.2026-08-01.md).\n\n- ARCH-tHome-1 · OPEN · the owning unit\n' > memory/backlog/ARCH.md
  printf '# rotated\n\n- ARCH-tHome-4 · CLOSED · a moved row\n' > memory/archive/ARCH.2026-08-01.md
  printf '# rotated from a family whose declared home is not tracked\n' > memory/archive/DEPL.2026-08-04.md
  # THE NAMESAKES. Neither is an index and neither announces anything; both share a stem's name.
  printf '# a build ledger that happens to be called DECISIONS.md\n' > memory/builds/tHome/build/ledger/DECISIONS.md
  printf '# a build note that happens to be called after a family\n' > memory/builds/tHome/ARCH.md
  printf -- '---\nslug: tHome\nnode: a\nopened: 2026-08-01\nstreams: architecture\nroster: ARCH\nids: ARCH-tHome-1\n---\n\n# tHome\n' > memory/builds/tHome/README.md
  printf '# ARCH-tHome-1 — the owning unit\n\nbody\n' > memory/builds/tHome/spec/2026-08-01-spec-tHome-1.md
  git add -A && "$_PY" "$HERE/gen_build_index.py" --write >/dev/null 2>&1; git add -A
  git commit -q -m homed --no-verify )
outhm=$(cd "$HM" && bash "$SCRIPT" 2>/dev/null)
c10hm=$(cblock "$outhm" 10)
n=$((n+1))
grep -qF 'memory/archive/DECISIONS.2026-08-01.md' <<<"$c10hm" \
  && { echo "FAIL check 10 red a DECISIONS archive its root index announces, because a build-folder file named DECISIONS.md joined the resolution — the stem's home is memory/DECISIONS.md and nothing else"; st=1; }
n=$((n+1))
grep -qF 'memory/archive/ARCH.2026-08-01.md' <<<"$c10hm" \
  && { echo "FAIL check 10 red a family archive its shard announces, because a build-folder file named ARCH.md joined the resolution — the stem's home is memory/backlog/ARCH.md and nothing else"; st=1; }
n=$((n+1))
grep -qF 'memory/archive/DEPL.2026-08-04.md' <<<"$c10hm" \
  || { echo "FAIL check 10 did not name an archive whose declared home is not tracked — a missing home is a finding, never a continue, and this is also the arm that proves the block above ran"; st=1; }
n=$((n+1))
grep -qF 'memory/backlog/DEPL.md' <<<"$c10hm" \
  || { echo "FAIL check 10's missing-home finding does not name the home it expected, memory/backlog/DEPL.md"; st=1; }

R=$TMP/runanchor
mkdir -p "$R/memory/builds/tOwner/spec" "$R/memory/builds/tRunBig" "$R/memory/builds/tRunOk" \
         "$R/memory/backlog" "$R/memory/project"
( cd "$R" && git init -q --template= .
  # The two waiver homes, empty, are what ARM the unit (TOOL-dWitnessedBar-17 S4); an empty orphan
  # waiver is legal because every id below is defined.
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\n' > .memory-tree.conf
  : > memory/project/id-orphan-waiver.txt; : > memory/project/corpus-path-unresolved.txt
  printf '# r\n' > memory/README.md
  printf '# ARCH backlog\n' > memory/backlog/ARCH.md
  printf '# stale-header-waiver.txt -- EMPTY is the expected state; the file must exist.\n' > memory/project/stale-header-waiver.txt
  printf '# legacy\n' > memory/project/legacy-files.txt
  rr() { printf -- '---\nslug: %s\nnode: a\nopened: 2026-08-01\nstreams: architecture\nroster: ARCH\nids: ARCH-tOwner-1\n---\n\n# %s\n' "$1" "$1"; }
  n=$((n+1))
  rr tOwner > memory/builds/tOwner/README.md
  rr tRunBig > memory/builds/tRunBig/README.md
  rr tRunOk > memory/builds/tRunOk/README.md
  printf '# ARCH-tOwner-1 — the owning unit\n\nbody\n' > memory/builds/tOwner/spec/2026-08-01-spec-tOwner-1.md
  printf '# run\n\n- ARCH-tOwner-1 · parked: this dash row ANCHORS the id\n' > memory/builds/tRunBig/RUN.md
  printf '# run\n\nThe mandate names ARCH-tOwner-1 inline, in prose, so nothing anchors here.\n' > memory/builds/tRunOk/RUN.md
  git add -A && "$_PY" "$HERE/gen_build_index.py" --write >/dev/null 2>&1; git add -A
  git commit -q -m runanchor --no-verify )
outr=$(cd "$R" && bash "$SCRIPT" 2>/dev/null)
grep -qF 'check 13: id ARCH-tOwner-1 is claimed by 2 build folders' <<<"$outr" \
  || { echo "FAIL a RUN.md dash row did not make its build folder a second claimant of the id"; st=1; }
n=$((n+1))
grep -F 'check 13: id ARCH-tOwner-1' <<<"$outr" | grep -qF 'tRunBig' \
  || { echo "FAIL check 13 did not name the run-state file's build folder as a claimant"; st=1; }
n=$((n+1))
grep -F 'check 13: id ARCH-tOwner-1' <<<"$outr" | grep -qF 'tRunOk' \
  && { echo "FAIL check 13 named tRunOk, whose RUN.md cites the id INLINE IN PROSE — prose is not an anchor"; st=1; }

# ---- THE SCAFFOLDER, asserted against the GATE rather than against a second description of itself.
# ---- A hand-built imitation asserts what this file BELIEVES adopt-memory-tree.sh emits, and that
# ---- belief is the copy that drifts; the young-tree arm above is exactly that, and stays as the
# ---- control. Here the real script builds the fixture. Scaffolding a shape the gate rejects and
# ---- rejecting a shape the scaffolder writes are both red bars, and only running both catches either.
# ---- Three preconditions, because the scaffolder refuses three ways before it writes anything: a
# ---- git repo, a .memory-tree.conf (absent -> it copies the example and exits 1), and NO existing
# ---- memory/ (present -> exit 0 "already scaffolded" over an unwritten tree, which would be a green
# ---- rc proving nothing).
n=$((n+1))
A=$TMP/scaffolded
mkdir -p "$A"
( cd "$A" && git init -q --template= .
  # READINESS_ROWS is a `required_keys_render` key (TOOL-aJoinedCanon-9), so this stand-in conf
  # declares it exactly as a real adopter's does — theirs is seeded from .memory-tree.conf.example,
  # which ships the key. Without it the scaffolder REFUSES rather than rendering a §5 holding one
  # empty bullet, and that refusal is the reader-table behaviour rather than a fixture accident.
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nREADINESS_ROWS="security|risks|testing"\n' > .memory-tree.conf
  # `&&` to the scaffold, which it was not: the subshell's status came from the commit alone, so a
  # scaffolder that refused outright still reported "did not complete" as a PASS and the five
  # registry arms below carried the whole diagnosis. That cost two wrong diagnoses in this build.
  bash "$HERE/adopt-memory-tree.sh" --scaffold >/dev/null 2>&1 &&
  git add -A && git commit -q -m scaffolded --no-verify ) || { echo "FAIL adopt-memory-tree.sh --scaffold did not complete"; st=1; }
# The retired session machinery: five names under project/ the gate no longer admits, so writing any
# of them would hand every new adopter a red tree on their first run. The prefix is interpolated
# rather than spelled into each entry, so this arm cannot itself be mistaken for a surviving fixture
# by a sweep looking for the old paths.
n=$((n+1))
for p in MEMORY.md IN-FLIGHT.md README.md in-flight journal; do
  [ -e "$A/memory/project/$p" ] && { echo "FAIL adopt-memory-tree.sh still scaffolds memory/project/$p, which check 3 now rejects"; st=1; }
done
# TOOL-cFencedWalk-3 — A NESTED CHECKOUT SEEDS NO ROW. The scaffold runs before the first commit, so
# its seeds fall back to a walk of the disk, and an adopter that parks linked worktrees inside its
# tree got carrier rows for another checkout's copy. The root's own copy is the control: a filter
# that dropped every path would pass the absence half alone.
n=$((n+1))
W=$TMP/scaffold-nested
mkdir -p "$W"
( cd "$W" && git init -q . && git config user.email t@t.test && git config user.name t && git config core.autocrlf false
  printf 'points at memory/guides/BUILD-METHOD.md\n' > notes.md
  git add notes.md && git commit -q -m notes --no-verify &&
  git worktree add -q .claude/worktrees/x >/dev/null 2>&1 &&
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nREADINESS_ROWS="security|risks|testing"\n' > .memory-tree.conf &&
  bash "$HERE/adopt-memory-tree.sh" --scaffold >/dev/null 2>&1 ) || { echo "FAIL the nested-checkout scaffold fixture did not complete"; st=1; }
_mc="$W/memory/project/method-carriers.txt"
grep -q $'^notes\\.md\t' "$_mc" 2>/dev/null \
  || { echo "FAIL adopt --scaffold seeded no carrier row for the root's own notes.md, so the nested-checkout arm proves nothing"; st=1; }
if grep -q '^\.claude/worktrees/' "$_mc" 2>/dev/null; then
  echo "FAIL adopt --scaffold seeded a carrier row for a file inside a linked worktree: $(grep '^\.claude/worktrees/' "$_mc" | head -1)"; st=1
fi
# ...and all THREE registries, not two. They are NAMED by gates and were created by nothing;
# "absent" and "present and empty" read identically to every consumer, which is what hid it.
n=$((n+1))
for r in legacy-files.txt curation-debt.txt unarmed-branches.txt; do
  [ -f "$A/memory/project/$r" ] || { echo "FAIL adopt-memory-tree.sh did not scaffold memory/project/$r"; st=1; }
done
# ...and NEITHER waiver home of checks 13-15, where "absent" and "present" are NOT the same answer:
# each arms its checks by being present, and a fresh tree's own rendered documents cite kit paths it
# does not hold, so a home written here reds check 15 on the adopter's first run
# (TOOL-dWitnessedBar-17 S4, its section 8 F11). The clean-run arm below is the other half.
n=$((n+1))
for r in id-orphan-waiver.txt corpus-path-unresolved.txt; do
  [ -e "$A/memory/project/$r" ] && { echo "FAIL adopt-memory-tree.sh --scaffold wrote memory/project/$r, which arms checks 13-15 on a fresh tree"; st=1; }
done
# ...and NO SCAFFOLDED HOME OWES A CONVERSION IT NEVER NEEDED (TOOL-dWitnessedBar-108 S5). Every
# `*-to-ledger` [[upgrade]] of this kit's descriptor runs its `witness` argv over the scaffolded tree
# and owes exit 0, and every [[ledger]] table whose home the scaffold wrote owes that home's first
# line equal to `render_header` of the table, read through the kit's own `legacy_ledger` and never
# through the adopter's `render_ledger_header`. Both populations are ENUMERATED from the descriptor,
# so a later registration is covered with no edit here, and an empty one is a FAIL, never coverage.
# WHAT IT DOES NOT CHECK: a home the scaffold leaves absent, which the witness answers as applied,
# and the rows of a seeded home, which the seed-across arms grade.
n=$((n+1))
_swo=$("$_PY" -I -c '
import pathlib, subprocess, sys, tomllib, types
here, target, py = sys.argv[1:4]
sys.path.insert(0, here)
import legacy_ledger
def write_line(text):
    sys.stdout.buffer.write((text + "\n").encode("utf-8"))
data = tomllib.loads(pathlib.Path(here, "kit.toml").read_text(encoding="utf-8"))
ran = compared = failed = 0
for up in data.get("upgrade", []):
    if not str(up.get("id", "")).endswith("-to-ledger"):
        continue
    ran += 1
    argv = [py if a == "python" else a.replace("{gov}", here + "/..").replace("{target}", target) for a in up["witness"]]
    p = subprocess.run(argv, capture_output=True, stdin=subprocess.DEVNULL, timeout=300)
    if p.returncode:
        failed += 1
        said = (p.stdout + p.stderr).decode("utf-8", "replace").strip().splitlines()
        write_line("FAIL scaffold ledger · %s · its witness exited %d: %s" % (up["id"], p.returncode, said[-1] if said else "(silent)"))
for table in data.get("ledger", []):
    home = pathlib.Path(target, table["home"])
    if not home.is_file():
        continue
    compared += 1
    first = home.read_bytes().decode("utf-8", "replace").split("\n")[0].rstrip("\r")
    want = legacy_ledger.render_header(types.SimpleNamespace(**table))
    if first != want:
        failed += 1
        write_line("FAIL scaffold ledger · %s · its first line is %r, not the rendered header %r" % (table["home"], first[:100], want))
if not ran:
    failed += 1
    write_line("FAIL scaffold ledger · (no upgrade) · the descriptor read no -to-ledger [[upgrade]] row: an empty population is not coverage")
if not compared:
    failed += 1
    write_line("FAIL scaffold ledger · (no home) · no [[ledger]] home of the descriptor was scaffolded: an empty population is not coverage")
sys.exit(1 if failed else 0)
' "$HERE" "$A" "$_PY" 2>&1) || { printf '%s\n' "$_swo" | grep . || echo "FAIL scaffold ledger · the arm itself exited non-zero and printed nothing"; st=1; }
n=$((n+1))
# TOOL-dFramedEntrypoint, round-2 M1/B1 — the KIT COPY the scaffolder writes into, which nothing
# asserted. The block above runs the adopter with the kit OUTSIDE the target tree, which is the flow
# where the ceiling strip must NOT fire; that arm alone is byte-identical whether the strip works, is
# inverted, or is deleted. This is the other half: copy the kit INTO the target and assert the strip
# DID fire there, and that the source kit it was copied from is untouched.
#
# The positive branch of that guard had never been observed before this arm existed. Its first
# spelling compared $HERE against the raw $ROOT — `C:/...` from git against `/c/...` from `cd && pwd`
# — so it never matched on any node in the registry and the strip was dead everywhere while the bar
# stayed green, because a blank ceiling is the legal UNARMED state and a blank one reads the same.
n=$((n+1))
B=$TMP/scaffolded-inside
mkdir -p "$B/$(dirname -- "$KIT_REL")"
cp -r "$HERE" "$B/$(dirname -- "$KIT_REL")/" 2>/dev/null
( cd "$B" && git init -q --template= .
  # Declares READINESS_ROWS for the reason the sibling arm above states: it is a
  # `required_keys_render` key, and without it the scaffolder refuses before it reaches the ceiling
  # strip this arm exists to observe.
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nREADINESS_ROWS="security|risks|testing"\n' > .memory-tree.conf
  bash "$KIT_REL/adopt-memory-tree.sh" --scaffold >/dev/null 2>&1 ) || true
_lim="$B/$KIT_REL/build-readme-slot-limits.txt"
if [ -f "$_lim" ]; then
  _valued=$(awk -F'\t' '/^## /{ if ($2 ~ /^[0-9]+$/) c++ } END{ print c+0 }' "$_lim")
  _rows=$(grep -c '^## ' "$_lim" || true)
  [ "$_valued" = 0 ] || { echo "FAIL adopt --scaffold left $_valued ceiling value(s) in the kit copy it installed; an adopter inherits a pin they never measured"; st=1; }
  [ "$_rows" -gt 0 ] || { echo "FAIL adopt --scaffold stripped the ROWS as well as the values; a missing row is a refusal, not the announced unarmed state"; st=1; }
else
  echo "FAIL adopt --scaffold did not install build-readme-slot-limits.txt into the kit copy"; st=1
fi
n=$((n+1))
_src_valued=$(awk -F'\t' '/^## /{ if ($2 ~ /^[0-9]+$/) c++ } END{ print c+0 }' "$HERE/build-readme-slot-limits.txt" 2>/dev/null || echo 0)
[ "$_src_valued" -gt 0 ] || { echo "FAIL adopt --scaffold blanked the SOURCE kit's ceilings; the only write in that script may land under \$ROOT and this one did not"; st=1; }

# ---- TOOL-dWitnessedBar-46 AC2 AC3 AC4, TOOL-dWitnessedBar-53 AC1 AC2 AND TOOL-dWitnessedBar-62 AC3 AC4 — ONE
# ---- SCAFFOLD SERVES BOTH (62 S36). A tree is made from the EXAMPLE conf, the kit staged as `govkit apply`
# ---- leaves it and the planted conf left UNTRACKED, as the adopter's seed-and-stop leaves it; nothing is
# ---- committed before the scaffold. The example assigns no pin since TOOL-dWitnessedBar-17 S3, so the
# ---- copied conf gains one planted `FOO_PIN="3"` (that unit's section 8 F7). The kit sits where the
# ---- registration's seed argv names it, read from the descriptor rather than spelled here. Beside it the
# ---- fixture tracks one registration no adopter seeds, `seed-across-fixture`, homed under memory/project/,
# ---- whose seed lists the root confs tracked AND untracked (62 S6), so a seed reading tracked files only
# ---- re-seeds it unequal after the commit (62 S7).
# ---- BEFORE THE COMMIT: the scaffold arms conf-scalar-pins and `keys-not-scalar` holds FOO_PIN; a `seed
# ---- --all` listing run then arms what the scaffold did not. P is every population an `armed
# ---- <population> <n>` line of the scaffold or of the listing run names (62 S5), so a registration
# ---- either seeds joins P with no edit here; `present` lines stay out, because a read-back registration
# ---- cannot rebuild a removed home (53 §8 F4, 62 §8 F4). Each home of P is saved; the tree is committed.
# ---- AFTER IT: `keys-not-scalar` holds FOO_PIN, asserted once for both units, and check 3 is quiet on the
# ---- seeded home (46 AC2); the home removed reads unarmed naming the seed (46 AC3); `--seed-pins`
# ---- re-seeds it and a second run leaves it byte-identical (46 AC4). Then every home of P is cleared,
# ---- re-seeded by `seed --population` and compared on its key and count columns (53 AC1), each saved row
# ---- carrying the null SHA of TOOL-dWitnessedBar-61 and each re-seeded row the commit's HEAD (62 S4), the
# ---- fixture registration among them (62 AC4). An empty P fails. WHAT IT DOES NOT CHECK: a home the
# ---- scaffold writes by a shell block, which no `armed` line names (53 §8 F4).
n=$((n+1))
W=$TMP/seed-across
_sk=$(sed -n 's/^seed = \["python", "\([^"]*\)\/ratchet\.py", "keys-not-scalar".*/\1/p' "$HERE/kit.toml")
mkdir -p "$W/$_sk" "$W/fx" "$TMP/seed-across.keep"
cp -r "$HERE/." "$W/$_sk/" 2>/dev/null; rm -rf "${W:?}/${_sk:?}/__pycache__"
printf '[[ledger]]\npopulation = "seed-across-fixture"\nleg = "the seed-across fixture"\nseed = ["python", "fx/seed.py"]\nkey = "site"\nfields = ["path"]\ndrain = "hunk"\ndirection = "shrink-only"\nhome = "memory/project/seed-across-fixture.txt"\n' > "$W/fx/kit.toml"
printf '%s\n' 'import subprocess' \
  'out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "--", ":(glob)*.conf"],' \
  '                     capture_output=True, text=True).stdout' \
  'for p in out.split():' '    print(p + "\t1")' > "$W/fx/seed.py"
_wo=$(cd "$W" && git init -q --template= . && git config core.autocrlf false && git add -- "$_sk" fx &&
  cp "$_sk/.memory-tree.conf.example" .memory-tree.conf && printf 'FOO_PIN="3"\n' >> .memory-tree.conf &&
  bash "$_sk/adopt-memory-tree.sh" --scaffold 2>&1) || { echo "FAIL AC1 the uncommitted example-made tree did not scaffold: $_wo"; st=1; }
_wa=$(printf '%s\n' "$_wo" | tr -d '\r' | sed -n 's/^armed \([^ ]*\) [0-9][0-9]*$/\1/p')
_wu=$(cd "$W" && git status --porcelain -- .memory-tree.conf)
{ printf '%s\n' "$_wa" | grep -qx 'conf-scalar-pins' && [ "$_wu" = '?? .memory-tree.conf' ] \
  && ! (cd "$W" && git rev-parse -q --verify HEAD >/dev/null); } \
  || { echo "FAIL AC1 the scaffold over an uncommitted tree with an untracked conf armed {$(printf '%s' "$_wa" | tr '\n' ' ')}, not conf-scalar-pins (conf: $_wu): $_wo"; st=1; }
run_across_leg() { ( cd "$W" && "$_PY" "$_sk/ratchet.py" keys-not-scalar 2>&1 ); }
n=$((n+1))
_ko=$(run_across_leg); _krc=$?
{ [ "$_krc" = 0 ] && printf '%s\n' "$_ko" | grep -q 'held · \.memory-tree\.conf	FOO_PIN	'; } \
  || { echo "FAIL AC2 keys-not-scalar before the first commit exited $_krc or did not hold FOO_PIN: $_ko"; st=1; }
n=$((n+1))
_wl=$(cd "$W" && "$_PY" "$_sk/legacy_ledger.py" seed --all 2>&1 | tr -d '\r')
_wp=$(printf '%s\n%s\n' "$_wa" "$(printf '%s\n' "$_wl" | sed -n 's/^armed \([^ ]*\) [0-9][0-9]*$/\1/p')" | sed '/^$/d' | sort -u)
{ printf '%s\n' "$_wl" | grep -qx 'armed seed-across-fixture [0-9]*' && printf '%s\n' "$_wl" | grep -qx 'present conf-scalar-pins' \
  && printf '%s\n' "$_wp" | grep -qx 'seed-across-fixture' && printf '%s\n' "$_wp" | grep -qx 'conf-scalar-pins'; } \
  || { echo "FAIL 62 AC3 the listing run before the commit did not arm seed-across-fixture beside the scaffold's conf-scalar-pins, or P left one out {$(printf '%s' "$_wp" | tr '\n' ' ')}: $_wl"; st=1; }
# One reader for save, clear and compare: the kit copy's own factory, through the registrations the
# target tracks, so a home is the one its descriptor declares and a row is what `read_rows` reads. The
# compare also prints, per population, whether every saved row carries the null SHA and every re-seeded
# row HEAD (62 S4), the SHA column being the one the key and count compare drops.
_wpy='import pathlib, shutil, sys
sys.path.insert(0, sys.argv[2]); import legacy_ledger as L
mode, keep = sys.argv[1], pathlib.Path(sys.argv[3])
regs = {r.population: r for r in L.read_registrations(".")}
head = L.read_head_sha(".")[0]  # the factory drops an inherited GIT_DIR, as the seed it compares does
bad = 0
for p in sys.argv[4:]:
    reg = regs[p]
    if mode == "save":
        shutil.copyfile(reg.home, keep / p)
    elif mode == "clear":
        pathlib.Path(reg.home).unlink()
    else:
        at = tuple(i for i, f in enumerate(reg.fields) if f in reg.verbatim)
        new_rows = L.read_ledger(".", reg)[0]
        old_rows = L.read_rows(keep / p, len(reg.fields), verbatim=at)[0]
        new = {k: v[0] for k, v in new_rows.items()}
        old = {k: v[0] for k, v in old_rows.items()}
        print("compared %s %d rows" % (p, len(old)))
        if new != old:
            print("unequal %s: saved %r, re-seeded %r" % (p, sorted(old.items()), sorted(new.items())))
            bad = 1
        shas = all(v[1][0] == "0" * 40 for v in old_rows.values()) and all(v[1][0] == head for v in new_rows.values())
        print("shas %s %s" % (p, "null-then-head" if shas else "wrong"))
sys.exit(bad)'
# shellcheck disable=SC2086  # P is one population name per word, the factory's own token
( cd "$W" && "$_PY" -c "$_wpy" save "$_sk" "$TMP/seed-across.keep" $_wp ) \
  || { echo "FAIL AC1 could not save the seeded homes of {$_wp}"; st=1; }
( cd "$W" && git add -A && git commit -q -m scaffolded --no-verify ) || { echo "FAIL AC1 the scaffolded tree did not commit"; st=1; }
n=$((n+1))
_npins=$(grep -cE '^[A-Z_]+_PIN=' "$W/.memory-tree.conf")
_ko=$(run_across_leg); _krc=$?
_held=$(printf '%s\n' "$_ko" | grep -c ' · held · \.memory-tree\.conf	[A-Z_]*_PIN	' || true)
{ [ "$_krc" = 0 ] && [ "$_held" = "$_npins" ] && [ "$_npins" = 1 ] \
  && printf '%s\n' "$_ko" | grep -q 'held · \.memory-tree\.conf	FOO_PIN	'; } \
  || { echo "FAIL AC2 keys-not-scalar after the first commit exited $_krc holding $_held of $_npins pins, not FOO_PIN alone: $_ko"; st=1; }
_h3=$(cd "$W" && bash "$SCRIPT" 2>&1)
{ [ -f "$W/memory/project/conf-scalar-pins.txt" ] && ! printf '%s\n' "$_h3" | grep -q 'memory/project/conf-scalar-pins\.txt'; } \
  || { echo "FAIL AC2 the seeded conf-scalar-pins.txt is absent or check 3 names it"; st=1; }
n=$((n+1))
rm -f "$W/memory/project/conf-scalar-pins.txt"
_ko=$(run_across_leg); _krc=$?
{ [ "$_krc" = 1 ] && printf '%s\n' "$_ko" | grep -q 'unarmed conf-scalar-pins' \
  && printf '%s\n' "$_ko" | grep -q 'legacy_ledger\.py seed --population conf-scalar-pins'; } \
  || { echo "FAIL AC3 keys-not-scalar over an absent conf-scalar-pins exited $_krc, not 1 naming the seed: $_ko"; st=1; }
n=$((n+1))
( cd "$W" && bash "$_sk/adopt-memory-tree.sh" --seed-pins >/dev/null 2>&1 )
cp "$W/memory/project/conf-scalar-pins.txt" "$TMP/scalar-pins.keep" 2>/dev/null
_ko=$(run_across_leg); _krc=$?
{ grep -q '^\.memory-tree\.conf	FOO_PIN	' "$W/memory/project/conf-scalar-pins.txt" 2>/dev/null && [ "$_krc" = 0 ]; } \
  || { echo "FAIL AC4 --seed-pins did not reseed the home, or keys-not-scalar then exited $_krc: $_ko"; st=1; }
( cd "$W" && bash "$_sk/adopt-memory-tree.sh" --seed-pins >/dev/null 2>&1 )
cmp -s "$W/memory/project/conf-scalar-pins.txt" "$TMP/scalar-pins.keep" \
  || { echo "FAIL AC4 a second --seed-pins rewrote an armed conf-scalar-pins home"; st=1; }
n=$((n+1))
# shellcheck disable=SC2086
( cd "$W" && "$_PY" -c "$_wpy" clear "$_sk" "$TMP/seed-across.keep" $_wp ) \
  || { echo "FAIL AC1 could not remove the seeded homes of {$_wp}"; st=1; }
for _p in $_wp; do
  ( cd "$W" && "$_PY" "$_sk/legacy_ledger.py" seed --population "$_p" >/dev/null 2>&1 ) \
    || { echo "FAIL AC1 seed --population $_p after the first commit failed"; st=1; }
done
# shellcheck disable=SC2086
_wc=$(cd "$W" && "$_PY" -c "$_wpy" compare "$_sk" "$TMP/seed-across.keep" $_wp 2>&1); _wrc=$?
_wc=$(printf '%s\n' "$_wc" | tr -d '\r')
printf '%s\n' "$_wc" | grep '^compared ' | sed 's/^/      seed-across: /'
{ [ "$_wrc" = 0 ] && [ -n "$_wp" ]; } \
  || { echo "FAIL AC1 a population the uncommitted scaffold or the listing run armed re-seeds unequal after the first commit: $_wc"; st=1; }
n=$((n+1))
{ printf '%s\n' "$_wc" | grep -q '^compared seed-across-fixture ' && ! printf '%s\n' "$_wc" | grep -q '^shas .* wrong$' \
  && [ "$(printf '%s\n' "$_wc" | grep -c '^shas .* null-then-head$')" = "$(printf '%s\n' "$_wp" | grep -c .)" ]; } \
  || { echo "FAIL 62 AC3 AC4 the fixture registration was not compared, or a saved row lacks the null SHA or a re-seeded row HEAD: $_wc"; st=1; }

# ---- TOOL-aRoutedQuill-5 AC5 + AC6 — the two routed keys the adopter APPENDS, derived from the tree
# ---- it runs in. The fixture tracks two product directories, a dot-directory and the memory root,
# ---- so a candidate that keeps either of the last two, or drops either of the first, reds.
n=$((n+1))
R=$TMP/routed
mkdir -p "$R/src" "$R/lib" "$R/.github" "$R/memory"
( cd "$R" && git init -q --template= .
  for _f in src/a lib/b .github/c memory/d; do printf 'x\n' > "$_f"; done
  git add -A && git commit -q -m base --no-verify )
_ro=$(cd "$R" && bash "$HERE/adopt-memory-tree.sh" --scaffold 2>&1); _rrc=$?
[ "$_rrc" = 1 ] || { echo "FAIL AC5 --scaffold with no conf exited $_rrc, not the seed-and-stop 1"; st=1; }
grep -qx 'ROUTED_PATHS="lib/ src/"' "$R/.memory-tree.conf" 2>/dev/null \
  || { echo "FAIL AC5 the seeded conf does not hold ROUTED_PATHS=\"lib/ src/\": $(grep '^ROUTED_PATHS' "$R/.memory-tree.conf" 2>/dev/null)"; st=1; }
grep -qE '^ROUTED_COMMIT_CUTOFF="[0-9]{4}-[0-9]{2}-[0-9]{2}"$' "$R/.memory-tree.conf" 2>/dev/null \
  || { echo "FAIL AC5 the seeded conf holds no dated ROUTED_COMMIT_CUTOFF"; st=1; }
{ printf '%s' "$_ro" | grep -q 'ROUTED_PATHS' && printf '%s' "$_ro" | grep -q 'ROUTED_COMMIT_CUTOFF'; } \
  || { echo "FAIL AC5 the seed-and-stop message does not name both keys: $_ro"; st=1; }
n=$((n+1))
printf 'MEMORY_ROOT=memory\n' > "$R/.memory-tree.conf"
_ro=$(cd "$R" && bash "$HERE/adopt-memory-tree.sh" --arm-routing 2>&1); _rrc=$?
{ [ "$_rrc" = 0 ] && [ "$(grep -c '^ROUTED_' "$R/.memory-tree.conf")" = 2 ] && printf '%s' "$_ro" | grep -q 'lib/ src/'; } \
  || { echo "FAIL AC6 --arm-routing on a conf assigning neither key did not append both and print the candidate (rc=$_rrc): $_ro"; st=1; }
for _kv in 'ROUTED_PATHS=""' 'ROUTED_COMMIT_CUTOFF="2026-01-01"'; do
  printf 'MEMORY_ROOT=memory\n%s\n' "$_kv" > "$R/.memory-tree.conf"; cp "$R/.memory-tree.conf" "$TMP/routed.keep"
  _ro=$(cd "$R" && bash "$HERE/adopt-memory-tree.sh" --arm-routing 2>&1)
  { cmp -s "$R/.memory-tree.conf" "$TMP/routed.keep" && printf '%s' "$_ro" | grep -q 'nothing written'; } \
    || { echo "FAIL AC6 --arm-routing rewrote a conf that already assigns $_kv: $_ro"; st=1; }
done

outa=$(cd "$A" && bash "$SCRIPT" 2>/dev/null); rca=$?
[ "$rca" = 0 ] || { echo "FAIL a tree built by adopt-memory-tree.sh --scaffold is not hygiene-clean (rc=$rca):"; printf '%s\n' "$outa" | sed 's/^/      /'; st=1; }

# ---- CHECK 21 — every record names the spec it is evidence about.
# ---- Five fail sites behind one check number, each armed on its OWN literal signature and each
# ---- asserted inside check 21's own output block via chit(), never against a global hit: this
# ---- check prints bare paths, and a global grep cannot tell which branch produced one.
# ---- The GREEN control matters as much as the reds. A cross-build record correctly named for the
# ---- SERVED id's slug must stay silent, or branch 5 would be a rule the corpus cannot satisfy.
K=$TMP/c21
mkdir -p "$K"
( cd "$K" && git init -q --template= .
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\n' > .memory-tree.conf
  mkdir -p memory/backlog memory/project memory/builds/tOne/spec memory/builds/tOne/reviews \
           memory/builds/tOne/build memory/builds/tTwo/spec memory/builds/tTwo/reviews
  printf '# r\n' > memory/README.md
  printf '# ARCH backlog\n' > memory/backlog/ARCH.md
  printf '# stale-header-waiver.txt -- EMPTY is the expected state; the file must exist.\n' > memory/project/stale-header-waiver.txt
  for r in legacy-files.txt curation-debt.txt unarmed-branches.txt method-carriers.txt; do : > "memory/project/$r"; done
  rk() { printf -- '---\nslug: %s\nnode: a\nopened: 2026-08-01\nstreams: architecture\nroster: ARCH\nids: ARCH-%s-1\n---\n\n# %s\n' "$1" "$1" "$1"; }
  rk tOne > memory/builds/tOne/README.md
  rk tTwo > memory/builds/tTwo/README.md
  printf '# ARCH-tOne-1 — unit one\n\nbody\n' > memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md
  printf '# ARCH-tTwo-1 — unit two\n\nbody\n' > memory/builds/tTwo/spec/2026-08-01-spec-tTwo-1.md
  # branch 1 — no line at all
  printf '# r\n\nbody\n' > memory/builds/tOne/reviews/2026-08-01-review-ARCH-tOne-1-a.md
  # branch 2 — an id no spec defines
  printf '# r\n\n**Serves:** spec-audit ARCH-tGhost-9\n' > memory/builds/tOne/reviews/2026-08-01-review-ARCH-tOne-1-b.md
  # branch 5 — the filename claims a real id the header does not list
  printf '# r\n\n**Serves:** spec-audit ARCH-tOne-1\n' > memory/builds/tOne/reviews/2026-08-01-review-ARCH-tTwo-1-c.md
  # branch 4 — two unbound records, one keyed in the `unbound-records` population and one planted with
  # no row (TOOL-dWitnessedBar-17 S1, AC3): the planted record is named by its path, never counted.
  printf '# r\n\n**Serves:** none — nothing to serve\n' > memory/builds/tOne/build/2026-08-01-build-ARCH-tOne-1-d.md
  printf '# r\n\n**Serves:** none — nothing to serve either\n' > memory/builds/tOne/build/2026-08-01-build-ARCH-tOne-1-e.md
  printf '# ledger · unbound-records · key record path · direction shrink-only · drain key\nmemory/builds/tOne/build/2026-08-01-build-ARCH-tOne-1-d.md\t1\tabcdef12\tseeded\n' \
    > memory/project/unbound-records.txt
  # the GREEN control — a CROSS-BUILD record, housed under tTwo, named for the id it SERVES
  printf '# r\n\n**Serves:** diff-review ARCH-tOne-1\n' > memory/builds/tTwo/reviews/2026-08-01-review-ARCH-tOne-1-f.md
  git add -A && "$_PY" "$HERE/gen_build_index.py" --write >/dev/null 2>&1; git add -A
  git commit -q -m c21 --no-verify )
out=$(cd "$K" && bash "$SCRIPT" 2>/dev/null)
chit 21 'records under build/, prompts/ or reviews/ whose head carries no conformant Serves line'
chit 21 'Serves or Commissions lines naming an id that no spec in this tree defines'
chit 21 'records carrying the unbound Serves form with no row in memory/project/unbound-records.txt — bind them, or widen the population through a widen record'
chit 21 'memory/builds/tOne/build/2026-08-01-build-ARCH-tOne-1-e.md'
cnot 21 'that no graded unbound record matches'
chit 21 'record filenames whose family, slug and ordinal name an id their own Serves line does not list'
cblock "$out" 21 | grep -qF '2026-08-01-review-ARCH-tOne-1-f.md' \
  && { echo "FAIL check 21 flagged a CROSS-BUILD record correctly named for the id it serves"; st=1; }
# the parse-refusal branch is SILENT while the real generator answers — its green control.
cnot 21 'the bindings parse did not complete'
# branch 3 — a row no graded unbound record matches is STALE: the record was bound, and a scalar pin
# would have netted it against a new unbound one. Both records keyed, plus a ghost's row.
( cd "$K" && printf '# ledger · unbound-records · key record path · direction shrink-only · drain key\nmemory/builds/tOne/build/2026-08-01-build-ARCH-tOne-1-d.md\t1\tabcdef12\tseeded\nmemory/builds/tOne/build/2026-08-01-build-ARCH-tOne-1-e.md\t1\tabcdef12\tseeded\nmemory/builds/tOne/build/2026-08-01-build-ARCH-tOne-1-g.md\t1\tabcdef12\tseeded\n' \
    > memory/project/unbound-records.txt )
out=$(cd "$K" && bash "$SCRIPT" 2>/dev/null)
chit 21 'rows of memory/project/unbound-records.txt that no graded unbound record matches — stale rows; the population is shrink-only, so delete each to lock the binding in'
chit 21 'memory/builds/tOne/build/2026-08-01-build-ARCH-tOne-1-g.md'
cnot 21 'with no row in memory/project/unbound-records.txt'
# branch 0 — the PARSE itself did not answer (TOOL-dMuffledSentinel-1). Reproduced as an adopter
# meets it: a COPY of the kit whose sibling generator lacks the mode, run over the fixture above,
# which still holds the no-Serves record branch 1 names. Two stubs, because the two ways a delegate
# fails to answer take different exits: a generator that refuses the flag (exit 2, the measured
# adopter case) and one that reads an unknown flag as its default and exits 0 having graded nothing.
# The fixture record must stay UNNAMED in both, since naming it would mean the stub was not reached.
KC=$TMP/kit21
mkdir -p "$KC" && cp "$HERE"/*.sh "$HERE"/*.py "$KC"/
for _stub in 'import sys; print("usage: gen_build_index.py [--check|--write]", file=sys.stderr); sys.exit(2)' \
             'print("build-index: 2 builds, 2 views current")'; do
  printf '%s\n' "$_stub" > "$KC/gen_build_index.py"
  out=$(cd "$K" && bash "$KC/check-memory-hygiene.sh" 2>/dev/null)
  chit 21 'the bindings parse did not complete, so no record was graded and every branch below would read as a clean corpus — gen_build_index.py --print-bindings exited'
  cnot 21 '2026-08-01-review-ARCH-tOne-1-a.md'
done

# ---- CHECK 20 — the duplicates a row document carries, against the `row-duplicates` population
# ---- (TOOL-dWitnessedBar-17 S1, AC2). The control is green with its one duplicate keyed; a planted new
# ---- duplicate is named by its key, and with the keyed duplicate repaired its row is named stale. A
# ---- scalar pin of 1 reads the second run green, a new duplicate and a repaired one netting to zero.
# ---- Check 20 prints no `HYGIENE check 20 FAILED` heading: row_grammar.py --check prints each
# ---- finding as a `check 20: ` line, its rows indented under it, and the engine prints that capture
# ---- as is. So `chit`, which reads only under the heading, read nothing and every arm below said
# ---- `did not report` against a correct gate (TOOL-dSteadyHold-1 S2). These arms read check 20's
# ---- own lines: each `check 20: ` line and the indented lines that follow it, nothing else.
check_c20_line() { n=$((n+1)); awk 'index($0, "check 20: ") == 1 { g = 1; print; next }
    g && /^[[:space:]]/ { print; next } { g = 0 }' <<<"$out" | grep -qF "$1" \
  || { echo "FAIL check 20 did not report: $1"; st=1; }; }
D20=$TMP/c20
mkdir -p "$D20"
( cd "$D20" && git init -q --template= .
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\n' > .memory-tree.conf
  mkdir -p memory/backlog memory/project
  printf '# r\n' > memory/README.md
  printf '# ARCH backlog\n' > memory/backlog/ARCH.md
  printf '# d\n\n- ARCH-tOne-1 · one\n- ARCH-tOne-1 · the same id again\n- ARCH-tOne-2 · two\n' > memory/DECISIONS.md
  printf '# ledger · row-duplicates · key record shard,row-key · direction shrink-only · drain key\nmemory/DECISIONS.md\tARCH-tOne-1\t2\tabcdef12\tseeded\n' \
    > memory/project/row-duplicates.txt
  printf '# stale-header-waiver.txt -- EMPTY is the expected state; the file must exist.\n' > memory/project/stale-header-waiver.txt
  for r in legacy-files.txt curation-debt.txt unarmed-branches.txt method-carriers.txt; do : > "memory/project/$r"; done
  git add -A && "$_PY" "$HERE/gen_build_index.py" --write >/dev/null 2>&1; git add -A
  git commit -q -m c20 --no-verify )
out=$(cd "$D20" && bash "$SCRIPT" --only 20 2>&1; echo "exit=$?")
hitl 'exit=0'
( cd "$D20" && printf -- '- ARCH-tOne-2 · two, planted twice\n' >> memory/DECISIONS.md )
out=$(cd "$D20" && bash "$SCRIPT" --only 20 2>&1; echo "exit=$?")
hitl 'exit=1'
check_c20_line 'with no row in memory/project/row-duplicates.txt'
check_c20_line 'memory/DECISIONS.md: ARCH-tOne-2 at lines'
( cd "$D20" && printf '# d\n\n- ARCH-tOne-1 · one\n- ARCH-tOne-2 · two\n- ARCH-tOne-2 · two, planted twice\n' > memory/DECISIONS.md )
out=$(cd "$D20" && bash "$SCRIPT" --only 20 2>&1; echo "exit=$?")
hitl 'exit=1'
check_c20_line 'memory/project/row-duplicates.txt holds the row memory/DECISIONS.md ARCH-tOne-1, which no duplicate matches'

# ---- CHECK 6 — the per-class caps are DECLARATIONS (TOOL-aLoosenedCeiling-2).
# ---- Every arm runs BOTH DIRECTIONS OVER ONE FIXTURE: the same file is silent at a loose cap and
# ---- named at a tight one. A one-directional arm over a tunable threshold proves nothing, because a
# ---- fixture under every cap passes whatever the cap says.
# ---- c6run() exists because the first cut of this block was itself the defect it guards against.
# ---- Its conf helper interpolated with %s, so a `\n` reached the file as two literal characters,
# ---- every declared-cap run aborted at status 2 with NO output, and each `cnot` read that silence
# ---- as "under the cap". Four arms passed by finding nothing. So the status is now asserted on
# ---- every run: a gate that refused to start is not a gate that found nothing.
C6=$TMP/caps
mkdir -p "$C6"
c6run() {  # $1 = extra conf lines (%b, so \n works); leaves $out set and asserts the gate RAN
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\n' > "$C6/.memory-tree.conf"
  [ -n "$1" ] && printf '%b' "$1" >> "$C6/.memory-tree.conf"
  out=$(cd "$C6" && bash "$SCRIPT" 2>/dev/null); c6rc=$?
  n=$((n+1))
  [ "$c6rc" != 2 ] || { echo "FAIL check-6 caps '$1' aborted the gate (status 2); a silent run below would prove nothing"; st=1; }
}
( cd "$C6" && git init -q --template= .
  mkdir -p memory/backlog memory/project memory/guides memory/builds/tBig memory/builds/tLong memory/builds/tWide
  printf '# r\n' > memory/README.md
  for r in legacy-files.txt curation-debt.txt unarmed-branches.txt method-carriers.txt; do : > "memory/project/$r"; done
  # ONE seq, reused. Building each line with its own command substitution cost this suite minutes.
  # 250 chars keeps every row under check 7's 300-char budget, so only check 6 speaks.
  R=$(printf 'y%.0s' $(seq 1 246))
  rows() { i=1; while [ "$i" -le "$1" ]; do printf -- '- %s\n' "$R"; i=$((i+1)); done; }
  fm() { printf -- '---\nslug: %s\nnode: a\nopened: 2026-08-01\nstreams: architecture\nroster: ARCH\nids: ARCH-%s-1\n---\n\n# %s\n\n' "$1" "$1" "$1"; }
  # (a) a GUIDE between the row-document cap and the guide cap: silent by default, named when the
  #     guide cap is declared below its size. ~30 KB over ~120 lines, so no line cap can be what fires.
  { printf '# tmid guide\n\n'; rows 120; } > memory/guides/tmid.md
  # (b) a ROW DOCUMENT over the shipped index cap: named by default, silent when the index cap is
  #     declared above its size. ~25 KB, ~100 lines — the BYTE cap is what fires, not the line cap.
  { printf '# ARCH backlog\n\n'; rows 100; } > memory/backlog/ARCH.md
  # (c) a BUILD README over the shipped build-README byte cap with NOTHING declared. This is the arm
  #     for the DEFAULT tier, which no arm in this suite reached before.
  { fm tBig; rows 120; } > memory/builds/tBig/README.md
  # (d) a BUILD README with more lines than the row-document tier allows and well under its OWN byte
  #     cap. Its silence is the proof that a zero LINE cap means NO line cap rather than a cap of zero.
  { fm tLong; i=1; while [ "$i" -le 400 ]; do printf -- '- row %d\n' "$i"; i=$((i+1)); done; } > memory/builds/tLong/README.md
  # (g) THE AUTHORED PRICE (TOOL-aMendedFleet-84). tGen's generated regions alone pass the cap and
  #     it is silent; tGenA is the same file with authored rows past the cap and is named as authored;
  #     tGenU drops one close marker, so its pairs do not balance and it is priced whole.
  mkdir -p memory/builds/tGen memory/builds/tGenA memory/builds/tGenU
  { fm tGen; printf '<!-- gen:build-index -->\n<!-- gen:build-units -->\n'; rows 80; printf '<!-- /gen:build-units -->\n<!-- /gen:build-index -->\n\n<!-- gen:build-order -->\n'; rows 40; printf '<!-- /gen:build-order -->\n'; } > memory/builds/tGen/README.md
  { fm tGenA; rows 110; printf '<!-- gen:build-index -->\n'; rows 120; printf '<!-- /gen:build-index -->\n'; } > memory/builds/tGenA/README.md
  { fm tGenU; printf '<!-- gen:build-index -->\n'; rows 80; printf '<!-- /gen:build-index -->\n\n<!-- gen:build-order -->\n'; rows 40; } > memory/builds/tGenU/README.md
  # (h) THE COVERAGE PAIR IS GENERATED (TOOL-dTrueNorth-3 AC9): tCov's authored rows sit under the
  #     cap and its coverage region tips the whole file over it, so it is silent only while check 6
  #     prices that pair as generated. Staged red by deleting the pair from check 6's marker lists.
  mkdir -p memory/builds/tCov
  { fm tCov; rows 95; printf '<!-- gen:build-index -->\n<!-- /gen:build-index -->\n\n<!-- gen:build-coverage -->\n'; rows 30; printf '<!-- /gen:build-coverage -->\n'; } > memory/builds/tCov/README.md
  # (e) and (f) — check 7's ENTRY budget, one fixture per class at a width BETWEEN the two shipped
  #     tiers. 320 characters is over the row-document 300 and under the build-README 350, so with
  #     nothing declared the row is named and the README is silent: one width, both defaults, and
  #     neither arm can pass while the other is broken.
  W=$(printf 'w%.0s' $(seq 1 316))
  { printf '# BRAND backlog\n\n'; printf -- '- %s\n' "$W"; } > memory/backlog/BRAND.md
  { fm tWide; printf -- '- %s\n' "$W"; } > memory/builds/tWide/README.md
  # (e) an INDEX-CLASS row document over the shipped LINE cap and far under its byte cap: ~800 short
  #     rows, about 7 KB. Named by default because the line axis fires, SILENT once INDEX_CAP_LINES is
  #     declared 0 — which is the only pair in this suite that proves a project can RETIRE the line axis
  #     for the index class. TOOL-aRelaxedShard-1 declares exactly that, and (d) cannot show it: tLong is
  #     a build README, whose own class already ships a zero line cap, so it is silent either way.
  { printf '# ARCH status\n'; i=1; while [ "$i" -le 800 ]; do printf -- '- r%d\n' "$i"; i=$((i+1)); done; } > memory/builds/tLong/STATUS.md
  git add -A && git commit -q -m caps --no-verify )

# --- DEFAULTS, nothing declared: (b), (c) and (e) are named, (a) and (d) are silent.
c6run ''
chit 6 'memory/builds/tLong/STATUS.md'
chit 6 'memory/backlog/ARCH.md'
chit 6 'memory/builds/tBig/README.md'
cnot 6 'memory/guides/tmid.md'
cnot 6 'memory/builds/tLong/README.md'
n=$((n+1))
cblock "$out" 6 | grep -qE 'memory/backlog/ARCH\.md \([0-9]+B [0-9]+L > 20480B/250L\)' \
  || { echo "FAIL check 6 named the row document but not against the SHIPPED 20480B/250L default"; st=1; }
n=$((n+1))
cblock "$out" 6 | grep -qE 'memory/builds/tBig/README\.md \([0-9]+B authored > 25600B; generated regions not priced; no line cap for this class\)' \
  || { echo "FAIL check 6 named the build README but not against the SHIPPED 25600B default, or printed a line cap for a class that has none"; st=1; }
# --- (g) the authored price: generated regions alone never bill the cap, authored growth past it
# --- does, and an unbalanced pair is priced whole. Staged red by deleting the subtraction in check 6.
cnot 6 'memory/builds/tGen/README.md'
chit 6 'memory/builds/tGenA/README.md'
chit 6 'memory/builds/tGenU/README.md'
n=$((n+1))
cblock "$out" 6 | grep -qE 'memory/builds/tGenA/README\.md \([0-9]+B authored > 25600B; generated regions not priced; no line cap for this class\)' \
  || { echo "FAIL check 6 named a README grown past the cap by authored rows without the authored-bytes message"; st=1; }
n=$((n+1))
_w=$(wc -c < "$C6/memory/builds/tGenU/README.md" | tr -d ' ')
cblock "$out" 6 | grep -qF "memory/builds/tGenU/README.md (${_w}B > 25600B; generated region markers unbalanced" \
  || { echo "FAIL check 6 did not price a README with an unbalanced region pair at its whole wc -c figure (${_w}B)"; st=1; }
# --- (h) the coverage pair: silent, and only because its region is not priced — the whole file is over.
cnot 6 'memory/builds/tCov/README.md'
n=$((n+1))
_w=$(wc -c < "$C6/memory/builds/tCov/README.md" | tr -d ' ')
[ "$_w" -gt 25600 ] || { echo "FAIL check 6's coverage-pair fixture is ${_w}B, not over the 25600B cap whole, so its silence proves nothing"; st=1; }
# --- CHECK 7's entry budget at the SHIPPED defaults. One 320-char fixture line in each class: the
# --- row document is over 300 and named, the build README is under 350 and silent. A single arm
# --- would pass under one merged tier; the pair is what observes the split.
chit 7 'memory/backlog/BRAND.md'
cnot 7 'memory/builds/tWide/README.md'

# --- the GUIDE cap declared BELOW the fixture: the file that was silent is now named, AGAINST THE
# --- DECLARED number — which is what proves the binding reached awk rather than the default surviving.
c6run 'GUIDE_CAP_BYTES=25000\nGUIDE_CAP_LINES=700\n'
chit 6 'memory/guides/tmid.md'
n=$((n+1))
cblock "$out" 6 | grep -qE 'memory/guides/tmid\.md \([0-9]+B [0-9]+L > 25000B/700L\)' \
  || { echo "FAIL check 6 named the guide but not against the DECLARED cap 25000B/700L"; st=1; }

# --- the INDEX cap declared ABOVE the fixture: the row document that was named goes silent, and a
# --- key that is not the build README's leaves that class exactly where it was.
c6run 'INDEX_CAP_BYTES=40000\n'
cnot 6 'memory/backlog/ARCH.md'
chit 6 'memory/builds/tBig/README.md'

# --- the BUILD-README cap declared above its fixture: named becomes silent, and the row document is
# --- untouched by a key that is not its own.
c6run 'BUILD_README_CAP_BYTES=60000\n'
cnot 6 'memory/builds/tBig/README.md'
chit 6 'memory/backlog/ARCH.md'

# --- CHECK 7 with the row budget declared ABOVE the fixture: the named line goes silent, and the
# --- build README stays silent because a key that is not its own does not reach it.
c6run 'ENTRY_CAP_CHARS=400\n'
cnot 7 'memory/backlog/BRAND.md'
cnot 7 'memory/builds/tWide/README.md'

# --- and with the BUILD-README budget declared BELOW its fixture: the silent one is named, while the
# --- row document returns to being named by its own untouched default.
c6run 'BUILD_README_ENTRY_CAP_CHARS=310\n'
chit 7 'memory/builds/tWide/README.md'
chit 7 'memory/backlog/BRAND.md'

# --- a zero LINE cap is LEGAL, and is not the same declaration as a zero byte cap. Without this the
# --- refusal below could have been written as "any zero is malformed", which would have made the
# --- build-README class undeclarable in the very conf this unit added.
c6run 'INDEX_CAP_LINES=0\n'
cnot 6 'memory/builds/tLong/README.md'
# --- ...and the arm that actually isolates the INDEX class: (e) is over the shipped line cap and
# --- under its byte cap, so only a retired line axis can silence it.
cnot 6 'memory/builds/tLong/STATUS.md'

# --- MALFORMED and ZERO-BYTE caps ABORT rather than fail a check. Own capture, because the shared
# --- idiom discards stderr and the status, and the whole point is that a gate which cannot read its
# --- thresholds must not report a clean tree. Asserted on stdout AND the status: either alone passes
# --- under the wrong choice of channel.
# '00' is here because the first cut of the guard matched the LITERAL 0 with a case pattern, so a
# leading zero walked past it and awk's +0 belt then coerced it to zero — every file in the class
# red, with no line pointing at the conf. The guard now compares ARITHMETICALLY; this arm is why.
for _bad in 'GUIDE_CAP_BYTES=abc' 'INDEX_CAP_LINES=' 'INDEX_CAP_BYTES=0' 'INDEX_CAP_BYTES=00' 'GUIDE_CAP_LINES=-5' 'ENTRY_CAP_CHARS=0' 'BUILD_README_ENTRY_CAP_CHARS=xyz'; do
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\n%s\n' "$_bad" > "$C6/.memory-tree.conf"
  outc=$(cd "$C6" && bash "$SCRIPT" 2>/dev/null); rcc=$?
  n=$((n+1))
  [ "$rcc" = 2 ] || { echo "FAIL a malformed check-6 cap ($_bad) exited $rcc, not the cannot-run status 2"; st=1; }
  n=$((n+1))
  printf '%s\n' "$outc" | grep -qF 'HYGIENE — cannot run: size cap(s) declared in .memory-tree.conf are unusable:' \
    || { echo "FAIL a malformed check-6 cap ($_bad) printed no cannot-run line on stdout"; st=1; }
  n=$((n+1))
  printf '%s\n' "$outc" | grep -qF "${_bad%%=*}" \
    || { echo "FAIL the cannot-run line did not name the offending key ${_bad%%=*}"; st=1; }
  n=$((n+1))
  printf '%s\n' "$outc" | grep -qF 'HYGIENE check' \
    && { echo "FAIL a malformed check-6 cap ($_bad) reported check findings instead of refusing to run"; st=1; }
done

# ---- the SHIPPED conf example declares every key this engine reads as an override. Nothing else
# ---- observes that file: no gate parses it, its only consumer is the adopt script that copies it,
# ---- and the rendered hygiene doc TELLS an adopter the keys are declared there. So a build can ship
# ---- the engine, the docs and the tests green with the example half-done — which is exactly what
# ---- happened here, and what the closing review caught.
EX="$HERE/.memory-tree.conf.example"
# ---- DERIVED from the engine's own validation loop, never retyped. The hand-kept version of this
# ---- list covered seven of the engine's keys and missed DOSSIER_CAP_* entirely, so adding two more
# ---- by hand would have been the same omission a third time. Nothing is appended any more:
# ---- READ_PATH_HEADROOM used to be, being corpus_ids.py's key rather than this engine's, and it was
# ---- retired with READ_PATH_CEILING in memory-tree 2.42.
_engkeys=$(sed -n 's/^for _k in \(.*\); do$/\1/p' "$HERE/check-memory-hygiene.sh" | head -1)
n=$((n+1))
[ -n "$_engkeys" ] || { echo "FAIL could not derive the cap-key list from the engine; the example-conf arms below would pass by finding nothing"; st=1; }
for _k in $_engkeys; do
  n=$((n+1))
  grep -qE "^$_k=" "$EX" || { echo "FAIL the shipped .memory-tree.conf.example does not declare $_k, so an adopter cannot discover it"; st=1; }
done

# ---- ...and the DATE CUTOFFS, which the loop above structurally cannot reach: they are read as
# ---- `${NAME:-}` and never validated by the cap loop, so a cutoff key added to the engine and
# ---- forgotten in the example was invisible to a parity arm derived from that loop alone. That is
# ---- what happened to both ACCEPTANCE_LEDGER keys, and the arm above passed the whole time.
# ----
# ---- THE HONEST POPULATION is every `${NAME:-}` the engine reads, MINUS the names it assigns itself
# ---- (those are internals, not overrides), MINUS a DECLARED exclusion carrying its reason. The
# ---- exclusion is asserted in BOTH directions: a name it lists that the engine no longer reads reds
# ---- too, because a stale exemption silently widens the surface it was written to narrow.
# COMMENT-STRIPPED, and with NO subtraction of the names the engine assigns itself. The first cut
# subtracted them on the rationale that a self-assigned name is an internal rather than an override,
# and `comm -12` over its own two derivations returned exactly one name — SPEC10_CUTOFF — which is a
# live adopter key with a shipped default that the conf overrides on top of. It was silently outside
# the parity requirement, which is precisely the failure this arm exists to prevent, one level up.
# The comment strip matters for the same reason: the raw pattern matched prose, so a key could reach
# the population by being MENTIONED rather than read.
# ---- TWO DERIVATIONS, UNIONED, and the second one is TOOL-aProvenReuse-5. The `${NAME:-}` form
# ---- below is not the only way the engine reads an adopter override: a key can be PRESET bare at
# ---- the top, sourced over by the conf, and read bare thereafter. Every CUTOFF in this file works
# ---- that way, so this arm could not see a single one of them — and two adopter keys were already
# ---- through the hole when that was found. FORK_MARK_CUTOFF and REVIEW_VERDICT_CUTOFF were absent
# ---- from the shipped example and nothing noticed; the build that found it had just added a third
# ---- key by the same route. `_CUTOFF$` is the shape, because that is the convention every one of
# ---- them follows and a broader `^[A-Z0-9_]+=` would sweep in engine internals.
_engpresets=$(sed 's/[[:space:]]#.*$//; s/^[[:space:]]*#.*$//' "$HERE/check-memory-hygiene.sh" \
  | grep -oE '^[A-Z][A-Z0-9_]*_CUTOFF=' | sed 's/=$//' | sort -u)
n=$((n+1))
[ -n "$_engpresets" ] || { echo "FAIL could not derive any bare *_CUTOFF preset from the engine, so the parity arm is back to the blind spot TOOL-aProvenReuse-5 closed"; st=1; }
# ---- THE CARRIED RESOLVER BLOCK IS LEFT OUT (TOOL-aClearedLedger-6). The engine carries the python
# ---- launcher resolver inline between two marker lines, a byte-identical copy another suite holds.
# ---- It reads the environment and no key a conf declares, so its reads are no adopter override.
# ---- $1 is the file read. A PARAMETER, so the staged arm below grades a file the suite built.
derive_engreads() { sed '/^# >>> resolve_python /,/^# <<< resolve_python$/d; s/[[:space:]]#.*$//; s/^[[:space:]]*#.*$//' "$1" | grep -oE '\$\{[A-Z][A-Z0-9_]+:[-=]' | sed 's/^\${//; s/:[-=]$//'; }
# A range whose closing line is missing deletes to the end of the file, and one whose opening line
# is missing deletes nothing: the first passes by reading less, the second hides nothing. So each
# marker matches exactly once in the engine.
n=$((n+1))
[ "$(grep -c '^# >>> resolve_python ' "$HERE/check-memory-hygiene.sh")" = 1 ] && [ "$(grep -c '^# <<< resolve_python$' "$HERE/check-memory-hygiene.sh")" = 1 ] \
  || { echo "FAIL the engine does not carry each resolve_python marker line exactly once, so the override derivation's range would read less or leave nothing out"; st=1; }
# The staged file: one read before the block, one inside it, one after it.
printf '%s\n' 'BEFORE="${EXAMPLE_BEFORE_KEY:-}"' '# >>> resolve_python — a staged block' \
  'INSIDE="${EXAMPLE_INSIDE_KEY:-}"' '# <<< resolve_python' 'AFTER="${EXAMPLE_AFTER_KEY:-}"' > "$TMP/engreads-staged.sh"
n=$((n+1))
derive_engreads "$TMP/engreads-staged.sh" | grep -qx 'EXAMPLE_INSIDE_KEY' \
  && { echo "FAIL the override derivation read EXAMPLE_INSIDE_KEY, staged inside a resolve_python marker block"; st=1; }
n=$((n+1))
derive_engreads "$TMP/engreads-staged.sh" | sort -u | tr '\n' ' ' | grep -qx 'EXAMPLE_AFTER_KEY EXAMPLE_BEFORE_KEY ' \
  || { echo "FAIL the override derivation did not read exactly the keys staged before and after a resolve_python marker block"; st=1; }
_engreads=$( { derive_engreads "$HERE/check-memory-hygiene.sh"
  printf '%s\n' "$_engpresets"; } | grep . | sort -u)
# NOT a conf key, and it says why. MAP_ROOT is the codebase-map kit's key, read from ITS conf by a
# check that integrates with it. Declaring it here would tell adopters to set a key this kit does
# not own.
# WSL_DISTRO_NAME is environment, not a conf key: the resolver's wrong-shell probe reads it to tell
# WSL from another POSIX shell, and an adopter never sets it (TOOL-dSteadyHold-1 S1).
_engexempt="MAP_ROOT WSL_DISTRO_NAME"
n=$((n+1))
[ -n "$_engreads" ] || { echo "FAIL could not derive the engine's conf reads; the cutoff-parity arm below would pass by finding nothing"; st=1; }
for _k in $_engexempt; do
  n=$((n+1))
  printf '%s\n' "$_engreads" | grep -qx "$_k" \
    || { echo "FAIL the example-conf exemption names $_k, which the engine no longer reads as an override — a stale exemption widens the surface it was written to narrow"; st=1; }
done
for _k in $_engreads; do
  case " $_engexempt " in *" $_k "*) continue ;; esac
  n=$((n+1))
  grep -qE "^$_k=" "$EX" \
    || { echo "FAIL the shipped .memory-tree.conf.example does not declare $_k, which the engine reads as an override, so an adopter cannot discover it"; st=1; }
done

# ---- ...and the kit's PYTHON modules, which the two arms above cannot see AT ALL: both derive from
# ---- the shell engine's own text, and every key below is read by a `.py` file sitting beside it.
# ---- THE RECEIVER IS UNCONSTRAINED, and that is the load-bearing half (TOOL-dDerivedDocket-50).
# ---- Every module that reads an override at all binds it to a dict called `conf`, so a derivation
# ---- anchored on that spelling reads every key this kit OWNS and cannot read the one shape this
# ---- arm exists to catch: a module reaching for a SECOND kit's conf has the name `conf` taken by
# ---- its own, so the line it writes is `ucfg["RECALL_CLI"]` — any receiver but that one — and a
# ---- narrow arm stays green straight through it. Measured both ways over this directory: the
# ---- narrow form loses nothing and gains nothing the wide form misses.
# ---- A RECEIVER IS REQUIRED, which is what keeps a bare list literal such as `["DECISIONS"]` out:
# ---- a list literal and a subscript are the same characters minus the receiver.
# ---- BOTH QUOTE STYLES, because one module reads `conf.get('UNIVERSAL_BUDGET')` and a
# ---- double-quote-only pattern would silently drop it.
# ---- COMMENTS ARE NOT STRIPPED, unlike the two arms above. Their pattern matched bare `${NAME}`
# ---- shapes that prose could produce by accident; this one is a whole dict read, which prose
# ---- reaches only by spelling the form out. Over-reading reds by NAME and is fixed in one line;
# ---- under-reading is the shape that passes by finding nothing.
_pykeys() {  # $1 module directory. A PARAMETER, so a fixture arm grades a tree it built itself.
  cat "$1"/*.py 2>/dev/null \
    | grep -oE "[]A-Za-z0-9_)](\.get\(|\[)[\"'][A-Z][A-Z0-9_]{2,}[\"']" \
    | sed "s/.*[\"']\([A-Z][A-Z0-9_]*\)[\"']\$/\1/" \
    | sort -u
}
# The grading, parameterised the same way and in BOTH directions. Prints one line per finding;
# silence is the pass. An EMPTY derivation is a finding rather than a pass — the shape both sibling
# arms above were each written to prevent, one level up.
_pyparity() {  # $1 module directory · $2 example conf · $3 exemption names
  _pk=$(_pykeys "$1")
  if [ -z "$_pk" ]; then
    echo "the python parity derivation found NO key in $1/*.py, so this arm would pass by scanning nothing"
    return 0
  fi
  for _x in $3; do
    printf '%s\n' "$_pk" | grep -qx "$_x" \
      || echo "the python exemption names $_x, which no module in $1 reads any more — a stale exemption widens the surface it was written to narrow"
  done
  for _x in $_pk; do
    case " $3 " in *" $_x "*) continue ;; esac
    grep -qE "^$_x=" "$2" \
      || echo "$2 does not declare $_x, which a module in $1 reads out of a dict, so an adopter cannot discover it"
  done
}
# NOT conf keys, and the list says why for each. Everything here is read out of a dict that is not a
# conf and text alone cannot tell apart from one — `os.environ` and `globals()` are dicts like any
# other — plus one fixture VIEW key. Same rule as `_engexempt` above, asserted in both directions.
#   GOV_BASH GOV_DEFAULT_BRANCH GOV_REMOTE PATH GIT_DIR GIT_GRAFT_FILE GIT_AUTHOR_DATE GIT_COMMITTER_DATE
#     — environment, read or set through os.environ by the engine and by its own fixtures.
#   GIT_INDEX_FILE — environment: gen_build_index.py carries it from os.environ into the hook's git
#     environment, so both readers stay on one index (TOOL-aTrimmedHook-4).
#   GOV_INDEX_SET_STDIN — environment: check-memory-hygiene.sh sets it on its own launch of
#     corpus_ids.py --check, or of gotchas.py --check-with-ids on an unscoped run, never in a conf,
#     to hand check 16 its index set (TOOL-aHastenedSweep-3).
#   GOV_HOOK_INDEX — environment: .githooks/pre-commit sets it to the index git handed it, and
#     tree_lib.py keeps GIT_INDEX_FILE only where the two name one path (TOOL-aSingleRefusal-3).
#   GRAMMAR_DIR GRAMMAR_WHERE READ_PATH_RULES_GATE — module-level constants, reached through
#     globals() by selftest arms that save and restore them. GRAMMAR_WHERE is swapped beside
#     GRAMMAR_DIR in corpus_ids.py (TOOL-aRepatriatedFork-46 S4).
#   EXMP — a fixture DISCIPLINE's view key inside a migration summary, not an override.
#   GATE_PUSH_BASE — environment: the push boundary exports it and routed_commits.py reads it through
#     os.environ, never from a conf (TOOL-dHomedResolver-8).
#   ROUTED_PATHS ROUTED_COMMIT_CUTOFF — conf keys the example declares COMMENTED,
#     on purpose: adopt-memory-tree.sh copies the example and appends both only when neither
#     is assigned, so an uncommented blank would skip that append and leave the write gate unarmed on
#     every new adopter. Discoverable in the example's comments, not by `^KEY=` (TOOL-dHomedResolver-8).
#   CLAUDECODE CLAUDE_CODE_SESSION_ID — environment: the harness sets them, and the record doors read
#     them through os.environ to stamp a record's origin and session (TOOL-dSteadyHold-1 S1).
#   COMPUTERNAME — environment: build_records.py names the node by it, door_fixture.py sets it.
#   FOREIGN_PREFIX_PROBE GOV_DOOR_VERB HS_RESOLVED TEMP — environment, read through os.environ by
#     annotations.py's probe arm, gov_record.py's door, history_store.py and door_fixture.py's temp root.
#   WSL_DISTRO_NAME — environment: the wrong-shell probe in tree_lib.py and legacy_ledger.py.
#   MAP_ROOT — the codebase-map kit's key, which annotations.py reads from `.codebase-map.conf`;
#     the same reason `_engexempt` gives.
#   CODEOWNERS NPM_TOKEN — fixture text in adopt_program.py's selftest: a practice name keyed in a
#     dict, and a workflow secret written into a fixture file.
#   HEAD — a revision name: seen_red.py keys the leg manifest's blobs by rev.
#   MEMO_PROBE — a fixture conf key corpus_ids.py's selftest plants to prove the walk memo keys on conf.
_pyexempt="CLAUDECODE CLAUDE_CODE_SESSION_ID CODEOWNERS COMPUTERNAME EXMP FOREIGN_PREFIX_PROBE GATE_PUSH_BASE GIT_AUTHOR_DATE GIT_COMMITTER_DATE GIT_DIR GIT_GRAFT_FILE GIT_INDEX_FILE GOV_BASH GOV_DEFAULT_BRANCH GOV_DOOR_VERB GOV_HOOK_INDEX GOV_INDEX_SET_STDIN GOV_REMOTE GRAMMAR_DIR GRAMMAR_WHERE HEAD HS_RESOLVED MAP_ROOT MEMO_PROBE NPM_TOKEN PATH READ_PATH_RULES_GATE ROUTED_COMMIT_CUTOFF ROUTED_PATHS TEMP WSL_DISTRO_NAME"
_pk_real=$(_pykeys "$HERE")
n=$((n+1))
[ -n "$_pk_real" ] || { echo "FAIL could not derive a single conf key from $HERE/*.py; the python example-conf arms below would pass by finding nothing"; st=1; }
n=$((n+1))
printf '%s\n' "$_pk_real" | grep -qx MEMORY_ROOT \
  || { echo "FAIL the python key derivation does not see MEMORY_ROOT, which five modules read — the population is not what it claims to be"; st=1; }
n=$((n+1))
printf '%s\n' "$_pk_real" | grep -qx ROTATION_MODE \
  || { echo "FAIL the python key derivation does not see ROTATION_MODE, which row_grammar.py reads — the population is not what it claims to be"; st=1; }
n=$((n+1))
_pyout=$(_pyparity "$HERE" "$EX" "$_pyexempt")
[ -z "$_pyout" ] || { printf '%s\n' "$_pyout" | sed 's/^/FAIL /'; st=1; }

# ---- THE FIXTURE, which is what makes the unconstrained receiver a claim rather than a comment.
# ---- Two modules: one reads an undeclared key through a dict named `conf`, the other reads a
# ---- SECOND kit's key through a dict named anything else while keeping a `conf` of its own — the
# ---- only spelling a cross-kit conf read can take. A `conf`-anchored derivation reds on the first
# ---- and passes on the second, which is this unit's own defect class one level up. The third arm
# ---- is the negative control: the fixture's DECLARED key must not be reported.
PY=$TMP/pyparity
mkdir -p "$PY/mod" "$PY/none"
printf 'MEMORY_ROOT=memory\n' > "$PY/example.conf"
printf 'def f(conf):\n    return conf.get("FIXTURE_OWN_KEY")\n' > "$PY/mod/a.py"
printf 'def g(conf, ucfg):\n    return conf["MEMORY_ROOT"], ucfg["RECALL_CLI"]\n' > "$PY/mod/b.py"
_fx=$(_pyparity "$PY/mod" "$PY/example.conf" "")
n=$((n+1))
printf '%s\n' "$_fx" | grep -q 'does not declare FIXTURE_OWN_KEY' \
  || { echo "FAIL the python parity arm did not red on an undeclared key read through a dict named conf"; st=1; }
n=$((n+1))
printf '%s\n' "$_fx" | grep -q 'does not declare RECALL_CLI' \
  || { echo "FAIL the python parity arm is anchored on the receiver spelling conf, so a module reading a SECOND kit's conf key through any other dict passes — the one shape this arm exists to catch"; st=1; }
n=$((n+1))
printf '%s\n' "$_fx" | grep -q 'does not declare MEMORY_ROOT' \
  && { echo "FAIL the python parity arm reported the fixture's DECLARED key as missing"; st=1; }
n=$((n+1))
_pyparity "$PY/none" "$PY/example.conf" "" | grep -q 'found NO key' \
  || { echo "FAIL the python parity derivation does not refuse an EMPTY population, so every arm above could pass by scanning nothing"; st=1; }
n=$((n+1))
_pyparity "$PY/mod" "$PY/example.conf" "NOBODY_READS_THIS" | grep -q 'stale exemption' \
  || { echo "FAIL the python exemption list is not asserted in the second direction, so a name no module reads any more silently widens the surface"; st=1; }

# ---- SPEC10_CUTOFF is a CONF DECLARATION, and the environment no longer reaches it
# ---- (TOOL-aDeclaredBound-2). Four runs over ONE nine-section spec dated 2026-08-01, which is
# ---- BEFORE the shipped 2026-08-04: absent, declared-early, declared-blank, and hostile-env.
# ---- The declared-early run is the only one that may speak, and it is what proves the other three
# ---- are silent because the value said so rather than because check 12 was asleep.
S10=$TMP/spec10
mkdir -p "$S10"
s10conf() {
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\n' > "$S10/.memory-tree.conf"
  [ -n "$1" ] && printf '%b' "$1" >> "$S10/.memory-tree.conf"
  return 0
}
( cd "$S10" && git init -q --template= .
  mkdir -p memory/builds/tTen/spec memory/backlog memory/project
  printf '# r\n' > memory/README.md
  for r in legacy-files.txt curation-debt.txt unarmed-branches.txt method-carriers.txt; do : > "memory/project/$r"; done
  printf -- '---\nslug: tTen\nnode: a\nopened: 2026-08-01\nstreams: architecture\nroster: ARCH\nids: ARCH-tTen-1\n---\n\n# tTen\n' > memory/builds/tTen/README.md
  { printf '# ARCH-tTen-1 — fixture\n\n**Status:** SPECCED · rev-1 · 2026-08-01 · node a · Tier-2 · base 0123abcd\n\n'
    for h in '1. Goal' '2. Scope (IN)' '3. Non-goals (OUT)' '4. Design' '5. Production-readiness checklist' \
             '6. Acceptance criteria' '7. Gates' '8. Open questions'; do
      printf '## %s\n\nbody.\n\n' "$h"
    done
    # §9 carries the header's rev or check 12 reds for a reason that has nothing to do with the
    # section canon — which is how the first cut of these arms measured the wrong thing three times.
    printf '## 9. Revision log

- rev-1 · 2026-08-01 · initial draft.
'; } > memory/builds/tTen/spec/2026-08-01-spec-tTen-1.md
  git add -A && git commit -q -m ten --no-verify )

# --- ABSENT: the shipped date applies, the spec predates it, the nine-section canon is enough.
s10conf ''
out=$(cd "$S10" && bash "$SCRIPT" 2>/dev/null)
cnot 12 'memory/builds/tTen/spec/2026-08-01-spec-tTen-1.md'

# --- DECLARED EARLIER than the spec: the ten-section canon is demanded and check 12 says so. This
# --- arm is the one that can speak, so it is what makes the three silences mean something.
s10conf 'SPEC10_CUTOFF="2026-07-01"\n'
out=$(cd "$S10" && bash "$SCRIPT" 2>/dev/null)
chit 12 'memory/builds/tTen/spec/2026-08-01-spec-tTen-1.md'

# --- DECLARED BLANK: resolves FORWARD to the shipped date, never to "off" and never to an empty
# --- string that compares earlier than every date. Identical verdict to absent.
s10conf 'SPEC10_CUTOFF=""\n'
out=$(cd "$S10" && bash "$SCRIPT" 2>/dev/null)
cnot 12 'memory/builds/tTen/spec/2026-08-01-spec-tTen-1.md'

# --- HOSTILE ENV with nothing declared: the retired channel has no effect. Before this unit the
# --- engine read `${SPEC10_CUTOFF:-<date>}` AFTER sourcing the conf, so this exact value would have
# --- demanded the ten-section canon here and reds 13 grandfathered specs in the real corpus.
s10conf ''
out=$(cd "$S10" && SPEC10_CUTOFF=1999-01-01 bash "$SCRIPT" 2>/dev/null)
cnot 12 'memory/builds/tTen/spec/2026-08-01-spec-tTen-1.md'

# --- PLAY-dOrderedCharter-42 S4 (AC4) — the typed-kinds round trip: the record factory writes one
# --- record of every kind tree_lib.TYPED_RECORD_KINDS names into its own scratch repository, and
# --- check 21's predicate, --print-bindings, prints no A row over it. Red on a kind the factory
# --- mints and the bindings reader does not admit.
out=$("$_PY" "$HERE/build_records.py" --fixture --plant typed-kinds 2>&1)
hit 'build-records: PASS typed-kinds'

# --- TOOL-dWitnessedBar-7 (AC1 AC2 AC3 AC4 AC6) — `test.seen-red`: each plant of `seen_red.py --fixture` is a
# --- scratch repository the join runs over, its exit the join's. Red on a reader that does not parse the
# --- seen-red line, an owed set missing an added manifest row or a `New arm:` line, an empty owed set
# --- printed as nothing, and a malformed line skipped rather than refused. TOOL-dWitnessedBar-51 (AC2): a
# --- `New arm:` first field carrying a flag resolves to the leg whose argv holds the path and the flag, and
# --- a line quoted outside the Gates section owes nothing.
for _sr in 'seen:0:seen-red: fix added leg · ' 'unseen-gate:1:seen-red: fix added leg · NO RECORD' \
           'unseen-arm:1:seen-red: fix base leg · NO RECORD' \
           'unseen-arm-with-args:1:seen-red: fix args leg · NO RECORD' \
           'arm-outside-gates:0:seen-red: dFix adds or changes no gate · nothing joined' \
           'bad-line:2:2026-01-01-build-TOOL-dFix-1-1-acceptance-ledger.md:7: a seen-red line outside its grammar' \
           'empty:0:seen-red: dFix adds or changes no gate · nothing joined'; do
  _srp=${_sr%%:*}; _srw=${_sr#*:}; _srn=${_srw#*:}; _srw=${_srw%%:*}
  out=$("$_PY" "$HERE/seen_red.py" --fixture --plant "$_srp" 2>&1); _src=$?
  n=$((n+1)); [ "$_src" = "$_srw" ] || { echo "FAIL seen_red.py --fixture --plant $_srp exited $_src, expected $_srw:"; printf '%s\n' "$out" | sed 's/^/      /'; st=1; }
  hit "$_srn"
  [ "$_srp" != seen ] || hit ' · memory/builds/dFix/build/2026-01-01-build-TOOL-dFix-1-1-acceptance-ledger.md'   # AC1: its record named
done

# --- TOOL-dDeclaredLoop-22 S1 (AC1) — the recommendation door: a score record and the reason answering it,
# --- each read back with every field, five refusals naming their field and writing nothing, and both
# --- bound. Red on a factory that writes a score outside its set or a reason answering no record.
out=$("$_PY" "$HERE/build_records.py" --fixture --plant recommendation 2>&1)
hit 'build-records: PASS recommendation'

# --- PLAY-dOrderedCharter-55 S8 (AC8) — a pending kind: a copy of the record factory with one kind's
# --- entry declared pending imports, `read` exits 2 naming the unit, and `write_record` refuses it
# --- naming the unit with no file written. Red on a write_record that writes a pending kind.
out=$("$_PY" "$HERE/build_records.py" --fixture --plant pending-kind 2>&1)
hit 'build-records: PASS pending-kind'

# --- TOOL-dQuickFold-1 S6 (AC1 to AC5) — the spec fold: dFreeFlow's fold of deviation 15 replayed from this
# --- repository's objects, equal to the rev-5 blob outside the generated region, its retry, its default
# --- clause and its diff, then each refusal writing nothing. Red on another wrap width, a clock date, a
# --- spec-to-code record admitted, or a refusal that writes. TOOL-dQuickFold-5 S6: two arms, the synthetic
# --- cases' PASS line, and the replay's PASS line or its SKIP counted in n_skip, since a skipped replay
# --- prints no PASS line of its own.
out=$("$_PY" "$HERE/build_records.py" --fixture --plant fold 2>&1)
hit 'build-records: PASS fold refusals'
if grep -qF 'build-records: SKIP fold replay' <<<"$out"; then
  echo "skip the fold replay: $(grep -F 'build-records: SKIP fold replay' <<<"$out")"; n_skip=$((${n_skip:-0}+1))
else
  hit 'build-records: PASS fold replay'
fi

# --- TOOL-dTotalRecall-2 (AC1 to AC10) — the record door, `gov_record.py new <kind>`, each call in a clone of a
# --- seed repository holding this kit's registry, over a bare remote, AC7's twin clones among them. Red on
# --- a door writing a kind with no row or another door (AC1, AC9), a value reaching disk past the kind's check
# --- (AC2), a replay writing twice or a changed value overwriting (AC3, AC4), a mint that misses the build's
# --- lease or claim (AC5), a counter mint not keyed by the content key (AC6), a scaffold copied or its claim
# --- skipped (AC7), a template its own check refuses (AC8) and a name the door invented or a typed kind's
# --- (AC10). The lease and the counter arms need the unattended kit beside this one and skip ALOUD without it.
GRD="$TMP/grd"; GRS="$GRD/seed"
run_record_door() { (cd "$GRD/$1" && CLAUDE_CODE_SESSION_ID="${GR_SESSION-s-mine}" "$_PY" "$HERE/gov_record.py" new "${@:2}" 2>&1); }
run_record_deviation() { run_record_door "$1" deviation --build "$2" --unit "TOOL-$2-2" --title t --field "Departs from=TOOL-$2-2@rev-1" \
  --field 'Hand-off=spec-to-code' --field 'Before=b' --field 'After=a' --field 'Cause=builder discovery' \
  --field "Reason=$3" --field 'Evidence=e' --field "Risk=${4:-additive}" --field 'Approver=p' --field 'Follow-through=gap x' \
  --field "Caused-by=TOOL-$2-2"; }
mkdir -p "$GRS/$KIT_REL" "$GRS/memory/builds/dTotalRecall/spec" "$GRS/memory/builds/xLeased" "$GRS/memory/builds/xNew"
{ cat "$HERE/record-kinds.toml"
  printf '\n[[record-kind]]\nname = "planted"\nwriter = "runlog"\n'
  printf '\n[[record-kind]]\nname = "planted-ask"\nhome = "memory/builds/*/asks/*.md"\nid-rule = "<FAMILY>-<slug>-<seq>.md"\n'
  printf 'schema = { form = "fields", fields = ["Serves", "Text"] }\nwriter = "gov_record.py new planted-ask"\n'; } > "$GRS/$KIT_REL/record-kinds.toml"
printf 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n' > "$GRS/.memory-tree.conf"
printf 'RUN_CLAIMS="on"\n' > "$GRS/.unattended.conf"
cp "$HERE/SPEC-TEMPLATE.template.md" "$GRS/memory/TEMPLATE-SPEC.md"
for _gb in dTotalRecall xLeased xNew; do printf -- '---\nslug: %s\n---\n\n# %s\n' "$_gb" "$_gb" > "$GRS/memory/builds/$_gb/README.md"; done
printf '# TOOL-dTotalRecall-2 — the record door\n\n**Status:** INPROGRESS · rev-1 · 2026-09-01 · node d · Tier-2 · base 0123abcd\n' \
  > "$GRS/memory/builds/dTotalRecall/spec/2026-09-01-spec-TOOL-dTotalRecall-2.md"
mkdir -p "$GRS/memory/builds/xLeased/spec"   # TOOL-dTotalRecall-19: a deviation's Caused-by names a unit the corpus defines
printf '# TOOL-xLeased-2 — the leased unit\n\n**Status:** INPROGRESS · rev-1 · 2026-09-01 · node d · Tier-2 · base 0123abcd\n' \
  > "$GRS/memory/builds/xLeased/spec/2026-09-01-spec-TOOL-xLeased-2.md"
git -C "$GRS" init -q --template= . && git -C "$GRS" add -A && git -C "$GRS" commit -qm seed
git init -q --bare --template= "$GRD/r.git" && git -C "$GRS" push -q "$GRD/r.git" HEAD:refs/heads/main
git -C "$GRD/r.git" symbolic-ref HEAD refs/heads/main
git clone -q "$GRD/r.git" "$GRD/a" && git clone -q "$GRD/r.git" "$GRD/b"
git clone -q "$GRD/r.git" "$GRD/nr" && git -C "$GRD/nr" remote remove origin

out=$(run_record_door a nosuch); hit 'refused nosuch: no [[record-kind]] row of record-kinds.toml names nosuch'   # AC1
out=$(run_record_door a planted --build dTotalRecall --unit TOOL-dTotalRecall-2 --title t); hit 'refused planted: its door is runlog'
out=$(run_record_deviation a dTotalRecall r1 bogus; git -C "$GRD/a" status --porcelain)   # AC2: the kind's check names Risk, nothing on disk
hit 'refused deviation: Risk bogus is outside'; miss 'deviation-1.md'
out=$(run_record_deviation a dTotalRecall r1); hit 'minted under the session rule: no claim or lease for dTotalRecall'   # AC3, AC5's neither
hit 'wrote memory/builds/dTotalRecall/build/'; _grk=$(printf '%s\n' "$out" | sed -n 's/^wrote .* key //p')
out=$(run_record_deviation a dTotalRecall r1; echo "files $(git -C "$GRD/a" status --porcelain | wc -l | tr -d ' ')")
printf -v _grd_day '%(%Y-%m-%d)T' -1
hit "exists memory/builds/dTotalRecall/build/$_grd_day-build-TOOL-dTotalRecall-2-deviation-1.md key ${_grk:-NONE}"
hit 'files 1'
out=$(run_record_deviation a dTotalRecall r2); hit "TOOL-dTotalRecall-2-deviation-2.md key"   # AC4: a changed field writes the next <n>
out=$(run_record_door a spec TOOL-dTotalRecall-2 --tier 2); hit 'refused spec: --new-spec: memory/builds/dTotalRecall/spec/2026-09-01-spec-TOOL-dTotalRecall-2.md already carries'
out=$("$_PY" "$HERE/build_records.py" read "$GRD/a/memory/builds/dTotalRecall/build/$_grd_day-build-TOOL-dTotalRecall-2-deviation-1.md" >/dev/null 2>&1; echo "rc=$?"
      grep -m1 '^\*\*Serves:\*\*' "$GRD/a/memory/builds/dTotalRecall/build/"*-deviation-1.md)   # AC8
hit 'rc=0'; hit '**Serves:** deviation TOOL-dTotalRecall-2'
out=$("$_PY" -c 'import sys, tomllib
rows = tomllib.load(open(sys.argv[1], "rb"))["record-kind"]
print("hand fields:", [r["name"] for r in rows if r["schema"]["form"] == "fields" and r["writer"] == "hand"])
print("doors:", " ".join(r["name"] + "=" + r["writer"] for r in rows if r["name"] in ("research", "log", "deviation")))' "$HERE/record-kinds.toml")
hit 'hand fields: []'; hit 'log=gov_record.py new log'; hit 'research=gov_record.py new research'; hit 'deviation=gov_record.py new deviation'   # AC9
out=$(run_record_door a exception --build dTotalRecall --unit TOOL-dTotalRecall-2 --title t); hit 'refused exception: its door is build_records.py new exception'
out=$(run_record_door a research --build dTotalRecall --unit TOOL-dTotalRecall-2 --title t --name 2026-11-22-build-TOOL-dTotalRecall-2-probe --caused-by TOOL-dTotalRecall-2)   # AC10
hit 'wrote memory/builds/dTotalRecall/build/2026-11-22-build-TOOL-dTotalRecall-2-probe.md key'
out=$(grep -m1 '^\*\*Serves:\*\*' "$GRD/a/memory/builds/dTotalRecall/build/2026-11-22-build-TOOL-dTotalRecall-2-probe.md"); hit '**Serves:** research TOOL-dTotalRecall-2'
out=$(run_record_door a research --build dTotalRecall --unit TOOL-dTotalRecall-2 --title t --caused-by TOOL-dTotalRecall-2); hit 'refused research: --name <stem> is required'
out=$(run_record_door a research --build dTotalRecall --unit TOOL-dTotalRecall-2 --title t --caused-by TOOL-dTotalRecall-2 --name 2026-11-22-build-TOOL-dTotalRecall-2-deviation-9)
hit 'is a deviation record'"'"'s name, graded by that kind alone'
# TOOL-aStraightErrand-2 (AC1 to AC3): `new <kind> --help` of every kind the generic door writes, the kinds derived,
# never listed, holds the kind's fields, a typed kind's from `KINDS` with its closed sets and any other's from its row,
# and the `--name` sentence where the row has no `id-rule`; and its printed command line, run, writes. Red on a field or
# a sentence the help misses, or a line the door refuses, which the last case stages by cutting the `example` map.
git clone -q "$GRD/r.git" "$GRD/h"
out=$(cd "$GRD/h" && CLAUDE_CODE_SESSION_ID=s-mine "$_PY" - "$HERE" 2>&1 <<'PY'
import os, shlex, subprocess, sys
kit = sys.argv[1]
sys.path.insert(0, kit)
import build_records, gov_record
from record_kinds import read_record_kinds
door = os.path.join(kit, "gov_record.py")
CUT = ("import sys; sys.path.insert(0, sys.argv[1]); import build_records, gov_record; "
       "del build_records.KINDS['deviation']['example']; sys.argv = [sys.argv[2]]; "
       "sys.stdout.reconfigure(encoding='utf-8'); gov_record.main(['new', 'deviation', '--help'])")
def run(*args):
    p = subprocess.run([sys.executable, *args], capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout + p.stderr
def run_printed(text, stem=""):
    line = text.rstrip().splitlines()[-1].replace("<slug>", "dTotalRecall").replace("<unit id>", "TOOL-dTotalRecall-2")
    line = line.replace("<stem>", stem)
    return run(*shlex.split(line)[1:])
for row in read_record_kinds("."):
    kind = row["name"]
    if row["writer"] != build_records.DOOR_WRITER.format(kind) or kind in gov_record.KIND_HANDLERS:
        continue
    entry, (rc, text) = build_records.KINDS.get(kind, {}), run(door, "new", kind, "--help")
    fields = entry.get("required") or [f for f in row["schema"]["fields"] if f != "Serves"]
    wants = [", in order: " + (" · ".join(fields) or "none") + "\n"] + [f"{f} is one of: " + " · ".join(v) + "\n" for f, v in entry.get("closed", ())]
    wants += [] if row["id-rule"] else [f"--name <stem> is needed: the record is <stem>.md, and its path matches {row['home']}\n"]
    missed = [w for w in wants if w not in text]
    stem = os.path.basename(row["home"])[:-3].replace("*", "2026-11-23-build-TOOL-dTotalRecall-2-" + kind, 1).replace("*", "1")
    code, said = run_printed(text, stem) if rc == 0 else (rc, text)
    ok = rc == 0 and not missed and code == 0 and "\nwrote " in "\n" + said
    print("kind help:", "PASS" if ok else "FAIL", kind, "" if ok else (rc, missed, code, said))
print("example cut:", *run_printed(run("-c", CUT, kit, door)[1]))
print("another door:", *run(door, "new", "exception", "--help"))
print("planted row:", *run(door, "new", "planted-ask", "--help"))
PY
)
for _grh in deviation act quiesce census ruling log research design-record; do hit "kind help: PASS $_grh"; done; miss 'kind help: FAIL'
hit 'example cut: 2 refused deviation: Departs from'; hit 'another door: 2 refused exception: its door is build_records.py new exception'
hit 'the fields of planted-ask, each required, in order: Text'
run_record_door a spec TOOL-xNew-1 --tier 2 >/dev/null; (cd "$GRD/b" && "$_PY" "$HERE/gen_build_index.py" --new-spec TOOL-xNew-1 --tier 2 >/dev/null 2>&1)   # AC7, the twins
out=$(cmp "$GRD/a/memory/builds/xNew/spec/"*-spec-TOOL-xNew-1.md "$GRD/b/memory/builds/xNew/spec/"*-spec-TOOL-xNew-1.md 2>&1 && echo twins-equal); hit 'twins-equal'
out=$("$_PY" - "$HERE" "$GRD/rd" 2>&1 <<'PY'
import os, subprocess, sys
kit, base = sys.argv[1], sys.argv[2]
sys.path.insert(0, kit)
import backlog, gen_build_index as g
seed, remote, home = os.path.join(base, "seed"), os.path.join(base, "r.git"), "memory/builds/aFoo/README.md"
os.makedirs(seed)
asks = [backlog.render_ask_row(f"EXMP-aFoo-{n}", "2026-09-01", f"the mandated ask {n}", clauses=(
    ("seen", "`memory/builds/aFoo/README.md`@abc1234"), ("accept", "the row says what done looks like"))) for n in (3, 4)]
g._build_backlog_fixture(seed, {
    home: ("---\nslug: aFoo\nnode: a\nopened: 2026-09-01\nstreams: tool\nroster: EXMP\nids: EXMP-aFoo-1\n---\n\n# aFoo\n\n"
           + g.PLAN_OPEN + "\n" + g.PLAN_CLOSE + "\n\n" + g.MARK_OPEN + "\n" + g.MARK_CLOSE + "\n"),
    "memory/builds/aFoo/spec/2026-09-01-spec-aFoo-90.md": g._render_backlog_spec("EXMP-aFoo-90"),
    "memory/builds/aFoo/BACKLOG.md": g._render_backlog_file("aFoo", asks),
    "memory/" + g.CONTRACT_REGISTRY: g._render_contract_fixture([(home, "exempt")], "# the fixture registry\n"),
    g.kit_rel() + "/record-kinds.toml": '[[record-kind]]\nname = "build-readme"\nwriter = "gov_record.py new build-readme"\n',
    ".unattended.conf": 'RUN_CLAIMS="off"\n'})
run = lambda cwd, *a: subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True)
run(seed, "commit", "-q", "-m", "home", "--no-verify"); run(base, "init", "-q", "--bare", remote)
run(seed, "push", "-q", remote, "HEAD:refs/heads/main"); run(remote, "symbolic-ref", "HEAD", "refs/heads/main")
run(seed, "remote", "add", "origin", remote)
p = subprocess.run([sys.executable, os.path.join(kit, "gov_record.py"), "new", "build-readme", "dLoop", "--asks", "EXMP-aFoo-3",
                    "-4"], cwd=seed, capture_output=True, text=True, encoding="utf-8")
readme = os.path.join(seed, "memory/builds/dLoop/README.md")
print("rc", p.returncode, "slug-grammar", os.path.isfile(readme) and any(ln.startswith("slug-grammar:") for ln in open(readme, encoding="utf-8")),
      "claim", bool(subprocess.run(["git", "rev-parse", "-q", "--verify", "refs/gov/claims/dLoop"], cwd=remote,
                                   capture_output=True).stdout.strip()))
PY
)
hit 'rc 0 slug-grammar True claim True'   # AC7: the scaffold's README, its claim on the remote
_gru=$(resolve_kit_dir "$_PY" unattended unattended.sh "$HERE" 2>/dev/null) || _gru=""
if [ -n "$_gru" ]; then
  _grt=$(cd "$GRD/a" && bash -c '. "$1" >/dev/null 2>&1 || exit 2; load_driver_conf >/dev/null 2>&1; resolve_fleet_tag 2>/dev/null' _ \
         "$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)/$_gru/unattended.sh")
  write_record_lease() { # fleet tag · session -> the lease of xLeased on the remote, held live by them
    local now m; TZ=UTC0 printf -v now '%(%Y-%m-%dT%H:%M:%SZ)T' -1
    printf -v m 'gov-claim xLeased/build\n\nslug: xLeased\nnode: %s\nhost: h\nsession: %s\nkeepalive: k\nstatus: live\nlease-utc: %s\nbeat-utc: %s\nepoch: 1\nkind: build\nfleet-tag: %s\nrenews: yes' "$1" "$2" "$now" "$now" "$1"
    git -C "$GRD/a" push -q -f origin "$(git -C "$GRD/a" commit-tree "$(git -C "$GRD/a" mktree </dev/null)" -m "$m"):refs/gov/leases/xLeased/build"; }
  write_record_lease z s-other; out=$(run_record_deviation a xLeased r1); hit 'refused deviation: the build lease of xLeased reads live, held by z session s-other'   # AC5
  (cd "$GRD/a" && CLAUDE_CODE_SESSION_ID=s-other bash "$HERE/gov-claim.sh" slug xLeased --claimant aaaaaaaaaaaa >/dev/null 2>&1)
  write_record_lease "${_grt:-NONE}" s-mine; out=$(run_record_deviation a xLeased r2); hit 'wrote memory/builds/xLeased/build/'
  out=$(grep -h '^- \*\*Made-by:\*\*' "$GRD/a/memory/builds/xLeased/build/"*-deviation-1.md); hit '- **Made-by:** lease-xLeased'   # TOOL-dTotalRecall-19 AC2
  git -C "$GRD/a" push -q origin :refs/gov/leases/xLeased/build
  out=$(run_record_deviation a xLeased r3); hit 'refused deviation: the claim of xLeased (refs/gov/remote/claims/xLeased) is held by session s-other'
  out=$(GR_SESSION=s-other run_record_deviation a xLeased r4); hit 'wrote memory/builds/xLeased/build/'
  # TOOL-dTotalRecall-121 AC2: an unnamed holder is never this session, and a named one refuses an absent caller
  out=$(GR_SESSION='' run_record_deviation a xLeased r5)
  hit 'refused deviation: the claim of xLeased (refs/gov/remote/claims/xLeased) is held by session s-other, not this session absent'
  (cd "$GRD/a" && CLAUDE_CODE_SESSION_ID='' bash "$HERE/gov-claim.sh" slug dTotalRecall --claimant bbbbbbbbbbbb >/dev/null 2>&1)
  out=$(GR_SESSION='' run_record_deviation a dTotalRecall r5); hit 'minted under the session rule: the claim of dTotalRecall names no session'
  out=$(run_record_deviation a dTotalRecall r6); hit 'minted under the session rule: the claim of dTotalRecall names no session'
  out=$(run_record_door a planted-ask --build dTotalRecall --unit TOOL-dTotalRecall-2 --title t --field Text=hello --caused-by TOOL-dTotalRecall-2)   # AC6, over the remote
  _grc=$(git -C "$GRD/r.git" rev-parse -q --verify refs/gov/claims/asks/TOOL-dTotalRecall)
  _gri=$(printf '%s\n' "$out" | sed -n 's|^wrote memory/builds/dTotalRecall/asks/\(TOOL-dTotalRecall-[0-9]*\)\.md key .*|\1|p')
  out=$(run_record_door a planted-ask --build dTotalRecall --unit TOOL-dTotalRecall-2 --title t --field Text=hello --caused-by TOOL-dTotalRecall-2
        echo "tip $(git -C "$GRD/r.git" rev-parse -q --verify refs/gov/claims/asks/TOOL-dTotalRecall)")
  hit "exists memory/builds/dTotalRecall/asks/${_gri:-NONE}.md"; hit "tip ${_grc:-NONE}"
  _grn=$(git -C "$GRD/nr" grep -h -o -w -I -E 'TOOL-dTotalRecall-[0-9]+' HEAD | sed 's/.*-//' | sort -n | tail -1)
  out=$(run_record_door nr planted-ask --build dTotalRecall --unit TOOL-dTotalRecall-2 --title t --field Text=hello --caused-by TOOL-dTotalRecall-2
        run_record_door nr planted-ask --build dTotalRecall --unit TOOL-dTotalRecall-2 --title t --field Text=hello --caused-by TOOL-dTotalRecall-2)
  hit "wrote memory/builds/dTotalRecall/asks/TOOL-dTotalRecall-$((${_grn:-0} + 1)).md"
  hit "exists memory/builds/dTotalRecall/asks/TOOL-dTotalRecall-$((${_grn:-0} + 1)).md"
  # TOOL-dWellOiledMachine-32 AC10: the node writer, a sessionless mint under its build run's own lease and no other
  out=$("$_PY" "$HERE/build_records.py" --fixture --plant node-writer 2>&1); hit 'build-records: PASS node-writer'
else
  echo "skip the record door's lease and counter arms: no unattended kit beside this one, so its 13 arms are UNEXERCISED here"; n_skip=$((${n_skip:-0}+13))
fi

# --- TOOL-dTotalRecall-9 (AC3, AC4, AC5, AC7, AC8, AC9) — the record finder and the read budget, each plant of
# --- `record_find.py --fixture --plant <case>` a scratch repository with this kit, the playbook-render, memory-recall
# --- and policy kits copy-installed, run through its own door: a 41-record build prints 40 rows and a total line
# --- naming --kind (AC4); a question whose only answer is an archived decision returns its key, and with a
# --- successor beside it only the successor prints (AC5); a blob no tree holds is read from git and sectioned
# --- (AC7); an over-cap read set under each `memory.over-budget` value (AC8); a superseded decision handed to a
# --- builder refused, then marked (AC9); and the door's `new spec` over a skeleton lacking `## 6. Acceptance
# --- criteria` refused by tag, no file written (AC3). Red on the cap line cut, on `memory.superseded-slices`
# --- read and ignored, and on `check_sections` skipped.
# --- TOOL-dTotalRecall-116 (AC1, AC2): an address pinned to a blob that is not the key's is refused: an unknown key,
# --- and a file-name key over a file that is no record and over another record the index holds. Red on the
# --- whole-blob fallback; the second and third red on `check_blob_path` cut.
run_find_plant() { out=$("$_PY" "$HERE/record_find.py" --fixture --plant "$1" 2>&1); }
run_find_plant cap; hit '41 rows match; narrow with --kind, --build or --paths'; hit 'record-find: fixture cap · exit 0'
out_rows=$(grep -c ' · deviation · bFix · ' <<<"$out"); n=$((n+1)); [ "$out_rows" = 40 ] || { echo "FAIL record find printed $out_rows rows, not 40"; st=1; }
# --- TOOL-dWellOiledMachine-1004 (AC1, AC2): `--all` prints all 41 records and no total line, and a question beside it is
# --- refused before any index is read. Red on FIND_CAP kept under `--all`, and on the refusal cut.
run_find_plant cap-all; miss 'rows match'; hit 'record-find: fixture cap-all · exit 0'
out_rows=$(grep -c ' · deviation · bFix · ' <<<"$out"); n=$((n+1)); [ "$out_rows" = 41 ] || { echo "FAIL record find --all printed $out_rows rows, not 41"; st=1; }
out=$(cd "$HERE" && "$_PY" "$HERE/gov_record.py" find "a question" --all 2>&1); rc=$?; hit 'refused find: --all lists every record its filters match, and a question ranks its nearest 200'
n=$((n+1)); [ "$rc" = 2 ] || { echo "FAIL record find of a question with --all exited $rc, not 2"; st=1; }
run_find_plant archive; hit 'DEC-tFix-1 · - · - · '; hit 'memory/archive/2025-01-01-decisions.md:3'
run_find_plant superseded; hit 'DEC-tFix-2 · - · - · '; miss 'DEC-tFix-1 · '
run_find_plant unheld-blob; hit 'the second'; miss 'the third'; hit 'record-find: fixture unheld-blob · exit 0'
run_find_plant blob-unknown-key; hit 'refused show: key NO-SUCH-KEY names no record of the served view'; hit 'record-find: fixture blob-unknown-key · exit 2'
run_find_plant blob-foreign-text; hit ' is no version of 2026-01-01-build-TOOL-bFix-1-deviation-1'; hit 'record-find: fixture blob-foreign-text · exit 2'
run_find_plant blob-foreign-record; hit ' is no version of 2026-01-01-build-TOOL-bFix-1-deviation-1'; hit 'record-find: fixture blob-foreign-record · exit 2'
run_find_plant over-report; hit 'memory over budget: gov-builder 130000 B > 96000 B'; hit 'record-find: fixture over-report · exit 0'
run_find_plant over-refuse; hit 'refused budget: memory over budget: gov-builder 130000 B > 96000 B'; hit 'record-find: fixture over-refuse · exit 2'
run_find_plant over-off; hit 'read 2026-01-01-build-TOOL-bFix-1-deviation-big 130000 B'; miss 'memory over budget'; hit 'fixture over-off · exit 0'
run_find_plant superseded-refuse; hit 'refused budget: DEC-tFix-1 is superseded by DEC-tFix-2'; hit 'fixture superseded-refuse · exit 2'
run_find_plant superseded-mark; hit 'read DEC-tFix-1 '; hit ' B superseded-by DEC-tFix-2'; hit 'fixture superseded-mark · exit 0'
run_find_plant missing-section; hit 'lacks the required section(s) section.acceptance; nothing was written'
hit 'record-find: fixture missing-section · spec files 0'; hit 'record-find: fixture missing-section · exit 2'
# --- TOOL-dTotalRecall-121 AC5: a section outside the addressed record is refused, and the file's stem reaches it. Red
# --- on the pick that falls back to any section of the tag.
run_find_plant section-outside; hit 'refused show: tag section.outcome names no section of TOOL-bFix-11'
hit "the second's outcome"; hit 'record-find: fixture section-outside · file stem · exit 0'; hit 'record-find: fixture section-outside · exit 2'
# --- TOOL-dTotalRecall-122 AC2: a file defining its id twice answers the row whose extent holds the section, unpinned,
# --- pinned and at a blob no tree holds, and a pinned read with no tag the first row. Red on the one-row pinned read.
run_find_plant section-later-row; hit "read unpinned · the later row's outcome"; hit "read pinned · the later row's outcome"
hit "read unheld · the later row's outcome"; hit 'read no tag · ## TOOL-bFix-21 — the first row'
hit 'record-find: fixture section-later-row · exit 0'; hit 'record-find: fixture section-later-row · pinned · exit 0'
hit 'record-find: fixture section-later-row · unheld · exit 0'; hit 'record-find: fixture section-later-row · no tag · exit 0'
# --- TOOL-dTotalRecall-122 AC5: an id two files define answers the file whose own extent holds the section. Red on the
# --- candidate loop's containment cut.
run_find_plant section-second-file; hit "the second file's outcome"; hit 'record-find: fixture section-second-file · exit 0'
# --- TOOL-dTotalRecall-122 AC6: a blob only another worktree's tree holds, at two paths, answers the record's own path,
# --- and with no path row left is refused. Red on the path lookup cut, on a plain `min` and on the refusal cut.
run_find_plant other-tree; hit "the other tree's"; hit 'record-find: fixture other-tree · exit 0'
hit 'fixture other-tree · path memory/builds/bFix/build/2026-01-01-build-TOOL-bFix-1-deviation-1.md'
run_find_plant other-tree-unpathed; hit 'stands at no path the index holds'; hit 'record-find: fixture other-tree-unpathed · exit 2'
# --- TOOL-dLinkedLibrary-9 AC7, AC8: each `find` row carries the record's origin, `unrecorded` where its head carries
# --- none, and each `show` slice opens with its `origin <value>` line. Red on the origin field dropped from the row.
run_find_plant origin; hit 'notes-origin-a · research · bFix · reconstructed@0123abcd notes.md · '
hit 'notes-origin-b · research · bFix · unrecorded · '; hit 'origin reconstructed@0123abcd notes.md'; hit 'origin unrecorded'
hit 'record-find: fixture origin · show origin-a · exit 0'; hit 'record-find: fixture origin · exit 0'

# --- TOOL-dTotalRecall-121 AC7 — the shape-run check's plants, one per red branch of `check_shape_runs` and a green
# --- one, each `<case>|<exit>|<a line it must print>`. Red on each branch's red cut, whose plant then exits 0.
# --- TOOL-dWellOiledMachine-962 AC1 to AC3 — the act form's three: red on a check joining an act form to a review,
# --- a second door call writing `-2`, a form check grading no `Shape`, and a door admitting a field outside the form.
if command -v git >/dev/null 2>&1; then
  while IFS='|' read -r _srp _srx _srw; do
    out=$("$_PY" "$HERE/shape_run.py" --fixture --plant "$_srp" 2>&1); _brc=$?
    n=$((n+1)); [ "$_brc" = "$_srx" ] || { echo "FAIL shape_run.py --fixture --plant $_srp exited $_brc, expected $_srx"; st=1; }
    hit "$_srw"; hit "shape-run: fixture $_srp · exit $_srx"
  done <<'SRP'
equal|0|shape-run: green
malformed|1|-shape-run-1.md · Round is
cause-none|1|-shape-run-1.md · Caused-by 2026-01-01-review-TOOL-bFix-19 names no tracked
cause-two|1|names 2 tracked review records, memory/builds/bFix/reviews/2026-01-01-review-TOOL-bFix-1.md, memory/builds/bOther/reviews/
review-no-line|1|gives no parsed line: no column-0 review-shape line
review-refused-line|1|gives no parsed line: round
field-differs|1|-shape-run-1.md · Raw · record 4 · line 3
field-absent|1|-shape-run-1.md · Merged · record absent · line 0
act-equal|0|exists memory/builds/bFix/build/
act-shape-absent|1|-shape-run-1.md · Shape is missing
act-door-refused|0|refused shape-run: Round is outside the act form's fields
SRP
else
  echo "skip the shape-run plants: no git on this host, so their 33 arms are UNEXERCISED here"; n_skip=$((${n_skip:-0}+33))
fi

# --- TOOL-dTotalRecall-19 (AC1 to AC8) — every record names its cause. The door's header plant: a `log` with
# --- no `--caused-by` refused naming `Caused-by`, nothing written; an undefined cause refused; `Made-by`
# --- `owner` and, under this session's build lease, `lease-<slug>`, each read back by `read_header_edges`;
# --- one `--edge` line under its heading and the unregistered-type, missing-anchor and second-line refusals;
# --- `root = true` on the `log` row admitting no cause. Then the causes and orphan checks over a seeded
# --- legacy population: a legacy record read green, a causeless new record named, a typed kind declaring
# --- no `Caused-by` graded on its Serves unit, a two-record cause cycle both orphans, a claim-rooted build's
# --- record reached, and `none` seeding no section row; and `root = "yes"` red in the registry check. Red
# --- on the cause refusal cut and on the walk seeded from the records instead of the roots.
out=$("$_PY" "$HERE/build_records.py" --fixture --plant door-header 2>&1)
if grep -q 'build-records: SKIP door-header' <<<"$out"; then
  echo "skip the door-header plant: $out"; n_skip=$((${n_skip:-0}+1))
else
  hit 'build-records: PASS door-header — 26 cases'
fi
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant legacy 2>&1); hit 'record causes: 0 causeless · 0 orphan(s)'   # AC4
hit '2026-01-01-build-TOOL-fRoot-1-notes.md findings causes'; hit '2026-01-01-build-TOOL-fRoot-1-notes.md findings-2 causes'   # AC8
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant causeless 2>&1)   # AC6
hit 'record causes: causes · memory/builds/fRoot/build/2026-01-02-build-TOOL-fRoot-1-new.md · names no Caused-by'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant legacy-drained 2>&1); _brc=$?   # TOOL-dTotalRecall-120 AC1
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant legacy-drained exited $_brc, expected 0"; st=1; }
hit 'record causes: causes · memory/builds/fRoot/build/2026-01-02-build-TOOL-fRoot-1-new.md · names no Caused-by'
hit 'record causes: cause-writer · 0 code files under tools'; hit 'record causes: 3 backfilled · 0 not backfilled'
hit 'record causes: fixture legacy-drained · PASS'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant typed-causeless 2>&1); hit 'record causes: 0 causeless · 0 orphan(s)'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant orphan 2>&1)   # AC7
hit 'record causes: orphans · memory/builds/fRoot/build/2026-01-02-build-TOOL-fRoot-1-cycle-a.md'
hit 'record causes: orphans · memory/builds/fRoot/build/2026-01-02-build-TOOL-fRoot-1-cycle-b.md'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant claim-root 2>&1); hit 'record causes: 0 causeless · 0 orphan(s)'
hit 'record causes: fixture claim-root · claim · refs/gov/remote/claims/fClaim'   # TOOL-dTotalRecall-119 AC2: the CLI's cache ref
# --- TOOL-dWellOiledMachine-1005 (AC1 AC2) — an act id in `Made-by` resolves through the runtime kit's bindings: one
# --- this clone holds and one only the remote holds are green, one neither holds and one that does not parse are
# --- each red. Red on the `made-by` edge skipped by `check_causes`, and on `local` alone accepted.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant made-by-bound 2>&1); _brc=$?   # AC2
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant made-by-bound exited $_brc, expected 0"; st=1; }
hit 'record causes: 2 act id(s) in Made-by · 2 resolved'; miss 'record causes: causes ·'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant made-by-not-local 2>&1); _brc=$?   # AC1
n=$((n+1)); [ "$_brc" = 1 ] || { echo "FAIL record_causes.py --fixture --plant made-by-not-local exited $_brc, expected 1"; st=1; }
hit 'TOOL-fRoot-1-absent.md · Made-by act-5e6f7a8b9c0d does not resolve: not-local'
hit 'TOOL-fRoot-1-malformed.md · Made-by act-7c8d9e0f1a2b does not resolve: malformed'
hit 'record causes: 2 act id(s) in Made-by · 0 resolved'
# --- TOOL-aForeignRunner-1 (AC1 AC2) — a native cause is judged only where this clone holds a session binding of its
# --- build's node, and is named and counted where it is not; a cause no class matches, or none, is red everywhere. Red
# --- on any grader put back on `check_cause_target`, on the CAUSE_NATIVES test dropped, on a node read past a header
# --- (`check card`, whose binding names node f in its card alone), and on a claim's build misread, the fourth cause.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant cause-not-local 2>&1); _brc=$?   # AC1
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant cause-not-local exited $_brc, expected 0"; st=1; }
hit 'record causes: fixture cause-not-local · PASS'
hit 'check none · record causes: 4 cause(s) not judged · this clone holds no session binding of node f'
hit 'check other · record causes: 4 cause(s) not judged · this clone holds no session binding of node f'
hit 'check card · record causes: 4 cause(s) not judged · this clone holds no session binding of node f'
hit 'check none · record causes: not judged · claims/fKeyed · caused-by intake-key f0e1d2c3b4a5'
hit 'check own · record causes: causes · claims/fKeyed · caused-by f0e1d2c3b4a5 does not resolve: this node holds no intake-key'
hit 'check own · record causes: 0 cause(s) not judged'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant cause-malformed 2>&1); _brc=$?   # AC2
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant cause-malformed exited $_brc, expected 0"; st=1; }
hit 'record causes: fixture cause-malformed · PASS'
hit 'check none · record causes: 0 cause(s) not judged'; hit 'check other · record causes: 0 cause(s) not judged'; hit 'check own · record causes: 0 cause(s) not judged'
# ...and a session a `Gov-Session` trailer of a commit HEAD reaches names resolves with no binding of it anywhere, which
# is how CI resolves every session cause. Red on the trailer read cut from `read_session_ids`.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant cause-in-trailer 2>&1); _brc=$?
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant cause-in-trailer exited $_brc, expected 0"; st=1; }
hit 'record causes: fixture cause-in-trailer · PASS'; hit 'check none · record causes: 0 causeless · 0 orphan(s)'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant none 2>&1)   # AC8's none
hit 'record causes: record-kinds-legacy · 2 record row(s) (-), 0 section row(s) · memory.legacy-anchors none'; miss 'findings causes'
# --- TOOL-dTotalRecall-36 AC6 — the writer census: a code file under the fixture's tool root spelling a Serves
# --- literal and no cause is red at its line, and the legacy plant's census holds no file. Red on
# --- `check_cause_writers` cut from `--check`.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant writer-without-cause 2>&1)
hit 'planted/writer.py:2 · red'; hit '1 census file(s) · 0 kept · 1 red'; hit 'record causes: RED'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant legacy 2>&1); hit '0 census file(s) · 0 kept · 0 red'
# --- TOOL-dTotalRecall-49 AC3 — the as-built view's renderer is kept because its one output is a pinned
# --- instrument's legacy record, and the census reds that reason where DESIGN_VIEW's `-` row is cut. Red on
# --- S3's legacy-row test skipped for the reason.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant kept-instrument-not-legacy 2>&1); _brc=$?
n=$((n+1)); [ "$_brc" = 1 ] || { echo "FAIL record_causes.py --fixture --plant kept-instrument-not-legacy exited $_brc, expected 1"; st=1; }
hit '/asbuilt_view.py:2 · red · kept renders a pinned instrument'; hit '1 census file(s) · 0 kept · 1 red'
# --- TOOL-dTotalRecall-39 AC2 AC3 — one header reader: a typed record's bulleted `- **Caused-by:**` is read
# --- by the causes check and by the playbook kit's edge walk alike, and two such fields are one refusal of
# --- the walk naming both lines, no edge read. Red on the edge grammar's header site reading the column-0
# --- form only, its own reader instead of `tree_lib.read_header_edges`.
_bcr='memory/builds/tFix/build/2026-01-02-build-TOOL-tFix-1-deviation-1.md'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant bulleted-cause 2>&1); _brc=$?
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant bulleted-cause exited $_brc, expected 0"; st=1; }
hit 'record causes: 0 causeless · 0 orphan(s)'; hit "walk · caused-by $_bcr -> TOOL-tFix-1"
hit 'record causes: fixture bulleted-cause · PASS'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant bulleted-twice 2>&1); _brc=$?
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant bulleted-twice exited $_brc, expected 0"; st=1; }
hit "walk · refused · $_bcr: Caused-by is given twice, at lines 5 and 6"; miss "walk · caused-by $_bcr"
hit 'record causes: fixture bulleted-twice · PASS'
out=$("$_PY" - "$HERE" 2>&1 <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import record_kinds
row = {"name": "log", "tag": "record.log", "root": "yes"}
print(*[r for r in record_kinds.check_row(row, 1, set(), ".", "") if "root" in r])
PY
)
hit "row log: the column \`root\` 'yes' is not a boolean"   # AC5
# --- TOOL-dTotalRecall-51 (AC1 AC2 AC3) — a non-Markdown record's cause line wears its Serves line's comment
# --- prefix: the reader reads a `#`-prefixed cause in a `.py` record, refuses a bare cause under a `#` Serves
# --- line and a `#` cause under a Markdown record's bare one, each naming both lines; the causes check grades
# --- the prefixed `.py` record green, names the bare-cause `.sh` refused and the causeless `.sh` causeless,
# --- and leaves an `.html` record with a bare head ungraded. Red on the reader taking the column-0 form only
# --- and on the graded set kept to the Markdown members.
out=$("$_PY" - "$HERE" 2>&1 <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import tree_lib
print(tree_lib.read_header_edges("# **Serves:** log TOOL-dFix-1\n# **Caused-by:** TOOL-dFix-1\nprint(1)\n", "x.py"))
for path, text in (("x.sh", "# **Serves:** log TOOL-dFix-1\n**Caused-by:** TOOL-dFix-1\n"),
                   ("x.md", "**Serves:** log TOOL-dFix-1\n# **Caused-by:** TOOL-dFix-1\n")):
    try:
        print("read", path, tree_lib.read_header_edges(text, path))
    except ValueError as exc:
        print("refused", exc)
PY
)
hit "'type': 'caused-by', 'targets': ['TOOL-dFix-1']"   # AC1
hit 'refused x.sh: Caused-by line 2 `**Caused-by:** TOOL-dFix-1` wears a prefix other than its Serves line 1 `# **Serves:** log TOOL-dFix-1`'   # AC2
hit 'refused x.md: Caused-by line 2 `# **Caused-by:** TOOL-dFix-1` wears a prefix other than its Serves line 1 `**Serves:** log TOOL-dFix-1`'
_scr='memory/builds/fRoot/build/2026-01-02-build-TOOL-fRoot-1-probe'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant script-cause-prefixed 2>&1)   # AC1
hit 'record causes: 2 Markdown record(s) · 1 comment-headed'; hit 'record causes: 0 causeless · 0 orphan(s)'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant script-cause-bare 2>&1)   # AC2
hit "record causes: causes · $_scr.sh · its header is refused: $_scr.sh: Caused-by line 2"
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant script-causeless 2>&1)   # AC3
hit "record causes: causes · $_scr.sh · names no Caused-by"; miss 'atlas.html'
# --- TOOL-dTotalRecall-47 (AC1 AC3) — the cause backfill, `record_causes.py --backfill`: over a seeded legacy
# --- population it writes the cause line into the causeless new records only, a `.sh` record's behind its
# --- Serves line's prefix (TOOL-dTotalRecall-60 AC11 AC20), leaving the legacy records, the root kind's record
# --- and a no-id record, the last listed `not backfilled`; `--check` then names exactly that one and a second
# --- run writes nothing. A typed `-deviation-1.md` record and one whose Serves line is the head window's last
# --- line are refused, the fixture's status clean. Red on the verb writing a legacy record, on it writing a
# --- typed record and on the `not markdown` refusal restored. TOOL-dTotalRecall-66 AC18: a `.json` and a `.js`
# --- record under `//` gain a `//` cause line, and a bare-headed `.html` record, never graded, is in no line. Red
# --- on a lead of `# ` whatever the Serves line wears.
_bfr='memory/builds/fRoot/build/2026-01-02-build-TOOL-fRoot-1'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant backfill-selection 2>&1); _brc=$?   # AC1
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant backfill-selection exited $_brc, expected 0"; st=1; }
hit "backfill 1 · record causes: backfilled · $_bfr-new.md · Caused-by TOOL-fRoot-1"
hit "backfill 1 · record causes: backfilled · $_bfr-probe.sh · Caused-by TOOL-fRoot-1"
hit "$_bfr-probe.sh"":2:# **Caused-by:** TOOL-fRoot-1"
hit "$_bfr-json-prefixed.json"":2:// **Caused-by:** TOOL-fRoot-1"; hit "$_bfr-js-prefixed.js"":2:// **Caused-by:** TOOL-fRoot-1"
miss 'html-bare'
hit "backfill 1 · record causes: not backfilled · $_bfr-unbound.md · no id"
hit 'backfill 2 · record causes: 0 backfilled'; hit 'record causes: fixture backfill-selection · PASS'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant backfill-refusals 2>&1); _brc=$?   # AC3
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant backfill-refusals exited $_brc, expected 0"; st=1; }
hit "not backfilled · $_bfr-deviation-1.md · typed kind"; hit "not backfilled · $_bfr-late.md · head window"
miss 'fixture backfill-refusals · status'; hit 'record causes: fixture backfill-refusals · PASS'
# --- TOOL-dTotalRecall-60 AC13 — `--backfill --build fRoot` writes fRoot's causeless record and lists fClaim's
# --- `not backfilled`, the fixture's status naming the first alone. Red on the folder test skipped.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant other-build-causeless 2>&1); _brc=$?   # AC13
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant other-build-causeless exited $_brc, expected 0"; st=1; }
hit "backfill 1 · record causes: not backfilled · memory/builds/fClaim/build/2026-01-02-build-TOOL-fClaim-1-new.md · another build's record"
hit "backfill 1 · record causes: backfilled · $_bfr-new.md · Caused-by TOOL-fRoot-1"
hit 'record causes: fixture other-build-causeless · PASS'
# --- TOOL-dTotalRecall-66 AC19 — `--backfill --build` refuses a value that is no build slug whole, and one that
# --- names no tracked build README, with exit 2 naming it, the fixture's status clean. Red on the slug test and on
# --- the README test skipped.
for _bsp in 'build-slug-traversal:--build .. is no build slug' 'build-slug-absent:--build absentBuild names no tracked build README'; do
  out=$("$_PY" "$HERE/record_causes.py" --fixture --plant "${_bsp%%:*}" 2>&1); _brc=$?   # AC19
  n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant ${_bsp%%:*} exited $_brc, expected 0"; st=1; }
  hit "backfill 1 · record causes: refused · ${_bsp#*:}"; hit "record causes: fixture ${_bsp%%:*} · PASS"
  miss "fixture ${_bsp%%:*} · status"
done
# --- TOOL-dTotalRecall-50 (AC2 AC3) — the pinned writer: a pinned row of the fixture's own
# --- census-kept-paths.txt, TOOL-dTotalRecall-66 S36, is red, named, once its instrument spells the cause past its binding window and once its ask row leaves the backlog; a causeless
# --- departures record its glob reads passes causes and orphans while the row stands, its cause its first Serves
# --- unit, and is named once the row is cut. Red on the row's drain and filed-ask tests skipped and on S3's
# --- interim read skipped.
_pwr='census-kept-paths.txt memory/builds/fRoot/build/2026-01-01-build-TOOL-fRoot-1-deviations.py (ask TOOL-fRoot-2)'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant pinned-writer-drained 2>&1); _brc=$?   # AC2
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant pinned-writer-drained exited $_brc, expected 0"; st=1; }
hit "check 1 · record causes: RED cause-writer $_pwr: spells Caused-by past its binding window"
hit "check 2 · record causes: RED cause-writer $_pwr: names ask TOOL-fRoot-2, which is not a filed ask"
hit 'check 1 exit 1 · check 2 exit 1'; hit 'record causes: fixture pinned-writer-drained · PASS'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant departures-pinned 2>&1); _brc=$?   # AC3
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant departures-pinned exited $_brc, expected 0"; st=1; }
hit 'check 1 · record causes: 0 causeless · 0 orphan(s)'
hit 'check 2 · record causes: causes · memory/builds/fRoot/build/2026-01-02-build-TOOL-fRoot-1-departures-build.md · names no Caused-by'
hit 'check 1 exit 0 · check 2 exit 1'; hit 'record causes: fixture departures-pinned · PASS'
# --- TOOL-dTotalRecall-60 AC19 — a pinned row whose ask is still filed but reads WONTDO at HEAD is red naming
# --- the row and its ask. Red on the liveness test skipped, which leaves the check green.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant pinned-ask-closed 2>&1); _brc=$?   # AC19
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant pinned-ask-closed exited $_brc, expected 0"; st=1; }
hit "check 1 · record causes: RED cause-writer $_pwr: names ask TOOL-fRoot-2, which is not live: it reads WONTDO at HEAD"
hit 'record causes: fixture pinned-ask-closed · PASS'
# --- TOOL-dTotalRecall-66 AC20 — a pinned row whose ask is an open spec's id is red naming the row and the id as no
# --- filed ask. Red on the filed-ask test skipped, which reads the open spec as live and leaves the check green.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant pinned-ask-is-spec 2>&1); _brc=$?   # AC20
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant pinned-ask-is-spec exited $_brc, expected 0"; st=1; }
hit "check 1 · record causes: RED cause-writer ${_pwr%(*}(ask TOOL-fRoot-1): names ask TOOL-fRoot-1, which is not a filed ask"
hit 'record causes: fixture pinned-ask-is-spec · PASS'
# --- TOOL-dTotalRecall-66 AC13 (TOOL-dTotalRecall-58 AC1) — a census marker in a build folder's script is red by
# --- line, its pinned row standing. Red on `check_marker_domain` skipped, which leaves the check green.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant marker-in-build-script 2>&1); _brc=$?   # AC13
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant marker-in-build-script exited $_brc, expected 0"; st=1; }
hit '-deviations.py'':13: carries the `cause-writer` census marker'; hit 'record causes: fixture marker-in-build-script · PASS'
# --- TOOL-dTotalRecall-70 AC3 — its remedy names the registry under the tree's memory root. Red on the old remedy text.
hit 'is kept by a row of `memory/project/census-kept-paths.txt`'
# --- TOOL-dTotalRecall-60 AC26 — the renderer's kept reason on two files that are not it, a tool-root writer's
# --- marker and a build-folder script's keep row, is one red each while the renderer's own marker keeps it.
# --- Red on the file test skipped, which exits the plant 0.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant reason-on-other-file 2>&1); _brc=$?   # AC26
n=$((n+1)); [ "$_brc" = 1 ] || { echo "FAIL record_causes.py --fixture --plant reason-on-other-file exited $_brc, expected 1"; st=1; }
hit '/reason.py'':2: kept because it renders a pinned instrument'
hit 'RED cause-writer census-kept-paths.txt memory/builds/fRoot/build/2026-01-01-build-TOOL-fRoot-1-kept.py: kept because it renders'
hit '/asbuilt_view.py:2 · kept renders a pinned instrument'
n=$((n+1)); [ "$(grep -c 'record causes: RED ' <<<"$out")" = 2 ] || { echo "FAIL reason-on-other-file: want exactly two reds"; st=1; }
# --- TOOL-dTotalRecall-55 AC2 — a census keep row cannot outlive its hit: a build-folder script kept by a
# --- row of the fixture's own registry while it spells no Serves literal past its binding window is one red naming
# --- census-kept-paths.txt and its path, and the run exits 1. Red on S4's drain test skipped, which exits the plant 0.
_krd='memory/builds/fRoot/build/2026-01-01-build-TOOL-fRoot-1-kept.py'
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant kept-row-drained 2>&1); _brc=$?   # AC2
n=$((n+1)); [ "$_brc" = 1 ] || { echo "FAIL record_causes.py --fixture --plant kept-row-drained exited $_brc, expected 1"; st=1; }
hit "record causes: cause-writer · kept row · $_krd · red · drained"
hit "record causes: RED cause-writer census-kept-paths.txt $_krd: spells no Serves line past its binding window"
n=$((n+1)); [ "$(grep -c 'record causes: RED ' <<<"$out")" = 1 ] || { echo "FAIL kept-row-drained: want exactly one red"; st=1; }
# --- TOOL-dTotalRecall-76 AC5 — a caller's exported remote moves no census plant: under `GOV_REMOTE` and
# --- `GOV_DEFAULT_BRANCH` naming no remote of the fixture, each plant prints its one red. Red on the two names out
# --- of those `set_fixture_env` holds aside, which refuses each plant, exit 2.
out=$(GOV_REMOTE=nope GOV_DEFAULT_BRANCH=nope "$_PY" "$HERE/record_causes.py" --fixture --plant kept-row-drained 2>&1); _brc=$?   # AC5
n=$((n+1)); [ "$_brc" = 1 ] || { echo "FAIL kept-row-drained under an exported GOV_REMOTE exited $_brc, expected 1"; st=1; }
hit "record causes: RED cause-writer census-kept-paths.txt $_krd: spells no Serves line past its binding window"
n=$((n+1)); [ "$(grep -c 'record causes: RED ' <<<"$out")" = 1 ] || { echo "FAIL kept-row-drained under an exported GOV_REMOTE: want exactly one red"; st=1; }
out=$(GOV_REMOTE=nope GOV_DEFAULT_BRANCH=nope "$_PY" "$HERE/record_kinds.py" --fixture --plant alias-row-drained 2>&1); _brc=$?   # AC5
n=$((n+1)); [ "$_brc" = 1 ] || { echo "FAIL alias-row-drained under an exported GOV_REMOTE exited $_brc, expected 1"; st=1; }
hit "record-kinds: RED alias-compare census-kept-paths.txt memory/builds/bFix/build/2026-01-08-build-TOOL-bFix-1-kept.py: holds no raw compare"
n=$((n+1)); [ "$(grep -c 'record-kinds: RED ' <<<"$out")" = 1 ] || { echo "FAIL alias-row-drained under an exported GOV_REMOTE: want exactly one red"; st=1; }
# --- TOOL-dTotalRecall-88 AC6 — nothing of a caller's git environment moves a census plant: under a `GIT_AUTHOR_DATE`
# --- that is no date, each plant prints its one red. Red on either `run_fixture` entering `set_env_aside` over the
# --- git location names and the two remote names instead of `set_fixture_env`, which refuses its plant, exit 2.
out=$(GIT_AUTHOR_DATE=nope "$_PY" "$HERE/record_causes.py" --fixture --plant kept-row-drained 2>&1); _brc=$?   # AC6
n=$((n+1)); [ "$_brc" = 1 ] || { echo "FAIL kept-row-drained under an exported GIT_AUTHOR_DATE exited $_brc, expected 1"; st=1; }
hit "record causes: RED cause-writer census-kept-paths.txt $_krd: spells no Serves line past its binding window"
n=$((n+1)); [ "$(grep -c 'record causes: RED ' <<<"$out")" = 1 ] || { echo "FAIL kept-row-drained under an exported GIT_AUTHOR_DATE: want exactly one red"; st=1; }
out=$(GIT_AUTHOR_DATE=nope "$_PY" "$HERE/record_kinds.py" --fixture --plant alias-row-drained 2>&1); _brc=$?   # AC6
n=$((n+1)); [ "$_brc" = 1 ] || { echo "FAIL alias-row-drained under an exported GIT_AUTHOR_DATE exited $_brc, expected 1"; st=1; }
hit "record-kinds: RED alias-compare census-kept-paths.txt memory/builds/bFix/build/2026-01-08-build-TOOL-bFix-1-kept.py: holds no raw compare"
n=$((n+1)); [ "$(grep -c 'record-kinds: RED ' <<<"$out")" = 1 ] || { echo "FAIL alias-row-drained under an exported GIT_AUTHOR_DATE: want exactly one red"; st=1; }
# --- TOOL-dTotalRecall-57 AC1 — a keep row may name only a build folder's file: a registry whose one row names a
# --- Python file in the `planted` folder under the fixture's tool root is one red naming that path and the
# --- census marker, and the run exits 1. Red on the domain match skipped, which reads the row as a keep and
# --- exits the plant 0.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant kept-row-editable 2>&1); _brc=$?   # AC1
n=$((n+1)); [ "$_brc" = 1 ] || { echo "FAIL record_causes.py --fixture --plant kept-row-editable exited $_brc, expected 1"; st=1; }
hit "record causes: RED cause-writer census-kept-paths.txt row "
n=$((n+1)); [ "$(grep 'record causes: RED ' <<<"$out" | grep '/editable.py' | grep -c 'census: kept')" = 1 ] || { echo "FAIL kept-row-editable: want exactly one red naming the row and the marker"; st=1; }
# --- TOOL-dTotalRecall-66 AC1 AC9 — a keep row is drained once its file is no hit, whatever the cause: a script
# --- that spells its cause past the binding window, and one never added to git; and a row naming a path with a `..`
# --- segment, or a file under a folder inside `build/`, is refused. Each is one red naming the registry and the
# --- path, exit 1. Red on the hit test skipped and on the domain match skipped, which exit the plants 0 or name a drain.
while IFS='|' read -r _krp _krs; do
  out=$("$_PY" "$HERE/record_causes.py" --fixture --plant "$_krp" 2>&1); _brc=$?   # AC1 AC9
  n=$((n+1)); [ "$_brc" = 1 ] || { echo "FAIL record_causes.py --fixture --plant $_krp exited $_brc, expected 1"; st=1; }
  hit "record causes: RED cause-writer census-kept-paths.txt $_krs"
  n=$((n+1)); [ "$(grep -c 'record causes: RED ' <<<"$out")" = 1 ] || { echo "FAIL $_krp: want exactly one red"; st=1; }
done <<KRP
kept-row-caused|$_krd: spells Caused-by past its binding window
kept-row-untracked|$_krd: is no file the build-folder walk reads
kept-row-traversal|row memory/builds/../build/traversal.py: is no file under
kept-row-nested|row memory/builds/fRoot/build/nested/nested.py: is no file under
KRP
# --- TOOL-dTotalRecall-70 AC2 — a reason of several words survives whole, a plain keep's on its line and a pinned
# --- writer's in its row. Red on the reason split at a space.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant kept-row-multiword 2>&1); _brc=$?   # AC2
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant kept-row-multiword exited $_brc, expected 0"; st=1; }
hit "cause-writer · $_krd"":13 · kept outside the write set"; hit 'pinned reason · pinned instrument'
hit 'record causes: fixture kept-row-multiword · PASS'
# --- TOOL-dTotalRecall-70 AC2 AC4 — a registry holding a row of the wrong field count, one of an unknown census, or
# --- a second row for one census and path is refused by line, and its hits read unkept. Red on each refusal
# --- skipped, which exits its plant 0.
while IFS='|' read -r _krp _krc _krs; do
  out=$("$_PY" "$HERE/record_causes.py" --fixture --plant "$_krp" 2>&1); _brc=$?   # AC2 AC4
  n=$((n+1)); [ "$_brc" = 1 ] || { echo "FAIL record_causes.py --fixture --plant $_krp exited $_brc, expected 1"; st=1; }
  hit "record causes: RED cause-writer census-kept-paths.txt: $_krs"
  n=$((n+1)); [ "$(grep -c 'record causes: RED ' <<<"$out")" = "$_krc" ] || { echo "FAIL $_krp: want exactly $_krc red(s)"; st=1; }
done <<KRP
kept-row-arity|1|line 2: not the key's fields
kept-row-unknown-census|1|line 2: census 'check_cause_writer' is none of
kept-row-duplicate|2|line 3: a second row for check_cause_writers $_krd, the first at line 2
KRP
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant kept-row-arity 2>&1)   # AC2: its second row too
hit "; line 3: not the key's fields"
# --- TOOL-dTotalRecall-66 AC7 — the row's domain is the conf's memory root: under `MEMORY_ROOT=docs/memory` a
# --- build-folder row keeps its hit. Red on the literal `memory` root, which refuses the row.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant kept-row-docs-root 2>&1); _brc=$?   # AC7
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant kept-row-docs-root exited $_brc, expected 0"; st=1; }
hit "cause-writer · docs/$_krd"":13 · kept outside the write set"
# --- TOOL-dTotalRecall-73 AC2 — the keep registry has one home, under the conf's memory root: under
# --- `MEMORY_ROOT=docs/memory` a registration at the literal home under `memory/` is one red naming both homes, and
# --- each line names its own. Red on the comparison skipped in `check_kept_home`, which exits the plant 0.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant kept-home-rooted 2>&1); _brc=$?   # AC2
n=$((n+1)); [ "$_brc" = 1 ] || { echo "FAIL record_causes.py --fixture --plant kept-home-rooted exited $_brc, expected 1"; st=1; }
hit 'cause-writer · keep registry · read at docs/memory/project/census-kept-paths.txt'
hit 'cause-writer · keep registry · registered at memory/project/census-kept-paths.txt in '
n=$((n+1)); [ "$(grep -c 'record causes: RED ' <<<"$out")" = 1 ] || { echo "FAIL kept-home-rooted: want exactly one red"; st=1; }
n=$((n+1)); [ "$(grep 'record causes: RED ' <<<"$out" | grep 'the censuses read docs/memory/project/census-kept-paths.txt and' | grep -c 'registers memory/project/census-kept-paths.txt,')" = 1 ] || { echo "FAIL kept-home-rooted: want its red naming both homes"; st=1; }
# --- TOOL-dTotalRecall-87 AC2 AC3 — the memory root the home joins is resolved once: under `MEMORY_ROOT=docs/memory/`
# --- the census reads and the ledger registers one home, no doubled slash and no red, and a declared blank is one red
# --- naming `MEMORY_ROOT`, the home read nowhere. Red on the conf's raw value joined in `resolve_kept_home`.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant kept-home-trailing-root 2>&1); _brc=$?   # AC2
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant kept-home-trailing-root exited $_brc, expected 0"; st=1; }
hit 'cause-writer · keep registry · read at docs/memory/project/census-kept-paths.txt'
hit 'cause-writer · keep registry · registered at docs/memory/project/census-kept-paths.txt in '
n=$((n+1)); [ "$(grep -c 'record causes: RED ' <<<"$out")" = 0 ] || { echo "FAIL kept-home-trailing-root: want no red"; st=1; }
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant kept-root-blank 2>&1); _brc=$?   # AC3
n=$((n+1)); [ "$_brc" = 1 ] || { echo "FAIL record_causes.py --fixture --plant kept-root-blank exited $_brc, expected 1"; st=1; }
hit 'cause-writer · keep registry · read nowhere: MEMORY_ROOT='
hit 'record causes: RED cause-writer MEMORY_ROOT='
n=$((n+1)); [ "$(grep -c 'record causes: RED ' <<<"$out")" = 1 ] || { echo "FAIL kept-root-blank: want exactly one red"; st=1; }
n=$((n+1)); [ "$(grep -c 'keep registry · read at' <<<"$out")" = 0 ] || { echo "FAIL kept-root-blank: want no read at line"; st=1; }
# --- TOOL-dTotalRecall-65 AC3 — the kit holds no keep row: in a fixture with no census-kept-paths.txt the check
# --- is green naming no kept or drained row, and the reader answers none for either census. Red on one
# --- engine-held row returned beside the registry's, which exits the plant 1.
out=$("$_PY" "$HERE/record_causes.py" --fixture --plant adopter-no-registry 2>&1); _brc=$?   # AC3
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL record_causes.py --fixture --plant adopter-no-registry exited $_brc, expected 0"; st=1; }
hit 'record causes: fixture adopter-no-registry · PASS'

# --- TOOL-dTotalRecall-121 AC8 — the census's three literal plants: a Serves literal past another's cause line, a
# --- second literal of one file, and a literal beside a kept one, each red by its own line. Red on a census by file.
for _crp in literal-without-cause duplicate-cause unmarked-writer; do
  out=$("$_PY" "$HERE/record_causes.py" --fixture --plant "$_crp" 2>&1); hit "record causes: fixture $_crp · PASS"
done
# --- TOOL-dTotalRecall-121 AC6 — the kind registry's plants, every `PLANTS` member of the module in a table of its
# --- selftest. Red on a plant added to the tuple and to no table.
out=$("$_PY" "$HERE/record_kinds.py" --selftest 2>&1); _brc=$?
n=$((n+1)); [ "$_brc" = 0 ] || { echo "FAIL the record-kinds selftest exited $_brc, expected 0"; st=1; }
hit 'record-kinds: selftest PASS · '
# --- TOOL-dTotalRecall-121 AC8 — the join: every `PLANTS` member of the four modules is a whole word of a live line of
# --- this suite, and the selftest call above stands on one. Red on an arm cut. What it does not check: that the arm
# --- asserts anything, and a member that is also a common word of another line.
out=$("$_PY" - "$HERE" "$HERE/check-memory-hygiene.test.sh" 2>&1 <<'JOIN'
import importlib, pathlib, re, sys
sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1])
live = [ln for ln in pathlib.Path(sys.argv[2]).read_text(encoding="utf-8").splitlines() if not ln.lstrip().startswith("#")]
unrun = [f"{name} {p}" for name in ("build_records", "record_causes", "record_find", "shape_run")
         for p in importlib.import_module(name).PLANTS
         if not any(re.search(r"(?<![\w-])" + re.escape(p) + r"(?![\w-])", ln) for ln in live)]
if not any("record_kinds.py" + '" --self' + "test" in ln for ln in live):
    unrun.append("record_kinds its selftest")
print("plant join: " + (", ".join(unrun) + " on no live line" if unrun else "every plant on a live line"))
JOIN
)
hit 'plant join: every plant on a live line'

# --- TOOL-dTotalRecall-7 (AC4 AC5 AC6 AC7 AC10 AC11 AC12) — the ask door, `gov_record.py new ask`: the plant
# --- runs the refuse, undeclared-family, file, replay, grade, refused-read and refused-filing-on-a-remote
# --- cases, each in a seed under the host temp directory. Red on a grade after the write, a family check
# --- cut, a mint before the grade and a listing cut. It needs the policy, unattended and loop kits beside
# --- this one and skips ALOUD without them. TOOL-dTotalRecall-41 (AC1 AC2 AC3 AC4) adds the cases
# --- text-newline, text-separator, pointer-cr, sev-newline, graded-args-not-row and two-rows-added under the
# --- same PASS hit: red on the check_row_value calls cut, the argument mapping graded and the count cut.
out=$("$_PY" "$HERE/build_records.py" --fixture --plant ask-door 2>&1)
if grep -qF 'build-records: SKIP ask-door' <<<"$out"; then
  echo "skip the ask door's plant: $(grep -F 'build-records: SKIP ask-door' <<<"$out"), so its 2 arms are UNEXERCISED here"; n_skip=$((${n_skip:-0}+2))
else
  hit 'build-records: PASS ask-door — 25 cases'
  miss 'build-records: FAIL'
fi

# --- TOOL-aQueuedLanding-2 (AC1 to AC6) — an override of the bar files the reds it leaves as one ask of its build:
# --- the plant runs `new override` over a planted gate ledger, each case in a scratch repository with a bare remote
# --- of its own. Red with the call of `write_owed_ask` cut from `main`. It needs the policy, playbook, unattended
# --- and loop kits beside this one and skips ALOUD without them.
out=$("$_PY" "$HERE/build_records.py" --fixture --plant override-reds 2>&1)
if grep -qF 'build-records: SKIP override-reds' <<<"$out"; then
  echo "skip the override's plant: $(grep -F 'build-records: SKIP override-reds' <<<"$out"), so its 2 arms are UNEXERCISED here"; n_skip=$((${n_skip:-0}+2))
else
  hit 'build-records: PASS override-reds — 24 cases'
  miss 'build-records: FAIL'
fi

# --- TOOL-aNimbleMend-9 S7 (AC2 to AC6) — the red-fix door and its join: the plant stages, in a scratch
# --- repository of its own, the door deriving Commit and Files from an abbreviated rev, its three
# --- refusals, an owed fix at HEAD, the --staged form red and then green, the clean join and each of J1
# --- to J6, and FAILs naming any case that did not hold. Red on a door that stores the rev as typed or
# --- writes for a commit that is no fix of the leg, and on a join that misses a finding.
out=$("$_PY" "$HERE/build_records.py" --fixture --plant red-fix-join 2>&1)
hit 'build-records: PASS red-fix-join'
miss 'build-records: FAIL'

# --- TOOL-dLinkedLibrary-112 S4 (AC1, AC2) — the red-fix door's derived Rerun: the plant plants a gate
# --- ledger per case and runs the door, `ok` and `retried` at the fix's child writing the green form and a
# --- `fail` row, a head before the fix, a head on a side branch and no ledger each the OWED form, then
# --- parses each value back and two typed values as legacy. Red on a door that grades the status alone.
out=$("$_PY" "$HERE/build_records.py" --fixture --plant red-fix-rerun 2>&1)
hit 'build-records: PASS red-fix-rerun'
miss 'build-records: FAIL'

# --- TOOL-dLinkedLibrary-114 S5 (AC1, AC2) — `seen red-fix`: the plant writes a fix before a base and one fix
# --- a leg after it through the door, plants a ledger and reads each state: a green Rerun and a ledger `ok`
# --- after the fix SEEN, a `fail` after it RED, an `ok` at the base, a `fail` off HEAD and a held leg with no
# --- row OWED, the fix before the base unprinted, exit 1 over the range and 0 over its all-SEEN tail. Red on
# --- a verb that reads a ledger row's status without its head, which reads the `ok` at the base SEEN.
out=$("$_PY" "$HERE/build_records.py" --fixture --plant red-fix-seen 2>&1)
hit 'build-records: PASS red-fix-seen'
miss 'build-records: FAIL'

# --- TOOL-aNimbleMend-9 S5 (AC7) — CHECK 31 THROUGH THE ENGINE, in a tree of its own. A fix at HEAD with
# --- no record is owed and passes the full run, and fails --staged, the commit that must be its
# --- record's; one commit later the unrecorded fix is below HEAD and check 31 fails naming it; and with
# --- its record written through the door and staged, check 31 passes on the join's summary line. Red
# --- on a check that is not wired, that --only does not select, or that reads no trailer or no record.
RF31=$TMP/rf31
mkdir -p "$RF31/memory/builds/tFix/spec" && git -C "$RF31" init -q --template= .
printf 'MEMORY_ROOT=memory\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\n' > "$RF31/.memory-tree.conf"
printf '# ARCH-tFix-1 — a unit\n\n**Status:** INPROGRESS · rev-1 · 2026-11-12 · node a · Tier-2 · base 0123abcd\n' > "$RF31/memory/builds/tFix/spec/2026-11-12-spec-ARCH-tFix-1.md"
write_rf31_commit() { ( cd "$RF31" && git add -A && git -c user.email=f@x -c user.name=f -c commit.gpgsign=false commit -q --no-verify "$@" ) >/dev/null 2>&1; }
run_rf31_gate() { ( cd "$RF31" && bash "$SCRIPT" "$@" 2>&1 ); }
write_rf31_commit -m 'a fix' -m 'Red-fix: the fixture leg'
out=$(run_rf31_gate --only 31); rf31rc=$?
n=$((n+1)); [ "$rf31rc" = 0 ] || { echo "FAIL check 31 through the engine: a fix at HEAD whose record is not yet due exited $rf31rc, not 0"; st=1; }
hit '1 owed'
out=$(run_rf31_gate --staged)
chit 31 'the fixture leg · the fix commit has no red-fix record'
printf 'later\n' > "$RF31/later.txt"; write_rf31_commit -m 'one more commit'
out=$(run_rf31_gate --only 31); rf31rc=$?
n=$((n+1)); [ "$rf31rc" = 1 ] || { echo "FAIL check 31 through the engine: an unrecorded fix below HEAD exited $rf31rc, not 1"; st=1; }
chit 31 'the fixture leg · the fix commit has no red-fix record'
chit 31 'a Red-fix: commit and its red-fix record disagree; write the record with build_records.py new red-fix'
"$_PY" "$HERE/build_records.py" new red-fix --root "$RF31" --build tFix --unit ARCH-tFix-1 --leg 'the fixture leg' \
  --red-line 'FAIL the fixture leg' --commit 'HEAD~1' >/dev/null 2>&1
git -C "$RF31" add -A >/dev/null 2>&1
out=$(run_rf31_gate --only 31); rf31rc=$?
n=$((n+1)); [ "$rf31rc" = 0 ] || { echo "FAIL check 31 through the engine: a fix with its record staged exited $rf31rc, not 0"; st=1; }
hit 'memory-hygiene: check 31: red-fix join · 1 fix commit(s) · 1 record(s) · 0 owed'
# --- The join's exit 2: the fix commit's loose object is removed, so the join's `git log` cannot walk
# --- HEAD's parent and check 31 fails on a join nobody could read. Last, since it breaks the fixture.
rf31sha=$(git -C "$RF31" rev-parse 'HEAD~1'); rm -f "$RF31/.git/objects/${rf31sha:0:2}/${rf31sha:2}"
out=$(run_rf31_gate --only 31)
chit 31 'the red-fix join could not be read, so no Red-fix: commit was joined to its record'

# --- TOOL-dIndexedDesign-13 AC2 to AC5 — THE SCOUT'S RETURN, in a tree of its own. One record at both caps
# --- conforms; each plant edits it and the CLI names the fault, and check 32 names the misordered one, clears
# --- the conforming one beside a `research` record it passes over, and fails on an index naming no commit.
# --- RED at the close by dropping the `- c5` line write_rs32_record writes, the sketch line a MUST duplicates.
# --- TOOL-dIndexedDesign-14 AC7: a bug class line reds under the dark cap, and one the index's catalogue lacks is
# --- named. RED at the close by dropping the `classes` arm from `tree_lib.py`'s check_reuse_scout.
RS32=$TMP/rs32; RS32REC=$RS32/memory/builds/tFix/build/2026-12-26-build-ARCH-tFix-1-reuse-scout.md
mkdir -p "$RS32/memory/builds/tFix/build" "$RS32/memory/gotchas" "$RS32/kits" && git -C "$RS32" init -q --template= .
printf 'MEMORY_ROOT=memory\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\n' > "$RS32/.memory-tree.conf"
printf 'def build_a%s(): pass\n' 1 2 3 4 5 6 7 8 9 10 11 12 13 > "$RS32/kits/a.py"
printf -- '---\nname: held-class\ndescription: d\n---\n\nFires on `kits/a.py`. No machine gate.\n' > "$RS32/memory/gotchas/held-class.md"
write_rs32_commit() { ( cd "$RS32" && git add -A && git -c user.email=f@x -c user.name=f -c commit.gpgsign=false commit -q --allow-empty --no-verify "$@" ) >/dev/null 2>&1; }
write_rs32_commit -m 'the implementation'
RS32SHA=$(git -C "$RS32" rev-parse --short=8 HEAD)
write_rs32_record() { # [<sed expression>] — the conforming record, then the plant's edit of it
  local _k
  { printf '**Serves:** seams ARCH-tFix-1\n**Index:** %s\n\n## Needs\n- one\n- two\n- three\n\n## Sketch\n' "$RS32SHA"
    for _k in 1 2 3 4 5 6; do printf -- '- c%s — component %s\n' "$_k" "$_k"; done
    printf '\n## Anchors\n- the kit — kits/a.py :: build_a1\n\n## Census\n- exit code: 1 on a finding (5 of 6)\n\n## Matches\n'
    for _k in 1 2 3 4 5; do printf -- '- MUST kits/a.py :: build_a%s — call it · duplicates c%s\n' "$_k" "$_k"; done
    for _k in 6 7 8 9 10 11 12; do printf -- '- SHOULD kits/a.py :: build_a%s — extend it\n' "$_k"; done
    printf '\n## Unmet\nnone\n\n## Bug classes\nnone\n\n## Establishes\n'
    for _k in 1 2 3 4 5 6 7 8 9 10 11 12; do printf -- '- seam-%s · seam · kits/a.py :: build_a%s\n' "$_k" "$_k"; done
  } > "$RS32REC"
  [ -z "${1:-}" ] || sed -i -e "$1" "$RS32REC"
}
run_rs32_gate() { ( cd "$RS32" && bash "$SCRIPT" "$@" 2>&1 ); }
check_rs32() { # <label> <want exit> <text the output must hold> [<sed expression>]
  local _rc
  write_rs32_record "${4:-}"; git -C "$RS32" add -A 2>/dev/null
  out=$(cd "$RS32" && "$_PY" "$HERE/gen_build_index.py" --reuse-scouts tFix --check 2>&1); _rc=$?
  n=$((n+1)); [ "$_rc" = "$2" ] || { echo "FAIL [scout return] $1: exit $_rc, wanted $2"; st=1; }
  hit "$3"
}
check_rs32 'at both caps' 0 '1 seams record(s) graded, 0 finding(s), 0 research record(s) passed over'
check_rs32 'a match past the cap' 1 '13 matches, past MATCH_CAP 12' \
  '/build_a12 — /a - SHOULD kits/a.py :: build_a13 — extend it'
check_rs32 'a MUST past the cap' 1 '6 MUSTs, past MUST_CAP 5' \
  's/^- SHOULD kits.a.py :: build_a6 — extend it$/- MUST kits\/a.py :: build_a6 — call it · duplicates c6/'
check_rs32 'a SHOULD before a MUST' 1 'the MUST kits/a.py :: build_a2 stands after a SHOULD' \
  's/^- MUST kits.a.py :: build_a1 — call it · duplicates c1$/- SHOULD kits\/a.py :: build_a1 — extend it/'
check_rs32 'a MUST naming no sketch line' 1 'the MUST kits/a.py :: build_a2 duplicates nothing: no `## Sketch` line is c9' 's/duplicates c2$/duplicates c9/'
check_rs32 'a MUST whose symbol is absent' 1 "kits/a.py at $RS32SHA holds no \`absent_symbol\`" 's/build_a3\( \|$\)/absent_symbol\1/'
printf '# build_x names it\nheld = "build_x"\n' >> "$RS32/kits/a.py"; printf 'key_x = 1\n# key_y = 1\n' > "$RS32/kits/a.toml"; write_rs32_commit -m 'the shapes'
RS32SHA=$(git -C "$RS32" rev-parse --short=8 HEAD)
check_rs32 'a MUST whose symbol a comment and a string name' 1 "kits/a.py at $RS32SHA names \`build_x\` and defines it nowhere" 's/build_a3\( \|$\)/build_x\1/'   # TOOL-dIndexedDesign-38 AC21
check_rs32 'a MUST whose symbol sits in a longer one' 1 "kits/a.py at $RS32SHA holds no \`build_a\`" 's/build_a3\( \|$\)/build_a\1/'
check_rs32 'a MUST on a TOML key' 0 '0 finding(s)' 's/a.py :: build_a3\( \|$\)/a.toml :: key_x\1/'
check_rs32 'a MUST on a commented TOML key' 1 "kits/a.toml at $RS32SHA names \`key_y\` and defines it nowhere" 's/a.py :: build_a3\( \|$\)/a.toml :: key_y\1/'
# --- TOOL-dIndexedDesign-46 AC13: each other shape that defines a symbol, and a symbol holding `(` read as its own text.
# --- RED at the close by dropping the `const` shape from `tree_lib.py`'s _JS_SHAPES, then the `re.escape` beside it.
printf 'class ShapeOne:\n    pass\nSHAPE_TWO = 1\n' >> "$RS32/kits/a.py"; printf 'shape_three() {\n  :\n}\n' > "$RS32/kits/a.sh"
printf 'const shapeFour = 1\n' > "$RS32/kits/a.js"; printf 'open(x) = 1\nopeny = 1\n' > "$RS32/kits/b.toml"; write_rs32_commit -m 'the other shapes'
RS32SHA=$(git -C "$RS32" rev-parse --short=8 HEAD)
check_rs32 'a MUST on a class' 0 '0 finding(s)' 's/build_a3\( \|$\)/ShapeOne\1/'
check_rs32 'a MUST on a module constant' 0 '0 finding(s)' 's/build_a3\( \|$\)/SHAPE_TWO\1/'
check_rs32 'a MUST on a shell function' 0 '0 finding(s)' 's/a.py :: build_a3\( \|$\)/a.sh :: shape_three\1/'
check_rs32 'a MUST on a JS const' 0 '0 finding(s)' 's/a.py :: build_a3\( \|$\)/a.js :: shapeFour\1/'
check_rs32 'a MUST whose symbol holds a parenthesis' 0 '0 finding(s)' 's/a.py :: build_a3\( \|$\)/b.toml :: open(x)\1/'
check_rs32 'a MUST whose symbol matches as a pattern alone' 1 "kits/b.toml at $RS32SHA holds no \`open(y)\`" 's/a.py :: build_a3\( \|$\)/b.toml :: open(y)\1/'
# --- TOOL-dIndexedDesign-46, the closing review's M4: each definition `check_symbol_defined` once denied, and beside it a
# --- twin that names the symbol, in a comment and for some in a use, and defines nothing. One process, one line per row that answers wrong. RED with a row of
# --- DEFINITION_SHAPES dropped, and, for the Python rows, with `read_python_names` leaving `ast.AnnAssign` out.
out=$("$_PY" - "$HERE" 2>&1 <<'SHAPES'
import sys
sys.path.insert(0, sys.argv[1])
from tree_lib import check_symbol_defined
fence = chr(96) * 3
rows = (
    ("a.sh", "CAP=3", "# CAP=3"), ("a.sh", "readonly CAP=3", "# readonly CAP=3"), ("a.sh", "  local x CAP", "  echo $CAP"),
    ("a.sh", "CAP+=x", "# CAP+=x"), ("a.py", "class A:\n    CAP = 1", "class A:\n    # CAP = 1\n    pass"),
    ("a.py", "class A:\n    CAP: int", "f(CAP=1)  # CAP: int"), ("a.py", "CAP, b = 1, 2", "# CAP, b = 1, 2"),
    ("a.py", f"x = '''\n{fence}\n'''\ndef CAP(): pass", "# def CAP(): pass"),
    ("a.py", "print 'x'\nCAP: int", "print 'x'\n# CAP: int"),
    ("a.js", "class A {\n  CAP(a, b) {", "// CAP(a, b) {"), ("a.js", "o = {\n  CAP: 1,", "// CAP: 1,"),
    ("a.js", "  static async CAP(x = f()) {", "CAP(function () {"), ("a.js", "let CAP;", "// let CAP;"),
    ("a.mjs", "export function CAP() {", "// export function CAP() {\nCAP()"),
    ("a.cjs", "const CAP = 1", "// const CAP = 1\nf(CAP)"),
    ("a.ts", "  private CAP(x: string): void {", "// private CAP(x: string): void {\nCAP(x)"),
    ("a.tsx", "export interface CAP {", "// export interface CAP {\n<CAP />"),
    ("a.jsx", "export default function CAP() {", "// function CAP() {\n<CAP />"),
    ("a.go", "func CAP() {}", "// func CAP() {}"), ("hook", "#!/usr/bin/env bash\nCAP() {", "#!/usr/bin/env bash\n# CAP() {"))
for path, defines, names in rows:
    got = check_symbol_defined(path, "CAP", defines), check_symbol_defined(path, "CAP", names)
    if got != (True, False):
        print("FAIL [symbol shapes]", path, repr(defines), "and", repr(names), "read", got)
print("shapes", len(rows))
SHAPES
)
n=$((n+20)); [ "$out" = 'shapes 20' ] || { printf '%s\n' "$out"; echo "FAIL [symbol shapes] a definition is denied, a mention is taken for one, or the table did not run"; st=1; }
check_rs32 'an anchor whose path is absent' 1 "names kits/none.py, absent at $RS32SHA" 's/^- the kit — kits.a.py/- the kit — kits\/none.py/'
check_rs32 'a match with no row' 1 'the match kits/a.py :: build_a2 has no `## Establishes` row seam-2' '/^- seam-2 /d'
check_rs32 'a row of another kind' 1 'the row seam-2 is of kind `finding`, not `seam`' 's/^- seam-2 · seam/- seam-2 · finding/'
check_rs32 'an empty section' 1 '`## Unmet` is empty: a section with nothing to say holds the line `none`' '/^none$/d'
check_rs32 'a line outside its grammar' 1 'a `## Census` line outside its grammar' 's/ (5 of 6)$//'
check_rs32 'a bug class under the dark cap' 1 '1 bug class line(s), past BUG_CLASS_CAP 0' '/^## Bug classes$/{n;s/.*/- `held-class` — the sketch repeats it/}'
check_rs32 'a bug class the catalogue lacks' 1 "the bug class \`no-such-class\` has no \`kind: class\` record at $RS32SHA" \
  '/^## Bug classes$/{n;s/.*/- `no-such-class` — the sketch repeats it/}'
check_rs32 'a bug class with no reason' 1 'a `## Bug classes` line outside its grammar' '/^## Bug classes$/{n;s/.*/- held-class/}'
check_rs32 'an index naming no commit' 2 'names the index 0badc0de, which is no commit here' 's/^\*\*Index:\*\* .*/**Index:** 0badc0de/'
out=$(run_rs32_gate --only 32); rs32rc=$?
n=$((n+1)); [ "$rs32rc" = 1 ] || { echo "FAIL check 32 through the engine: a record with no readable index exited $rs32rc, not 1"; st=1; }
chit 32 'a seams record could not be graded, so none is cleared'
write_rs32_record 's/^## Needs$/## Held/; s/^## Sketch$/## Needs/; s/^## Held$/## Sketch/'; git -C "$RS32" add -A 2>/dev/null
out=$(run_rs32_gate --only 32); rs32rc=$?
n=$((n+1)); [ "$rs32rc" = 1 ] || { echo "FAIL check 32 through the engine: a misordered record exited $rs32rc, not 1"; st=1; }
chit 32 "a seams record does not conform to the scout's return; correct the lines named, or have the scout return again"
chit 32 '2026-12-26-build-ARCH-tFix-1-reuse-scout.md:9: the sections are out of order: `## Needs` stands after `## Sketch`'
out=$(run_rs32_gate --staged)
chit 32 'the sections are out of order: `## Needs` stands after `## Sketch`'
printf '**Serves:** research ARCH-tFix-1\n\n## Matches\n- kits/a.py — a need — call it\n' > "${RS32REC%.md}-b.md"
write_rs32_record; git -C "$RS32" add -A 2>/dev/null
out=$(run_rs32_gate --only 32); rs32rc=$?
n=$((n+1)); [ "$rs32rc" = 0 ] || { echo "FAIL check 32 through the engine: the conforming record exited $rs32rc, not 0"; st=1; }
hit 'memory-hygiene: check 32: reuse scouts — 1 seams record(s) graded, 0 finding(s), 1 research record(s) passed over, 0 not graded'

# ---- the verdict, printed AFTER the last arm. Upstream printed PASS ~150 lines early and landed a
# ---- red merge bar because the head of the output said success.
# FLOOR_ASSERTIONS — TOOL-cBriefedPilot-23, and it closes TOOL-cTracedPromise-4 rather than
# colliding with it. Both branches independently found that the number here was AUTHORED and had sat
# at 130 while arms were added under it more than once. main's fix was to DELETE it, on the reasoning
# that a tally which cannot be derived is the two-answers-to-one-question defect wearing a reassuring
# number — correct about the authored form, and exactly why this one is DERIVED instead: `n`
# increments in the assertion helpers, so nobody maintains it.
# TOOL-cSettledDocket-4 made the count WHOLE: the 52 inline sites (`<test> || { echo FAIL...; st=1; }`)
# now increment too, at each statement's start rather than inside its failure brace — inside, it
# would count failures and a green run would report near zero. main's static call-site count of 115
# "reconciled with nothing" for exactly this reason. Derivation, so a reader can re-check rather than
# trust: 88 helper-only -> 137 whole, and the sweep inserted 52. The gap is NOT arithmetic error
# and NOT — as this comment first claimed — sites on paths the run does not take. Measured: some
# increments sit inside SUBSHELLS, where `n=$((n+1))` mutates a copy that dies with the subshell.
# Those assertions DO run; only their count is discarded. The floor is therefore slightly lower
# than the true executed total, which is safe (it under-claims) but is not what it looks like.
# Written down twice now, because the first explanation was a guess dressed as a measurement.
# 137 -> 136 is a DELIBERATE lowering, and the only kind that is legitimate: the sweep had inserted
# one increment between two function DEFINITIONS, counting an assertion that does not exist. The
# floor went down because the count got HONEST, not because coverage shrank.
# Floored shrink-only, because an arm stranded past an `exit` stays in the file and only a runtime
# total can see it go dark.
n=$((n+1))
# ---- The hand-kept five-key version of this arm lived here and was DELETED, not left beside the
# ---- derived loop above it. A strict subset asserting the identical property over the identical
# ---- file can only under-cover, and it is the copy that silently falls behind the next engine
# ---- key -- the exact hand-kept-list drift the derived loop was written to remove. A reader
# ---- grepping for the assertion would have landed on whichever copy came first and concluded
# ---- coverage was five keys. The derived loop is now the ONLY site naming .memory-tree.conf.example.

# ---- THE README'S CHECK COUNT IS DERIVED, NEVER TRUSTED. AGENTS.md designates the kit README as THE
# ---- carrier of this number and the gate-leg names carry none, so it is the one figure a reader is
# ---- told to trust - and it has now been retyped wrong three times, most recently sitting at 21
# ---- through a whole build that added check 22. Nothing gated it, because a number in prose beside
# ---- the thing it counts is exactly the shape no check ever looks at.
#
# ---- The population is every site that can EMIT a check id: `fail <n>` in the shell, `check <n>:`
# ---- in the two delegated pythons, and row_grammar's `CHECK = <n>` and `ROTATION_CHECK = <n>`
# ---- module constants, the spelling the other two greps miss. It hid check 20 first, and then
# ---- check 24, whose `ROTATION_CHECK` the first anchor `^CHECK =` could not see: the README said
# ---- 23 over 24 checks and this arm agreed, until check 25 made the README true and the arm red.
# ---- And `transition_audit.py`'s `SAY` prefix, the fourth spelling: check 26 prints through it and
# ---- the engine calls no `fail 26`, so it was invisible here while it shared the number 25 with the
# ---- reader inventory, and would have stayed invisible under its own number.
n=$((n+1))
_hy_ids=$( { grep -oE 'fail [0-9]+' "$HERE/check-memory-hygiene.sh" | grep -oE '[0-9]+'
             grep -rhoE 'check [0-9]+:' "$HERE/corpus_ids.py" "$HERE/gotchas.py" | grep -oE '[0-9]+'
             grep -oE '^[A-Z_]*CHECK = [0-9]+' "$HERE/row_grammar.py" | grep -oE '[0-9]+'
             grep -oE '^SAY = "memory-hygiene: check [0-9]+ ' "$HERE/transition_audit.py" | grep -oE '[0-9]+'; } | sort -n -u )
_hy_derived=$(printf '%s\n' "$_hy_ids" | grep -c .)


# WHAT THIS COUNT CANNOT SEE, stated because the gap is real and was paid for. `sort -u` folds two
# checks that share an id into ONE, so after a cross-build merge the hygiene engine and the
# unattended leg each carried two different check 22s and this total still matched the README. A
# ratchet over a SET is blind to duplication inside it, by construction.
#
# NOT GATED, and the candidate predicate is recorded so nobody re-derives it hopefully: flagging an
# id whose `fail` sites are non-contiguous looks right and REDS CHECKS 5 AND 6 on this tree, because
# each legitimately has a main call site plus a stale-line guard for its own registry, with other
# checks in between. Measured before wiring and dropped for that reason. Telling that shape from a
# real collision needs per-check block declarations the engine does not carry. DOCUMENTED MANUAL
# CHECK: when adding a check, grep the id first - across BOTH kits, because the collision crossed them.
# ANCHORED ON THE ROW, NOT ON THE DASH. The first spelling was `the gate . [0-9]+ checks`, and the
# separator is an EM DASH - three bytes in UTF-8, which a single `.` matches one byte of under this
# repo's own ambient locale. The read came back EMPTY and the arm refused, which is the behaviour it
# was written to have; it is still the wrong predicate. Same byte-offset trap check 12 carries a
# warning about, one file over.
_hy_claimed=$(grep -F 'check-memory-hygiene.sh' "$HERE/README.md" | grep -oE '[0-9]+ checks' | grep -oE '^[0-9]+' | head -1)
[ -n "$_hy_claimed" ] || { echo "FAIL the kit README states no check count in the shape this arm reads, so the figure AGENTS.md designates as canonical is now ungraded - fix the arm or the README, but do not leave the number unwatched"; st=1; }
n=$((n+1))
[ "$_hy_claimed" = "$_hy_derived" ] || { echo "FAIL the kit README claims $_hy_claimed checks and the engine defines $_hy_derived ($(echo $_hy_ids | tr '
' ' ')) - the one figure a reader is told to trust is wrong"; st=1; }

# ---- check 16's NON-GATING channel must reach a human THROUGH THIS SCRIPT.
# ---- corpus_ids.py prints notes (not-asked, the grace banner, a retired key still declared) and
# ---- exits 0. The wrapper used to capture stdout and print it ONLY on a non-zero exit, so every
# ---- one of those notices was computed and thrown away. Adopters run this gate, never the module,
# ---- so the retirement had no notification channel at all. The class generalises: a delegated
# ---- checker gained a channel that is meaningful at exit 0, and every arm called the callee.
_b1=$(mktemp -d)
# THIS TREE IS ALSO THE PROJECT-KEY FIXTURE (TOOL-aRatifiedRulings-3), so its conf is written by the
# one helper the project-key arms rewrite it with: the four base lines plus the retired
# READ_PATH_CEILING that provokes the notice, then the arm's one key line.
write_pk_conf() {   # $1 = a conf line, or empty for the fixture's base conf
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\nCHARTER="AGENTS.md"\n' > "$_b1/.memory-tree.conf"
  printf 'READ_PATH_CEILING="135677"\n' >> "$_b1/.memory-tree.conf"
  [ -n "${1:-}" ] && printf '%s\n' "$1" >> "$_b1/.memory-tree.conf"
  return 0
}
(
  cd "$_b1" || exit 1
  git init -q --template= .
  mkdir -p memory/guides memory/builds/tOne/spec memory/project
  write_pk_conf ""
  printf '# charter\n\nRead `memory/README.md` first.\n' > AGENTS.md
  printf '# r\n' > memory/README.md
  printf '# d\n\n- ARCH-tOne-1 - a decision\n' > memory/DECISIONS.md
  # the index generator REFUSES a missing stale-header-waiver.txt, so this fixture needs it
  # too — see the note on the hand-built trees above. TOOL-dRetiredFork-31.
  printf '# stale-header-waiver.txt -- EMPTY is expected; the file must exist.\n' \
    > memory/project/stale-header-waiver.txt
  printf -- '---\nslug: tOne\nnode: a\nopened: 2026-08-01\nstreams: arch\nroster: ARCH\nids: ARCH-tOne-1\nstatus: OPEN\n---\n\n# tOne\n\n<!-- gen:build-index -->\n\n<!-- /gen:build-index -->\n' > memory/builds/tOne/README.md
  printf '# ARCH-tOne-1 - a unit\n\nbody\n' > memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md
  git add -A >/dev/null 2>&1
  git -c commit.gpgsign=false commit -q -m f --no-verify >/dev/null 2>&1
  "$_PY" "$HERE/gen_build_index.py" --write >/dev/null 2>&1
  git add -A >/dev/null 2>&1
  git -c commit.gpgsign=false commit -q -m gen --no-verify >/dev/null 2>&1
) >/dev/null 2>&1
_b1out=$(cd "$_b1" && bash "$HERE/check-memory-hygiene.sh" 2>&1); _b1rc=$?
n=$((n+1))
[ "$_b1rc" = 0 ] || { echo "FAIL the check-16 note fixture is not otherwise clean (rc=$_b1rc), so the arm below would pass or fail for the wrong reason:"; printf '%s\n' "$_b1out" | sed 's/^/      /'; st=1; }
n=$((n+1))
case "$_b1out" in
  *"READ_PATH_CEILING is declared"*) : ;;
  *) echo "FAIL the gate exited 0 and said nothing about a conf that still declares the retired READ_PATH_CEILING; corpus_ids.py prints that notice at exit 0 and this wrapper is the only caller an adopter ever runs"; st=1 ;;
esac

# ---- TOOL-aHastenedSweep-3: check 16's index set is HANDED DOWN on stdin when checks 1 to 5 ran
# ---- clean, and ASKED of the print mode otherwise. A bash that does not exist proves which route
# ---- ran: the ask resolves GOV_BASH and names it, the hand-down never spawns a shell. The notice
# ---- proves the run reached check 16, so silence on both counts is not a run that stopped early.
_ixo=$(cd "$_b1" && GOV_BASH="$_b1/no-such-bash" bash "$HERE/check-memory-hygiene.sh" 2>&1)
n=$((n+1))
case "$_ixo" in
  *"corpus_ids: GOV_BASH is set"*|*"check 16 rule 3"*) echo "FAIL a clean unscoped run did not hand check 16 its index set: the classifier asked the shell, or was handed an empty set:"; printf '%s\n' "$_ixo" | sed 's/^/      /'; st=1 ;;
  *"READ_PATH_CEILING is declared"*) echo "ok   a clean unscoped run hands check 16 the index set it already holds" ;;
  *) echo "FAIL the hand-down arm's run never reached check 16, so its silence proves nothing:"; printf '%s\n' "$_ixo" | sed 's/^/      /'; st=1 ;;
esac
# A checks 1 to 5 failure must take the ASK, so the "answered with findings" refusal still fires: a
# stray file staged at the memory root, run plain, with the variable exported, and under --only 16.
_ixt=$(mktemp -d)
cp -R "$_b1/." "$_ixt/"
( cd "$_ixt" && printf '# stray\n' > memory/stray.md && git add memory/stray.md ) >/dev/null 2>&1
for _ixm in plain exported; do
  if [ "$_ixm" = plain ]; then _ixo=$(cd "$_ixt" && bash "$HERE/check-memory-hygiene.sh" 2>&1)
  else _ixo=$(cd "$_ixt" && GOV_INDEX_SET_STDIN=1 bash "$HERE/check-memory-hygiene.sh" 2>&1); fi
  n=$((n+1))
  case "$_ixo" in
    *"HYGIENE check 3 FAILED"*"answered with findings"*) echo "ok   a checks 1 to 5 failure ($_ixm) is not handed down, so corpus_ids refuses the findings" ;;
    *) echo "FAIL a checks 1 to 5 failure ($_ixm) did not reach corpus_ids' 'answered with findings' refusal:"; printf '%s\n' "$_ixo" | sed 's/^/      /'; st=1 ;;
  esac
done
_ixo=$(cd "$_ixt" && bash "$HERE/check-memory-hygiene.sh" --only 16 2>&1)
n=$((n+1))
case "$_ixo" in
  *"answered with findings"*) echo "ok   a scoped run that never ran checks 1 to 5 asks for the index set" ;;
  *) echo "FAIL --only 16 handed down a set although checks 1 to 5 never ran:"; printf '%s\n' "$_ixo" | sed 's/^/      /'; st=1 ;;
esac
rm -rf "$_ixt"
# The standalone CLI keeps the ask: with the variable unset it reads no stdin and resolves GOV_BASH.
_ixo=$(cd "$_b1" && env -u GOV_INDEX_SET_STDIN GOV_BASH="$_b1/no-such-bash" "$_PY" "$HERE/corpus_ids.py" --check 2>&1 </dev/null)
n=$((n+1))
case "$_ixo" in
  *"corpus_ids: GOV_BASH is set"*) echo "ok   the standalone corpus_ids --check still asks the print mode" ;;
  *) echo "FAIL the standalone corpus_ids --check did not ask the print mode for the index set:"; printf '%s\n' "$_ixo" | sed 's/^/      /'; st=1 ;;
esac

# ---- TOOL-aHastenedSweep-4: an unscoped run takes checks 13-16 and 17-19 from ONE interpreter and
# ---- SPLITS its two frames. A pinned orphan reds check 14 and an invariant citing no decision reds
# ---- check 18 in one run, so a split handing either block to the other's variables keys a line wrongly.
# ---- The check 18 red is an invariant with no `decision:`: a class record naming no gate reds nothing
# ---- since TOOL-dLinkedLibrary-24 AC13 retired that demand (TOOL-dSteadyHold-1 S4).
_ixinv='---\nname: x\ndescription: d\nkind: invariant\n---\n\n## Looks wrong\nIt looks wrong in `AGENTS.md`.\n\n## Actually\nIt is the ruling.\n\n## Do\nKeep it.\n\n## Do not\nChange it.\n\n## Guarded by\nno machine gate\n'
_ixred=$'check 17-19\tHYGIENE check 18: memory/gotchas/x.md is an invariant with no `decision:`'
_ixt=$(mktemp -d)
cp -R "$_b1/." "$_ixt/"
(
  cd "$_ixt" || exit 1
  : > memory/project/id-orphan-waiver.txt   # the orphan waiver, empty, arms check 14 (TOOL-dWitnessedBar-17 S4)
  printf '# r\n\nContext lives in ARCH-tNone-9 upstream.\n' > memory/README.md
  mkdir -p memory/gotchas
  printf -- "$_ixinv" > memory/gotchas/x.md
  "$_PY" "$HERE/gotchas.py" --write
  git add -A && git -c commit.gpgsign=false commit -q -m t --no-verify
) >/dev/null 2>&1
_ixo=$(cd "$_ixt" && bash "$HERE/check-memory-hygiene.sh" --offenders 2>&1)
n=$((n+1))
case "$_ixo" in
  *$'check 13-16\tHYGIENE check 14: id ARCH-tNone-9'*) echo "ok   the one-process run keys check 14's orphan under 13-16" ;;
  *) echo "FAIL the one-process run did not key check 14's orphan under 13-16:"; printf '%s\n' "$_ixo" | sed 's/^/      /'; st=1 ;;
esac
n=$((n+1))
case "$_ixo" in
  *"$_ixred"*) echo "ok   the one-process run keys check 18's undecided invariant under 17-19" ;;
  *) echo "FAIL the one-process run did not key check 18's undecided invariant under 17-19:"; printf '%s\n' "$_ixo" | sed 's/^/      /'; st=1 ;;
esac
rm -rf "$_ixt"

# ---- TOOL-aHastenedSweep-6: ONE side red at a time, so a split that reads one verb's rc for the other
# ---- reds alone. The arm above reds both, and a swapped rc keys both of its lines anyway. The _b1
# ---- notice prints at exit 0, so a misread 13-16 rc keys it; a green 17-19 block prints nothing.
_ixt=$(mktemp -d)
cp -R "$_b1/." "$_ixt/"
(
  cd "$_ixt" || exit 1
  mkdir -p memory/gotchas
  printf -- "$_ixinv" > memory/gotchas/x.md
  "$_PY" "$HERE/gotchas.py" --write
  git add -A && git -c commit.gpgsign=false commit -q -m t --no-verify
) >/dev/null 2>&1
_ixo=$(cd "$_ixt" && bash "$HERE/check-memory-hygiene.sh" --offenders 2>&1)
n=$((n+1))
case "$_ixo" in
  *$'check 13-16\t'*) echo "FAIL a bug-class-only red keyed a line under 13-16, so the split read the gotchas rc for corpus_ids':"; printf '%s\n' "$_ixo" | sed 's/^/      /'; st=1 ;;
  *"$_ixred"*) echo "ok   a bug-class-only red keys check 18 under 17-19 and nothing under 13-16" ;;
  *) echo "FAIL a bug-class-only red did not key check 18's undecided invariant under 17-19:"; printf '%s\n' "$_ixo" | sed 's/^/      /'; st=1 ;;
esac
rm -rf "$_ixt"
_ixt=$(mktemp -d)
cp -R "$_b1/." "$_ixt/"
(
  cd "$_ixt" || exit 1
  : > memory/project/id-orphan-waiver.txt   # the orphan waiver, empty, arms check 14 (TOOL-dWitnessedBar-17 S4)
  printf '# r\n\nContext lives in ARCH-tNone-9 upstream.\n' > memory/README.md
  git add -A && git -c commit.gpgsign=false commit -q -m t --no-verify
) >/dev/null 2>&1
_ixo=$(cd "$_ixt" && bash "$HERE/check-memory-hygiene.sh" --offenders 2>&1)
n=$((n+1))
case "$_ixo" in
  *$'check 17-19\t'*) echo "FAIL an id-classifier-only red keyed a line under 17-19, so the split read corpus_ids' rc for the gotchas one:"; printf '%s\n' "$_ixo" | sed 's/^/      /'; st=1 ;;
  *$'check 13-16\tHYGIENE check 14: id ARCH-tNone-9'*) echo "ok   an id-classifier-only red keys check 14 under 13-16 and nothing under 17-19" ;;
  *) echo "FAIL an id-classifier-only red did not key check 14's orphan under 13-16:"; printf '%s\n' "$_ixo" | sed 's/^/      /'; st=1 ;;
esac
rm -rf "$_ixt"

# ---- TOOL-aHastenedSweep-6: a frame that does not split falls back LOUDLY under 13-16, never as a
# ---- second gotchas.py --check launch. A GOV_PYTHON wrapper answers --check-with-ids with one
# ---- unframed line, at exit 0 (the split's [[ ]] fails) and at exit 2 (the launch fails, the usage
# ---- exit an older adopter-owned gotchas.py gives), and passes every other call to the real
# ---- interpreter, which resolve_python's probe needs. What it does not check: the exit alone, since
# ---- the fallback's _gotrc=1 keeps the run at 1 with its _idsrc=1 zeroed; the key reds that.
_ixt=$(mktemp -d)
cp -R "$_b1/." "$_ixt/"
_ixw=$(mktemp -d); _ixl="$_ixw/log"
for _ixm in 0 2; do
  printf '#!/usr/bin/env bash\ncase " $* " in *" --check-with-ids "*) echo "wrapper: an unframed answer"; exit %s ;; esac\nprintf '"'"'%%s\\n'"'"' "$*" >> "%s"\nexec "%s" "$@"\n' "$_ixm" "$_ixl" "$_PY" > "$_ixw/py.sh"
  chmod +x "$_ixw/py.sh"; : > "$_ixl"
  _ixo=$(cd "$_ixt" && GOV_PYTHON="$_ixw/py.sh" bash "$HERE/check-memory-hygiene.sh" --offenders 2>&1); _ixrc=$?
  _ixc=$(grep -c 'gotchas\.py --check$' "$_ixl")
  n=$((n+1))
  case "$_ixc:$_ixrc:$_ixo" in
    0:[1-9]:*$'check 13-16\twrapper: an unframed answer'*) echo "ok   an unframed --check-with-ids answer (exit $_ixm) reds keyed under 13-16, with no second launch" ;;
    *) echo "FAIL an unframed --check-with-ids answer (exit $_ixm) left the run green, was not keyed under 13-16, or launched gotchas.py --check again (rc $_ixrc, launches $_ixc):"; printf '%s\n' "$_ixo" | sed 's/^/      /'; st=1 ;;
  esac
done
rm -rf "$_ixt" "$_ixw"

# ---- TOOL-dRetiredFork-15: the five project keys -------------------------------------------------
# Three arms per validated key -- default, valid override, INVALID override -- because the invalid
# case is the only one that matters here. RECORD_SERVES_CUTOFF NARROWS what is graded, so a bad
# value does not red: it silently grades nothing and reports green. These arms are what stop that
# reaching an adopter. BUILD_SLUG_RE is RETIRED as an input (TOOL-dTotalRecall-5 S6): any set value
# refuses naming the three policy keys, and check 4 reads the slug grammar's derived pattern.
#
# ONE FIXTURE, REUSED, AND IT IS THE CHECK-16 NOTE TREE ABOVE (TOOL-aRatifiedRulings-3). The second
# cut ran every arm over a `git archive` of this whole repository: 1902 tracked files at 28 s a
# run, seven proceeding runs plus the archive build, 37% of the suite's wall clock -- and its
# control arm was red whenever the live corpus was, mid-build included, so every arm beneath it
# graded a red no key owned. The arms vary ONE CONF LINE. The check-16 fixture tree above is
# already asserted clean at rc 0 and already provokes a notice, which is the positive artifact the
# control needs; 8 s a run. Its size is `git ls-files | wc -l` in that tree, not a number typed here. One run per arm, and every arm that grades a RED asserts the finding's TEXT,
# never an rc alone -- the rc-only violated-slug arm printed `ok` on that unowned red.
#
# THE ONE RUNNER: stdout and stderr on stdout, the checker's rc as its own. `pk_rc` is gone -- an
# abort arm used to run the checker twice over the same conf, once for rc and once for text.
run_pk_gate() { ( cd "$_b1" && bash "$HERE/check-memory-hygiene.sh" 2>&1 ); }

# BUILD_SLUG_RE
# THE CONTROL READS THE CLEAN RUN ABOVE, not a run of its own: rc 0 AND the notice, so a clean
# verdict carries proof that run reached check 16 rather than exiting 0 on nothing.
n=$((n+1))
case "$_b1rc:$_b1out" in
  0:*"READ_PATH_CEILING is declared"*) echo "ok   project keys: the fixture is clean with no key set" ;;
  *) echo "FAIL project keys: the fixture is not clean unset (rc=$_b1rc), or its clean run never reached check 16 — every arm below is meaningless"; st=1 ;;
esac

# A PASSING RUN PRINTS NO SLUG GRAMMAR LINE. This fixture is master-pinned, so it has no landed
# revision, the policy reader refuses and the defaults apply, and that reason explains nothing here.
n=$((n+1))
case "$_b1out" in
  *"slug grammar:"*) echo "FAIL a passing run printed the slug grammar's fallback line, which explains no finding"; st=1 ;;
  *) echo "ok   a passing run prints no slug grammar line" ;;
esac

# EVERY SET VALUE REFUSES, a satisfiable, a violated and a match-everything one alike: the conf is no
# second carrier of the slug grammar, so no value of it is read (TOOL-dTotalRecall-5 AC6).
for set_re in '^[A-Za-z]+$' '^zzz[A-Za-z]+$' '.*'; do
  write_pk_conf "BUILD_SLUG_RE=\"$set_re\""; o=$(run_pk_gate); r=$?
  n=$((n+1))
  case "$r:$o" in
    2:*"BUILD_SLUG_RE='$set_re' (retired"*builds.slug-words*builds.slug-style*builds.slug-date*) echo "ok   BUILD_SLUG_RE='$set_re' refuses naming the three policy keys" ;;
    *) echo "FAIL BUILD_SLUG_RE='$set_re' did not refuse naming builds.slug-words, builds.slug-style and builds.slug-date (rc=$r) — the conf value is still read"; st=1 ;;
  esac
done
write_pk_conf ""

# CHECK 4 READS THE DERIVED PATTERN, and the reason the defaults apply prints ONCE, after its first
# finding: a planted folder `d_bad` no grammar admits reds check 4 by name (TOOL-dTotalRecall-5 AC13).
mkdir -p "$_b1/memory/builds/d_bad" && printf '# d_bad\n' > "$_b1/memory/builds/d_bad/README.md"
( cd "$_b1" && git add -- memory/builds/d_bad/README.md )
o=$(run_pk_gate); r=$?
( cd "$_b1" && git rm -rfq -- memory/builds/d_bad ) >/dev/null 2>&1; rm -rf "$_b1/memory/builds/d_bad"
n=$((n+1))
_sg_after=${o#*memory/builds/d_bad (bad folder name}
case "$o" in
  *"HYGIENE check 4 FAILED"*"memory/builds/d_bad (bad folder name"*) echo "ok   check 4 reds a planted folder the derived slug pattern refuses (rc=$r)" ;;
  *) echo "FAIL check 4 did not red memory/builds/d_bad (rc=$r) — the derived pattern is not reaching check 4"; st=1 ;;
esac
n=$((n+1))
_sg_n=$(grep -c '^slug grammar: the policy reader refused builds.slug-words, the defaults apply: ' <<<"$o" || true)
case "$_sg_n:$_sg_after" in
  1:*"slug grammar: the policy reader refused builds.slug-words"*) echo "ok   the slug grammar's fallback line prints once, after check 4's finding" ;;
  *) echo "FAIL the fallback line printed $_sg_n time(s), or before check 4's finding, not once after it"; st=1 ;;
esac

# RECORD_SERVES_CUTOFF
write_pk_conf 'RECORD_SERVES_CUTOFF="2020-01-01"'; o=$(run_pk_gate); r=$?
n=$((n+1)); [ "$r" = 0 ] && echo "ok   RECORD_SERVES_CUTOFF: a past cutoff is accepted" \
  || { echo "FAIL RECORD_SERVES_CUTOFF: a past cutoff redded (rc=$r)"; st=1; }

for bad_cut in '2099-01-01' 'yesterday'; do
  write_pk_conf "RECORD_SERVES_CUTOFF=\"$bad_cut\""; o=$(run_pk_gate); r=$?
  n=$((n+1))
  case "$r:$o" in
    2:*RECORD_SERVES_CUTOFF*) echo "ok   RECORD_SERVES_CUTOFF='$bad_cut' ABORTS naming the key" ;;
    *) echo "FAIL RECORD_SERVES_CUTOFF='$bad_cut' did not abort (rc=$r)"; st=1 ;;
  esac
done

# ENTRY_CAP_UNIT
for unit in chars bytes; do
  write_pk_conf "ENTRY_CAP_UNIT=\"$unit\""; o=$(run_pk_gate); r=$?
  n=$((n+1)); [ "$r" = 0 ] && echo "ok   ENTRY_CAP_UNIT=$unit is accepted" \
    || { echo "FAIL ENTRY_CAP_UNIT=$unit redded (rc=$r)"; st=1; }
done
write_pk_conf 'ENTRY_CAP_UNIT="glyphs"'; o=$(run_pk_gate); r=$?
n=$((n+1))
case "$r:$o" in
  2:*ENTRY_CAP_UNIT*) echo "ok   ENTRY_CAP_UNIT='glyphs' ABORTS naming the key" ;;
  *) echo "FAIL ENTRY_CAP_UNIT='glyphs' did not abort (rc=$r)"; st=1 ;;
esac

# ROTATION_MODE — a CLOSED set whose BLANK is a different answer from an invalid one, which is the
# whole reason it is validated rather than merely read. The blank arm is the load-bearing one: an
# adopter conf predating the key must not red on a kit upgrade, so a missing key has to pass, and an
# arm that only tested the abort would leave that free to regress silently. TOOL-cSpliceWarden-1.
for rmode in cut snapshot; do
  write_pk_conf "ROTATION_MODE=\"$rmode\""; o=$(run_pk_gate); r=$?
  n=$((n+1)); [ "$r" = 0 ] && echo "ok   ROTATION_MODE=$rmode is accepted"     || { echo "FAIL ROTATION_MODE=$rmode redded (rc=$r)"; st=1; }
done
write_pk_conf 'ROTATION_MODE=""'; o=$(run_pk_gate); r=$?
n=$((n+1)); [ "$r" = 0 ] && echo "ok   ROTATION_MODE blank is UNDECLARED and passes"   || { echo "FAIL ROTATION_MODE blank redded (rc=$r) — an adopter conf predating the key would red on upgrade"; st=1; }
# Case matters, and the near-miss is the arm worth having: `Cut` is the typo a human makes.
for rbad in Cut rotate; do
  write_pk_conf "ROTATION_MODE=\"$rbad\""; o=$(run_pk_gate); r=$?
  n=$((n+1))
  case "$r:$o" in
    2:*ROTATION_MODE*) echo "ok   ROTATION_MODE='$rbad' ABORTS naming the key" ;;
    *) echo "FAIL ROTATION_MODE='$rbad' did not abort (rc=$r)"; st=1 ;;
  esac
done

# ---- TOOL-aRepatriatedFork-10: legacy-files.txt reaches check 4's ENTRY branch and check 21's
# ---- missing-Serves branch, a KIT registry is admitted by name, and RECORD_UNDATED_ARTIFACTS
# ---- narrows check 21 OUT LOUD. One commit adds the fixtures; the conf line and the registry decide
# ---- the rest. No `unbound-records` home is written here, the empty population, so check 21's
# ---- unbound branch names every graded unbound record and never stands in for another branch's red; and `zz-probe.txt` is an unlisted registry whose check-3 finding
# ---- proves check 3 RAN before its silence about `pass-order-waiver.txt` is read as a pass.
mkdir -p "$_b1/memory/builds/tOne/build"
printf 'status\n' > "$_b1/memory/builds/tOne/NOTES.md"
printf '# a build record\n\nno serves line\n' > "$_b1/memory/builds/tOne/build/2026-08-01-build-tOne-1.md"
printf '{"a": 1}\n' > "$_b1/memory/builds/tOne/build/result.json"
printf '# pass-order waivers\n' > "$_b1/memory/project/pass-order-waiver.txt"
printf '# stand-in waivers\n' > "$_b1/memory/project/role-stand-in-waiver.txt"
printf '# keep rows, or landed debt\n' | tee "$_b1/memory/project/census-kept-paths.txt" > "$_b1/memory/project/routed-debt.txt"
printf 'x\n' > "$_b1/memory/project/zz-probe.txt"
printf '# legacy\n' > "$_b1/memory/project/legacy-files.txt"
( cd "$_b1" && git add -A && git -c commit.gpgsign=false commit -q -m rf10 --no-verify ) >/dev/null 2>&1
write_pk_conf ""; o=$(run_pk_gate)
n=$((n+1))
case "$o" in
  *"HYGIENE check 4 FAILED"*"memory/builds/tOne/NOTES.md"*) echo "ok   check 4: an UNLISTED build-root NOTES.md reds" ;;
  *) echo "FAIL check 4: an unlisted build-root NOTES.md did not red — the entry arm's control is dead"; st=1 ;;
esac
n=$((n+1))
case "$o" in
  *"memory/builds/tOne/build/2026-08-01-build-tOne-1.md — no Serves line"*) echo "ok   check 21: an UNLISTED unbound record reds" ;;
  *) echo "FAIL check 21: an unlisted unbound record was not named"; st=1 ;;
esac
n=$((n+1))
case "$o" in
  *"memory/builds/tOne/build/result.json — no Serves line"*) echo "ok   RECORD_UNDATED_ARTIFACTS blank: an undated result.json is graded" ;;
  *) echo "FAIL RECORD_UNDATED_ARTIFACTS blank: an undated result.json was not graded — blank must mean today's behaviour"; st=1 ;;
esac
n=$((n+1))
case "$o" in
  *"undated non-markdown artifact(s) not graded"*) echo "FAIL RECORD_UNDATED_ARTIFACTS blank: the exemption count printed, so the filter ran with the key blank"; st=1 ;;
  *) echo "ok   RECORD_UNDATED_ARTIFACTS blank: the filter does not run" ;;
esac
n=$((n+1))
case "$o" in
  *"memory/project/pass-order-waiver.txt"*) echo "FAIL check 3 named pass-order-waiver.txt, a registry the unattended kit reads at its default path"; st=1 ;;
  *"memory/project/role-stand-in-waiver.txt"*) echo "FAIL check 3 named role-stand-in-waiver.txt, a registry the roles kit reads at its default path"; st=1 ;;
  *"memory/project/census-kept-paths.txt"*|*"memory/project/routed-debt.txt"*) echo "FAIL check 3 named census-kept-paths.txt or routed-debt.txt, which this kit reads or writes at its default path (TOOL-aLapsedWaiver-3 AC6)"; st=1 ;;
  *"HYGIENE check 3 FAILED"*"memory/project/zz-probe.txt"*) echo "ok   check 3 admits the kit registries pass-order-waiver.txt, role-stand-in-waiver.txt, census-kept-paths.txt and routed-debt.txt by name" ;;
  *) echo "FAIL check 3 did not name the unlisted zz-probe.txt, so its silence about either kit registry proves nothing"; st=1 ;;
esac
printf '# legacy\nmemory/builds/tOne/NOTES.md\nmemory/builds/tOne/build/2026-08-01-build-tOne-1.md\n' > "$_b1/memory/project/legacy-files.txt"
( cd "$_b1" && git add -A && git -c commit.gpgsign=false commit -q -m rf10-legacy --no-verify ) >/dev/null 2>&1
write_pk_conf 'RECORD_UNDATED_ARTIFACTS="exempt"'; o=$(run_pk_gate)
n=$((n+1))
case "$o" in
  *"memory/builds/tOne/NOTES.md"*) echo "FAIL check 4: a build-root NOTES.md legacy-files.txt lists still reds — the entry branch ignores LEG"; st=1 ;;
  *) echo "ok   check 4: a legacy-listed build-root NOTES.md is grandfathered" ;;
esac
n=$((n+1))
case "$o" in
  *"2026-08-01-build-tOne-1.md — no Serves line"*) echo "FAIL check 21: a record legacy-files.txt lists is still graded for its Serves line"; st=1 ;;
  *) echo "ok   check 21: a legacy-listed unbound record is grandfathered" ;;
esac
n=$((n+1))
case "$o" in
  *"result.json — no Serves line"*) echo "FAIL RECORD_UNDATED_ARTIFACTS=exempt: result.json is still graded"; st=1 ;;
  *"check 21: 1 undated non-markdown artifact(s) not graded (RECORD_UNDATED_ARTIFACTS=exempt)"*) echo "ok   RECORD_UNDATED_ARTIFACTS=exempt drops result.json and prints the count" ;;
  *) echo "FAIL RECORD_UNDATED_ARTIFACTS=exempt: result.json vanished without the count printing — a silent narrowing"; st=1 ;;
esac
write_pk_conf 'RECORD_UNDATED_ARTIFACTS="grade"'; o=$(run_pk_gate)
n=$((n+1))
case "$o" in
  *"result.json — no Serves line"*) echo "ok   RECORD_UNDATED_ARTIFACTS=grade grades result.json" ;;
  *) echo "FAIL RECORD_UNDATED_ARTIFACTS=grade did not grade result.json"; st=1 ;;
esac
write_pk_conf 'RECORD_UNDATED_ARTIFACTS="Exempt"'; o=$(run_pk_gate); r=$?
n=$((n+1))
case "$r:$o" in
  2:*RECORD_UNDATED_ARTIFACTS*) echo "ok   RECORD_UNDATED_ARTIFACTS='Exempt' ABORTS naming the key" ;;
  *) echo "FAIL RECORD_UNDATED_ARTIFACTS='Exempt' did not abort (rc=$r) — an unknown value read as blank"; st=1 ;;
esac

# ---- TOOL-aRepatriatedFork-32: RECORD_SERVES_CUTOFF exempts a record from EVERY check-21 branch.
# ---- Three pairs of records, one per branch the cutoff used to miss: an id no spec defines, a name
# ---- with no family-qualified id, and the unbound form the `unbound-records` population keys. Each
# ---- pair is one record before the cutoff and one after it. The blank-cutoff run is the control: it
# ---- must name the pre-cutoff half, or the arms below would pass on a branch that never fired. The
# ---- population's home is written UNTRACKED by `write_unbound_rows` and removed after the last arm.
write_unbound_rows() {   # $@ = the dates whose `z` record holds a row; none removes the home
  local _h="$_b1/memory/project/unbound-records.txt" _d
  rm -f "$_h"; [ "$#" -gt 0 ] || return 0
  printf '# ledger · unbound-records · key record path · direction shrink-only · drain key\n' > "$_h"
  for _d in "$@"; do
    printf 'memory/builds/tOne/build/%s-build-ARCH-tOne-1-z.md\t1\tabcdef12\tseeded\n' "$_d" >> "$_h"
  done
}
for _d32 in 2026-08-02 2026-09-02; do
  printf '# r\n\n**Serves:** journal ARCH-tOne-9\n' > "$_b1/memory/builds/tOne/build/$_d32-build-ARCH-tOne-9-x.md"
  printf '# r\n\n**Serves:** journal ARCH-tOne-1\n' > "$_b1/memory/builds/tOne/build/$_d32-build-tOne-1-y.md"
  printf '# r\n\n**Serves:** none — a fixture that serves nothing\n' > "$_b1/memory/builds/tOne/build/$_d32-build-ARCH-tOne-1-z.md"
done
( cd "$_b1" && git add -A && git -c commit.gpgsign=false commit -q -m rf32 --no-verify ) >/dev/null 2>&1
write_unbound_rows 2026-09-02
write_pk_conf 'RECORD_UNDATED_ARTIFACTS="exempt"'; o=$(run_pk_gate)
n=$((n+1))
case "$o" in
  *"2026-08-02-build-ARCH-tOne-9-x.md — ARCH-tOne-9 is named"*"with no row in memory/project/unbound-records.txt"*"2026-08-02-build-ARCH-tOne-1-z.md"*"2026-08-02-build-tOne-1-y.md — bound, but the name carries no family-qualified id"*) echo "ok   check 21 control: with no cutoff the id, filename and unbound branches all grade the pre-cutoff records" ;;
  *) echo "FAIL check 21 control: a blank cutoff did not red all three pre-cutoff records, so the cutoff arms below prove nothing"; st=1 ;;
esac
write_pk_conf "$(printf 'RECORD_UNDATED_ARTIFACTS="exempt"\nRECORD_SERVES_CUTOFF="2026-09-01"')"; o=$(run_pk_gate)
n=$((n+1))
case "$o" in
  *"2026-08-02-build-ARCH-tOne-9-x.md"*) echo "FAIL RECORD_SERVES_CUTOFF: the id branch still grades a record dated before the cutoff"; st=1 ;;
  *"2026-09-02-build-ARCH-tOne-9-x.md — ARCH-tOne-9 is named"*) echo "ok   RECORD_SERVES_CUTOFF: the id branch exempts the pre-cutoff record and grades the later one" ;;
  *) echo "FAIL RECORD_SERVES_CUTOFF: the id branch stopped grading the record dated after the cutoff"; st=1 ;;
esac
n=$((n+1))
case "$o" in
  *"2026-08-02-build-tOne-1-y.md"*) echo "FAIL RECORD_SERVES_CUTOFF: the filename branch still grades a record dated before the cutoff"; st=1 ;;
  *"2026-09-02-build-tOne-1-y.md — bound, but the name carries no family-qualified id"*) echo "ok   RECORD_SERVES_CUTOFF: the filename branch exempts the pre-cutoff record and grades the later one" ;;
  *) echo "FAIL RECORD_SERVES_CUTOFF: the filename branch stopped grading the record dated after the cutoff"; st=1 ;;
esac
n=$((n+1))
case "$o" in
  *"with no row in memory/project/unbound-records.txt"*|*"that no graded unbound record matches"*) echo "FAIL RECORD_SERVES_CUTOFF: the population still grades the unbound record dated before the cutoff"; st=1 ;;
  *) echo "ok   RECORD_SERVES_CUTOFF: the population keys only the unbound record at or after the cutoff" ;;
esac
write_unbound_rows
write_pk_conf "$(printf 'RECORD_UNDATED_ARTIFACTS="exempt"\nRECORD_SERVES_CUTOFF="2026-09-01"')"; o=$(run_pk_gate)
n=$((n+1))
case "$o" in
  *"with no row in memory/project/unbound-records.txt"*"2026-09-02-build-ARCH-tOne-1-z.md"*) echo "ok   RECORD_SERVES_CUTOFF: the population still grades the unbound record after the cutoff" ;;
  *) echo "FAIL RECORD_SERVES_CUTOFF: the population stopped grading the unbound record dated after the cutoff"; st=1 ;;
esac
# rev-3 (the closing review's C1), re-pointed by TOOL-dWitnessedBar-17 S1: a row keyed for a record the
# cutoff exempts is a STALE row, never headroom a new unbound record could spend, and the measurement
# it is read against prints on every run with all three numbers.
write_unbound_rows 2026-08-02 2026-09-02
write_pk_conf "$(printf 'RECORD_UNDATED_ARTIFACTS="exempt"\nRECORD_SERVES_CUTOFF="2026-09-01"')"; o=$(run_pk_gate)
n=$((n+1))
case "$o" in
  *"that no graded unbound record matches — stale rows"*"2026-08-02-build-ARCH-tOne-1-z.md"*) echo "ok   check 21: a row for a cutoff-exempt record reds as stale, naming it" ;;
  *) echo "FAIL check 21: a row keyed for a cutoff-exempt record passed"; st=1 ;;
esac
n=$((n+1))
case "$o" in
  *"check 21: the unbound population grades 1 of N 2 unbound record(s), 1 exempt by RECORD_SERVES_CUTOFF or legacy-files.txt, against memory/project/unbound-records.txt"*) echo "ok   check 21: the population's measurement prints graded, total and exempt counts" ;;
  *) echo "FAIL check 21: the population's measurement did not print its three counts"; st=1 ;;
esac
# A generator that predates the U row prints N and no U, which would leave the pin unreachable. A
# copy of this kit whose generator lost the line models an adopter's forked one.
rm -rf "$TMP/kit32"; cp -r "$HERE" "$TMP/kit32"
sed -i '/print(f"U\\t{rel}")/d' "$TMP/kit32/gen_build_index.py"
o=$( cd "$_b1" && bash "$TMP/kit32/check-memory-hygiene.sh" 2>&1 )
n=$((n+1))
case "$o" in
  *"the bindings parse printed N 2 but 0 U row(s)"*) echo "ok   check 21: a generator printing N and no U row reds instead of leaving the pin ungraded" ;;
  *) echo "FAIL check 21: a generator printing no U row left the pin silently ungraded"; st=1 ;;
esac
rm -rf "$TMP/kit32"
write_unbound_rows
( cd "$_b1" && git rm -q memory/builds/tOne/build/2026-0[89]-02-build-* && git -c commit.gpgsign=false commit -q -m rf32-out --no-verify ) >/dev/null 2>&1

# ---- TOOL-dTrueNorth-5: check 21's AUDIT-PIN ARM. A second build whose one spec carries a status
# ---- header at rev-2, so a pin has a header to be read against, and two spec-audit records dated
# ---- after SPEC_AUDIT_PIN_CUTOFF: one naming the id with no pin, one pinning it at rev-5. Rendered
# ---- by the generator so check 9 stays quiet, and taken out again after the arms. Against the base
# ---- engine and generator every positive arm here reds: neither prints a pin row or the arm's line.
mkdir -p "$_b1/memory/builds/tTwo/spec" "$_b1/memory/builds/tTwo/build"
printf -- '---\nslug: tTwo\nnode: a\nopened: 2026-08-01\nstreams: arch\nroster: ARCH\nids: ARCH-tTwo-1\n---\n\n# tTwo\n\n<!-- gen:build-index -->\n\n<!-- /gen:build-index -->\n' > "$_b1/memory/builds/tTwo/README.md"
printf '# ARCH-tTwo-1 — a pinned unit\n\n**Status:** OPEN · rev-2 · 2026-08-01 · node a · Tier-2 · base 0123abcd\n' > "$_b1/memory/builds/tTwo/spec/2026-08-01-spec-tTwo-1.md"
printf '# r\n\n**Serves:** spec-audit ARCH-tTwo-1\n' > "$_b1/memory/builds/tTwo/build/2026-09-02-build-ARCH-tTwo-1-u.md"
printf '# r\n\n**Serves:** spec-audit ARCH-tTwo-1@rev-5\n' > "$_b1/memory/builds/tTwo/build/2026-09-02-build-ARCH-tTwo-1-o.md"
cp "$_b1/memory/project/legacy-files.txt" "$TMP/legacy.tn5"
( cd "$_b1" && git add -A && "$_PY" "$HERE/gen_build_index.py" --write && git add -A && git -c commit.gpgsign=false commit -q -m tn5 --no-verify ) >/dev/null 2>&1
write_pk_conf 'SPEC_AUDIT_PIN_CUTOFF="2026-09-01"'; o=$(run_pk_gate)
n=$((n+1))
case "$o" in
  *"spec-audit records at or after SPEC_AUDIT_PIN_CUTOFF whose Serves line leaves an id unpinned or pins it past its spec's header revision"*"2026-09-02-build-ARCH-tTwo-1-o.md — ARCH-tTwo-1@rev-5 pins a revision its spec has not reached, header rev-2"*"2026-09-02-build-ARCH-tTwo-1-u.md — ARCH-tTwo-1 carries no @rev-N pin"*) echo "ok   check 21: the audit-pin arm names the over-pinned and the unpinned spec-audit records" ;;
  *) echo "FAIL check 21: the audit-pin arm did not name both the over-pinned and the unpinned spec-audit record"; st=1 ;;
esac
n=$((n+1))
case "$o" in
  *"check 21: the audit-pin arm graded 2 spec-audit record(s) from SPEC_AUDIT_PIN_CUTOFF=2026-09-01"*) echo "ok   check 21: the audit-pin arm prints what it graded and from what cutoff" ;;
  *) echo "FAIL check 21: the audit-pin arm did not print its graded count and cutoff"; st=1 ;;
esac
# The ONE population filter: a record legacy-files.txt lists is exempt from this branch too, and the
# over-pinned record beside it is the control that the branch still ran.
printf 'memory/builds/tTwo/build/2026-09-02-build-ARCH-tTwo-1-u.md\n' >> "$_b1/memory/project/legacy-files.txt"
( cd "$_b1" && git add -A && git -c commit.gpgsign=false commit -q -m tn5-legacy --no-verify ) >/dev/null 2>&1
o=$(run_pk_gate)
n=$((n+1))
case "$o" in
  *"2026-09-02-build-ARCH-tTwo-1-u.md — ARCH-tTwo-1 carries no @rev-N pin"*) echo "FAIL check 21: the audit-pin arm grades a record legacy-files.txt lists — its rows skip extract_graded_rows"; st=1 ;;
  *"2026-09-02-build-ARCH-tTwo-1-o.md — ARCH-tTwo-1@rev-5 pins a revision its spec has not reached, header rev-2"*) echo "ok   check 21: the audit-pin arm exempts a legacy-listed record and still grades its sibling" ;;
  *) echo "FAIL check 21: the audit-pin arm stopped naming the over-pinned control record"; st=1 ;;
esac
write_pk_conf ""; o=$(run_pk_gate)
n=$((n+1))
case "$o" in
  *"check 21: the audit-pin arm is off (SPEC_AUDIT_PIN_CUTOFF blank)"*) echo "ok   check 21: a blank SPEC_AUDIT_PIN_CUTOFF prints the arm's off line" ;;
  *) echo "FAIL check 21: a blank SPEC_AUDIT_PIN_CUTOFF printed no off line"; st=1 ;;
esac
n=$((n+1))
case "$o" in
  *"pins a revision its spec has not reached"*) echo "FAIL check 21: the audit-pin arm graded a record with SPEC_AUDIT_PIN_CUTOFF blank"; st=1 ;;
  *) echo "ok   check 21: a blank SPEC_AUDIT_PIN_CUTOFF grades no record" ;;
esac
# A generator without the arm prints N and no Q row, which would leave every pin ungraded in silence.
rm -rf "$TMP/kit5"; cp -r "$HERE" "$TMP/kit5"
sed -i '/print(f"Q\\t{graded}/d' "$TMP/kit5/gen_build_index.py"
write_pk_conf 'SPEC_AUDIT_PIN_CUTOFF="2026-09-01"'
o=$( cd "$_b1" && bash "$TMP/kit5/check-memory-hygiene.sh" 2>&1 )
n=$((n+1))
case "$o" in
  *"the bindings parse printed N 0 and no Q row, so a generator without the audit-pin arm leaves every spec-audit record's @rev-N pin ungraded"*) echo "ok   check 21: a generator printing N and no Q row reds instead of leaving the audit pin ungraded" ;;
  *) echo "FAIL check 21: a generator printing no Q row left the audit pin silently ungraded"; st=1 ;;
esac
rm -rf "$TMP/kit5"
cp "$TMP/legacy.tn5" "$_b1/memory/project/legacy-files.txt"
write_pk_conf ""
( cd "$_b1" && git rm -q -r memory/builds/tTwo && git add -A && "$_PY" "$HERE/gen_build_index.py" --write && git add -A && git -c commit.gpgsign=false commit -q -m tn5-out --no-verify ) >/dev/null 2>&1

# ---- TOOL-dTrueNorth-14 AC4: check 21's audit-pin arm over a record an OLDER HARNESS wrote. Commit
# ---- A plants a fixture review harness lacking renderAuditBinding where the generator reads it, the
# ---- workflows kit's path in its own repository; a branch from A commits an unpinned spec-audit
# ---- record dated after SPEC_AUDIT_PIN_CUTOFF; the trunk lands L, which adds the function, then
# ---- merges the branch. Check 21 passes and its line counts the exempt record from the four-field Q
# ---- row. Against the base engine, which cuts the row in three, the line carries no exempt count;
# ---- against the base generator the record prints a P row and check 21 fails. Taken out after.
# ---- The record sits in the build's `reviews/` folder because the writer test reads that folder
# ---- alone, one glob pathspec (TOOL-dTrueNorth-19 S1): planted under `build/`, its adding commit is
# ---- never read and it is graded (TOOL-dTrueNorth-29 S6).
# ---- Its conf exempts undated artifacts as the TOOL-aRepatriatedFork-32 confs do: the TOOL-aRepatriatedFork-10 block's result.json stays in this tree and would otherwise be the check 21 red the second arm reads (TOOL-dTrueNorth-30).
WF_KIT=$(resolve_kit_dir "$_PY" workflows tier2-review.js "$HERE" 2>/dev/null) || WF_KIT=""
if [ -z "$WF_KIT" ]; then
  echo "skip check 21's writer test through the engine: no workflows kit beside this one, so its two arms are UNEXERCISED here"; n_skip=$((${n_skip:-0}+2))
else
  ( cd "$_b1" && mkdir -p "$WF_KIT" memory/builds/tOne/reviews \
    && printf 'export function review() {}\n' > "$WF_KIT/tier2-review.js" \
    && git add -A && git -c commit.gpgsign=false commit -q -m tn14-a --no-verify \
    && git checkout -q -b tn14-run \
    && printf '# r\n\n**Serves:** spec-audit ARCH-tOne-1\n' > memory/builds/tOne/reviews/2026-09-02-review-ARCH-tOne-1-w.md \
    && git add -A && git -c commit.gpgsign=false commit -q -m tn14-run --no-verify \
    && git checkout -q - \
    && printf 'export function renderAuditBinding() {}\n' >> "$WF_KIT/tier2-review.js" \
    && git add -A && git -c commit.gpgsign=false commit -q -m tn14-l --no-verify \
    && git -c commit.gpgsign=false merge -q --no-ff --no-edit tn14-run \
    && "$_PY" "$HERE/gen_build_index.py" --write && git add -A && git -c commit.gpgsign=false commit -q -m tn14-gen --no-verify ) >/dev/null 2>&1
  write_pk_conf $'SPEC_AUDIT_PIN_CUTOFF="2026-09-01"\nRECORD_UNDATED_ARTIFACTS="exempt"'; o=$(run_pk_gate)
  n=$((n+1))
  case "$o" in
    *"check 21: the audit-pin arm graded 1 spec-audit record(s) from SPEC_AUDIT_PIN_CUTOFF=2026-09-01, 1 written by a harness before renderAuditBinding"*) echo "ok   check 21: the audit-pin arm counts a record an older harness wrote as exempt, from the Q row's fourth field" ;;
    *) echo "FAIL check 21: the audit-pin arm did not count the record an older harness wrote as exempt"; st=1 ;;
  esac
  n=$((n+1))
  case "$o" in
    *"HYGIENE check 21 FAILED"*) echo "FAIL check 21: a record an older harness wrote, merged after the pinning harness landed, fails check 21"; st=1 ;;
    *"check 21: the audit-pin arm graded 1 spec-audit record(s)"*) echo "ok   check 21: passes over a merged record an older harness wrote" ;;
    *) echo "FAIL check 21: the audit-pin arm printed no graded line, so its pass over the exempt record is unobserved"; st=1 ;;
  esac
  write_pk_conf ""
  ( cd "$_b1" && git rm -q "$WF_KIT/tier2-review.js" memory/builds/tOne/reviews/2026-09-02-review-ARCH-tOne-1-w.md && git branch -q -D tn14-run \
    && git add -A && "$_PY" "$HERE/gen_build_index.py" --write && git add -A && git -c commit.gpgsign=false commit -q -m tn14-out --no-verify ) >/dev/null 2>&1
fi

# ---- TOOL-aRepatriatedFork-10 S5 and S6: a FLAT install at `scripts/` with a govkit receipt,
# ---- rendered through `--render`. The rendered HYGIENE.md states THIS tree's two conf values, and
# ---- TEMPLATE-SPEC.md names the codebase-map generator under the receipt's prefix — the kit
# ---- directory's own parent is empty here, which is the case the receipt exists for.
_fl=$(mktemp -d)
(
  cd "$_fl" || exit 1
  git init -q --template= .
  mkdir -p scripts memory .governance
  cp "$HERE"/*.template.md "$HERE/adopt-memory-tree.sh" scripts/
  # The second row RE-HOMES one sibling, as a `kit.codebase-map.prefix` override records it: only
  # per row. Closing review round 1 L4 — a top-level `prefix` read renders it at `scripts/` anyway.
  mkdir -p lib/cm; : > lib/cm/house_index.py
  printf '{\n  "schema": 3,\n  "prefix": "scripts",\n  "files": [{"prefix": "decoy"}, {"path": "lib/cm/house_index.py", "source": "%s/%s/house_index.py", "kit": "codebase-map"}]\n}\n' gov "$CODEBASE_MAP" > .governance/install.json
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\nREADINESS_ROWS="security|risks"\nINDEX_CAP_LINES="500"\nENTRY_CAP_UNIT="bytes"\n' > .memory-tree.conf
  printf '<!-- gov:kit memory-tree@0 -->\n' > memory/HYGIENE.md
  git add -A && git -c commit.gpgsign=false commit -q -m flat --no-verify
  bash scripts/adopt-memory-tree.sh --render
) >/dev/null 2>&1
n=$((n+1))
if grep -qF '`INDEX_CAP_LINES`, is: 500.' "$_fl/memory/HYGIENE.md" 2>/dev/null \
   && grep -qF '`ENTRY_CAP_UNIT` is: bytes.' "$_fl/memory/HYGIENE.md" 2>/dev/null \
   && ! grep -qF 'INDEX_CAP_LINES=0' "$_fl/memory/HYGIENE.md"; then
  echo "ok   --render states the adopter's INDEX_CAP_LINES and ENTRY_CAP_UNIT, never gov's"
else
  echo "FAIL --render did not state the fixture's own INDEX_CAP_LINES=500 / ENTRY_CAP_UNIT=bytes, or still spells gov's INDEX_CAP_LINES=0"; st=1
fi
if [ -z "$CODEBASE_MAP_DIR" ]; then
  n=$((n+2))   # COUNTED EITHER WAY, so the floor grades this suite and not which kits sit beside it
  echo "  SKIP slot point.memory.consult · not-installed: the map arms skip, no codebase-map kit resolving beside this one; their 2 assertions are counted, not run"
else
n=$((n+1))
if grep -qF "\`scripts/${CODEBASE_MAP_DIR##*/}/gen_map.py\`" "$_fl/memory/TEMPLATE-SPEC.md" 2>/dev/null; then
  echo "ok   a flat install renders TOOL_ROOT from the receipt's prefix"
else
  echo "FAIL a flat install with a receipt prefix of scripts did not render the codebase-map generator under scripts/ — TOOL_ROOT is still the empty parent"; st=1
fi
n=$((n+1))
if grep -qF '`lib/cm/house_index.py`' "$_fl/memory/TEMPLATE-SPEC.md" 2>/dev/null; then
  echo "ok   a sibling file the receipt re-homes renders at its row's path, not at the top-level prefix"
else
  echo "FAIL the receipt row re-homing the codebase-map house index to lib/cm/ was ignored — the render read the top-level prefix only"; st=1
fi
fi
rm -rf "$_fl"

# ---- TOOL-dLinkedLibrary-3 S2, AC2 and AC3: THE LOOKUP CUTOFF. A fixture whose history deletes the
# ---- lookup on 2026-09-01: a spec dated that day whose section 10 cites only the lookup is named with
# ---- the scout-record message; its twin dated the day before, and a same-day spec citing a reuse scout
# ---- record, are silent. A `--depth 1` clone of it announces the skipped derivation and grades the
# ---- same-day lookup spec as before. Staged red by restoring `reuse_lookup` to `hasP` past the cutoff.
_lc=$(mktemp -d)
(
  cd "$_lc" || exit 1
  git init -q --template= -b main .
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nSPEC10_CUTOFF="2026-08-04"\nSPEC10_EVIDENCE_CUTOFF="2026-08-24"\n' > .memory-tree.conf
  mkdir -p kits/map "$D/spec"
  : > kits/map/reuse_lookup.py
  printf 'sentinel\n' > memory/HYGIENE.md
  git add -A && GIT_COMMITTER_DATE=2026-08-20T00:00:00 git -c commit.gpgsign=false commit -q -m base --no-verify
  git rm -q kits/map/reuse_lookup.py
  GIT_COMMITTER_DATE=2026-09-01T00:00:00 git -c commit.gpgsign=false commit -q -m "the lookup deleted" --no-verify
  lc_spec() { good10 | sed "s/tFixture-1/tFixture-$2/; s/2026-08-10/$1/g; s/base 0123abcd/base 0123abcd · streams architecture/" \
    | sed "s|^No existing seam fits\.\$|$3 Recall terms used: alpha beta gamma delta.|"; }
  lc_spec 2026-09-01 61 'The seam is `kits/map/reuse_lookup.py`.' > "$D/spec/2026-09-01-spec-tFixture-61.md"
  lc_spec 2026-08-31 62 'The seam is `kits/map/reuse_lookup.py`.' > "$D/spec/2026-08-31-spec-tFixture-62.md"
  lc_spec 2026-09-01 63 'The seam is in `2026-09-01-build-ARCH-tFixture-63-reuse-scout-a.md`.' > "$D/spec/2026-09-01-spec-tFixture-63.md"
  git add -A && git -c commit.gpgsign=false commit -q -m specs --no-verify
  git clone -q --depth 1 "file://$_lc" shallow
) >/dev/null 2>&1
out=$(cd "$_lc" && bash "$SCRIPT" --only 12 2>&1)
hit  'tFixture-61.md (§10 Reuse audit does not record the probe result (a reuse scout record citation'
miss 'tFixture-62.md (§10 Reuse audit'          # dated before the deletion: the lookup still counts
miss 'tFixture-63.md (§10 Reuse audit'          # past it, a reuse scout record counts
out=$(cd "$_lc/shallow" && bash "$SCRIPT" --only 12 2>&1)
hit  'the §10 lookup cutoff is SKIPPED — this is a shallow repository'
miss 'tFixture-61.md (§10 Reuse audit'          # graded as before the deletion
rm -rf "$_lc"

# ---- DEPL-dBlankedReceipt-5 S6, AC1 to AC5: THE LOOKUP CUTOFF UNDER --staged, read from the tree being
# ---- committed and the history of both its parents. merge: a merge in progress whose MERGE_HEAD takes
# ---- the lookup out on 2026-09-01 and adds a spec past it citing a reuse scout record is silent; the
# ---- base engine named it with the lookup-citation message. held: the lookup in the index means no
# ---- cutoff. indel: its deletion in HEAD's history dates the cutoff. shallow: the skip is announced.
# ---- deleting: the commit taking the lookup out grades with no cutoff. Staged red by reading the
# ---- presence test from HEAD's tree, or the side set's ancestry path to HEAD alone: the merge arm reds.
_lk=kits/map/reuse_lookup.py
write_lookup_spec() { # date number probe-sentence -> a post-cutoff good10 spec at $D/spec
  good10 | sed "s/tFixture-1/tFixture-$2/; s/2026-08-10/$1/g; s/base 0123abcd/base 0123abcd · streams architecture/" \
    | sed "s|^No existing seam fits\.\$|$3 Recall terms used: alpha beta gamma delta.|" > "$D/spec/$1-spec-tFixture-$2.md"
}
run_dated_commit() { GIT_COMMITTER_DATE=$1 git -c commit.gpgsign=false commit -q --no-verify -m "$2"; }
run_lookup_case() { # case -> a fresh fixture staged as the case states, and the engine's --staged output over it
  _ls=$(mktemp -d)
  ( cd "$_ls" || exit 1
    set -e
    {
      git init -q --template= -b main .
      printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nSPEC10_CUTOFF="2026-08-04"\nSPEC10_EVIDENCE_CUTOFF="2026-08-24"\n' > .memory-tree.conf
      mkdir -p kits/map "$D/spec"; : > "$_lk"; printf 'sentinel\n' > memory/HYGIENE.md
      git add -A
      run_dated_commit 2026-08-20T00:00:00 base
      _lsl="The seam is \`$_lk\`."
      case $1 in
        merge) git checkout -q -b side; : > side.txt; git add side.txt
          run_dated_commit 2026-08-21T00:00:00 side
          git checkout -q main; git rm -q "$_lk"
          run_dated_commit 2026-09-01T00:00:00 deleted
          write_lookup_spec 2026-09-02 64 'The seam is in `2026-09-02-build-ARCH-tFixture-64-reuse-scout-a.md`.'
          git add -A
          run_dated_commit 2026-09-02T00:00:00 spec
          git checkout -q side; git merge -q --no-ff --no-commit main
          write_lookup_spec 2026-09-02 70 "$_lsl"; git add -A ;;
        held) write_lookup_spec 2026-09-02 65 'The seam is in `2026-09-02-build-ARCH-tFixture-65-reuse-scout-a.md`.'; git add -A ;;
        indel) git rm -q "$_lk"
          run_dated_commit 2026-09-01T00:00:00 deleted
          write_lookup_spec 2026-09-01 67 "$_lsl"; write_lookup_spec 2026-08-31 68 "$_lsl"; git add -A ;;
        shallow) git rm -q "$_lk"
          run_dated_commit 2026-09-01T00:00:00 deleted
          git clone -q --depth 1 "file://$_ls" s; cd s; mkdir -p "$D/spec"
          write_lookup_spec 2026-09-02 69 "$_lsl"; git add -A ;;
        deleting) git rm -q "$_lk"; write_lookup_spec 2026-09-02 66 "$_lsl"; git add -A ;;
      esac
    } >/dev/null 2>&1
    _lbad=
    git rev-parse -q --verify HEAD >/dev/null || _lbad="HEAD is not born"
    case $1 in
      merge) _ltip=MERGE_HEAD
        git rev-parse -q --verify MERGE_HEAD >/dev/null || _lbad="no MERGE_HEAD, so no merge is in progress" ;;
      *) _ltip=HEAD ;;
    esac
    case $1 in merge|indel)
      [ -n "$(git log --diff-filter=D --format=%H "$_ltip" -- "$_lk" 2>/dev/null)" ] \
        || _lbad=${_lbad:-"no commit deleting $_lk in $_ltip's history"} ;; esac
    case $1 in deleting)
      [ -n "$(git ls-tree -r --name-only HEAD -- "$_lk")" ] || _lbad="HEAD's tree does not hold $_lk"
      [ -z "$(git ls-files -- "$_lk")" ] || _lbad="the index still holds $_lk" ;; esac
    [ -z "$_lbad" ] || { echo "lookup fixture $1: setup FAIL — $_lbad" >&2; exit 1; }
    echo "lookup fixture $1: setup ok"
    bash "$SCRIPT" --staged 2>&1 )
  rm -rf "$_ls"
}
# Each case first proves its fixture built what it names, then that its spec was staged and graded.
out=$(run_lookup_case merge)
hit  'lookup fixture merge: setup ok'
hit  '2026-09-02-spec-tFixture-64.md is staged as A'
miss 'tFixture-64.md (§10 Reuse audit'          # D8: the merge is graded as the tree it creates
# TOOL-dWellOiledMachine-1011 S13: a spec staged beside the merge, citing only the lookup. Both reverse with the
# engine's MERGE_HEAD line deleted: 64 is named and 70 is silent.
hit  'tFixture-70.md (§10 Reuse audit does not record the probe result (a reuse scout record citation'
out=$(run_lookup_case held)
hit  'lookup fixture held: setup ok'
hit  'tFixture-65.md (§10 Reuse audit does not record the probe result (a reuse_lookup citation'
out=$(run_lookup_case indel)
hit  'lookup fixture indel: setup ok'
hit  'tFixture-67.md (§10 Reuse audit does not record the probe result (a reuse scout record citation'
hit  'stopped counting at its deletion, 2026-09-01)'
miss 'tFixture-68.md (§10 Reuse audit'
out=$(run_lookup_case shallow)
hit  'lookup fixture shallow: setup ok'
hit  'the §10 lookup cutoff is SKIPPED — this is a shallow repository'
miss 'tFixture-69.md (§10 Reuse audit'
out=$(run_lookup_case deleting)
hit  'lookup fixture deleting: setup ok'
hit  '2026-09-02-spec-tFixture-66.md is staged as A'
miss 'tFixture-66.md (§10 Reuse audit'          # S4: the commit taking the lookup out has no cutoff yet

# ---- TOOL-aRepatriatedFork-42: every adopter path in the renders comes from the adopter's own
# ---- declarations. A flat install at `scripts/`, memory root `notes`, a gate runner that is not
# ---- the run-gates kit, kickoff selected with its two answers, review-harness and unattended NOT
# ---- selected, and not the shipping repo. The playbook engine is copied from the sibling kit and
# ---- given a two-row fixture descriptor, so no gov-only declaration is read.
_pbk=""
for _c in "$HERE/playbook" "$(dirname "$HERE")/playbook"; do
  [ -f "$_c/render_playbook.py" ] && { _pbk=$_c; break; }
done
# The fixture's playbook kit takes the ENGINE's directory name, found above rather than typed: a
# kit name typed under the fixture's literal prefix is what the install-prefix ban counts.
_PB=${_pbk##*/}
if [ -z "$_pbk" ]; then
  echo "skip adopter-declared paths: no playbook-render engine beside this kit, so its three arms are UNEXERCISED here"; n_skip=$((${n_skip:-0}+3))
else
_ad=$(mktemp -d)
(
  cd "$_ad" || exit 1
  git init -q --template= .
  mkdir -p "scripts/$_PB" notes .governance
  cp "$HERE"/*.template.md "$HERE/adopt-memory-tree.sh" scripts/
  cp "$_pbk/render_playbook.py" "scripts/$_PB/"
  printf '[[placeholder]]\nkey = "GATE_RUNNER"\nclass = "derived"\nprobe = "gate_runner"\n' > "scripts/$_PB/playbook.kit.toml"
  printf '[[entry]]\nid = "%s"\n\n' memory-tree kickoff-manifest review-harness unattended > "scripts/$_PB/registry.toml"
  printf 'gov_source = "../gov"\nkits = ["memory-tree", "kickoff-manifest"]\n\n[answers]\ngate_runner = "bash scripts/gate.sh"\nmanifest_path = ".claude/SESSION-KICKOFF.md"\nuser_skills = "~/.claude/skills"\n' > .governance/deploy.toml
  printf 'MEMORY_ROOT=notes\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\nREADINESS_ROWS="security|risks"\n' > .memory-tree.conf
  printf '<!-- gov:kit memory-tree@0 -->\n' > notes/HYGIENE.md
  git add -A && git -c commit.gpgsign=false commit -q -m adopter --no-verify
  bash scripts/adopt-memory-tree.sh --render
) >/dev/null 2>&1
_bm="$_ad/notes/guides/BUILD-METHOD.md"
_docs="$_ad/notes/HYGIENE.md $_ad/notes/TEMPLATE-SPEC.md $_bm $_ad/notes/guides/ANNOTATION-STYLE.md"
n=$((n+1))
# shellcheck disable=SC2086
if grep -qF '`bash scripts/gate.sh`' "$_bm" 2>/dev/null && grep -qF '`.claude/SESSION-KICKOFF.md`' "$_bm" \
   && grep -qF '`~/.claude/skills/session-kickoff/SKILL.md`' "$_bm" && grep -qF '`notes/TEMPLATE-SPEC.md`' "$_bm" \
   && ! grep -qE 'run-gates\.sh|check-spec-tokens\.py|REVIEW-PROTOCOL\.md|UNATTENDED-PROTOCOL\.md|`memory/|`skills/session-kickoff/' $_docs; then
  echo "ok   --render names the adopter's declared bar, manifest, skill and memory root, and no gov path"
else
  echo "FAIL --render put a gov path in an adopter's docs, or missed its declared bar, manifest, skill or memory root"; st=1
fi
# With no engine to answer, every placeholder states its phrase and no brace survives.
( cd "$_ad" && rm -rf "scripts/$_PB" && bash scripts/adopt-memory-tree.sh --render ) >/dev/null 2>&1
n=$((n+1))
# shellcheck disable=SC2086
if grep -qF 'the merge bar of this repo' "$_bm" 2>/dev/null && grep -qF 'The spec-token checker of the shipping repo' "$_ad/notes/TEMPLATE-SPEC.md" \
   && ! grep -q '{{[A-Z_]*}}' $_docs && ! grep -qE 'run-gates\.sh|check-spec-tokens\.py' $_docs; then
  echo "ok   with no playbook engine every adopter placeholder states its phrase and names no path"
else
  echo "FAIL with no playbook engine a placeholder survived, or a default named a path"; st=1
fi
# A selected kickoff kit with no manifest answer is a named refusal, and no doc moves.
cp "$_bm" "$_ad/bm.before"
( cd "$_ad" && mkdir -p "scripts/$_PB" && cp "$_pbk/render_playbook.py" "scripts/$_PB/" \
  && printf '[[placeholder]]\nkey = "GATE_RUNNER"\nclass = "derived"\nprobe = "gate_runner"\n' > "scripts/$_PB/playbook.kit.toml" \
  && printf '[[entry]]\nid = "%s"\n\n' memory-tree kickoff-manifest > "scripts/$_PB/registry.toml" \
  && sed -i '/^manifest_path/d' .governance/deploy.toml ) >/dev/null 2>&1
o=$( cd "$_ad" && bash scripts/adopt-memory-tree.sh --render 2>&1 ); rc=$?
n=$((n+1))
if [ "$rc" != 0 ] && printf '%s' "$o" | grep -q 'answers no manifest_path' && cmp -s "$_bm" "$_ad/bm.before"; then
  echo "ok   a selected kickoff kit with no manifest_path is refused by name and no doc moves"
else
  echo "FAIL a selected kickoff kit with no manifest_path rendered anyway (rc=$rc), or the refusal named nothing:"; printf '%s\n' "$o" | head -3 | sed 's/^/      /'; st=1
fi
rm -rf "$_ad"
fi

# ---- TOOL-aRepatriatedFork-42 rev-3: the round-1 closing review, one arm per defect, each on its
# ---- own copy of the fixture above with MEMORY_ROOT declared the way the real engine declares it.
if [ -z "$_pbk" ]; then
  echo "skip the rev-3 render arms: no playbook-render engine beside this kit, so its 9 arms are UNEXERCISED here"; n_skip=$((${n_skip:-0}+9))
else
build_fixture_r3() {
  local d; d=$(mktemp -d)
  ( cd "$d" || exit 1
    git init -q --template= .
    mkdir -p "scripts/$_PB" notes .governance
    cp "$HERE"/*.template.md "$HERE/adopt-memory-tree.sh" scripts/
    cp "$_pbk/render_playbook.py" "scripts/$_PB/"
    printf '[[placeholder]]\nkey = "GATE_RUNNER"\nclass = "derived"\nprobe = "gate_runner"\n\n[[placeholder]]\nkey = "MEMORY_ROOT"\nclass = "derived"\nprobe = "memory_root"\n' > "scripts/$_PB/playbook.kit.toml"
    printf '[[entry]]\nid = "%s"\n\n' memory-tree kickoff-manifest review-harness unattended > "scripts/$_PB/registry.toml"
    printf 'gov_source = "../gov"\nkits = ["memory-tree", "kickoff-manifest"]\n\n[answers]\ngate_runner = "bash scripts/gate.sh"\nmanifest_path = ".claude/SESSION-KICKOFF.md"\nuser_skills = "~/.claude/skills"\n' > .governance/deploy.toml
    printf 'MEMORY_ROOT=notes\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\nREADINESS_ROWS="security|risks"\n' > .memory-tree.conf
    printf '<!-- gov:kit memory-tree@0 -->\n' > notes/HYGIENE.md
    git add -A && git -c commit.gpgsign=false commit -q -m adopter --no-verify ) >/dev/null 2>&1
  printf '%s\n' "$d"
}
derive_bm_r3() { printf '%s/notes/guides/BUILD-METHOD.md' "$1"; }
check_untouched_r3() { [ "$(cat "$1/notes/HYGIENE.md")" = '<!-- gov:kit memory-tree@0 -->' ] && [ ! -e "$(derive_bm_r3 "$1")" ]; }
# C1 — a multi-line [charter] value is refused by name before any doc is written.
_d=$(build_fixture_r3); printf '\n[charter]\ngate_runner = """bash run.sh\nbuild\nz"""\n' >> "$_d/.governance/deploy.toml"
o=$( cd "$_d" && bash scripts/adopt-memory-tree.sh --render 2>&1 ); rc=$?
n=$((n+1))
if [ "$rc" != 0 ] && printf '%s' "$o" | grep -qF 'value for {{GATE_RUNNER}} carries a tab, CR or newline' && check_untouched_r3 "$_d"; then
  echo "ok   a multi-line answer is refused by name and no doc is written"
else
  echo "FAIL a multi-line answer rendered (rc=$rc), or a doc moved:"; printf '%s\n' "$o" | tail -2 | sed 's/^/      /'; st=1
fi
rm -rf "$_d"
# C2 — an engine below the floor is no engine: the phrases, one named line, no usage error.
_d=$(build_fixture_r3); sed -i 's/^KIT_PLAYBOOK_RENDER_VERSION = "[0-9.]*"/KIT_PLAYBOOK_RENDER_VERSION = "1.10"/' "$_d/scripts/$_PB/render_playbook.py"
o=$( cd "$_d" && bash scripts/adopt-memory-tree.sh --render 2>&1 ); rc=$?
n=$((n+1))
if [ "$rc" = 0 ] && grep -qF 'the merge bar of this repo' "$(derive_bm_r3 "$_d")" && printf '%s' "$o" | grep -qF 'is 1.10, below the 1.11' \
   && printf '%s' "$o" | grep -qF 'govkit update --kits playbook-render' && ! printf '%s' "$o" | grep -q 'unrecognized arguments'; then
  echo "ok   an engine below the floor renders the phrases and names the update that repairs it"
else
  echo "FAIL an engine below the floor refused or rendered an answer (rc=$rc):"; printf '%s\n' "$o" | tail -2 | sed 's/^/      /'; st=1
fi
rm -rf "$_d"
# C3 — a non-ASCII answer on a node without UTF-8 mode lands as UTF-8.
_d=$(build_fixture_r3); sed -i 's|^gate_runner = .*|gate_runner = "bash run.sh \\u2192 the bar"|' "$_d/.governance/deploy.toml"
o=$( cd "$_d" && PYTHONUTF8=0 PYTHONIOENCODING= bash scripts/adopt-memory-tree.sh --render 2>&1 ); rc=$?
n=$((n+1))
if [ "$rc" = 0 ] && "$_PY" -c 'import sys; sys.exit(0 if "bash run.sh " + chr(0x2192) + " the bar" in open(sys.argv[1], encoding="utf-8").read() else 1)' "$(derive_bm_r3 "$_d")" 2>/dev/null; then
  echo "ok   a non-ASCII answer renders as UTF-8 without UTF-8 mode"
else
  echo "FAIL a non-ASCII answer did not land as UTF-8 without UTF-8 mode (rc=$rc):"; printf '%s\n' "$o" | tail -2 | sed 's/^/      /'; st=1
fi
rm -rf "$_d"
# I2 — the engine refusal itself reaches the operator without UTF-8 mode, not a traceback.
_d=$(build_fixture_r3); sed -i 's|^kits = .*|kits = ["memory-tree", "kickoff-manifest", "lexcon"]|' "$_d/.governance/deploy.toml"
o=$( cd "$_d" && PYTHONUTF8=0 PYTHONIOENCODING= bash scripts/adopt-memory-tree.sh --render 2>&1 ); rc=$?
n=$((n+1))
if [ "$rc" != 0 ] && printf '%s' "$o" | grep -qF 'render-playbook: REFUSED' && ! printf '%s' "$o" | grep -q 'Traceback' && check_untouched_r3 "$_d"; then
  echo "ok   an engine refusal prints by name without UTF-8 mode"
else
  echo "FAIL an engine refusal became a traceback without UTF-8 mode, or rendered (rc=$rc):"; printf '%s\n' "$o" | tail -2 | sed 's/^/      /'; st=1
fi
rm -rf "$_d"
# C4 — a manifest answered under [kit.kickoff-manifest] alone is the one govkit installs at.
_d=$(build_fixture_r3); sed -i '/^manifest_path/d' "$_d/.governance/deploy.toml"
printf '\n[kit.kickoff-manifest]\nmanifest_path = "x.md"\n' >> "$_d/.governance/deploy.toml"
o=$( cd "$_d" && bash scripts/adopt-memory-tree.sh --render 2>&1 ); rc=$?
n=$((n+1))
if [ "$rc" = 0 ] && grep -qF '`x.md`' "$(derive_bm_r3 "$_d")"; then
  echo "ok   a manifest answered in its kit table renders where govkit installs it"
else
  echo "FAIL a manifest answered in its kit table was refused or missed (rc=$rc):"; printf '%s\n' "$o" | tail -2 | sed 's/^/      /'; st=1
fi
rm -rf "$_d"
# C4 — a memory root declared apart from the conf and differing from it is refused, naming both.
_d=$(build_fixture_r3); sed -i 's|^\[answers\]|[answers]\nmemory_root = "docs/mem"|' "$_d/.governance/deploy.toml"
o=$( cd "$_d" && bash scripts/adopt-memory-tree.sh --render 2>&1 ); rc=$?
n=$((n+1))
if [ "$rc" != 0 ] && printf '%s' "$o" | grep -qF 'MEMORY_ROOT=notes' && printf '%s' "$o" | grep -qF 'docs/mem' && check_untouched_r3 "$_d"; then
  echo "ok   two memory roots are refused by name and no doc is written"
else
  echo "FAIL two memory roots rendered (rc=$rc), or the refusal named neither:"; printf '%s\n' "$o" | tail -2 | sed 's/^/      /'; st=1
fi
rm -rf "$_d"
# I4, C5 — a protocol renders where its kit's rendered receipt row says, and a selected kit with
# no such row states the phrase, which asserts nothing about what is installed.
_d=$(build_fixture_r3); sed -i 's|^kits = .*|kits = ["memory-tree", "kickoff-manifest", "review-harness", "unattended"]|' "$_d/.governance/deploy.toml"
printf '{"files": [{"path": "docs/rp.md", "source": "kit/REVIEW-PROTOCOL.template.md", "role": "rendered", "kit": "review-harness"}]}\n' > "$_d/.governance/install.json"
o=$( cd "$_d" && bash scripts/adopt-memory-tree.sh --render 2>&1 ); rc=$?
_bm=$(derive_bm_r3 "$_d")
n=$((n+1))
if [ "$rc" = 0 ] && grep -qF '`docs/rp.md`' "$_bm" && grep -qF 'the unattended-run protocol of this repo' "$_bm" \
   && ! grep -qE 'PROTOCOL\.md`|not installed here\)' "$_bm"; then
  echo "ok   a protocol renders at its receipt row, and one with no row states the phrase"
else
  echo "FAIL a protocol path is not the receipt's, or a phrase asserted an install state (rc=$rc):"; printf '%s\n' "$o" | tail -2 | sed 's/^/      /'; st=1
fi
rm -rf "$_d"
# I3 — a repo-relative skill path renders only once git tracks it there.
_d=$(build_fixture_r3); sed -i 's|^user_skills = .*|user_skills = ".claude/skills"|' "$_d/.governance/deploy.toml"
mkdir -p "$_d/.claude/skills"; echo x > "$_d/.claude/skills/session-kickoff"
( cd "$_d" && git add -A && git -c commit.gpgsign=false commit -qm file --no-verify ) >/dev/null 2>&1
o=$( cd "$_d" && bash scripts/adopt-memory-tree.sh --render 2>&1 ); rc=$?
_bm=$(derive_bm_r3 "$_d")
_un=no; grep -qF 'the session-kickoff skill' "$_bm" && ! grep -qF 'session-kickoff/SKILL.md' "$_bm" && _un=yes
( cd "$_d" && git rm -q .claude/skills/session-kickoff && mkdir -p .claude/skills/session-kickoff && echo s > .claude/skills/session-kickoff/SKILL.md \
  && git add -A && git -c commit.gpgsign=false commit -qm dir --no-verify && bash scripts/adopt-memory-tree.sh --render ) >/dev/null 2>&1
n=$((n+1))
if [ "$rc" = 0 ] && [ "$_un" = yes ] && grep -qF '`.claude/skills/session-kickoff/SKILL.md`' "$_bm"; then
  echo "ok   a repo-relative skill renders only when git tracks it"
else
  echo "FAIL an untracked repo-relative skill was named, or a tracked one was not (rc=$rc, untracked phrase $_un)"; st=1
fi
rm -rf "$_d"
# C5, C7 — with no engine, the unattended phrase asserts no install state, and the spec template
# names no gate-leg path for the shipping repo's checker.
_d=$(build_fixture_r3); rm -rf "$_d/scripts/$_PB"
o=$( cd "$_d" && bash scripts/adopt-memory-tree.sh --render 2>&1 ); rc=$?
n=$((n+1))
if [ "$rc" = 0 ] && grep -qF 'the unattended-run protocol of this repo' "$(derive_bm_r3 "$_d")" && ! grep -qF 'not installed here)' "$(derive_bm_r3 "$_d")" \
   && grep -qF "gate name against its own repo's gate-leg manifest" "$_d/notes/TEMPLATE-SPEC.md"; then
  echo "ok   with no engine the unattended phrase asserts nothing and the checker sentence names no path"
else
  echo "FAIL with no engine a phrase asserted an install state, or the checker sentence named a path (rc=$rc)"; st=1
fi
rm -rf "$_d"
fi

# PROJECT_REGISTRY_EXTRA — it only WIDENS, so the arm that matters is that it does not widen to
# everything. The first cut of this key sat above the named cases in check 3 and matched all of
# them, accepting any file under project/ and disabling the check while reporting clean. BOTH
# files are committed: the registry the key names must be absent from check 3's list and the
# probe it does not name must be in it, and a `*unlisted-probe*` match alone could not tell the
# key widening from check 3 listing everything.
write_pk_conf 'PROJECT_REGISTRY_EXTRA="my-registry.txt"'
printf 'x\n' > "$_b1/memory/project/my-registry.txt"
printf 'x\n' > "$_b1/memory/project/unlisted-probe.txt"
( cd "$_b1" && git add -A && git -c commit.gpgsign=false commit -q -m probe --no-verify ) >/dev/null 2>&1
o=$(run_pk_gate)
rm -rf "$_b1"
n=$((n+1))
case "$o" in
  *"memory/project/my-registry.txt"*) echo "FAIL PROJECT_REGISTRY_EXTRA: check 3 named the registry the key admits — the key is not reaching check 3"; st=1 ;;
  *"HYGIENE check 3 FAILED"*"memory/project/unlisted-probe.txt"*) echo "ok   PROJECT_REGISTRY_EXTRA widens only what it names" ;;
  *) echo "FAIL PROJECT_REGISTRY_EXTRA accepted a file it does not name — check 3 is disabled"; st=1 ;;
esac

# ---- TOOL-dDerivedDocket-8: THE DECLARED BACKLOG LAYOUT ------------------------------------------
# ONE FIXTURE, TWO CONFS, TWO RUNS, in the shape the project-key arms above use (TOOL-aLeakedHandle-8
# gave them that shape and aRatifiedRulings built it): everything graded here is in the tree for BOTH
# runs and only the declared mode moves. A tree per mode would let an absent fixture read as a
# correct verdict in exactly the half that matters — the `builds` half, where almost every assertion
# is that something is NOT named.
#
# WHAT EACH FILE IS FOR, because a fixture nobody can read is a fixture nobody maintains:
#   backlog/ARCH.md    over the index cap AND carrying one 320-character row. Under `shards` it is
#                      an authored shard and check 6 names it; under `builds` it is a GENERATED view
#                      that leaves check 6 and STAYS in check 7, which is the pair D3 decided.
#   backlog/BRAND.md   over the index cap, every row short, and the ONLY row in curation-debt.txt.
#                      Under `shards` the row earns check 6; under `builds` it earns nothing and the
#                      stale-ENTRY guard reds it — the red the switch-over clears by deleting it.
#   builds/tAsk/       a build with a README and a BACKLOG.md that is over the cap and carries one
#                      500-character ask row: check 4's admission, check 6's never-rotate branch and
#                      check 7's exemption, all on one file.
#   builds/tHome/      a FILING HOME: a build folder holding nothing but BACKLOG.md.
#   archive/ARCH...    a family archive referenced from no preamble.
BM=$TMP/bmode
mkdir -p "$BM"
bm_set() {   # $1 = the BACKLOG_MODE line, or empty for a conf that never declares the key
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture brand"\nFAMILIES="architecture:ARCH brand:BRAND"\n' > "$BM/.memory-tree.conf"
  [ -n "${1:-}" ] && printf '%s\n' "$1" >> "$BM/.memory-tree.conf"
  return 0
}
( cd "$BM" && git init -q --template= .
  bm_set ""
  mkdir -p memory/backlog memory/project memory/archive memory/builds/tAsk memory/builds/tHome
  printf '# r\n' > memory/README.md
  printf '# d\n\n- ARCH-tOne-1 · a decision\n' > memory/DECISIONS.md
  for r in legacy-files.txt unarmed-branches.txt method-carriers.txt stale-header-waiver.txt; do : > "memory/project/$r"; done
  printf 'memory/backlog/BRAND.md\t1\tabcdef12\tseeded\n' > memory/project/curation-debt.txt
  # ONE seq, reused, for the reason the check-6 cap fixtures above give: building each line with its
  # own command substitution costs this suite minutes.
  BMR=$(printf 'y%.0s' $(seq 1 230))
  BMW=$(printf 'w%.0s' $(seq 1 294))
  BMA=$(printf 'a%.0s' $(seq 1 463))
  { printf '# ARCH asks\n\n'
    i=1; while [ "$i" -le 100 ]; do printf -- '- ARCH-tRow%d-1 · OPEN · %s\n' "$i" "$BMR"; i=$((i+1)); done
    printf -- '- ARCH-tWide-1 · OPEN · %s\n' "$BMW"; } > memory/backlog/ARCH.md
  { printf '# BRAND asks\n\n'
    i=1; while [ "$i" -le 100 ]; do printf -- '- BRAND-tRow%d-1 · OPEN · %s\n' "$i" "$BMR"; i=$((i+1)); done
  } > memory/backlog/BRAND.md
  printf -- '---\nslug: tAsk\nnode: a\nopened: 2026-08-01\nstreams: architecture\nroster: ARCH\nids: ARCH-tAsk-1\n---\n\n# tAsk\n' > memory/builds/tAsk/README.md
  { printf '# tAsk asks\n\n## Asks\n\n'
    printf -- '- ARCH-tAsk-1 · filed 2026-08-01 · %s\n' "$BMA"
    i=2; while [ "$i" -le 100 ]; do printf -- '- ARCH-tAsk%d-1 · filed 2026-08-01 · %s\n' "$i" "$BMR"; i=$((i+1)); done
  } > memory/builds/tAsk/BACKLOG.md
  printf '# tHome asks\n\n## Asks\n\n- ARCH-tHome-1 · filed 2026-08-01 · a build folder that is nothing but a filing home\n' > memory/builds/tHome/BACKLOG.md
  printf -- '- ARCH-tGone-1 · CLOSED · a rotated ask nobody announced\n' > memory/archive/ARCH.2026-01-01.md
  git add -A && git commit -q -m bmode --no-verify ) >/dev/null 2>&1

bm_run() {   # $1 = the BACKLOG_MODE line; leaves $out set and asserts the gate actually RAN
  bm_set "${1:-}"
  out=$(cd "$BM" && bash "$SCRIPT" 2>/dev/null); bmrc=$?
  n=$((n+1))
  [ "$bmrc" != 2 ] || { echo "FAIL backlog-mode '$1' aborted the gate (status 2); every arm below would prove nothing"; st=1; }
}

# --- SHARDS. The whole point of this half is that it is byte-for-byte what the engine did before
# --- this unit, so every `builds` assertion below has a control that is not merely "silence".
bm_run 'BACKLOG_MODE="shards"'
chit 4 'memory/builds/tAsk/BACKLOG.md'
chit 4 'memory/builds/tHome/BACKLOG.md'
chit 6 'memory/backlog/ARCH.md'
chit 7 'memory/backlog/ARCH.md'
cnot 7 'memory/builds/tAsk/BACKLOG.md'
chit 10 'memory/archive/ARCH.2026-01-01.md'
cnot 6 'curation-debt.txt lists paths that now pass checks 6, 7 and 8 unwaived'
n=$((n+1))
grep -qF 'memory-hygiene: check 8 graded' <<<"$out" \
  || { echo "FAIL under shards check 8 did not print its graded-row line"; st=1; }
n=$((n+1))
grep -qF 'check 8: backlog layout builds' <<<"$out" \
  && { echo "FAIL under shards check 8 printed the builds-mode retirement line"; st=1; }
n=$((n+1))
cblock "$out" 6 | grep -qF 'rotate to archive/' \
  || { echo "FAIL under shards an oversized shard was not named with the ROTATE remedy"; st=1; }

# --- BUILDS. Each arm's pair above is what makes it an observation rather than a silence.
bm_run 'BACKLOG_MODE="builds"'
cnot 4 'memory/builds/tAsk/BACKLOG.md'
cnot 4 'memory/builds/tHome/BACKLOG.md'
cnot 6 'memory/backlog/ARCH.md'
chit 6 'memory/builds/tAsk/BACKLOG.md'
n=$((n+1))
cblock "$out" 6 | grep -qF "a build's BACKLOG.md over cap — move detail into a build/ recording; never rotate" \
  || { echo "FAIL under builds an oversized BACKLOG.md was not named on the never-rotate branch"; st=1; }
# ...and it is a SEPARATE branch, not the rotate message widened: a BACKLOG.md author told to rotate
# is told to do the one thing the per-build layout forbids.
n=$((n+1))
cblock "$out" 6 | grep -F 'rotate to archive/' | grep -qF 'BACKLOG.md' \
  && { echo "FAIL under builds the BACKLOG.md finding rode the ROTATE message"; st=1; }
chit 7 'memory/backlog/ARCH.md'
cnot 7 'memory/builds/tAsk/BACKLOG.md'
n=$((n+1))
grep -qF 'memory-hygiene: check 8: backlog layout builds — graded by check 9' <<<"$out" \
  || { echo "FAIL under builds check 8 did not announce its retirement"; st=1; }
n=$((n+1))
grep -qF 'HYGIENE check 8 FAILED' <<<"$out" \
  && { echo "FAIL under builds check 8 reported a finding from a check that is retired"; st=1; }
n=$((n+1))
grep -qF 'memory-hygiene: check 8 graded' <<<"$out" \
  && { echo "FAIL under builds check 8 printed its graded-row line as well as the retirement line"; st=1; }
# The POPULATION GUARD is the half that would have fired on its own: its precondition counts
# BACKLOG.md files, which under `builds` are exactly the files check 8 no longer grades.
n=$((n+1))
grep -qF 'no backlog shard under memory/backlog/' <<<"$out" \
  && { echo "FAIL under builds check 8's empty-population guard fired over a check that is retired"; st=1; }
cnot 10 'memory/archive/ARCH.2026-01-01.md'
n=$((n+1))
grep -qF "memory-hygiene: check 10: 1 family archive(s) left to check 9's archive guard" <<<"$out" \
  || { echo "FAIL under builds check 10 did not count the archive it left to check 9"; st=1; }
chit 6 'curation-debt.txt lists paths that now pass checks 6, 7 and 8 unwaived'
chit 6 'memory/backlog/BRAND.md'

# --- AC9: the shell reader and the Python reader agree over EVERY value, and a typo ABORTS.
# --- The shell's reading is observable only through its print mode: the project-key stderr line
# --- prints a value that was SET, so an absent key and a blank one are both silence there.
cat > "$TMP/readmode.py" <<'BMPY'
import os
import sys

sys.path.insert(0, os.environ["KITDIR"])
import backlog
import corpus_ids

print(backlog.read_conf(corpus_ids.load_conf(".")).mode)
BMPY
for bmpair in 'absent:' 'blank:BACKLOG_MODE=""' 'shards:BACKLOG_MODE="shards"' 'builds:BACKLOG_MODE="builds"'; do
  bm_set "${bmpair#*:}"
  bmsh=$(cd "$BM" && bash "$SCRIPT" --print-backlog-mode 2>/dev/null)
  bmpy=$(cd "$BM" && KITDIR="$HERE" "$_PY" "$TMP/readmode.py" 2>&1)
  n=$((n+1))
  [ "$bmsh" = "$bmpy" ] || { echo "FAIL BACKLOG_MODE ${bmpair%%:*}: the shell read '$bmsh' and the python reader read '$bmpy'"; st=1; }
  n=$((n+1))
  [ -n "$bmsh" ] || { echo "FAIL BACKLOG_MODE ${bmpair%%:*}: the shell print mode returned nothing, so the agreement arm above compared two empty strings"; st=1; }
done
# Case matters, and the near-miss is the arm worth having: a value the shell read as `shards` while
# the python reader refused it would half-migrate a tree, quietly.
for bmbad in buildz Builds ' builds'; do
  bm_set "BACKLOG_MODE=\"$bmbad\""
  o=$(cd "$BM" && bash "$SCRIPT" 2>&1); r=$?
  n=$((n+1))
  case "$r:$o" in
    2:*BACKLOG_MODE*) echo "ok   BACKLOG_MODE='$bmbad' ABORTS naming the key" ;;
    *) echo "FAIL BACKLOG_MODE='$bmbad' did not abort (rc=$r)"; st=1 ;;
  esac
  n=$((n+1))
  printf '%s\n' "$o" | grep -qF 'not one of: shards builds' \
    || { echo "FAIL the BACKLOG_MODE abort did not name its legal values"; st=1; }
done

# ---- TOOL-dDerivedDocket-31 AC6 — THE F-ITEM SHAPE ARM, under --staged, in a tree of its own so no
# ---- verdict above moves. A LIVE Tier-2 spec dated past FORK_ITEM_CUTOFF whose §8 carries a plain
# ---- bullet before its first F-item is the finding: a shape arm that ran only at a terminal status
# ---- would let a live spec escape per-item grading by never writing an F-item. The same bytes dated
# ---- BEFORE the cutoff, and the same bytes with the key BLANK, are the two controls, so the silence
# ---- they assert is an observation of the guard and not the absence of a run.
FI=$TMP/fitem
mkdir -p "$FI"
write_fork_spec() { # filename date -> a live Tier-2 spec, the only one in the tree, staged
  rm -rf "$FI/memory/builds/tFork"; mkdir -p "$FI/memory/builds/tFork/spec"
  good10 | sed 's/^none$/- an early note written as a bullet\n- **F1 — which way?** options, and no mark yet./' \
    > "$FI/memory/builds/tFork/spec/$1-spec-ARCH-tFork-1.md"
  ( cd "$FI" && git add -A ) >/dev/null 2>&1
}
( cd "$FI" && git init -q --template= .
  mkdir -p memory && printf 'sentinel\n' > memory/HYGIENE.md
  git add -A && git commit -q -m fitem --no-verify ) >/dev/null 2>&1
FI_CONF='MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\n'
printf "${FI_CONF}FORK_ITEM_CUTOFF=\"2026-09-10\"\n" > "$FI/.memory-tree.conf"
write_fork_spec 2026-09-20
out_fi=$(cd "$FI" && bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF '2026-09-20-spec-ARCH-tFork-1.md (§8 is not F-item shaped, required of a Tier-2 spec at/after FORK_ITEM_CUTOFF 2026-09-10: a bullet or sub-head sits before the first F-item' <<<"$out_fi" \
  || { echo "FAIL the F-item shape arm did not name a LIVE Tier-2 spec whose §8 opens with a bullet before its first F-item, under --staged"; st=1; }
write_fork_spec 2026-09-01
out_fi=$(cd "$FI" && bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF 'is not F-item shaped' <<<"$out_fi" && { echo "FAIL the F-item shape arm fired on a spec dated BEFORE FORK_ITEM_CUTOFF, which reds frozen specs"; st=1; }
printf "${FI_CONF}FORK_ITEM_CUTOFF=\"\"\n" > "$FI/.memory-tree.conf"
write_fork_spec 2026-09-20
out_fi=$(cd "$FI" && bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF 'is not F-item shaped' <<<"$out_fi" && { echo "FAIL the F-item shape arm fired with FORK_ITEM_CUTOFF BLANK, the declared off state every adopter ships with"; st=1; }

# ---- TOOL-dBoundRoles-11 AC1 AC2 AC3 — THE FORK RECORD ARM, in a tree of its own so no verdict above
# ---- moves. One CLOSED Tier-2 spec dated past FORK_ITEM_CUTOFF and FORK_RECORD_CUTOFF whose §8 holds one
# ---- F-item per case: a pick outside its options (F1), an agent mark with no record (F2), an owner mark
# ---- with no record (F3, silent), a pick that is not the first (F4), an `admitted-by` of another shape
# ---- (F5), a well-shaped tag the registry lacks (F6), a one-option record that holds (F7, silent) and a
# ---- record in backticks (F8, no record). The control re-grades the same bytes with FORK_RECORD_CUTOFF
# ---- blank. The failing case, owed at the close: the record predicate removed from check 12, under which
# ---- F1, F2, F4, F5, F6 and F8 draw no line. TOOL-dBoundRoles-92: this suite resolves the playbook kit's
# ---- principles.toml itself, so where it stands F6 owes the refusal line and the absent-registry note reds it,
# ---- and where it does not F6 owes the note. The engine prints that note on ANY failure of its reader, so an
# ---- engine whose tag regex is renamed reds here. WHAT IT DOES NOT CHECK: the note in a tree resolving the kit.
FR=$TMP/frecord
mkdir -p "$FR/memory/builds/tRec/spec"
good10 | sed 's/^\*\*Status:\*\* SPECCED/**Status:** CLOSED/; s/2026-08-10/2026-09-20/g; /^## 8\. Open questions$/,/^## 9\./{/^none$/d}' \
  | awk '{ print } /^## 8\. Open questions$/ { getline; print
      print "- **F1 — which way?** two ways. RESOLVED (agent, 2026-09-20, delegated): (c)."
      print "  options: (a) > (b) · pick: (c) · admitted-by: principle.p18"
      print "- **F2 — which other way?** RESOLVED (agent, 2026-09-20, delegated): (a), and no record."
      print "- **F3 — the owner way?** RESOLVED (owner, 2026-09-20): (b), and no record."
      print "- **F4 — a third way?** RESOLVED (agent, 2026-09-20, delegated): (b)."
      print "  options: (a) > (b) · pick: (b) · admitted-by: principle.p18"
      print "- **F5 — a fourth way?** RESOLVED (agent, 2026-09-20, delegated): (a)."
      print "  options: (a) > (b) · pick: (a) · admitted-by: practice.small"
      print "- **F6 — a fifth way?** RESOLVED (agent, 2026-09-20, delegated): (a)."
      print "  options: (a) > (b) · pick: (a) · admitted-by: principle.p0"
      print "- **F7 — a held way?** RESOLVED (agent, 2026-09-20, delegated): (a)."
      print "  options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none"
      print "- **F8 — a quoted way?** RESOLVED (agent, 2026-09-20, delegated): (a)."
      print "  `options: (a) > (b) · pick: (a) · admitted-by: principle.p18`" }' \
  > "$FR/memory/builds/tRec/spec/2026-09-20-spec-ARCH-tRec-1.md"
( cd "$FR" && git init -q --template= .
  mkdir -p memory && printf 'sentinel\n' > memory/HYGIENE.md
  git add -A && git commit -q -m frecord --no-verify ) >/dev/null 2>&1
FR_CONF='MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nFORK_ITEM_CUTOFF="2026-09-10"\n'
printf "${FR_CONF}FORK_RECORD_CUTOFF=\"2026-09-15\"\n" > "$FR/.memory-tree.conf"
out_fr=$(cd "$FR" && bash "$SCRIPT" --only 12 2>&1)
FR_AT='2026-09-20-spec-ARCH-tRec-1.md (terminal Status, §8 '
n=$((n+1)); grep -qF "${FR_AT}F1 fork record, at/after FORK_RECORD_CUTOFF 2026-09-15): pick (c) is not an admitted option" <<<"$out_fr" \
  || { echo "FAIL [fork-record AC1] a pick outside its options drew no line naming F1"; st=1; }
n=$((n+1)); grep -qF "${FR_AT}F4 fork record, at/after FORK_RECORD_CUTOFF 2026-09-15): pick (b) is not the first of its ranking (a)" <<<"$out_fr" \
  || { echo "FAIL [fork-record AC2] a pick that is not the first drew no line naming F4 and both options"; st=1; }
n=$((n+1)); grep -qF "${FR_AT}F2 carries an agent mark and no fork record" <<<"$out_fr" \
  || { echo "FAIL [fork-record AC3] an agent mark with no record drew no line naming F2"; st=1; }
n=$((n+1)); grep -qF "${FR_AT}F3 " <<<"$out_fr" && { echo "FAIL [fork-record AC3] an owner mark with no record was graded"; st=1; }
n=$((n+1)); grep -qF "${FR_AT}F5 fork record, at/after FORK_RECORD_CUTOFF 2026-09-15): admitted-by practice.small is not a principle.<seg> tag" <<<"$out_fr" \
  || { echo "FAIL [fork-record AC3] an admitted-by of another shape drew no line naming the tag"; st=1; }
n=$((n+1)); FR_NOTE='because no principle registry was read'
if resolve_kit_dir "$_PY" playbook principles.toml "$HERE" >/dev/null 2>&1; then
  grep -qF "${FR_AT}F6 fork record, at/after FORK_RECORD_CUTOFF 2026-09-15): admitted-by principle.p0 is no tag the principle registry holds" <<<"$out_fr" \
    && ! grep -qF "$FR_NOTE" <<<"$out_fr" \
    || { echo "FAIL [fork-record S2] a tag the registry lacks drew no line, or the engine read no registry though principles.toml resolves"; st=1; }
else
  grep -qF "$FR_NOTE" <<<"$out_fr" \
    || { echo "FAIL [fork-record S2] no principles.toml resolves and the engine did not say it read no registry"; st=1; }
fi
n=$((n+1)); grep -qF "${FR_AT}F7 " <<<"$out_fr" && { echo "FAIL [fork-record AC1] a one-option record whose pick is its first drew a line"; st=1; }
n=$((n+1)); grep -qF "${FR_AT}F8 carries an agent mark and no fork record" <<<"$out_fr" \
  || { echo "FAIL [fork-record S1] a record quoted in backticks recorded something"; st=1; }
printf "${FR_CONF}FORK_RECORD_CUTOFF=\"\"\n" > "$FR/.memory-tree.conf"
out_fr=$(cd "$FR" && bash "$SCRIPT" --only 12 2>&1)
n=$((n+1)); grep -qF 'fork record' <<<"$out_fr" && { echo "FAIL [fork-record] the record arm fired with FORK_RECORD_CUTOFF BLANK, the declared off state"; st=1; }

# ---- TOOL-aRoutedQuill-1 AC1-AC5 — THE TIER-1 MICRO-SPEC ARM, in a tree of its own so no verdict
# ---- above moves, and under --staged because that is the commit-time grade the write gate trusts.
# ---- The base engine passes the header-and-revision-log spec of the first arm, which is the red.
# ---- The green controls are the conforming eight, the same eight renumbered, the key BLANK and a
# ---- pre-cutoff date, so each silence observes a guard and not the absence of a run.
T1=$TMP/tier1
build_t1_eight() { # $1 tier digit -> the eight required sections, numbered 1 to 8
  printf '# ARCH-tMicro-1 — a micro-spec\n\n**Status:** SPECCED · rev-1 · 2026-09-20 · node a · Tier-%s · base 0123abcd · streams architecture\n\n' "$1"
  printf '## 1. Goal\n\nG.\n\n## 2. Scope (IN)\n\n- **S1** — s. Observed by AC1.\n\n## 3. Non-goals (OUT)\n\nN.\n\n## 4. Design\n\nD.\n\n'
  printf '## 5. Acceptance criteria\n\n- **AC1** — When `true` runs, it exits 0.\n  Red when: it exits 1.\n\n## 6. Gates\n\n`memory hygiene`\n\n'
  printf '## 7. Open questions\n\nnone\n\n## 8. Revision log\n\n- rev-1 · 2026-09-20 · initial draft.\n'
}
write_t1_spec() { # $1 filename date, stdin -> the only spec in the tree, staged
  rm -rf "$T1/memory/builds/tMicro"; mkdir -p "$T1/memory/builds/tMicro/spec"
  cat > "$T1/memory/builds/tMicro/spec/$1-spec-ARCH-tMicro-1.md"
  ( cd "$T1" && git add -A ) >/dev/null 2>&1
}
mkdir -p "$T1"
( cd "$T1" && git init -q --template= .
  mkdir -p memory && printf 'sentinel\n' > memory/HYGIENE.md
  git add -A && git commit -q -m tier1 --no-verify ) >/dev/null 2>&1
T1_CONF='MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\n'
printf "${T1_CONF}SPEC_TIER1_CUTOFF=\"2026-09-10\"\n" > "$T1/.memory-tree.conf"
T1_MSG='2026-09-20-spec-ARCH-tMicro-1.md (Tier-1 micro-spec sections, required at/after SPEC_TIER1_CUTOFF 2026-09-10; found by heading text, numbering free): '
printf '# ARCH-tMicro-1 — thin\n\n**Status:** SPECCED · rev-1 · 2026-09-20 · node a · Tier-1 · base 0123abcd · streams architecture\n\n## 1. Revision log\n\n- rev-1 · 2026-09-20 · initial draft.\n' \
  | write_t1_spec 2026-09-20
out_t1=$(cd "$T1" && bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF "${T1_MSG}missing: Goal, Scope (IN), Non-goals (OUT), Design, Acceptance criteria, Gates, Open questions" <<<"$out_t1" \
  || { echo "FAIL AC1/AC4: the micro-spec arm did not name the seven missing titles of a header-and-revision-log Tier-1 spec under --staged"; st=1; }
build_t1_eight 1 | write_t1_spec 2026-09-20
out_t1=$(cd "$T1" && bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF 'Tier-1 micro-spec sections' <<<"$out_t1" && { echo "FAIL AC2: the micro-spec arm fired on a conforming eight-section Tier-1 spec"; st=1; }
build_t1_eight 1 | sed 's/^## 5\. Acc/## 6. Acc/; s/^## 6\. Gat/## 7. Gat/; s/^## 7\. Ope/## 8. Ope/; s/^## 8\. Rev/## 9. Rev/' | write_t1_spec 2026-09-20
out_t1=$(cd "$T1" && bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF 'Tier-1 micro-spec sections' <<<"$out_t1" && { echo "FAIL AC2: the micro-spec arm graded a renumbered Tier-1 spec by ordinal, not by title"; st=1; }
build_t1_eight 2 | write_t1_spec 2026-09-20
out_t1=$(cd "$T1" && bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF '2026-09-20-spec-ARCH-tMicro-1.md (## sections differ from the canonical ten' <<<"$out_t1" \
  || { echo "FAIL AC2: the Tier-2 canon admitted the eight micro-spec sections"; st=1; }
build_t1_eight 1 | sed '/^D\.$/d' | write_t1_spec 2026-09-20
out_t1=$(cd "$T1" && bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF "${T1_MSG}empty: Design" <<<"$out_t1" || { echo "FAIL AC3: the micro-spec arm did not name an emptied Design section"; st=1; }
build_t1_eight 1 | awk '/^## 3\./ { h = 1 } /^## 4\./ { h = 2 } /^## 5\./ { printf "%s", hold; h = 0 } h == 1 { hold = hold $0 "\n"; next } { print }' | write_t1_spec 2026-09-20
out_t1=$(cd "$T1" && bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF "${T1_MSG}out of order: Non-goals (OUT)" <<<"$out_t1" || { echo "FAIL AC3: the micro-spec arm did not name Non-goals placed after Design"; st=1; }
{ build_t1_eight 1; printf '\n## 9. Notes\n\nextra\n'; } | write_t1_spec 2026-09-20
out_t1=$(cd "$T1" && bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF "${T1_MSG}not canonical: ## 9. Notes" <<<"$out_t1" || { echo "FAIL AC3: the micro-spec arm did not name a non-canonical heading"; st=1; }
printf '# ARCH-tMicro-1 — thin\n\n**Status:** SPECCED · rev-1 · 2026-09-01 · node a · Tier-1 · base 0123abcd · streams architecture\n\n## 1. Revision log\n\n- rev-1 · 2026-09-01 · initial draft.\n' \
  | write_t1_spec 2026-09-01
out_t1=$(cd "$T1" && bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF 'Tier-1 micro-spec sections' <<<"$out_t1" && { echo "FAIL AC5: the micro-spec arm graded a Tier-1 spec dated BEFORE SPEC_TIER1_CUTOFF"; st=1; }
out_t1=$(cd "$T1" && bash "$SCRIPT" 2>/dev/null)
n=$((n+1))
grep -qF 'the Tier-1 micro-spec arm graded NO spec — SPEC_TIER1_CUTOFF is 2026-09-10' <<<"$out_t1" \
  || { echo "FAIL AC5: an armed SPEC_TIER1_CUTOFF grading no spec was silent in a full run"; st=1; }
printf "${T1_CONF}SPEC_TIER1_CUTOFF=\"\"\n" > "$T1/.memory-tree.conf"
printf '# ARCH-tMicro-1 — thin\n\n**Status:** SPECCED · rev-1 · 2026-09-20 · node a · Tier-1 · base 0123abcd · streams architecture\n\n## 1. Revision log\n\n- rev-1 · 2026-09-20 · initial draft.\n' \
  | write_t1_spec 2026-09-20
out_t1=$(cd "$T1" && bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1))
grep -qF 'Tier-1 micro-spec sections' <<<"$out_t1" && { echo "FAIL AC5: the micro-spec arm fired with SPEC_TIER1_CUTOFF BLANK, the declared off state every adopter ships with"; st=1; }

# ---- TOOL-dIndexedDesign-6 AC1 to AC6 — THE SPEC AGREEMENT AXES, each plant of `--agreement-fixture` graded by the CLI
# ---- and by check 12: the planted axis red, the clean plant green. RED at the close by dropping the backtick on the
# ---- consumer's name in the clean plant, which `build_agreement_spec` writes.
AGR="$HERE/design_lib.py"
run_agr() { ( cd "$TMP/agree-$1" && shift && "$_PY" "$AGR" --agreement tAgree "$@" 2>&1 ); }   # <plant> [args]
check_agr() { # <label> <want exit> <got exit> [<text the output must hold>]...
  local _w _l=$1 _x=$2 _g=$3; shift 3
  n=$((n+1)); [ "$_g" = "$_x" ] || { echo "FAIL [spec agreement] $_l: exit $_g, wanted $_x"; st=1; }
  for _w in "$@"; do n=$((n+1)); [[ $out_ag == *"$_w"* ]] || { echo "FAIL [spec agreement] $_l: no '$_w' in: $out_ag"; st=1; }; done
}
for _ag_p in interface scope tier ref clean; do
  _ag_c=$("$_PY" "$AGR" --agreement-fixture "$TMP/agree-$_ag_p" --plant "$_ag_p"); [ "$_ag_p" != ref ] || _ag_ref=${_ag_c##* }
done
_ag_ref=${_ag_ref%$'\r'}
out_ag=$(run_agr interface); check_agr "AC1 interface" 1 "$?" "agreement interface memory/builds/tAgree/spec/2026-11-02-spec-TOOL-tAgree-1.md — TOOL-tAgree-1 hands TOOL-tAgree-2 \`fixture_token\`"
out_ag=$(run_agr scope); check_agr "AC2 scope" 1 "$?" "agreement scope memory/builds/tAgree/spec/2026-11-02-spec-TOOL-tAgree-1.md — TOOL-tAgree-1 leaves \`kits/kit-a/a.py\` to TOOL-tAgree-2"
out_ag=$(run_agr tier); check_agr "AC3 tier" 1 "$?" "TOOL-tAgree-6 is Tier-1 and its write set is cross-kit by" "TOOL-tAgree-7 is Tier-1 and its write set is kit-contract by" "TOOL-tAgree-8 is Tier-1 and its write set is declared by" "3 finding(s)"
out_ag=$(run_agr ref); check_agr "AC4 the ref unread" 0 "$?" "0 finding(s)"
out_ag=$(run_agr ref --ref "$_ag_ref"); check_agr "AC4 the ref read" 1 "$?" "agreement interface ${_ag_ref:0:8}:memory/builds/tAgree/spec/" "- TOOL-tAgree-1 · TOOL-tOther-1 · kits/kit-a/shared.py · unacknowledged"
out_ag=$(run_agr clean); check_agr "AC1 AC2 AC5 clean" 0 "$?" "0 finding(s)" "graded 5 spec(s)" "TOOL-tAgree-1, " "does not check"
out_ag=$(cd "$TMP/agree-interface" && bash "$SCRIPT" --only 12 2>/dev/null); check_agr "AC6 check 12 over the interface plant" 1 "$?" "HYGIENE check 12 FAILED — specs of one build disagree on an interface or a scope, or a spec's tier is below its change's class (SPEC_AGREEMENT_CUTOFF" "design-lib: agreement interface "
out_ag=$(cd "$TMP/agree-clean" && bash "$SCRIPT" --only 12 2>/dev/null); check_agr "AC6 check 12 over the clean plant" 0 "$?"
out_ag=$(cd "$TMP/agree-interface" && bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1)); grep -qF 'the spec agreement axes, interface, scope and tier, are HELD on this run' <<<"$out_ag" && ! grep -qF 'agreement interface ' <<<"$out_ag" \
  || { echo "FAIL [spec agreement] AC6 --staged did not hold the axes with its one line"; st=1; }
sed -i 's/^SPEC_AGREEMENT_CUTOFF=.*/SPEC_AGREEMENT_CUTOFF=""/' "$TMP/agree-interface/.memory-tree.conf"
out_ag=$(run_agr interface); check_agr "AC5 a blank key" 0 "$?" "design-lib: agreement off"
n=$((n+1)); [ "$(grep -c . <<<"$out_ag")" = 1 ] || { echo "FAIL [spec agreement] AC5 a blank key printed more than its one line: $out_ag"; st=1; }

# ---- TOOL-dIndexedDesign-8 AC2 AC3 AC4 AC6 — THE DECOMPOSE JOINS, each plant of `--decompose-fixture` graded by the CLI
# ---- and by check 12: the planted fault red, its clean twin green, and each `design.forks` value over one fork set. RED at
# ---- the close by dropping the fork record `fork-recorded` writes. TOOL-dIndexedDesign-38 AC22 adds a class outside the
# ---- three, a fact with no FACT-QUESTION prefix, a FACT-QUESTION that is no fact, and a pick off its own options. A root
# ---- file nobody has written yet is outside the boundary, and a policy key among the write words is no finding and named.
run_dcp() { ( cd "$TMP/dcp-$1" && "$_PY" "$HERE/design_lib.py" --decompose tFix 2>&1 ); }   # <plant>
run_dcp12() { ( cd "$TMP/dcp-$1" && bash "$SCRIPT" --only 12 2>/dev/null ); }   # <plant>
check_dcp() { # <label> <want exit> <got exit> [<text the output must hold>]...
  local _w _l=$1 _x=$2 _g=$3; shift 3
  n=$((n+1)); [ "$_g" = "$_x" ] || { echo "FAIL [decompose] $_l: exit $_g, wanted $_x"; st=1; }
  for _w in "$@"; do n=$((n+1)); [[ $out_dc == *"$_w"* ]] || { echo "FAIL [decompose] $_l: no '$_w' in: $out_dc"; st=1; }; done
}
_dc_say="HYGIENE check 12 FAILED — a build's feature designs, its fork records and its specs disagree, or one of them cannot be read (SPEC_FORK_RECORD_CUTOFF "
printf -v _dc_bt "\\x60"; _dc_one=memory/builds/tFix/spec/2026-11-02-spec-TOOL-tFix-1.md; _dc_rec=memory/builds/tFix/build/2026-11-02-build-TOOL-tFix-1
while IFS='|' read -r _dc_p _dc_x _dc_w _dc_n <&3; do   # <plant>|<exit>|<text>|<findings>
  "$_PY" "$HERE/design_lib.py" --decompose-fixture "$TMP/dcp-$_dc_p" --plant "$_dc_p" >/dev/null
  out_dc=$(run_dcp "$_dc_p"); check_dcp "$_dc_p" "$_dc_x" "$?" "$_dc_w" "· $_dc_n finding(s)"
  out_dc=$(run_dcp12 "$_dc_p"); _dc_g=$?
  if [ "$_dc_x" = 0 ]; then check_dcp "check 12 over $_dc_p" 0 "$_dc_g"
  else check_dcp "check 12 over $_dc_p" 1 "$_dc_g" "$_dc_say" "$_dc_w"; fi
done 3<<DCP
feature|0|decompose graded 1 of 1 build(s) for features (tFix)|0
unknown-unit|1|decompose unit ${_dc_rec}-feature-record-door.md — feature.record-door names TOOL-tFix-9|1
undesigned|1|decompose undesigned ${_dc_one/tFix-1.md/tFix-3.md} — TOOL-tFix-3 implements=feature.ghost|1
unclaimed-unit|1|decompose membership ${_dc_one/tFix-1.md/tFix-3.md} — ${_dc_rec}-feature-record-door.md lists TOOL-tFix-3|2
foreign-party|1|decompose party ${_dc_rec}-feature-record-door.md — feature.record-door's interface|1
undeclared-interface|1|- **hands-off** TOOL-tFix-2 — close_record, the door it calls|1
undeclared-interface-row|1|decompose edge ${_dc_one/tFix-1.md/tFix-2.md} — the Interfaces row|1
boundary|1|tools/other/use.py|1
boundary-wide|1|decompose boundary ${_dc_one/tFix-1.md/tFix-2.md} — TOOL-tFix-2 writes|1
boundary-root|1|TOOL-tFix-2 writes ${_dc_bt}NEWFILE.md$_dc_bt, outside every boundary|1
boundary-key|0|graded by no boundary: TOOL-tFix-2 ${_dc_bt}design.forks$_dc_bt|0
fork-unrecorded|1|decompose fork $_dc_one — TOOL-tFix-1 F1 carries an agent mark of 2026-11-02 and no fork record: write ${_dc_rec}-fork-2.md, bound ${_dc_bt}fork TOOL-tFix-1$_dc_bt, with ${_dc_bt}Fork: F1$_dc_bt|3
fork-two-units|0|2 resolved fork(s) of 3 spec(s)|0
fork-recorded|0|1 resolved fork(s) of 3 spec(s)|0
fork-resolver|1|TOOL-tFix-1 F1 reads Resolver owner|1
fork-pick|1|TOOL-tFix-1 F1 reads Pick (b), and its span in $_dc_one reads pick: (a)|1
fork-pick-foreign|1|TOOL-tFix-1 F1 reads Pick (c), which is none of its Options, (a) > (b)|2
fork-class-unlisted|1|TOOL-tFix-1 F1 reads Class preferences, which is none of fact, preference, goal|1
fork-fact-unmarked|1|TOOL-tFix-1 F1 is recorded as a fact fork, and its item in $_dc_one carries no FACT-QUESTION prefix|1
fork-question-unfact|1|TOOL-tFix-1 F1 is recorded as a preference fork, and its item in $_dc_one carries the FACT-QUESTION prefix|1
fork-stray|1|TOOL-tFix-1 F7 has a record, and $_dc_one holds no such F-item|2
fork-classes|0|design.forks agents-feature-rich-expandable|0
fork-classes-park|1|TOOL-tFix-1 F1 is a preference fork under an agent mark, which design.forks preference-forks-park|1
fork-classes-held|1|TOOL-tFix-1 F2 is a fact fork under an agent mark, which design.forks owner-decides-all|2
fork-classes-owner|0|design.forks owner-decides-all|0
DCP
# ---- TOOL-dIndexedDesign-53 S5 S13: beside an untracked `-fork-2.md` the three findings of one run take the next three numbers,
# ---- one each. RED at the close by numbering each finding from the folder alone, and by counting the tracked files alone.
cp "$TMP/dcp-fork-unrecorded/${_dc_rec%1}3-fork-1.md" "$TMP/dcp-fork-unrecorded/${_dc_rec%1}3-fork-2.md"
out_dc=$(run_dcp fork-unrecorded); check_dcp "three forks nobody recorded, beside an untracked record" 1 "$?" "${_dc_rec}-fork-3.md" "${_dc_rec}-fork-4.md" "${_dc_rec%1}2-fork-5.md"
rm "$TMP/dcp-fork-unrecorded/${_dc_rec%1}3-fork-2.md"
out_dc=$(cd "$TMP/dcp-fork-unrecorded" && bash "$SCRIPT" --staged 2>/dev/null)
n=$((n+1)); [[ $out_dc == *"the decompose joins, feature designs and fork records, are HELD on this run"* && $out_dc != *"decompose fork "* ]] \
  || { echo "FAIL [decompose] --staged did not hold the joins with its one line"; st=1; }
sed -i 's/^SPEC_FORK_RECORD_CUTOFF=.*/SPEC_FORK_RECORD_CUTOFF="2026-12-01"/' "$TMP/dcp-fork-unrecorded/.memory-tree.conf"
out_dc=$(run_dcp12 fork-unrecorded); check_dcp "a key past every spec" 0 "$?" 'the fork-record join graded NO spec — SPEC_FORK_RECORD_CUTOFF is 2026-12-01'
cp "$TMP/dcp-feature/${_dc_rec}-feature-record-door.md" "$TMP/dcp-feature/${_dc_rec%1}2-feature-twice.md"; git -C "$TMP/dcp-feature" add -A
out_dc=$(run_dcp feature); check_dcp "one feature designed twice" 2 "$?" "design-lib: REFUSING — feature.record-door is designed twice"

# ---- TOOL-dIndexedDesign-4 AC2 to AC7 — THE SECTION 10 PROBE JOIN, in a tree of its own: one spec whose outcome line and
# ---- rejected candidates each call plants, beside scout records holding a MUST, a SHOULD and no match, one serving another
# ---- unit and one bound `research`. The CLI names each broken fact, check 12 prints the CLI's lines from the key's date on,
# ---- and a date no calendar holds is refused before any check. RED at the close by dropping the `--reuse` call from check 12.
RJ=$TMP/probejoin; RJB=memory/builds/tRj; RJR=$RJB/build/2026-11-01-build-ARCH-tRj-1-reuse-scout; RJF=""
mkdir -p "$RJ/$RJB/spec" "$RJ/$RJB/build" "$RJ/kits" && git -C "$RJ" init -q --template= .
printf 'def build_a(): pass\n' > "$RJ/kits/a.py"; printf 'the reuse-first waiver\n' > "$RJ/$RJB/build/waiver.md"
# The tree's conf, the probe key set to $1 as spelled.
write_rj_conf() {
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nSPEC10_EVIDENCE_CUTOFF="2026-08-24"\nSPEC10_PROBE_CUTOFF="%s"\n' "$1" > "$RJ/.memory-tree.conf"
}
# One scout record: its name tail $1, the kind and ids it is bound to $2, its Matches line $3.
write_rj_record() { printf '**Serves:** %s\n**Index:** 0badc0de\n\n## Matches\n%s\n\n## Unmet\nnone\n' "$2" "$3" > "$RJ/$RJR-$1.md"; }
write_rj_record must 'seams ARCH-tRj-1' '- MUST kits/a.py :: build_a — call it · duplicates c1'
write_rj_record should 'seams ARCH-tRj-1' '- SHOULD kits/a.py :: build_a — extend it'
write_rj_record none 'seams ARCH-tRj-1' none
write_rj_record torn 'seams ARCH-tRj-1' '- kits/a.py is close'
write_rj_record other 'seams ARCH-tRj-2' '- SHOULD kits/a.py :: build_a — extend it'
write_rj_record plain 'research ARCH-tRj-1' '- SHOULD kits/a.py :: build_a — extend it'
# The one spec, dated $3 or past the key: its section 10 finding $1, its rejected candidates $2; staged, its path in RJF.
write_rj_spec() {
  local d=${3:-2026-11-02}
  rm -f "$RJ/$RJB/spec/"*.md; RJF=$RJB/spec/$d-spec-ARCH-tRj-1.md
  { printf '# ARCH-tRj-1 — a unit\n\n**Status:** SPECCED · rev-1 · %s · node a · Tier-2 · base 0123abcd · streams architecture\n\n## 1. Goal\n\nG.\n\n' "$d"
    printf '## 2. Scope (IN)\n\n- **S1** — s. Observed by AC1.\n\n## 3. Non-goals (OUT)\n\nN.\n\n## 4. Design\n\n### Alternatives rejected\n\n%s\n\n' "$2"
    printf '## 5. Production-readiness checklist\n\nP.\n\n## 6. Acceptance criteria\n\n- **AC1** — When `true` runs, it exits 0.\n\n## 7. Gates\n\nG.\n\n'
    printf '## 8. Open questions\n\nnone\n\n## 9. Revision log\n\n- rev-1 · %s · initial draft.\n\n## 10. Reuse audit\n\n%s\n\nRecall terms used: alpha beta gamma delta.\n' "$d" "$1"
  } > "$RJ/$RJF"
  git -C "$RJ" add -A 2>/dev/null
}
# The exit $2 against the one wanted $1, then each later text held by $out, $3 the label.
check_rj() {
  local _x=$1 _g=$2 _l=$3 _w; shift 3
  n=$((n+1)); [ "$_g" = "$_x" ] || { echo "FAIL [probe join] $_l: exit $_g, wanted $_x: $out"; st=1; }
  for _w in "$@"; do n=$((n+1)); [[ $out == *"$_w"* ]] || { echo "FAIL [probe join] $_l: no '$_w' in: $out"; st=1; }; done
}
# One plant through the CLI: label $1, exit wanted $2, section 10 finding $3, rejected candidates $4, then the texts.
check_rj_plant() {
  local _l=$1 _x=$2 _s=$3 _a=$4 _rc; shift 4
  write_rj_spec "$_s" "$_a"
  out=$(cd "$RJ" && "$_PY" "$HERE/design_lib.py" --reuse 2026-01-01 "$RJF" 2>&1); _rc=$?
  check_rj "$_x" "$_rc" "$_l" "$@"
}
RJN='- none — lost to only one mechanism exists · kits/a.py'
RJA='- extending `kits/a.py` — lost to its fixture · `python kits/a.py --check`'
write_rj_conf 2026-11-01
check_rj_plant 'AC2 no outcome line' 1 'No existing seam fits.' "$RJN" "$RJB/spec/2026-11-02-spec-ARCH-tRj-1.md (§10 carries no \`**Outcome:**\` line"
check_rj_plant 'AC2 no scout record' 1 "**Outcome:** seam kits/a.py" "$RJN" '(§10 outcome seam cites kits/a.py, which is no tracked reuse scout record of tRj bound `seams`'
check_rj_plant 'AC2 a research record' 1 "**Outcome:** seam $RJR-plain.md" "$RJN" 'reuse-scout-plain.md, which is no tracked reuse scout record of tRj bound `seams`'
check_rj_plant 'AC2 another unit' 1 "**Outcome:** seam $RJR-other.md" "$RJN" 'which serves ARCH-tRj-2 and not ARCH-tRj-1'
check_rj_plant 'AC2 two outcomes' 1 "**Outcome:** seam $RJR-should.md"$'\n'"**Outcome:** seam $RJR-must.md" "$RJN" '(§10 carries 2 `**Outcome:**` lines'
check_rj_plant 'AC2 a waiver that does not say so' 1 '**Outcome:** reuse-first kits/a.py' "$RJN" 'which does not spell reuse-first'
check_rj_plant 'AC2 the waiver' 0 "**Outcome:** reuse-first $RJB/build/waiver.md" '' 'reuse graded 1 spec(s) dated on or after 2026-01-01' '0 finding(s)'
check_rj_plant 'AC3 a MUST' 1 "**Outcome:** no existing seam fits $RJR-must.md" "$RJA" 'whose MUST kits/a.py :: build_a is an implementation to reuse' ' 1 finding(s)'
check_rj_plant 'AC3 a seam over none' 1 "**Outcome:** seam $RJR-none.md" "$RJN" 'whose `## Matches` reads none'
check_rj_plant 'AC3 matches that do not parse' 1 "**Outcome:** seam $RJR-torn.md" "$RJN" 'whose `## Matches` section does not parse'
check_rj_plant 'AC3 a SHOULD unanswered' 1 "**Outcome:** no existing seam fits $RJR-should.md" "$RJN" 'leaves kits/a.py, a SHOULD of' ' 1 finding(s)'
check_rj_plant 'AC3 a SHOULD answered' 0 "**Outcome:** no existing seam fits $RJR-should.md" "$RJA" '0 finding(s)'
check_rj_plant 'AC4 no test' 1 "**Outcome:** seam $RJR-should.md" '- a cache — slower' '(§10 rejects a candidate with no test it lost to: `- a cache — slower`'
check_rj_plant 'AC4 evidence untracked' 1 "**Outcome:** seam $RJR-should.md" '- a cache — lost to its fixture · kits/gone.py' 'kits/gone.py is no tracked path' ' 1 finding(s)'
check_rj_plant 'AC4 evidence with a line suffix' 0 "**Outcome:** seam $RJR-should.md" '- a cache — lost to its fixture · kits/a.py'':1-2' '0 finding(s)'   # TOOL-dIndexedDesign-38 AC21
check_rj_plant 'AC4 evidence in prose' 1 "**Outcome:** seam $RJR-should.md" '- a cache — lost to its fixture · the table above' 'on evidence that is prose, `the table above`: evidence is a tracked path' ' 1 finding(s)'
check_rj_plant 'AC5 no candidate' 1 "**Outcome:** no existing seam fits $RJR-none.md" '' '`### Alternatives rejected` holds no bullet'
check_rj_plant 'AC5 another absence' 1 "**Outcome:** no existing seam fits $RJR-none.md" '- none — lost to time · kits/a.py' 'the one admitted absence is `only one mechanism exists`'
check_rj_plant 'AC5 the one absence' 0 "**Outcome:** no existing seam fits $RJR-none.md" "$RJN" '0 finding(s)'
write_rj_spec 'No existing seam fits.' "$RJN"
out=$(cd "$RJ" && bash "$SCRIPT" --only 12 2>/dev/null); check_rj 1 "$?" 'AC6 past the key' 'HYGIENE check 12 FAILED' "2026-11-02-spec-ARCH-tRj-1.md (§10 carries no \`**Outcome:**\` line"
write_rj_spec 'No existing seam fits.' "$RJN" 2026-10-20
out=$(cd "$RJ" && bash "$SCRIPT" --only 12 2>/dev/null); check_rj 0 "$?" 'AC6 before the key' 'the §10 probe join graded NO spec — SPEC10_PROBE_CUTOFF is 2026-11-01'
write_rj_spec "**Outcome:** no existing seam fits $RJR-none.md" "$RJN"
out=$(cd "$RJ" && bash "$SCRIPT" --only 12 2>/dev/null); check_rj 0 "$?" 'AC6 backed'
write_rj_conf 2026-13-01; write_rj_spec 'No existing seam fits.' "$RJN"
out=$(cd "$RJ" && bash "$SCRIPT" --only 12 2>/dev/null); check_rj 2 "$?" 'AC7 no calendar date' 'HYGIENE — cannot run: ' "SPEC10_PROBE_CUTOFF='2026-13-01' (no calendar date"
write_rj_conf ''
out=$(cd "$RJ" && bash "$SCRIPT" --only 12 2>/dev/null); check_rj 0 "$?" 'AC7 a blank key'

# ---- TOOL-dIndexedDesign-9 AC3, AC4 — SECTIONS NAMED BY TAG, in a tree of its own. AC3 grades the canon: at or
# ---- after SPEC_TAGS_CUTOFF both tiers want each heading as `## [section.<seg>] <Title>`, before it, or with the
# ---- key blank, the numbered canon stands, and a mixed spec is red on either side; the spec's own date sits in
# ---- its filename. RED with `taglive` held at 0, the canon reading one form for every date. AC4 plants one break
# ---- per title-keyed arm in a numbered spec and in its tagged copy: every arm must name both, the canon aside.
TG=$TMP/tagged
build_tg_spec() { # $1 tier · $2 num|tag · $3 date · [$4 Acceptance heading over the form's own] -> one spec
  awk -v tier="$1" -v form="$2" -v day="$3" -v odd="${4:-}" 'BEGIN {
    n = split("goal=Goal|scope=Scope (IN)|non-goals=Non-goals (OUT)|design=Design|readiness=Production-readiness checklist|acceptance=Acceptance criteria|gates=Gates|open-questions=Open questions|revision-log=Revision log|reuse-audit=Reuse audit", row, "|")
    body["scope"] = "- **S1** — s. Observed by AC1."; body["open-questions"] = "none"
    body["acceptance"] = "- **AC1** — When `true` runs, it exits 0.\n  Red when: it exits 1."
    body["revision-log"] = "- rev-1 · " day " · initial draft."
    printf "# ARCH-tTag-1 — a spec\n\n**Status:** SPECCED · rev-1 · %s · node a · Tier-%s · base 0123abcd · streams architecture\n", day, tier
    for (i = 1; i <= n; i++) {
      p = index(row[i], "="); seg = substr(row[i], 1, p - 1); title = substr(row[i], p + 1)
      if (tier == 1 && (seg == "readiness" || seg == "reuse-audit")) continue
      head = (form == "tag") ? "## [section." seg "] " title : "## " (++k) ". " title
      if (seg == "acceptance" && odd != "") head = odd
      printf "\n%s\n\n%s\n", head, (seg in body) ? body[seg] : "Text."
    } }'
}
write_tg_spec() { # $1 filename date · $2 sequence, stdin -> one spec of the tree
  cat > "$TG/memory/builds/tTag/spec/$1-spec-ARCH-tTag-$2.md"
}
check_tg() { # $1 sequence · $2 red|clean · $3 label: whether the canon arms name that spec in $out_tg
  n=$((n+1))
  if grep -qE -- "-spec-ARCH-tTag-$1\.md \((## sections differ from the canonical|Tier-1 micro-spec sections)" <<<"$out_tg"; then _tg=red; else _tg=clean; fi
  [ "$_tg" = "$2" ] || { echo "FAIL [section tags] $3: the canon said $_tg, wanted $2"; st=1; }
}
mkdir -p "$TG/memory/builds/tTag/spec"
printf 'sentinel\n' > "$TG/memory/HYGIENE.md"
build_tg_spec 2 tag 2026-11-02 | write_tg_spec 2026-11-02 1
build_tg_spec 1 tag 2026-11-02 | write_tg_spec 2026-11-02 2
build_tg_spec 2 num 2026-11-02 | write_tg_spec 2026-11-02 3
build_tg_spec 1 num 2026-11-02 | write_tg_spec 2026-11-02 4
build_tg_spec 2 tag 2026-10-30 | write_tg_spec 2026-10-30 5
build_tg_spec 1 tag 2026-10-30 | write_tg_spec 2026-10-30 6
build_tg_spec 2 tag 2026-11-02 '## 6. Acceptance criteria' | write_tg_spec 2026-11-02 7
build_tg_spec 1 num 2026-10-30 '## [section.acceptance] Acceptance criteria' | write_tg_spec 2026-10-30 8
build_tg_spec 2 num 2026-10-30 | write_tg_spec 2026-10-30 9
build_tg_spec 1 tag 2026-11-02 '## [section.gates] Acceptance criteria' | write_tg_spec 2026-11-02 10
( cd "$TG" && git init -q --template= . && git add -A && git commit -q -m tagged --no-verify ) >/dev/null 2>&1
TG_CONF='MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nSPEC10_CUTOFF="2026-08-04"\nSPEC_TIER1_CUTOFF="2026-09-10"\n'
printf "${TG_CONF}SPEC_TAGS_CUTOFF=\"2026-11-01\"\n" > "$TG/.memory-tree.conf"
out_tg=$(cd "$TG" && bash "$SCRIPT" --only 12 2>&1)
check_tg 1 clean "a tagged Tier-2 spec past the cutoff"
check_tg 2 clean "a tagged Tier-1 spec past the cutoff"
check_tg 3 red "a numbered Tier-2 spec past the cutoff"
check_tg 4 red "a numbered Tier-1 spec past the cutoff"
check_tg 5 red "a tagged Tier-2 spec before the cutoff"
check_tg 6 red "a tagged Tier-1 spec before the cutoff"
check_tg 7 red "a Tier-2 spec past the cutoff with one numbered heading"
check_tg 8 red "a Tier-1 spec before the cutoff with one tagged heading"
check_tg 9 clean "a numbered Tier-2 spec before the cutoff"
check_tg 10 red "a heading tagged as another title's section"
n=$((n+1)); grep -qF '2026-11-02-spec-ARCH-tTag-3.md (## sections differ from the canonical ten of memory/TEMPLATE-SPEC.md, each named by tag at/after SPEC_TAGS_CUTOFF 2026-11-01):' <<<"$out_tg" \
  && grep -qF '< ## [section.goal] Goal' <<<"$out_tg" \
  || { echo "FAIL [section tags] the canon red names no SPEC_TAGS_CUTOFF, or its excerpt is not the tagged canon's"; st=1; }
printf "${TG_CONF}SPEC_TAGS_CUTOFF=\"\"\n" > "$TG/.memory-tree.conf"
out_tg=$(cd "$TG" && bash "$SCRIPT" --only 12 2>&1)
check_tg 1 red "a tagged Tier-2 spec with the key blank"
check_tg 2 red "a tagged Tier-1 spec with the key blank"
check_tg 3 clean "a numbered Tier-2 spec with the key blank"
check_tg 4 clean "a numbered Tier-1 spec with the key blank"
printf "${TG_CONF}SPEC_TAGS_CUTOFF=\"soon\"\n" > "$TG/.memory-tree.conf"
out_tg=$(cd "$TG" && bash "$SCRIPT" --only 12 2>&1); _tg_rc=$?
n=$((n+1)); [ "$_tg_rc" = 2 ] && grep -qF 'cannot run: SPEC_TAGS_CUTOFF is soon and check 12 has no tagged canon: it is no ISO date' <<<"$out_tg" \
  || { echo "FAIL [section tags] a SPEC_TAGS_CUTOFF that is no date did not refuse naming the key (exit $_tg_rc)"; st=1; }
rm -f "$TG"/memory/builds/tTag/spec/*.md
_tg_i=0
for _tg_form in num tag; do
  _tg_i=$((_tg_i+1))
  build_tg_spec 2 "$_tg_form" 2026-11-02 | awk '
    /^\*\*Status:/ { sub(/SPECCED · rev-1/, "CLOSED · rev-2") }
    /^- \*\*S1\*\*/ { print "- **S1** — s, observed by nothing."; next }
    /^- \*\*AC1\*\*/ { print "- **AC1** — it works."; next }
    /^none$/ { print "- **F1 — a question?** open."; next }
    /^- rev-1/ { print; print "- rev-2 · 2026-11-02 · moved things."; next }
    /^## .*Reuse audit$/ { print; exit }
    { print }' | write_tg_spec 2026-11-02 "$_tg_i"
done
( cd "$TG" && git add -A ) >/dev/null 2>&1
printf "${TG_CONF}SPEC_WITNESS_CUTOFF=\"2026-08-01\"\nSCOPE_JOIN_CUTOFF=\"2026-08-01\"\nSPEC10_EVIDENCE_CUTOFF=\"2026-08-05\"\nREV_SCOPE_CUTOFF=\"2026-08-01\"\nFORK_ITEM_CUTOFF=\"2026-08-01\"\n" > "$TG/.memory-tree.conf"
out_tg=$(cd "$TG" && bash "$SCRIPT" --only 12 2>&1)
for _tg_i in 1 2; do
  for _tg_why in 'acceptance bullets' 'scope items naming neither' '§10 Reuse audit does not record' 'revision entries naming no section' 'F-items carrying no conforming resolution mark'; do
    n=$((n+1)); grep -F -- "-spec-ARCH-tTag-$_tg_i.md (" <<<"$out_tg" | grep -qF -- "$_tg_why" \
      || { echo "FAIL [section tags] spec $_tg_i, 1 numbered and 2 tagged: the planted break drew no line reading: $_tg_why"; st=1; }
  done
done

# ---- TOOL-aGraftedHelix-14 — CHECK 27's DISPATCH BLOCK, observed THROUGH THE ENGINE. The block
# ---- delegates to `row_grammar.py --check-relations`, whose own selftest arms the predicate; none of
# ---- those arms runs this script, so none sees whether the block sets status=1 on the module's
# ---- exit or prints its summary on a green run, and the one grep that observed it is satisfied by
# ---- a comment. A block that swallowed the exit would leave the leg green over every near match.
# ---- A COPY-INSTALL fixture, the shape that module's check-27 arms use: this kit's scripts and
# ---- modules sit where THIS install has them, so the index builder in id_grammar.py resolves and
# ---- binds its id grammar to the fixture rather than to the host
# ---- (`grammar-bound-to-the-wrong-root`). Otherwise clean on the _b1 shape, so 27 is the branch's
# ---- only offence. The branch row PARAPHRASES the base row: a verbatim restatement is also an exact
# ---- duplicate, which is TOOL-aGraftedHelix-6's check 28 and not this arm's subject. Every run pins
# ---- GOV_DEFAULT_BRANCH=main, because the relation base is derived from it.
R27=$TMP/rel27
_r27host=${HERE%/"$KIT_REL"}
mkdir -p "$R27/$KIT_REL"
cp "$HERE"/*.sh "$HERE"/*.py "$R27/$KIT_REL"/
# The receipt rides along when there is one.
if [ -f "$_r27host/.governance/install.json" ]; then
  mkdir -p "$R27/.governance" && cp "$_r27host/.governance/install.json" "$R27/.governance/"
fi
(
  cd "$R27" || exit 1
  git init -q --template= . && git symbolic-ref HEAD refs/heads/main
  mkdir -p memory/builds/tOne/spec memory/project
  printf '/%s/\n/.governance/\n__pycache__/\n' "${KIT_REL%%/*}" > .gitignore
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\nCHARTER="AGENTS.md"\nNEAR_MATCH_GATE="red:0.125"\n' > .memory-tree.conf
  printf '# charter\n\nRead `memory/README.md` first.\n' > AGENTS.md
  printf '# r\n' > memory/README.md
  printf '# d\n\n- ARCH-tOne-1 - rotation archives keep terminal rows only, and a live row never moves into one\n' > memory/DECISIONS.md
  printf '# stale-header-waiver.txt -- EMPTY is expected; the file must exist.\n' > memory/project/stale-header-waiver.txt
  printf -- '---\nslug: tOne\nnode: a\nopened: 2026-08-01\nstreams: arch\nroster: ARCH\nids: ARCH-tOne-1\nstatus: OPEN\n---\n\n# tOne\n\n<!-- gen:build-index -->\n\n<!-- /gen:build-index -->\n' > memory/builds/tOne/README.md
  printf '# ARCH-tOne-1 - a unit\n\nbody\n' > memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md
  git add -A && git -c commit.gpgsign=false commit -q -m base --no-verify
  "$_PY" "$KIT_REL/gen_build_index.py" --write
  git add -A && git -c commit.gpgsign=false commit -q -m gen --no-verify
  git checkout -q -b arm
  printf -- '- ARCH-tTwo-1 - a live row is never moved into a rotation archive, which holds only terminal rows\n' >> memory/DECISIONS.md
  git add -A && git -c commit.gpgsign=false commit -q -m paraphrase --no-verify
) >/dev/null 2>&1
run_rel27_gate() { local _b=$1; shift; ( cd "$R27" && git checkout -q "$_b" && GOV_DEFAULT_BRANCH=main bash "$R27/$KIT_REL/check-memory-hygiene.sh" "$@" 2>&1 ); }
o27=$(run_rel27_gate arm); r27rc=$?
n=$((n+1))
if [ "$r27rc" != 0 ] && grep -qE '^check 27: ARCH-tTwo-1 \(memory/DECISIONS\.md:[0-9]+\) near-matches ARCH-tOne-1 at ' <<<"$o27"; then
  echo "ok   check 27 through the engine: a paraphrased decision row reds the leg, naming itself and the base row"
else
  echo "FAIL check 27 through the engine: the branch adding a paraphrased row exited $r27rc without a check 27 line naming ARCH-tTwo-1 and ARCH-tOne-1 - the block swallowed the module's exit, or never ran it:"; printf '%s\n' "$o27" | sed 's/^/      /'; st=1
fi
# TOOL-aGraftedHelix-17: the paraphrase is all that keeps check 28 off this branch. A branch row
# whose body restates the base row's is a content duplicate, check 28 reds the same run, and the
# exit is no longer 27's to claim. The --offenders arm below reds then too, but its message is
# about the offending check; this one names the fixture's row as the cause.
n=$((n+1))
if grep -qE '^check 28:' <<<"$o27"; then
  echo "FAIL check 27 through the engine: the branch run printed a check 28 line - the fixture's branch row ARCH-tTwo-1 is a content duplicate of its base row ARCH-tOne-1, so the exit belongs to check 28 and not to 27; paraphrase the row again:"; grep -E '^check 28:' <<<"$o27" | sed 's/^/      /'; st=1
else
  echo "ok   check 27 through the engine: the branch run prints no check 28 line, so its row is no content duplicate of the base row"
fi
# --offenders, not a grep of the prose: it keys EVERY check's offence the same way, a delegated
# module's and corpus_ids' refusal included, and it is the only reader of the block's own key line.
_r27k=$(run_rel27_gate arm --offenders | cut -f1 | sort -u)
n=$((n+1))
[ "$_r27k" = "check 27" ] || { echo "FAIL check 27 through the engine: --offenders keyed the branch as [$(printf '%s' "$_r27k" | tr '\n' ',')] rather than check 27 alone - another check offends, so the exit is not 27's to claim, or the block keys nothing under 27"; st=1; }
o27=$(run_rel27_gate main); r27rc=$?
n=$((n+1))
case "$r27rc:$o27" in
  0:*"row-grammar: check 27 graded 0 added record(s)"*) echo "ok   check 27 through the engine: the clean main exits 0 and prints the module's graded summary" ;;
  *) echo "FAIL check 27 through the engine: the clean main exited $r27rc, or the green run did not print the 'row-grammar: check 27 graded 0' summary - the block drops its capture on exit 0:"; printf '%s\n' "$o27" | sed 's/^/      /'; st=1 ;;
esac
o27=$(GOV_DEFAULT_BRANCH=no-such-branch run_rel27_gate main); r27rc=$?
n=$((n+1))
[ "$r27rc" = 0 ] || { echo "FAIL check 27 through the engine: an exported GOV_DEFAULT_BRANCH naming no branch reached the pinned run (rc=$r27rc), so these arms grade the shell rather than the block:"; printf '%s\n' "$o27" | sed 's/^/      /'; st=1; }

# ---- TOOL-aGraftedHelix-13 — CHECK 28's DISPATCH BLOCK, observed THROUGH THE ENGINE, for the reason
# ---- the check-27 arms above exist: `row_grammar.py --selftest` arms the predicate and never runs
# ---- this script, and the one grep that observed the block (`check-content`) is satisfied by a
# ---- comment or a dead block. A block that swallowed the module's exit would leave the leg green
# ---- over a duplicated record. COPY-INSTALLED as the check-27 fixture is, because the build index
# ---- and the gotcha catalogue render against the generator's own path: a kit copy outside the
# ---- tree reds checks 9 and 17-19, and this kit's own engine resolves check 26's conf above
# ---- itself, so either would let a check other than 28 hold the exit. No recall kit: check 28
# ---- reads none, and 27 is NOT ARMED with NEAR_MATCH_GATE blank. Otherwise clean on the _b1
# ---- shape; the branch adds a gotcha whose body is main's, so 28 is its only offence. Every run
# ---- pins GOV_DEFAULT_BRANCH=main, because the content base is derived from it.
C28=$TMP/cont28
mkdir -p "$C28/$KIT_REL"
cp "$HERE"/*.sh "$HERE"/*.py "$C28/$KIT_REL"/
(
  cd "$C28" || exit 1
  git init -q --template= . && git symbolic-ref HEAD refs/heads/main
  mkdir -p memory/builds/tOne/spec memory/project memory/gotchas
  printf '/%s/\n__pycache__/\n' "${KIT_REL%%/*}" > .gitignore
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\nCHARTER="AGENTS.md"\n' > .memory-tree.conf
  printf '# charter\n\nRead `memory/README.md` first.\n' > AGENTS.md
  printf '# r\n' > memory/README.md
  printf '# d\n\n- ARCH-tOne-1 - a decision\n' > memory/DECISIONS.md
  printf '# stale-header-waiver.txt -- EMPTY is expected; the file must exist.\n' > memory/project/stale-header-waiver.txt
  printf -- '---\nslug: tOne\nnode: a\nopened: 2026-08-01\nstreams: arch\nroster: ARCH\nids: ARCH-tOne-1\nstatus: OPEN\n---\n\n# tOne\n\n<!-- gen:build-index -->\n\n<!-- /gen:build-index -->\n' > memory/builds/tOne/README.md
  printf '# ARCH-tOne-1 - a unit\n\nbody\n' > memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md
  printf -- '---\nname: held-once\ndescription: a fixture class\nkind: class\nuniversal: true\n---\n\n# A class\n\nA fixture body naming its resolution. No machine gate.\n' > memory/gotchas/held-once.md
  git add -A && git -c commit.gpgsign=false commit -q -m base --no-verify
  "$_PY" "$KIT_REL/gen_build_index.py" --write && "$_PY" "$KIT_REL/gotchas.py" --write
  git add -A && git -c commit.gpgsign=false commit -q -m gen --no-verify
  git checkout -q -b arm
  printf -- '---\nname: held-twice\ndescription: a fixture class\nkind: class\nuniversal: true\n---\n\n# A class\n\nA fixture body naming its resolution. No machine gate.\n' > memory/gotchas/held-twice.md
  "$_PY" "$KIT_REL/gotchas.py" --write
  git add -A && git -c commit.gpgsign=false commit -q -m copy --no-verify
) >/dev/null 2>&1
run_cont28_gate() { local _b=$1; shift; ( cd "$C28" && git checkout -q "$_b" && GOV_DEFAULT_BRANCH=main bash "$C28/$KIT_REL/check-memory-hygiene.sh" "$@" 2>&1 ); }
o28=$(run_cont28_gate arm); r28rc=$?
_c28l=$(grep -E '^check 28: ' <<<"$o28")
# Check 24's UNDECLARED announcement is excluded BY ITS TEXT: the block prints it at exit 0 since
# TOOL-aGraftedHelix-47, and it is a `check 24:` line that is no offence. Declaring the mode instead
# would add a project-key line to the --offenders run below.
_c28x=$(grep -E '^check [0-9]+:' <<<"$o28" | grep -vE '^check 28: |^check 24: ROTATION_MODE is UNDECLARED')
n=$((n+1))
# The middle line carries the block's `# arm-signature:` text, the module's own words on every
# content refusal, so check-arms.py reads check 28's delegated site as armed (TOOL-aGraftedHelix-47).
if [ "$r28rc" != 0 ] && grep -qF 'memory/gotchas/held-once.md (held-once)' <<<"$_c28l" \
   && grep -qF 'records hold one content key' <<<"$_c28l" \
   && grep -qF 'memory/gotchas/held-twice.md (held-twice)' <<<"$_c28l" && [ -z "$_c28x" ]; then
  echo "ok   check 28 through the engine: a branch adding a gotcha whose body main holds reds the leg, naming both, and no other check"
else
  echo "FAIL check 28 through the engine: the branch adding a duplicated gotcha exited $r28rc without one check 28 line naming held-once and held-twice and no other check line - the block swallowed the module's exit, never ran it, or another check holds the exit:"; printf '%s\n' "$o28" | sed 's/^/      /'; st=1
fi
# --offenders, as the check-27 arm reads it: it keys every check's offence the same way, and it is
# the only reader of the block's own add_offender_keys line.
_c28k=$(run_cont28_gate arm --offenders | cut -f1 | sort -u)
n=$((n+1))
[ "$_c28k" = "check 28" ] || { echo "FAIL check 28 through the engine: --offenders keyed the branch as [$(printf '%s' "$_c28k" | tr '\n' ',')] rather than check 28 alone - another check offends, so the exit is not 28's to claim, or the block keys nothing under 28"; st=1; }
o28=$(run_cont28_gate main); r28rc=$?
n=$((n+1))
case "$r28rc:$o28" in
  0:*"row-grammar: check 28 graded 2 record(s)"*) echo "ok   check 28 through the engine: the clean main exits 0 and prints the module's graded summary" ;;
  *) echo "FAIL check 28 through the engine: the clean main exited $r28rc, or the green run did not print the 'row-grammar: check 28 graded 2' summary - the block drops its capture on exit 0:"; printf '%s\n' "$o28" | sed 's/^/      /'; st=1 ;;
esac

# ---- TOOL-aGraftedHelix-47 — CHECK 24's DISPATCH BLOCK, observed THROUGH THE ENGINE, for the reason
# ---- the check-28 arms above exist: `row_grammar.py --selftest` arms the predicate and never runs
# ---- this script, and check-arms.py reads the block's `# arm-signature:` marker as ARMED only by a
# ---- positive assertion of that text here. Copy-installed on the check-28 shape with
# ---- ROTATION_MODE="cut". Main holds a rotated decision archive its live index announces on line 3,
# ---- the preamble check 10 reads, as the TOOL-aRelaxedShard-4 rotation block announces its own, so
# ---- checks 9 and 10 accept it. The branch adds to that archive an id the live index also holds,
# ---- so 24 is its only offence. The clean run must PRINT the module's verdict, because the block
# ---- swallowed its capture at exit 0 until this unit (F4 of its spec).
C24=$TMP/rot24
mkdir -p "$C24/$KIT_REL"
cp "$HERE"/*.sh "$HERE"/*.py "$C24/$KIT_REL"/
(
  cd "$C24" || exit 1
  git init -q --template= . && git symbolic-ref HEAD refs/heads/main
  mkdir -p memory/builds/tOne/spec memory/project memory/gotchas memory/archive
  printf '/%s/\n__pycache__/\n' "${KIT_REL%%/*}" > .gitignore
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\nCHARTER="AGENTS.md"\nROTATION_MODE="cut"\n' > .memory-tree.conf
  printf '# charter\n\nRead `memory/README.md` first.\n' > AGENTS.md
  printf '# r\n' > memory/README.md
  printf '# d\n\n> Rotated 2026-07-01 to [archive/DECISIONS.2026-07-01.md](archive/DECISIONS.2026-07-01.md).\n\n- ARCH-tOne-1 - a decision\n' > memory/DECISIONS.md
  printf '# rotated\n' > memory/archive/DECISIONS.2026-07-01.md
  printf '# stale-header-waiver.txt -- EMPTY is expected; the file must exist.\n' > memory/project/stale-header-waiver.txt
  printf -- '---\nslug: tOne\nnode: a\nopened: 2026-08-01\nstreams: arch\nroster: ARCH\nids: ARCH-tOne-1\nstatus: OPEN\n---\n\n# tOne\n\n<!-- gen:build-index -->\n\n<!-- /gen:build-index -->\n' > memory/builds/tOne/README.md
  printf '# ARCH-tOne-1 - a unit\n\nbody\n' > memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md
  printf -- '---\nname: held-once\ndescription: a fixture class\nkind: class\nuniversal: true\n---\n\n# A class\n\nA fixture body naming its resolution. No machine gate.\n' > memory/gotchas/held-once.md
  git add -A && git -c commit.gpgsign=false commit -q -m base --no-verify
  "$_PY" "$KIT_REL/gen_build_index.py" --write && "$_PY" "$KIT_REL/gotchas.py" --write
  git add -A && git -c commit.gpgsign=false commit -q -m gen --no-verify
  git checkout -q -b arm
  printf -- '- ARCH-tOne-1 - the live id, rotated without being cut from the index\n' >> memory/archive/DECISIONS.2026-07-01.md
  "$_PY" "$KIT_REL/gen_build_index.py" --write
  git add -A && git -c commit.gpgsign=false commit -q -m uncut --no-verify
) >/dev/null 2>&1
run_rot24_gate() { local _b=$1; shift; ( cd "$C24" && git checkout -q "$_b" && GOV_DEFAULT_BRANCH=main bash "$C24/$KIT_REL/check-memory-hygiene.sh" "$@" 2>&1 ); }
o24=$(run_rot24_gate arm); r24rc=$?
_c24x=$(grep -E '^check [0-9]+:' <<<"$o24" | grep -vE '^check 24: ')
n=$((n+1))
case "$r24rc:$o24" in
  0:*) echo "FAIL check 24 through the engine: the branch holding an id in both the archive and its live index exited 0 - the block swallowed the module's exit or never ran it:"; printf '%s\n' "$o24" | sed 's/^/      /'; st=1 ;;
  *"and this tree does not honour it"*)
    if [ -z "$_c24x" ]; then
      echo "ok   check 24 through the engine: an id in both a cut archive and its live index reds the leg with the module's refusal, and no other check"
    else
      echo "FAIL check 24 through the engine: the branch run printed another check's line, so the exit is not 24's to claim:"; printf '%s\n' "$_c24x" | sed 's/^/      /'; st=1
    fi ;;
  *) echo "FAIL check 24 through the engine: the branch run exited $r24rc without the module's cut refusal in its output - the block dropped the capture it exists to print:"; printf '%s\n' "$o24" | sed 's/^/      /'; st=1 ;;
esac
# stderr DROPPED, unlike every other run of this fixture: the declared ROTATION_MODE draws the
# engine's project-key announcement there, and it is no offender key.
_c24k=$( ( cd "$C24" && git checkout -q arm && GOV_DEFAULT_BRANCH=main bash "$C24/$KIT_REL/check-memory-hygiene.sh" --offenders 2>/dev/null ) | cut -f1 | sort -u)
n=$((n+1))
[ "$_c24k" = "check 24" ] || { echo "FAIL check 24 through the engine: --offenders keyed the branch as [$(printf '%s' "$_c24k" | tr '\n' ',')] rather than check 24 alone - another check offends, or the block keys nothing under 24"; st=1; }
o24=$(run_rot24_gate main); r24rc=$?
n=$((n+1))
case "$r24rc:$o24" in
  0:*"rotation-mode: clean ("*) echo "ok   check 24 through the engine: the clean main exits 0 and prints the module's clean verdict" ;;
  *) echo "FAIL check 24 through the engine: the clean main exited $r24rc, or the green run did not print 'rotation-mode: clean (' - the block drops its capture on exit 0:"; printf '%s\n' "$o24" | sed 's/^/      /'; st=1 ;;
esac

# ---- TOOL-dTrueNorth-3 — CHECK 29 THROUGH THE ENGINE: a chain build's spec at INPROGRESS while its
# ---- build's coverage is red. Copy-installed on the check-24 shape, with the spec-token checker in
# ---- the kit directory's parent, where the generator loads it from, over a design of the fixture's
# ---- own: a view giving the chain build dAlpha two clauses, a record at the fixture's baseline and a
# ---- deriver owning one node, all of them carried by dAlpha's one spec. A row planted in the view
# ---- gives dAlpha an uncarried clause and refuses the INPROGRESS spec; taken out, the run is green;
# ---- with the plant standing and the spec OPEN nothing is refused; a DESIGN_VIEW naming a missing
# ---- file fails on its own branch; and --staged holds the check unless a spec or the conf is staged.
# ---- Every plant is undone before the next arm. Skipped aloud when no checker sits beside this kit.
C29=$TMP/cov29
C29S=memory/builds/dAlpha/spec/2026-09-02-spec-dAlpha-1.md
C29A1='The reader takes `alpha-one` first.'
C29A2='The run writes `alpha-two`.'
# TOOL-dTrueNorth-27 S7: the view at a dated record name, so check 30's render derives its head's names.
C29W=memory/design/2026-09-02-build-ARCH-dAlpha-1-as-built.md
write_cov29_view() {   # $1 = an extra view row ending in \n, or empty
  printf '# the view\n\n| Build | Clause | Text | Since |\n|---|---|---|---|\n| dAlpha | `cl-dAlpha-0001` | %s | baseline |\n| dAlpha | `cl-dAlpha-0002` | %s | baseline |\n%b' "$C29A1" "$C29A2" "$1" > "$C29/$C29W"
}
write_cov29_spec() {   # $1 = the spec's status word
  printf '# ARCH-dAlpha-1 — a unit\n\n**Status:** %s · rev-1 · 2026-09-02 · node a · Tier-2 · base 0123abcd\n\n**Carries:** cl-dAlpha-0001@%s whole\n**Carries:** cl-dAlpha-0002@%s whole\n**Carries:** node:item.alpha-node\n\nIt reads `alpha-one` and writes `alpha-two`.\n' "$1" "$H29A1" "$H29A2" > "$C29/$C29S"
}
run_cov29_gate() { ( cd "$C29" && bash "$C29/$KIT_REL/check-memory-hygiene.sh" "$@" 2>&1 ); }
if [ -f "$HERE/../check-spec-tokens.py" ]; then
  H29A1=$("$_PY" -c 'import hashlib,sys; print(hashlib.sha256(sys.argv[1].encode("utf-8")).hexdigest()[:8])' "$C29A1" | tr -d '\r')
  H29A2=$("$_PY" -c 'import hashlib,sys; print(hashlib.sha256(sys.argv[1].encode("utf-8")).hexdigest()[:8])' "$C29A2" | tr -d '\r')
  mkdir -p "$C29/$KIT_REL" "$C29/memory/builds/dAlpha/spec" "$C29/memory/project" "$C29/memory/design"
  cp "$HERE"/*.sh "$HERE"/*.py "$C29/$KIT_REL"/
  cp "$HERE/../check-spec-tokens.py" "$C29/$KIT_REL/../"
  # The policy kit beside them: an armed join reads `design.coverage` through it and refuses without it (TOOL-dIndexedDesign-16).
  C29P=$(resolve_kit_dir "$_PY" policy policy.py "$HERE") && cp -r "$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)/$C29P" "$C29/$KIT_REL/../"
  write_cov29_view ''
  write_cov29_spec INPROGRESS
  (
    cd "$C29" || exit 1
    git init -q --template= . && git symbolic-ref HEAD refs/heads/main
    printf '/%s/\n__pycache__/\n' "${KIT_REL%%/*}" > .gitignore
    printf 'MEMORY_ROOT=memory\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\nCHARTER="AGENTS.md"\n' > .memory-tree.conf
    printf '# charter\n\nRead `memory/README.md` first.\n' > AGENTS.md
    printf '# r\n' > memory/README.md
    printf '# d\n' > memory/DECISIONS.md
    printf '# stale-header-waiver.txt -- EMPTY is expected; the file must exist.\n' > memory/project/stale-header-waiver.txt
    printf -- '---\nslug: dAlpha\nnode: a\nopened: 2026-09-02\nstreams: arch\nroster: ARCH\nids: ARCH-dAlpha-1\n---\n\n# dAlpha\n\n<!-- gen:build-index -->\n<!-- /gen:build-index -->\n' > memory/builds/dAlpha/README.md
    printf '# a design record\n\n## [chain]\n\n| Build | Node | Owner | Clauses | Note |\n|---|---|---|---|---|\n| dAlpha | a | b | %s `cl-dAlpha-0001`; %s `cl-dAlpha-0002` | c |\n\n## [clause-ids]\n\nRetired: `cl-dAlpha-0009`\n' "$C29A1" "$C29A2" > memory/design/record.md
    printf 'OWNED = ("item",)\n\n\ndef derive():\n    return None, {"item": [{"key": "alpha-node", "rels": [("owner", ["dAlpha"])]}]}\n' > memory/design/nodes.py
    # TOOL-dTrueNorth-26 S16: the view's merge=ours line, so check 30's clean arm reads a guarded view.
    printf '%s merge=ours\n' "$C29W" > .gitattributes
    git add -A && git -c commit.gpgsign=false commit -q -m design --no-verify
    printf '\nBaseline: `%s`\n' "$(git rev-parse HEAD)" >> memory/design/record.md
    printf 'SPEC_CARRIES_CUTOFF="2026-09-02"\nDESIGN_RECORD="memory/design/record.md"\nDESIGN_BASELINE="%s"\nDESIGN_VIEW="%s"\nDESIGN_NODES="memory/design/nodes.py"\n' "$(git rev-parse HEAD)" "$C29W" >> .memory-tree.conf
    "$_PY" "$KIT_REL/gen_build_index.py" --write
    git add -A && git -c commit.gpgsign=false commit -q -m armed --no-verify
  ) >/dev/null 2>&1
  cp "$C29/.memory-tree.conf" "$TMP/cov29-conf"
  # AC6 — the planted uncarried clause refuses the INPROGRESS spec, naming it and the finding.
  write_cov29_view '| dAlpha | `cl-dAlpha-0599` | a planted clause | baseline |\n'
  out=$(run_cov29_gate --only 29); r29rc=$?
  n=$((n+1)); [ "$r29rc" = 1 ] || { echo "FAIL check 29 through the engine: a planted uncarried clause under an INPROGRESS chain spec exited $r29rc, not 1"; st=1; }
  chit 29 "a chain build's spec is INPROGRESS while its build's coverage is red:"
  chit 29 "$C29S is INPROGRESS while dAlpha's coverage is red: uncarried cl-dAlpha-0599"
  # AC6 — the row taken out, the same spec passes.
  write_cov29_view ''
  out=$(run_cov29_gate --only 29); r29rc=$?
  n=$((n+1)); case "$r29rc:$out" in 0:*"HYGIENE --only 29 ran checks 29"*) ;; *) echo "FAIL check 29 through the engine: the clean INPROGRESS chain spec exited $r29rc, or check 29 never ran:"; printf '      %s\n' "${out//$'\n'/$'\n'      }"; st=1 ;; esac
  cnot 29 "is INPROGRESS while"
  # TOOL-dTrueNorth-15 AC1 AC3 — the coverage clean and no chain spec INPROGRESS, as between two units:
  # check 29 grades nothing, and its green run carries the verb's count line saying so. Red against a
  # verb that prints nothing on a green run. LC_ALL=C and `.+` over each dash: the line is the
  # generator's, so its dashes are whatever bytes that Python's stdout encoding wrote.
  write_cov29_spec OPEN
  out=$(run_cov29_gate --only 29); r29rc=$?
  n=$((n+1)); [ "$r29rc" = 0 ] || { echo "FAIL check 29 through the engine: a clean chain build with no INPROGRESS spec exited $r29rc, not 0"; st=1; }
  n=$((n+1)); LC_ALL=C grep -qE '^memory-hygiene: check 29: coverage .+ check 29 graded 0 INPROGRESS chain spec\(s\) in 0 of 1 chain build\(s\) .+ nothing graded: no chain spec is INPROGRESS; a spec reads INPROGRESS only from the records commit that dispatches its unit to the records commit after its pass' <<<"$out" \
    || { echo "FAIL check 29 through the engine: a green run grading no INPROGRESS chain spec printed no count line naming the empty population:"; printf '      %s\n' "${out//$'\n'/$'\n'      }"; st=1; }
  # AC7 — the plant standing and the spec OPEN, before its Design exit: not refused.
  write_cov29_view '| dAlpha | `cl-dAlpha-0599` | a planted clause | baseline |\n'
  write_cov29_spec OPEN
  out=$(run_cov29_gate --only 29); r29rc=$?
  n=$((n+1)); [ "$r29rc" = 0 ] || { echo "FAIL check 29 through the engine: the planted clause refused a chain spec at OPEN, before its Design exit (exit $r29rc)"; st=1; }
  cnot 29 "is INPROGRESS while"
  write_cov29_spec INPROGRESS
  # --staged — a commit staging no spec and no conf holds the check and says so; one staging the
  # INPROGRESS spec over the standing plant is refused at that commit.
  printf '# r, edited\n' > "$C29/memory/README.md"; git -C "$C29" add -- memory/README.md
  out=$(run_cov29_gate --staged)
  hit "memory-hygiene: check 29: coverage held under --staged — no staged path is a build-index input or the carries checker"
  printf '\n' >> "$C29/$C29S"; git -C "$C29" add -- "$C29S"
  out=$(run_cov29_gate --staged)
  chit 29 "$C29S is INPROGRESS while dAlpha's coverage is red: uncarried cl-dAlpha-0599"
  git -C "$C29" reset -q --hard; write_cov29_view ''
  # TOOL-dTrueNorth-16 AC21 — the staged trigger is the render's, passed through: with DESIGN_VIEW in a
  # build's build/ folder, a build-index input, a view row staged ALONE refuses the INPROGRESS spec.
  # Red before this unit, whose check tested a spec/ path or the conf itself and held.
  C29V=memory/builds/dAlpha/build/2026-09-02-build-ARCH-dAlpha-1-view.md
  mkdir -p "$C29/memory/builds/dAlpha/build"; cp "$C29/$C29W" "$C29/$C29V"
  sed -i "s|^DESIGN_VIEW=.*\$|DESIGN_VIEW=\"$C29V\"|" "$C29/.memory-tree.conf"
  git -C "$C29" add -A >/dev/null 2>&1; git -C "$C29" -c commit.gpgsign=false commit -q -m view-in-build --no-verify >/dev/null 2>&1
  printf '| dAlpha | `cl-dAlpha-0599` | a planted clause | baseline |\n' >> "$C29/$C29V"; git -C "$C29" add -- "$C29V"
  out=$(run_cov29_gate --staged)
  chit 29 "$C29S is INPROGRESS while dAlpha's coverage is red: uncarried cl-dAlpha-0599"
  git -C "$C29" reset -q --hard HEAD~1; cp "$TMP/cov29-conf" "$C29/.memory-tree.conf"; write_cov29_view ''
  # A DESIGN_VIEW naming a missing file is a coverage nobody could read, which fails on its own branch.
  sed -i 's|^DESIGN_VIEW=.*$|DESIGN_VIEW="memory/design/no-such-view.md"|' "$C29/.memory-tree.conf"
  out=$(run_cov29_gate --only 29); r29rc=$?
  n=$((n+1)); [ "$r29rc" = 1 ] || { echo "FAIL check 29 through the engine: a DESIGN_VIEW naming a missing file exited $r29rc, not 1"; st=1; }
  chit 29 "the coverage could not be read, so no chain build's INPROGRESS spec was graded:"
  chit 29 "DESIGN_VIEW names memory/design/no-such-view.md"
  cp "$TMP/cov29-conf" "$C29/.memory-tree.conf"
  # TOOL-dTrueNorth-16 AC17 — CHECK 30 THROUGH THE ENGINE: a record departing from a clause through a
  # gap row fails check 30, whose finding check 9 no longer reads; taken out, check 30 prints its clean
  # count line; a pin naming no commit is a view nobody could render, failing on its own branch; and
  # --staged holds it, saying so, while no record, design record, view or conf is staged.
  C29G=memory/builds/dAlpha/build/2026-09-02-build-ARCH-dAlpha-1-deviation-1.md
  mkdir -p "$C29/memory/builds/dAlpha/build"
  printf -- '# ARCH-dAlpha-1 deviation 1 — a departure through a gap row\n\n**Serves:** deviation ARCH-dAlpha-1\n\n- **Departs from:** `cl-dAlpha-0001@%s` [chain]\n- **Hand-off:** design-to-spec\n- **Before:** the clause\n- **After:** the clause\n- **Cause:** builder discovery\n- **Reason:** the fixture departs\n- **Evidence:** the fixture\n- **Risk:** additive\n- **Approver:** author\n- **Follow-through:** gap gap-mem-47\n- **Caused-by:** ARCH-dAlpha-1\n' "$H29A1" > "$C29/$C29G"
  # TOOL-dTrueNorth-26 S7: the view reads TRACKED records, so the record is staged to be read.
  git -C "$C29" add -- "$C29G"
  out=$(run_cov29_gate --only 30); r30rc=$?
  n=$((n+1)); [ "$r30rc" = 1 ] || { echo "FAIL check 30 through the engine: a record departing through a gap row exited $r30rc, not 1"; st=1; }
  chit 30 "the as-built view's deviation records and its design record disagree, which --write cannot cure:"
  chit 30 "2026-09-02-build-ARCH-dAlpha-1-deviation-1: departs from cl-dAlpha-0001 and carries no amends or supersedes row"
  # TOOL-dTrueNorth-27 AC5 — A FULL RUN READS CHECKS 29 AND 30 FROM CHECK 9'S PROCESS and prints what their
  # standalone verbs print. Over the INPROGRESS spec on a planted uncarried clause and the planted gap
  # record, the full run's check 29 and 30 lines and FAILED blocks equal the two --only runs', each block
  # naming its plant; and once both plants are out, the two green count lines equal theirs. Red against a
  # section split that drops, adds or reorders a line, and against a full run whose two checks read nothing.
  write_cov29_view '| dAlpha | `cl-dAlpha-0599` | a planted clause | baseline |\n'
  full29=$(run_cov29_gate); only29=$(run_cov29_gate --only 29); only30=$(run_cov29_gate --only 30)
  # An --only run's block runs on through its `HYGIENE --only` scope line, which a full run never prints.
  f29=$({ grep -E '^memory-hygiene: check (29|30): ' <<<"$full29"; cblock "$full29" 29; cblock "$full29" 30; } | grep -v '^HYGIENE --only ')
  s29=$({ grep -E '^memory-hygiene: check (29|30): ' <<<"$only29"$'\n'"$only30"; cblock "$only29" 29; cblock "$only30" 30; } | grep -v '^HYGIENE --only ')
  n=$((n+1)); { [ "$f29" = "$s29" ] && [[ $f29 == *"uncarried cl-dAlpha-0599"* ]] \
    && [[ $f29 == *"departs from cl-dAlpha-0001 and carries no amends or supersedes row"* ]]; } \
    || { echo "FAIL check 29 and 30 through the engine: the full run's red verdicts differ from the --only runs', or name no plant:"; printf '      %s\n' "${f29//$'\n'/$'\n'      }" "---- the --only runs:" "${s29//$'\n'/$'\n'      }"; st=1; }
  write_cov29_view ''
  git -C "$C29" rm -qf -- "$C29G"
  full29=$(run_cov29_gate); only29=$(run_cov29_gate --only 29); only30=$(run_cov29_gate --only 30)
  f29=$(grep -E '^memory-hygiene: check (29|30): ' <<<"$full29")
  s29=$(grep -E '^memory-hygiene: check (29|30): ' <<<"$only29"$'\n'"$only30")
  n=$((n+1)); { [ "$f29" = "$s29" ] && [[ $f29 == *"memory-hygiene: check 29: coverage"*"memory-hygiene: check 30: as-built clean · 0 deviation records"* ]]; } \
    || { echo "FAIL check 29 and 30 through the engine: the full run's green count lines differ from the --only runs':"; printf '      %s\n' "${f29//$'\n'/$'\n'      }" "---- the --only runs:" "${s29//$'\n'/$'\n'      }"; st=1; }
  out=$(run_cov29_gate --only 30); r30rc=$?
  n=$((n+1)); case "$r30rc:$out" in 0:*"memory-hygiene: check 30: as-built clean · 0 deviation records"*) ;; *) echo "FAIL check 30 through the engine: the clean view exited $r30rc, or check 30 printed no clean count line:"; printf '      %s\n' "${out//$'\n'/$'\n'      }"; st=1 ;; esac
  sed -i 's|^DESIGN_BASELINE=.*$|DESIGN_BASELINE="0000000000000000000000000000000000000000"|' "$C29/.memory-tree.conf"
  out=$(run_cov29_gate --only 30); r30rc=$?
  n=$((n+1)); [ "$r30rc" = 1 ] || { echo "FAIL check 30 through the engine: a pin naming no commit exited $r30rc, not 1"; st=1; }
  chit 30 "the as-built view could not be rendered, so none of its verdicts was read:"
  cp "$TMP/cov29-conf" "$C29/.memory-tree.conf"
  printf '# r, edited again\n' > "$C29/memory/README.md"; git -C "$C29" add -- memory/README.md
  out=$(run_cov29_gate --staged)
  hit "memory-hygiene: check 30: as-built held under --staged"
  git -C "$C29" reset -q --hard
else
  echo "skip check 29 and check 30 through the engine: no check-spec-tokens.py in this kit directory's parent, so their 24 arms are UNEXERCISED here"; n_skip=$((${n_skip:-0}+24))
fi

# ---- TOOL-dPavedRoad-4 — THE STAGED JOINS, in a tree of its own so no verdict above moves. Under
# ---- --staged check 12's edge joins read each staged spec's whole build and report an edge either
# ---- of whose ends is staged, and check 23 grades the units a staged spec or log record names,
# ---- against their own build folders. Ten specs in build tPair: 1 hands-off 2 one-way, 4 and 5 a
# ---- conforming pair, 6 hands-off 7 one-way, 8 with no Edges block, and 3, 9 and 10 CLOSED with
# ---- ledgers; build tOther holds a record evidencing ARCH-tPair-9 with an AC8 its spec never numbers.
PR4=$TMP/pr4
mkdir -p "$PR4" && git -C "$PR4" init -q --template= .
PR4S=memory/builds/tPair/spec; PR4B=memory/builds/tPair/build
mkdir -p "$PR4/$PR4S" "$PR4/$PR4B" "$PR4/memory/builds/tOther/build"
printf 'MEMORY_ROOT=memory\nDISCIPLINES="architecture"\nFAMILIES="architecture:ARCH"\nSPEC_FORMAT_CUTOFF="2026-07-15"\nSPEC_EDGES_CUTOFF="2026-09-08"\nACCEPTANCE_LEDGER_CUTOFF="2026-08-20"\nLEDGER_LABEL_CUTOFF="2026-09-08"\n' > "$PR4/.memory-tree.conf"
write_pr4_spec() { # <n> <status> <order or ""> <Edges body or "-" for no block> <criterion labels>
  local a
  {
    printf '# ARCH-tPair-%s — fixture\n**Status:** %s · rev-1 · 2026-11-10 · node a · Tier-2 · base 0123abcd%s\n\n' "$1" "$2" "${3:+ · order $3}"
    printf '## 1. Goal\n\nx\n\n## 2. Scope (IN)\n\nx\n\n## 3. Non-goals (OUT)\n\nx\n\n'
    [ "$4" = - ] || printf '### Edges\n\n%s\n\n' "$4"
    printf '## 4. Design\n\nx\n\n## 5. Production-readiness checklist\n\nx\n\n## 6. Acceptance criteria\n\nx\n'
    for a in $5; do printf -- '- **%s** — `x` holds.\n' "$a"; done
    printf '\n## 7. Gates\n\nx\n\n## 8. Open questions\n\n%s\n\n' "$( [ "$2" = CLOSED ] && echo none || echo x )"
    printf '## 9. Revision log\n\n- rev-1 · 2026-11-10 · initial draft.\n\n## 10. Reuse audit\n\nx\n'
  } > "$PR4/$PR4S/2026-11-10-spec-ARCH-tPair-$1.md"
}
write_pr4_ledger() { # <build dir> <unit id> <criterion labels>
  local a
  { printf '**Serves:** journal %s\n\n**Evidences:** %s\n' "$2" "$2"
    for a in $3; do printf -- '- %s — `x` — seen.\n' "$a"; done; } > "$PR4/$1/2026-11-10-build-$2-1-acceptance-ledger.md"
}
write_pr4_spec 1 OPEN 1 '- **hands-off** `ARCH-tPair-2`' ""
write_pr4_spec 2 OPEN 2 none ""
write_pr4_spec 3 CLOSED "" none "AC1 AC2"
write_pr4_spec 4 OPEN "" '- **hands-off** `ARCH-tPair-5`' ""
write_pr4_spec 5 OPEN "" '- **consumes-from** `ARCH-tPair-4`' ""
write_pr4_spec 6 OPEN "" '- **hands-off** `ARCH-tPair-7`' ""
write_pr4_spec 7 OPEN "" none ""
write_pr4_spec 8 OPEN "" - ""
write_pr4_spec 9 CLOSED "" none "AC1"
write_pr4_spec 10 CLOSED "" none "AC1"
write_pr4_ledger "$PR4B" ARCH-tPair-3 "AC1"
write_pr4_ledger "$PR4B" ARCH-tPair-9 "AC1 AC9"
write_pr4_ledger "$PR4B" ARCH-tPair-10 "AC1 AC9"
write_pr4_ledger memory/builds/tOther/build ARCH-tPair-9 "AC8"
( cd "$PR4" && git add -A && git -c user.email=f@x -c user.name=f commit -q --no-verify -m pr4 ) >/dev/null 2>&1
run_pr4_staged() { # stages a one-line append to each path, runs --staged, and resets
  local p
  for p in "$@"; do printf 'y\n' >> "$PR4/$p"; git -C "$PR4" add -- "$p"; done
  out=$(cd "$PR4" && bash "$SCRIPT" --staged 2>/dev/null)
  git -C "$PR4" reset -q --hard
}
PR4R='2026-11-10-spec-ARCH-tPair-1.md (§3 declares **hands-off** `ARCH-tPair-2` and that unit declares no matching **consumes-from**'
# AC1 — the one-way edge reds from EITHER end: staging only its target is the commit that can fix it.
run_pr4_staged "$PR4S/2026-11-10-spec-ARCH-tPair-2.md"
n=$((n+1)); { grep -qF 'HYGIENE check 12' <<<"$out" && grep -qF "$PR4R" <<<"$out"; } \
  || { echo "FAIL --staged did not report a one-way edge whose TARGET alone is staged"; st=1; }
run_pr4_staged "$PR4S/2026-11-10-spec-ARCH-tPair-1.md"
n=$((n+1)); grep -qF "$PR4R" <<<"$out" || { echo "FAIL --staged did not report a one-way edge whose declaring spec is staged"; st=1; }
# AC2 — a sibling read for its edges reports nothing of its own, and the conforming pair stays green.
run_pr4_staged "$PR4S/2026-11-10-spec-ARCH-tPair-2.md" "$PR4S/2026-11-10-spec-ARCH-tPair-5.md"
n=$((n+1)); grep -qE 'ARCH-tPair-4`|ARCH-tPair-5`' <<<"$out" && { echo "FAIL --staged reported an edge of the conforming pair 4 and 5"; st=1; }
n=$((n+1)); grep -qF '2026-11-10-spec-ARCH-tPair-6.md (' <<<"$out" && { echo "FAIL --staged reported a one-way edge neither end of which is staged"; st=1; }
n=$((n+1)); grep -qF '2026-11-10-spec-ARCH-tPair-8.md (' <<<"$out" && { echo "FAIL --staged reported an UNSTAGED sibling's own shape finding"; st=1; }
n=$((n+1)); grep -qF "memory-hygiene: the §3 edge JOINS grade each staged spec against its own build's specs as they stand in the worktree" <<<"$out" \
  || { echo "FAIL --staged did not announce what the edge joins read"; st=1; }
n=$((n+1)); grep -qF 'the §3 edge JOINS are held under --staged' <<<"$out" && { echo "FAIL --staged still holds the edge joins"; st=1; }
# AC3 and AC4 — check 23 grades the unit a staged spec or a staged record names, and no other.
run_pr4_staged "$PR4S/2026-11-10-spec-ARCH-tPair-3.md"; pr4o3=$out
n=$((n+1)); grep -F 'HYGIENE check 23' <<<"$pr4o3" | grep -F 'a CLOSED unit numbers an acceptance criterion that no log record evidences' | grep -qF 'ARCH-tPair-3/AC2' \
  || { echo "FAIL --staged did not grade check 23 for a staged CLOSED spec"; st=1; }
run_pr4_staged "$PR4B/2026-11-10-build-ARCH-tPair-9-1-acceptance-ledger.md"; pr4o9=$out
n=$((n+1)); grep -F 'HYGIENE check 23' <<<"$pr4o9" | grep -F 'a log record evidences a criterion label its own spec does not number' | grep -qF 'ARCH-tPair-9/AC9' \
  || { echo "FAIL --staged did not grade check 23 for the unit a staged ledger record evidences"; st=1; }
for out in "$pr4o3" "$pr4o9"; do
  n=$((n+1)); grep -qE 'ARCH-tPair-10/AC9|ARCH-tPair-9/AC8' <<<"$out" \
    && { echo "FAIL --staged check 23 reported an unstaged unit, or read a record outside the staged build folders"; st=1; }
  n=$((n+1)); grep -qF 'check 23 HELD under --staged' <<<"$out" && { echo "FAIL --staged still holds check 23"; st=1; }
  n=$((n+1)); grep -qF 'memory-hygiene: check 23 graded 1 unit(s)' <<<"$out" || { echo "FAIL --staged check 23 did not announce one graded unit"; st=1; }
done

# THE HIGHER OF THE TWO PINS, not the merge's arithmetic. This branch carried 224 and main carried
# 235; the merged suite measures 251, so 235 is satisfied and 224 would be a silent LOWERING of a
# shrink-only pin. A discount from the new measurement would give ~202, which is lower still - the
# rule is shrink-only upward, so the tighter surviving pin wins over recomputing from scratch.
# RAISED TO THE PRINTED COUNT and HOISTED to sit immediately above the PASS line
# (TOOL-aRatifiedRulings-3): it used to be graded BEFORE the project-key section, so it read `n`
# thirteen short of what the PASS line prints, and a pin read off that line would have redded
# the suite on its first run. The pinned number is now the printed number, exactly.
# TOOL-dGatedProse-1 RAISED this by 37, from 374: the hit, miss, hitl, chit and cnot calls in its
# check-25 block, counted between that block's two marker comments. Every one runs at top level,
# never in a subshell, so each is one increment of `n` and the pin stays the printed number.
# RAISED 411 -> 434 at the closing diff review of dGatedProse, round 1, to the PRINTED count again:
# its two R2 chit calls, and the arms the reconcile with main brought in without a raise.
# RAISED 434 -> 436 at round 2 of that review: the chit calls for fixtures 220 and 221.
# RAISED 436 -> 448 by TOOL-aRepatriatedFork-10: its ten registry/key arms and two flat-render arms,
# each one top-level increment of `n`.
# RAISED 448 -> 454 by TOOL-aRepatriatedFork-32: its control, four cutoff arms and the U-row arm, each top-level.
# RAISED 454 -> 456 by its rev-3 fold: the slack arm and the measurement-line arm, both top-level.
# RAISED 374 -> 416 by TOOL-dDerivedDocket-8, which adds 42 executed assertions: 28 outside its two
# loops (16 chit/cnot, 10 written out, 2 inside `bm_run`) plus 4x2 and 3x2 inside them. DERIVED from
# the block rather than read off a PASS line, because that suite run is a held leg the unit's pass
# does not make. The figure is one-sided: this is a `-ge` floor, so an undercount still passes and
# still catches a block stranded past an exit, which is what the pin is for.
# RAISED 425 -> 431 by TOOL-dDerivedDocket-23, which adds six executed `--offenders` assertions
# beside the main block's. Derived from the block, for the reason the paragraph above gives.
# RAISED 431 -> 434 by TOOL-dDerivedDocket-31, whose F-item shape block adds three executed
# assertions, none inside a loop. Derived from the block, for the same reason.
# MERGED at the dDerivedDocket x origin/main reconcile: base 374 + ours' 60 (374 -> 434 above) + theirs'
# 82 (374 -> 456 above) = 516, each side's raise counting only the arms that side added.
# RAISED 456 -> 462 by TOOL-aRepatriatedFork-42, to the PRINTED count: its three adopter-declared-path
# arms, each top-level, and three earlier top-level arms that landed without a raise.
# A tree with no playbook-render engine skips them ALOUD and n_skip carries the three, so the floor
# still catches an unreachable block without redding a kit installed without its sibling.
# RAISED 462 -> 471 by its rev-3 fold: nine top-level arms, one per defect of the closing review,
# skipped aloud with the three above when no engine sits beside the kit.
# MERGED at the landing reconcile with d6e1749c: the fork 456 + ours' 60 (374 -> 434 above) +
# theirs' 15 (456 -> 471 above) = 531, keeping theirs' skip-aware predicate, which counts the
# arms skipped aloud when no playbook-render engine sits beside the kit.
# RAISED 531 -> 535 by TOOL-aGraftedHelix-14: its four check-27 engine arms, each top-level and
# skipped aloud with n_skip carrying the four when no memory-recall kit sits beside this one.
# RAISED 535 -> 538 by TOOL-aGraftedHelix-13: its three check-28 engine arms, each top-level and
# never skipped, because that fixture needs no sibling kit.
# RAISED 538 -> 539 by TOOL-aGraftedHelix-17: its no-check-28 arm on the check-27 branch run,
# top-level and skipped aloud with that block's other four.
# RAISED 539 -> 542 by TOOL-aGraftedHelix-47: its three check-24 engine arms, each top-level and
# never skipped, because that fixture needs no sibling kit.
# RAISED 542 -> 546 by TOOL-dHomedResolver-1: its four check-10 declared-home arms over the
# `homed` fixture, each top-level and never skipped.
# RAISED 546 -> 547 by TOOL-dHomedResolver-2: its check-9 refusal arm over the `rotarchive`
# fixture's half-staged state, top-level and never skipped.
# RAISED 542 -> 552 by TOOL-aRoutedQuill-1: its ten Tier-1 micro-spec arms, each top-level and
# never skipped, because that fixture needs no sibling kit.
# RAISED 552 -> 613 by TOOL-aSparedSpawn-7: 97 % of the 63 `--only` assertions its main-block arms add,
# counted by reading since the pass runs no suite (AC6's nine, AC7's twelve, the partition's forty-two),
# none skipped. OWED: observed at VERIFYING.
# MERGED at the dHomedResolver x origin/main b726385f reconcile: base 542 + ours' 5 + theirs' 10
# = 557, each side's raise counting only the arms that side added.
# MERGED at the TOOL-aSparedSpawn-32 reconcile with origin/main 37200355: this build's 613 plus
# origin's raise of 5 over the shared 552 = 618, each side's raise counting only its own arms.
# RAISED 557 -> 573 at the aTrimmedHook x origin/main reconcile: TOOL-aTrimmedHook-2's ten
# narrowed-staged-leg arms and TOOL-aTrimmedHook-6's six staged-minors arms, each top-level and
# never skipped.
# MERGED at the TOOL-aSparedSpawn-34 reconcile with local main: the shared 557, plus this build's
# 61 (557 -> 618) and local main's 16 (557 -> 573) = 634, each side's raise counting only its own arms.
# RAISED 634 -> 648 by TOOL-dTrueNorth-3: its two check-6 coverage-pair assertions and its twelve
# check-29 engine assertions, each top-level, the twelve skipped aloud with n_skip carrying them when
# no spec-token checker sits in the kit directory's parent. Counted by reading, since the pass runs no
# suite; OWED: observed at the close.
# RAISED 648 -> 650 by TOOL-dTrueNorth-15: its two check-29 count-line assertions, each top-level and
# skipped aloud with that block's twelve. Counted by reading; OWED: observed at the close.
# RAISED 650 -> 656 by TOOL-dTrueNorth-5: its six check-21 audit-pin assertions, each top-level and
# never skipped. Counted by reading; OWED: observed at the close.
# RAISED 656 -> 658 by TOOL-dTrueNorth-14: its two check-21 writer-test assertions, each top-level and
# skipped aloud with n_skip carrying them when no workflows kit sits beside this one. Counted by
# reading; OWED: observed at the close.
# RAISED 658 -> 666 by TOOL-dTrueNorth-16: its one check-29 staged-view-row assertion and its seven
# check-30 engine assertions, each top-level and skipped aloud with the check-29 block's fourteen when no
# spec-token checker sits in the kit directory's parent. Counted by reading; OWED: observed at the close.
# RAISED 666 -> 668 by TOOL-dTrueNorth-27: its two full-run check-29-and-30 assertions, each top-level and
# skipped aloud with that block's others. Counted by reading; OWED: observed at the close.
# RAISED 668 -> 670 by TOOL-dGroundRules-25 S35: its two no-launcher assertions, exit 2 and the line,
# each top-level and never skipped. Counted by reading; OWED: observed at the close.
# RAISED 670 -> 673 by PLAY-dOrderedCharter-64: its three words-form rev-scope assertions, fixtures
# 95, 96 and 97, each top-level and never skipped. Counted by reading; OWED: observed at the close.
# RAISED 673 -> 674 by PLAY-dOrderedCharter-42: its typed-kinds round-trip assertion, top-level and
# never skipped. Counted by reading; OWED: observed at the close.
# RAISED 674 -> 675 by PLAY-dOrderedCharter-55: its pending-kind assertion, top-level and never
# skipped. Counted by reading; OWED: observed at the close.
# RAISED 670 -> 685 by TOOL-dPavedRoad-4: its fifteen staged-joins arms, nine top-level and six in a
# two-pass loop, none skipped. Counted by reading; OWED: observed at the close.
# MERGED at PLAY-dOrderedCharter-83's reconcile of 47ed57fab: the base 670, plus this branch's 5 from
# PLAY-dOrderedCharter-64, -42 and -55, plus TOOL-dPavedRoad-4's 15 = 690. Counted by reading; OWED: observed at the close.
# RAISED 690 -> 696 by TOOL-aWitnessedCrash-1: its six crash-witness assertions, each top-level and
# never skipped. Counted by reading; OWED: observed at the close.
# RAISED 690 -> 699 by TOOL-aNimbleMend-9: its two red-fix-join plant assertions and its seven check-31
# engine assertions, each top-level and never skipped. Counted by reading; OWED: observed at the close.
# RAISED 699 -> 701 by TOOL-aNimbleMend-9's second pass: check 31's two failure texts, one assertion
# each, top-level and never skipped. Counted by reading; OWED: observed at the close.
# MERGED at this build's reconcile of origin/main cac14c195: the base 690, plus TOOL-aWitnessedCrash-1's 6,
# plus TOOL-aNimbleMend-9's 11 = 707. Counted by reading; OWED: observed at the close.
# RAISED 707 -> 708 by TOOL-aClearedLedger-6: its three resolver-block assertions, each top-level and
# never skipped, less OSTYPE out of the population loop and GOV_PYTHON out of the exemption loop.
# Counted by reading; OWED: observed at the close.
# RAISED 708 -> 709 by TOOL-dDeclaredLoop-22: its recommendation plant assertion, top-level and never
# skipped. Counted by reading; OWED: observed at the close.
# RAISED 708 -> 710 by TOOL-aHastenedSweep-4: its two one-process split assertions, each top-level and
# never skipped. Counted by reading; OWED: observed at the close.
# RAISED 710 -> 719 by TOOL-aHastenedSweep-6: TOOL-aHastenedSweep-3's five hand-down assertions, which
# its commit never counted, three top-level and two in a two-pass loop; TOOL-aHastenedSweep-4's two are
# the raise above; and TOOL-aHastenedSweep-6's four, two one-red arms top-level and its frame-fallback
# arm's two in a two-pass loop, none skipped. Counted by reading; OWED: observed at the close.
# RAISED 719 -> 742 by TOOL-aHastenedSweep-7, to the PRINTED count: the suite printed PASS (742
# assertions) at 0c1935569 (PINNED, 2026-11-16, node a, n_skip 0). The floor sat 23 below the count
# before this build began; this build's eleven are the two raises above, so this pins the floor to
# the measured count and a stranded block of any size reds it.
# RAISED 707 -> 745 by TOOL-aTrimmedWait-2: its scope arms, eleven top-level and twenty-seven in a
# nine-pass refusal loop, none skipped. Counted by reading; OWED: observed at the close.
# RAISED 745 -> 749 by TOOL-aTrimmedWait-11: its four check 26 set-aside fixture assertions, each
# top-level and never skipped. Counted by reading; OWED: observed at the close.
# MERGED at TOOL-aTrimmedWait-12's reconcile of local main at 5d48501da: the base 707 at 846d51d39, plus main's 1
# (TOOL-aClearedLedger-6), plus this branch's 42 (TOOL-aTrimmedWait-2's 38 and -11's 4) = 750.
# Counted by reading; OWED: observed at the close.
# MERGED at TOOL-aTrimmedWait-18's reconcile of local main at 8eda4a5a0: this branch's 750,
# plus main's 34 since 5d48501da (TOOL-aHastenedSweep-4's 2, -6's 9 and -7's pin of 23) = 784.
# Counted by reading; OWED: observed at the close.
# MERGED at dDeclaredLoop's reconcile of origin/main 4e6ac5f7c: main's 784, plus TOOL-dDeclaredLoop-22's one
# recommendation assertion above = 785. Counted by reading; OWED: observed at the close.
# RAISED 785 -> 789 by TOOL-dWitnessedBar-53 on 2026-11-19: its four seed-across-commit assertions, the
# armed set, the leg before and after the first commit and the re-seed compare, each top-level and
# never skipped. Counted by reading; OWED: observed at the close.
# RAISED 789 -> 792 by TOOL-dWitnessedBar-56 on 2026-11-20 for TOOL-dWitnessedBar-46, whose pass left the
# floor where it was: the scalar-pins arm's three `n=$((n+1))`, AC2, AC3 and AC4, each top-level and
# never skipped. Counted by reading; OWED: observed at the close.
# RAISED 792 -> 796 by TOOL-dWitnessedBar-56 on 2026-11-20 for TOOL-dWitnessedBar-51, whose pass left the
# floor where it was: its AC2 arm's two seen_red plants, `unseen-arm-with-args` and `arm-outside-gates`,
# each one `n=$((n+1))` and one `hit` in the loop. Counted by reading; OWED: observed at the close.
# RAISED 796 -> 797 by TOOL-dWitnessedBar-62 on 2026-11-20: unit 46's scalar-pins arm and unit 53's
# seed-across arm become one scaffold, so the after-commit FOO_PIN assertion is made once (-1), and the
# arm gains the listing run's armed set and the null-then-HEAD SHA and fixture-compared assertion (+2),
# each one top-level `n=$((n+1))`, never skipped. Counted by reading; OWED: observed at the close.
# RAISED 797 -> 828 by TOOL-dTotalRecall-2 on 2026-11-22: the record door's thirty-one assertions, twenty-three
# top-level and never skipped, and eight behind the unattended kit, skipped aloud with n_skip carrying them.
# Counted by reading; OWED: observed at the close.
# RAISED 828 -> 830 by TOOL-dTotalRecall-7 on 2026-11-22: the ask-door plant's two assertions, its PASS line
# and no FAIL line, top-level and skipped aloud with n_skip carrying them where a kit the door runs beside is
# absent. Counted by reading; OWED: observed at the close.
# RAISED 830 -> 836 by TOOL-dTotalRecall-116 on 2026-11-25: the three blob plants' refusal and exit lines, two
# assertions each, top-level and never skipped. Counted by reading; OWED: observed at the close.
# RAISED 836 -> 837 by TOOL-dTotalRecall-119 on 2026-11-25: the claim-root plant's cache ref line, one top-level
# hit, never skipped. Counted by reading; OWED: observed at the close.
# RAISED 837 -> 842 by TOOL-dTotalRecall-120 on 2026-11-25: the drained-home plant's exit, causes line, census count
# line, backfill count line and PASS line, five top-level assertions, never skipped. Counted by reading; OWED:
# observed at the close.
# RAISED 842 -> 879 by TOOL-dTotalRecall-121 on 2026-11-25: three claim arms, four of section-outside, three of each of
# the eight shape-run plants, the three census plants, the kind selftest's exit and PASS line and the plant join; the
# claim arms and the shape-run ones are skipped aloud with n_skip carrying them. Counted by reading; OWED: observed at
# the close.
# RAISED 879 -> 894 by TOOL-dTotalRecall-122 on 2026-11-25: eight of section-later-row, two of section-second-file,
# three of other-tree and two of other-tree-unpathed, fifteen top-level assertions, never skipped. Counted by reading;
# OWED: observed at the close.
# RAISED 894 -> 903 by TOOL-dBoundRoles-11 on 2026-11-23, reconciled at dBoundRoles' merge of origin/main f0320427d:
# the fork record arm's nine `n=$((n+1))`, eight over the armed fixture and one over its blank-cutoff control, each
# top-level and never skipped, over main's 894. Counted by reading; OWED: observed at the close.
# RAISED 903 -> 912 by TOOL-dWellOiledMachine-962 on 2026-12-13: three of each of the three act-form shape-run plants,
# skipped aloud with n_skip carrying them. Counted by reading; OWED: observed at the close.
# RAISED 903 -> 904 by TOOL-dQuickFold-1 on 2026-12-14: the fold plant's PASS line, one top-level hit, never
# skipped. Counted by reading; OWED: observed at the close.
# RAISED 904 -> 905 by TOOL-dQuickFold-5 on 2026-12-14: the fold arm split in two, the refusals' PASS line and
# the replay's PASS line, or its SKIP counted in n_skip, which the floor adds. Counted by reading; OWED: observed
# at the close.
# RAISED 914 -> 919 by TOOL-dWellOiledMachine-1004 on 2026-12-19: the cap-all plant's three and the refused pair's two,
# each top-level and never skipped. Counted by reading; OWED: observed at the close.
# RAISED 919 -> 926 by TOOL-dWellOiledMachine-1005 on 2026-12-19: the made-by-bound plant's three and the
# made-by-not-local plant's four, each top-level and never skipped. Counted by reading; OWED: observed at the close.
# RAISED 926 -> 927 by TOOL-dWellOiledMachine-1011 on 2026-12-20: the lookup cutoff's merge case names the spec
# staged beside the merge, one top-level hit, never skipped. Counted by reading; OWED: observed at the close.
# RAISED 927 -> 929 by TOOL-aQueuedLanding-2 on 2026-12-23: the override-reds plant's two assertions, its PASS line and
# no FAIL line, top-level and skipped aloud with n_skip carrying them where a kit the command runs beside is absent.
# Counted by reading; OWED: observed at the close.

# RAISED 929 -> 933 by TOOL-dIndexedDesign-2 on 2026-12-26: the acknowledgement verb's four, top-level and never
# skipped. Counted by reading; OWED: observed at the close.

# RAISED 933 -> 960 by TOOL-dIndexedDesign-6 on 2026-12-26: the agreement axes' twenty-seven, top-level and never
# skipped. COUNTED by a probe that ran the block alone; OWED: observed at the close.

# RAISED 960 -> 992 by TOOL-dIndexedDesign-13 on 2026-12-26: the scout return's thirty-two, top-level and never
# skipped, and check 32's block in the scope partition, which adds none. COUNTED by a probe that ran the block alone; OWED: observed at the close.

# RAISED 992 -> 1040 by TOOL-dIndexedDesign-4 on 2026-12-26: the probe join's forty-eight, top-level and never
# skipped. COUNTED by a probe that ran the block alone; OWED: observed at the close.

# RAISED 1040 -> 1145 by TOOL-dIndexedDesign-8 on 2026-12-27: the decompose joins' hundred and five, top-level and never
# skipped. COUNTED by a probe that ran the block alone; OWED: observed at the close.

# RAISED 1145 -> 1186 by TOOL-dIndexedDesign-38: the fork class's twenty-four, the MUST's eight, the evidence's five and
# the refused payload's four, top-level and never skipped. Counted by reading; OWED: observed at the close.

# RAISED 1198 -> 1202 by TOOL-dIndexedDesign-53: the numbered findings' four, top-level and never skipped. COUNTED by a
# probe that ran the lines alone; OWED: observed at the close.
# RAISED 1202 -> 1232 by TOOL-dIndexedDesign-46, the closing review's M4 and M13: the symbol shapes' twenty and the two
# boundary plants' ten, top-level and never skipped. COUNTED by the arms cut out and run alone.
# RAISED 1232 -> 1242 by TOOL-aForeignRunner-1 on 2026-12-30: the two cause plants' exit, PASS line and three count
# lines each, top-level and never skipped. Counted by reading; OWED: observed at the close.
# RAISED 1242 -> 1248 by the fix pass of TOOL-aForeignRunner-1: the card state's count line, the claim's line under two
# states, and the trailer plant's exit, PASS line and orphan line, top-level and never skipped. COUNTED by the block
# cut out and run alone.
# JOINED at 1260 when aStraightErrand merged main: 1248 and that build's 12 over the shared 929, nine of
# TOOL-aStraightErrand-2 and three of TOOL-aStraightErrand-1: the record door's help, its kinds' PASS lines, no FAIL
# line, the example cut, another door's kind and the planted row. Counted by reading; OWED: observed at the close.
FLOOR_ASSERTIONS=1260
[ "$((n + ${n_skip:-0}))" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent; look for a block stranded past an exit or a return"; st=1; }

[ "$st" = 0 ] && echo "PASS ($n assertions)"
exit "$st"
