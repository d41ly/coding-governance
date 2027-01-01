#!/usr/bin/env bash
# check-brief-recorded.test.sh - arms for the brief-recorded history leg. TOOL-aHoistedPass-7.
#
# EVERY ARM DRIVES A REAL FIXTURE REPOSITORY with real commits, because the whole subject of the leg
# is what a COMMIT carries and a fixture that fakes the history proves nothing about a check that
# reads it. The arms that matter are a matched pair: the same build, once with the brief row at the
# build commit and once without. An arm for the refusal alone would not distinguish a leg that reds
# correctly from one that reds on everything.
#
# THESE ARMS CARRY THE WHOLE EVIDENTIAL WEIGHT OF THE LEG, and that is a deliberate trade rather than
# an accident. `BRIEF_RECORDED_CUTOFF` is dated at the landing, so the leg grades ZERO units on the
# day it lands: every build that carries brief rows opened before that date, and five units among
# them carry no row at all, so any cutoff old enough to grade the conforming ones is old enough to
# make the leg unlandable. The bar therefore cannot fail because of this leg until the first
# unattended run lands after the cutoff. Three of the arms below are staged failures observed RED
# before the leg landed; they are what stands in for a population.
#
# NO KIT_REL SWEEP IN THIS FILE, DELIBERATELY, and the sibling suite's header says why at length:
# every path below is INSIDE the fixture tree this suite builds with `mkdir -p <prefix>/unattended`, so
# `<prefix>/` here is the FIXTURE's own layout and not gov's install prefix. Sweeping it to a derived
# prefix broke 14 of 19 arms in the sibling, because the `.unattended.conf` heredoc is QUOTED.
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
check_suite_grant "${0##*/}" "the unattended brief-recorded selftest leg"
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "check-brief-recorded.test: not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
case "$KIT_REL" in */*) PFX="${KIT_REL%/*}/" ;; *) PFX="" ;; esac
# TOOL-aRepatriatedFork-46: a kit is named by the name its directory has in THIS install, never
# as a literal segment: this suite's own from where it sits, a sibling's through the resolver,
# which reads the install receipt first. A fixture mirrors that layout by the resolved NAME.
KIT_NAME="${KIT_REL##*/}"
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
_rkd_py=$(resolve_python) || { echo "check-brief-recorded.test: no usable python, so the sibling kits cannot be resolved"; exit 2; }
MT_KIT_DIR=$(resolve_kit_dir "$_rkd_py" memory-tree gen_build_index.py "$HERE") || exit 2
MT_KIT="${MT_KIT_DIR##*/}"
st=0; n=0
LEG="${PFX}${KIT_NAME}/check-brief-recorded.sh"
# The fixture's own driver, beside the fixture's own leg. Derived from LEG rather than spelled, so the
# fixture layout is written in one place.
DRV="${LEG%/*}/unattended.sh"
KIT="$(cd "$(dirname "$0")" && pwd)"
[ -f "$KIT/check-brief-recorded.sh" ] || { echo "FAIL cannot find check-brief-recorded.sh beside this test"; exit 2; }

# The kits a fixture's reads load come from the one helper (TOOL-dRedeemedHarness-1). It is asked once here, over
# a tree thrown away, because every `mkfixture` runs in a subshell: the derived list then reaches each of them,
# and a kit that does not answer stops the suite with its own line instead of redding every arm.
. "$KIT/fixture-kits.sh"
FXK_PRIME=$(mktemp -d) || exit 2
seed_fixture_kits "$FXK_PRIME/${PFX}$KIT_NAME" memory-tree || exit 2
rm -rf "$FXK_PRIME"

same() { n=$((n+1)); if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1 -- got '$2' want '$3'"; st=1; fi }
has()  { n=$((n+1)); case "$2" in *"$3"*) echo "ok   $1" ;; *) echo "FAIL $1 -- output did not carry '$3'"; st=1 ;; esac }
hasnt(){ n=$((n+1)); case "$2" in *"$3"*) echo "FAIL $1 -- output carried '$3' and must not"; st=1 ;; *) echo "ok   $1" ;; esac }

# ---------------------------------------------------------------------------------------------
# THE FIXTURE. One build, one CLOSED unit, one build commit. What varies is the brief row that
# commit carries. The build commit must touch a path OUTSIDE the build folder, the generated indexes
# and the shared records, or `build_commit` correctly declines to call it a build commit at all --
# `<prefix>/product.sh` is that path, and dropping it would make every arm below pass vacuously.
mkfixture() { # mode -> prints the fixture root
  local mode="$1" T
  T=$(mktemp -d) || exit 2
  ( cd "$T" || exit 2
    git init -q .
    git config user.email t@t; git config user.name t; git config commit.gpgsign false
    # BUILT BEFORE ITS RUN (TOOL-aRepatriatedFork-56): an earlier run built the unit, behind the base
    # this run pins, and the in-range commit below is a later one naming it. `prebuilt-far` puts two
    # commits between that build and the base, beyond a cap of one.
    case "$mode" in
      prebuilt|prebuilt-far)
        mkdir -p src; printf 'v1\n' > src/x.txt
        git add -A >/dev/null; git commit -q -m "ARCH-tBrief-1: the first run builds it" --no-verify ;;
    esac
    case "$mode" in
      prebuilt-far)
        printf 'a\n' > filler.txt; git add -A >/dev/null; git commit -q -m "filler one" --no-verify
        printf 'b\n' > filler.txt; git add -A >/dev/null; git commit -q -m "filler two" --no-verify ;;
    esac
    mkdir -p ${PFX}unattended memory/builds/tBrief/spec memory/builds/tBrief/prompts
    cp "$KIT/lib-unattended.sh" ${PFX}${KIT_NAME}/
    cp "$KIT/unattended.sh"     ${PFX}${KIT_NAME}/
    cp "$KIT/check-brief-recorded.sh" "$KIT/brief_row.py" "$KIT/history_store.py" ${PFX}${KIT_NAME}/
    seed_fixture_kits "${PFX}$KIT_NAME" memory-tree || exit 2
    cat > .unattended.conf <<'CONF'
MEMORY_ROOT=memory
BRIEF_RECORDED_CUTOFF="2026-01-01"
GENERATED_INDEXES="memory/LIVE.md:{PFX}{MT_KIT}/gen_build_index.py"
SHARED_RECORDS="memory/DECISIONS.md memory/backlog"
CONF
    sed -i "s#{PFX}#${PFX}#; s#{MT_KIT}#${MT_KIT}#" .unattended.conf   # the quoted heredoc cannot expand either
    cat > memory/builds/tBrief/README.md <<'RM'
---
slug: tBrief
opened: 2026-06-01
ids: ARCH-tBrief-1
---
# tBrief
<!-- gen:build-index -->
<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [ARCH-tBrief-1 — the unit](spec/one.md) | 1 | 2 | CLOSED | rev-1 | 2026-06-01 |
<!-- /gen:build-units -->
<!-- /gen:build-index -->
RM
    git add -A >/dev/null; git commit -q -m "fixture base" --no-verify
    BASE=$(git rev-parse HEAD)
    printf '# tBrief — run state\n<!-- run:generated -->\n<!-- /run:generated -->\n## Run facts\nbase: %s\n## Parked\n' "$BASE" > memory/builds/tBrief/RUN.md
    git add -A >/dev/null; git commit -q -m "run state" --no-verify

    # THE RUN'S PHASE, for the arms TOOL-dPolishedVitrine-14 added. A record carrying base, phase and
    # witness in the grammar the driver writes. Every mode written before that unit falls through
    # this case untouched and grades the phase-less record above, which is the fixture it always
    # graded. `copied` lands a FIRST run and retires it before the unit is built, so the claim the
    # build commit forges is one a retired record already made.
    R=memory/builds/tBrief/RUN.md
    REC='# tBrief — run state\n<!-- run:generated -->\n<!-- /run:generated -->\n## Run facts\nbase: %s\nphase: %s\nwitness: %s\n## Parked\n'
    case "$mode" in
      live|reopened|baseonly|prebuilt|prebuilt-far) printf "$REC" "$BASE" BUILDING "$BASE" > "$R" ;;
      landing|flip)           printf "$REC" "$BASE" LANDING "$BASE" > "$R" ;;
      postrun|misselect)      printf "$REC" "$BASE" LANDED "$BASE" > "$R" ;;
      postrun-aborted|rotated|migrated) printf "$REC" "$BASE" ABORTED "$BASE" > "$R" ;;
      copied)
        printf "$REC" "$BASE" LANDED "$BASE" > "$R"
        git add -A >/dev/null; git commit -q -m "records: the first run landed" --no-verify
        H8=$(git hash-object "$R" | cut -c1-8)
        git mv "$R" "memory/builds/tBrief/RUN.LANDED.$H8.md"
        printf "$REC" "$BASE" BUILDING "$BASE" > "$R" ;;
    esac
    case "$mode" in
      live|reopened|baseonly|landing|flip|postrun|postrun-aborted|rotated|migrated|copied|misselect|prebuilt|prebuilt-far)
        git add -A >/dev/null; git commit -q -m "records: the run's phase" --no-verify ;;
    esac
    # THE WRONG PICK, for round 3's R3-4. Between the first run landing and the second starting, a hand
    # commit names the unit and touches a path outside the record surface, so `build_commit`, which
    # takes the EARLIEST such commit, picks it. The second run's preflight then retires the first
    # record in the same commit that scaffolds the next, with its BASE before the hand commit, so the
    # hand commit is in range and the retired record still makes the finished claim at HEAD.
    case "$mode" in
      misselect)
        mkdir -p docs; printf 'approach notes\n' > docs/notes.md
        git add -A >/dev/null; git commit -q -m "docs: ARCH-tBrief-1 approach notes" --no-verify
        H8=$(git hash-object "$R" | cut -c1-8)
        git mv "$R" "memory/builds/tBrief/RUN.LANDED.$H8.md"
        printf "$REC" "$BASE" BUILDING "$BASE" > "$R"
        git add -A >/dev/null; git commit -q -m "records: a second run, the first one retired" --no-verify ;;
    esac

    # THE MISREAD PICK (TOOL-aPunctualBrief-3): a records commit that names the unit and writes outside the
    # build's folder, all of it under the memory root. `misread-product` writes a product file with it.
    PASS=()
    case "$mode" in
      misread|misread-product)
        printf 'a note on the unit\n' > memory/notes.md
        [ "$mode" = misread ] || printf 'early\n' > ${PFX}early.sh
        git add -A >/dev/null; git commit -q -m "records: ARCH-tBrief-1 is specced" --no-verify
        PASS=(-m "Pass: ARCH-tBrief-1") ;;
    esac

    # THE BUILD PASS. The brief file is written and hashed, then the row is appended to the run-state
    # file, then the product lands -- all in ONE commit, because `--brief` STAGES its row rather than
    # committing it. That is the whole reason this leg anchors on the build commit and not on its
    # first parent.
    printf 'the brief the builder was handed\n' > memory/builds/tBrief/prompts/brief.md
    H=$(git hash-object memory/builds/tBrief/prompts/brief.md | cut -c1-12)
    case "$mode" in
      norow) ;;   # AC1's staged break: the pass records nothing about what it was handed.
      untracked)
        printf '\n2026-06-02T00:00:00Z brief · item ARCH-tBrief-1 · reason %s memory/builds/tBrief/prompts/gone.md\n' "$H" >> memory/builds/tBrief/RUN.md ;;
      emptyreason)
        # THE VACUOUS SELECTOR. The hash comparison is a PREFIX match, so an empty hash is a prefix
        # of every blob there is. Measured with the shape guard staged AWAY, this fixture still reds
        # -- `git ls-tree <commit> -- ""` REFUSES an empty pathspec -- so what the guard buys is that
        # the leg refuses on the term that is wrong instead of inheriting a refusal from git's
        # pathspec parser. The arm asserts the MESSAGE for that reason, and the message is what
        # failed when the guard was removed.
        printf '\n2026-06-02T00:00:00Z brief · item ARCH-tBrief-1 · reason \n' >> memory/builds/tBrief/RUN.md ;;
      dirpath)
        # The row names a DIRECTORY rather than a file. `ls-tree` answers with a TREE sha, which is a
        # perfectly good hex string for a prefix comparison to succeed against by luck. Measured with
        # the type filter staged away, this fixture reds anyway, because that particular tree sha does
        # not happen to share twelve hex with the brief's blob -- which is luck, not a check, and
        # filtering on the entry type is what makes the answer mean "the brief FILE".
        printf '\n2026-06-02T00:00:00Z brief · item ARCH-tBrief-1 · reason %s memory/builds/tBrief/prompts\n' "$H" >> memory/builds/tBrief/RUN.md ;;
      stale)
        # AC3's staged break: the brief is EDITED inside the same commit after the row was written,
        # so the row's twelve hex no longer describe the file it names. No unit in real history
        # exercises this -- measured, all 26 rows join -- which is why it is staged.
        printf '\n2026-06-02T00:00:00Z brief · item ARCH-tBrief-1 · reason %s memory/builds/tBrief/prompts/brief.md\n' "$H" >> memory/builds/tBrief/RUN.md
        printf 'a DIFFERENT brief, swapped under the row\n' > memory/builds/tBrief/prompts/brief.md ;;
      rebrief)
        # THE LAST ROW WINS. An earlier row carrying a dead hash must not red the unit, and must not
        # satisfy it either: the corpus re-briefs, and three real units carry two or three rows each.
        printf '\n2026-06-02T00:00:00Z brief · item ARCH-tBrief-1 · reason 000000000000 memory/builds/tBrief/prompts/brief.md\n' >> memory/builds/tBrief/RUN.md
        printf '\n2026-06-02T01:00:00Z brief · item ARCH-tBrief-1 · reason %s memory/builds/tBrief/prompts/brief.md\n' "$H" >> memory/builds/tBrief/RUN.md ;;
      stale-last)
        # The same two rows in the OTHER order, which is what a bare existential would pass. The
        # newest row is the dead one, and it must RED.
        printf '\n2026-06-02T00:00:00Z brief · item ARCH-tBrief-1 · reason %s memory/builds/tBrief/prompts/brief.md\n' "$H" >> memory/builds/tBrief/RUN.md
        printf '\n2026-06-02T01:00:00Z brief · item ARCH-tBrief-1 · reason 000000000000 memory/builds/tBrief/prompts/brief.md\n' >> memory/builds/tBrief/RUN.md ;;
      # THE POST-RUN MODES RECORD NO BRIEF, every one of them: a unit built by hand after its run
      # is exactly the shape the owner ruled out of this leg, and the modes that must still RED
      # need the missing row to have something to red on.
      live|landing|postrun|postrun-aborted|rotated|migrated|misselect|prebuilt|prebuilt-far) ;;
      # THE LATE ROWS are written after this commit, below; `late-moved` swaps the brief its row describes.
      late|late-after) ;;
      late-moved) printf 'a DIFFERENT brief\n' > memory/builds/tBrief/prompts/brief.md ;;
      # THE BOUNDARY: the build commit is the one that writes the terminal phase.
      flip) printf "$REC" "$BASE" LANDED "$BASE" > "$R" ;;
      # THE FORGERY, two ways. The build commit claims the run finished and the next commit makes it
      # live again; `copied` forges a claim a record retired BEFORE the build commit already made.
      reopened|copied) printf "$REC" "$BASE" LANDED "$BASE" > "$R" ;;
      # A record carrying a base and nothing else, and a base that spells a terminal phase. With no
      # terminator on the claim, that base is what a phase read returns.
      baseonly) printf '## Run facts\nbase: LANDED\n' > "$R" ;;
      *)
        printf '\n2026-06-02T00:00:00Z brief · item ARCH-tBrief-1 · reason %s memory/builds/tBrief/prompts/brief.md\n' "$H" >> memory/builds/tBrief/RUN.md ;;
    esac
    printf 'the product\n' > ${PFX}product.sh
    printf 'regenerated index\n' > memory/LIVE.md
    git add -A >/dev/null; git commit -q -m "ARCH-tBrief-1: build the thing" ${PASS[@]+"${PASS[@]}"} --no-verify

    # AFTER THE BUILD COMMIT. The forgeries put the run back to live, which no driver verb does; the
    # rotation retires the finished record the way `--preflight` does, by renaming it to the name
    # its own phase and blob derive, and starts a second run in the same commit.
    case "$mode" in
      late|late-after|late-moved)
        AT=2026-06-02T00:00:00Z; [ "$mode" != late-after ] || AT=2999-01-01T00:00:00Z
        printf '\n%s brief · item ARCH-tBrief-1 · reason %s memory/builds/tBrief/prompts/brief.md\n' "$AT" "$H" >> "$R"
        git add -A >/dev/null; git commit -q -m "records: the brief row the pass left out" --no-verify ;;
      reopened|copied|baseonly)
        printf "$REC" "$BASE" BUILDING "$BASE" > "$R"
        git add -A >/dev/null; git commit -q -m "records: the run is live again" --no-verify ;;
      rotated)
        H8=$(git hash-object "$R" | cut -c1-8)
        git mv "$R" "memory/builds/tBrief/RUN.ABORTED.$H8.md"
        printf "$REC" "$BASE" RUNNING "$BASE" > "$R"
        git add -A >/dev/null; git commit -q -m "records: a second run, the first one retired" --no-verify ;;
      migrated)
        # The shape a kit migration gave six real aborted records: a fact ADDED to a finished record,
        # which moves its bytes and none of its claim.
        sed -i 's/^phase: ABORTED$/phase: ABORTED\nhalt-code: scope-approval-needed/' "$R"
        git add -A >/dev/null; git commit -q -m "records: migrate a halt code onto the finished record" --no-verify ;;
    esac
  ) >/dev/null 2>&1
  printf '%s' "$T"
}

# ---- AC1, THE PASSING CASE FIRST. A refusal with no observed passing case is a gate that cannot be
# ---- satisfied, and it is the arm most often missing.
T=$(mkfixture ok)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "brief recorded at the build commit: the leg is green" "$rc" "0"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${st:-0}" = 0 ] && echo "PASS (${n:-1} assertions)" || echo "FAIL (${n:-1} assertions)"; [ "${st:-0}" = 0 ] && exit 0; exit 1; fi
has  "brief recorded: the unit was GRADED, not skipped" "$o" "graded 1 closed unit"
hasnt "brief recorded: nothing is reported as a violation" "$o" "FAILED"
rm -rf "$T"

# ---- AC1, THE FAILING CASE, OBSERVED. This is the arm the whole leg exists for, and until it has
# ---- been seen RED the leg is an assertion about nothing.
T=$(mkfixture norow)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "no brief row at the build commit: the leg REDS" "$rc" "1"
has  "no brief row: the message names the unit" "$o" "ARCH-tBrief-1"
has  "no brief row: the message names the build commit" "$o" "BUILT at"
has  "no brief row: the unit was graded, not skipped" "$o" "graded 1 closed unit"
rm -rf "$T"

# ---- AC3: the brief was EDITED inside the build commit and no re-brief row recorded it. Staged,
# ---- because no unit in real history exercises it -- all 26 tracked rows join their blobs.
T=$(mkfixture stale)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "hash no longer joins: the leg REDS" "$rc" "1"
has  "stale hash: the ROW's twelve hex are named" "$o" "carries hash"
has  "stale hash: the BLOB's id is named beside it" "$o" "blob at the same commit is"
rm -rf "$T"

# ---- The row names a path that is not tracked at that commit. A row recording that a brief existed
# ---- and joining to nothing is the same defect one step earlier.
T=$(mkfixture untracked)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "row names an untracked path: the leg REDS" "$rc" "1"
has  "untracked path: the message says it joins to nothing" "$o" "joins to nothing"
rm -rf "$T"

# ---- THE VACUOUS SELECTOR, both shapes, and what these two arms actually demonstrate is stated
# ---- rather than assumed. Both fixtures were run against the leg with its guards STAGED AWAY: both
# ---- still redded, one because git refuses an empty pathspec and one because a tree sha happened not
# ---- to share twelve hex with a blob. So neither guard closed an open green. What they buy is that
# ---- the refusal comes from the term that is wrong, on this leg's own message, instead of from a
# ---- neighbouring tool's error and a coincidence -- which is why the message assertion below is the
# ---- one that failed when the guard was removed, and the exit-status assertion was not.
T=$(mkfixture emptyreason)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "empty reason field: REDS rather than matching every blob there is" "$rc" "1"
has  "empty reason: the message says what the comparison would have done" "$o" "match every blob"
rm -rf "$T"
T=$(mkfixture dirpath)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "row names a directory: REDS rather than comparing against a tree sha" "$rc" "1"
rm -rf "$T"

# ---- THE QUANTIFIER, both directions, and one arm alone would decide neither. A stale FIRST row must
# ---- not red a re-briefed unit; a stale LAST row must not be rescued by a live earlier one, which is
# ---- exactly what a bare existential would do.
T=$(mkfixture rebrief)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "re-briefed, newest row joins: green" "$rc" "0"
rm -rf "$T"
T=$(mkfixture stale-last)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "re-briefed, newest row is DEAD: REDS rather than being rescued by the older one" "$rc" "1"
rm -rf "$T"

# ---- AC5: the cutoff, both directions. Blank ANNOUNCES rather than passing silently; malformed is a
# ---- REFUSAL, because a cutoff nothing can compare grades every build or none.
T=$(mkfixture norow)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "cutoff control: the fixture REDS before the cutoff is touched" "$rc" "1"
( cd "$T" && sed -i 's/^BRIEF_RECORDED_CUTOFF=.*/BRIEF_RECORDED_CUTOFF=""/' .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "cutoff BLANK: exits 0 over a tree that would otherwise RED" "$rc" "0"
has  "cutoff BLANK: the skip ANNOUNCES itself and names the key" "$o" "BRIEF_RECORDED_CUTOFF"
( cd "$T" && sed -i 's/^BRIEF_RECORDED_CUTOFF=.*/BRIEF_RECORDED_CUTOFF="last tuesday"/' .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "cutoff MALFORMED: refuses rather than grading everything or nothing" "$rc" "2"
has  "cutoff MALFORMED: the refusal names the value" "$o" "last tuesday"
# The grandfathering direction: a build OPENED before the cutoff is skipped and COUNTED.
( cd "$T" && sed -i 's/^BRIEF_RECORDED_CUTOFF=.*/BRIEF_RECORDED_CUTOFF="2026-12-01"/' .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "cutoff AFTER the build opened: grandfathered, exits 0" "$rc" "0"
has  "cutoff AFTER: the skipped build is COUNTED, not silent" "$o" "1 build(s) skipped by the"
rm -rf "$T"

# ---- AC6: THE DEAD PROBE. When the driver no longer spells the row grammar, every unit would red for
# ---- a row nothing can write any more. That is a corpus of false accusations wearing a finding's
# ---- clothes, and the leg must refuse INSTEAD of reporting any of them. Staged on the conforming
# ---- fixture, so the only thing that changed is the grammar.
T=$(mkfixture ok)
( cd "$T" && sed -i 's/brief · item/brief-item/g' ${PFX}${KIT_NAME}/unattended.sh )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "driver grammar gone: exits 2 rather than accusing every unit" "$rc" "2"
has  "driver grammar gone: it says DEAD PROBE" "$o" "DEAD PROBE"
hasnt "driver grammar gone: it printed no violation and no liveness line" "$o" "graded"
rm -rf "$T"

# ---- AC4: THE LIVENESS LINE. Four counts, every one of them present, and `graded` minus
# ---- `unbuilt-in-range` is what proves term 1 actually ran -- `graded` alone increments before the
# ---- build-commit selection, so a unit graded by nothing still counts as graded.
T=$(mkfixture ok)
o=$(cd "$T" && bash "$LEG" 2>&1)
has   "liveness: the graded population is named" "$o" "graded 1 closed unit"
has   "liveness: the cutoff population is named" "$o" "skipped by the"
has   "liveness: the no-BASE population is named" "$o" "with no pinned run BASE"
has   "liveness: the unbuilt population is named" "$o" "0 unit(s) unbuilt-in-range"
has   "liveness: the post-run population is named, at zero" "$o" "0 unit(s) built after their run finished"
has   "liveness: the unborne-claim population is named, at zero" "$o" "0 unit(s) built under a finished claim"
has   "liveness: the exclusion set is printed beside the counts" "$o" "the record surface excluded from build-commit selection was"
hasnt "liveness: it never claims a bare 'clean'" "$o" "clean"
rm -rf "$T"

# ---- THE HOSTILE CONF. `$CONF` is a TRACKED file the graded run commits, so a leg that SOURCES it
# ---- lets its own subject end or hijack it. Both shapes were reproduced against the sibling leg
# ---- before its import was hardened: `exit 0` gave rc 0 with zero output, byte-indistinguishable
# ---- from a clean tree, and `trap` was worse -- the leg PRINTED its own FAILED line and exited 0.
# ---- This block was copied from that leg with its allow-list narrowed, so the arms come too.
T=$(mkfixture norow)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "hostile-conf control: the fixture reds BEFORE the conf is touched" "$rc" "1"
( cd "$T" && printf '\nexit 0\n' >> .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
n=$((n+1)); [ "$rc" != 0 ] && echo "ok   hostile conf: an appended \`exit 0\` cannot end the leg at 0" || { echo "FAIL an appended exit 0 ended the leg at 0 -- the subject silenced its own gate"; st=1; }
rm -rf "$T"
T=$(mkfixture norow)
( cd "$T" && printf "\ntrap 'exit 0' EXIT\n" >> .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
n=$((n+1)); [ "$rc" != 0 ] && echo "ok   hostile conf: an appended EXIT trap cannot force rc 0" || { echo "FAIL an appended EXIT trap forced rc 0 -- the worse shape, where the leg prints FAILED and exits green"; st=1; }
# THE VECTOR THE SPLICE MISSED. This leg sets DRIVER above its import, exactly as the sibling does,
# and the sibling's blanket uppercase assignment let one tracked conf line redirect that path.
( cd "$T" && printf '\nDRIVER="'"${PFX}${KIT_NAME}/evil.sh"'"\n' >> .unattended.conf )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
hasnt "hostile conf: DRIVER is not assignable from the conf" "$o" "evil.sh"
rm -rf "$T"

# ---- AN UNCOMMITTED EDIT MUST NOT CHANGE THE VERDICT. Every read in this leg comes from the graded
# ---- commit; the sibling met the working-tree version of this as a closing-review blocker at three
# ---- separate reads, so the class is asserted here rather than inherited on trust.
T=$(mkfixture norow)
( cd "$T" && sed -i 's/ CLOSED / OPEN /' memory/builds/tBrief/README.md \
    && sed -i 's/^opened: .*/opened: 2020-01-01/' memory/builds/tBrief/README.md )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "uncommitted README edits do not exempt the unit" "$rc" "1"
has  "uncommitted README edits: still graded from the commit" "$o" "graded 1 closed unit"
# The INDEX mutation, which a content edit cannot reach: the selector that decides which builds are
# read at all was the sibling's round-2 blocker, and `git rm --cached` is the only staging for it.
( cd "$T" && git checkout -q -- memory/builds/tBrief/README.md && git rm -q --cached memory/builds/tBrief/README.md >/dev/null )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "an UNCOMMITTED index removal does not drop the build" "$rc" "1"
rm -rf "$T"

# ---- A BUILD WITH NO PINNED RUN BASE IS COUNTED, never silently skipped. The brief row lives in the
# ---- run-state file, so a build with no readable one cannot be graded -- and a build that cannot be
# ---- graded must not print what a build that graded clean prints.
T=$(mkfixture ok)
( cd "$T" && sed -i 's/^base: .*/base: not-a-sha/' memory/builds/tBrief/RUN.md \
    && git add -A >/dev/null && git commit -q -m 'break the base' --no-verify )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same "unusable run BASE: exits 0" "$rc" "0"
has  "unusable run BASE: the build is COUNTED as ungradeable" "$o" "1 build(s) with no pinned run BASE"
has  "unusable run BASE: and nothing was graded" "$o" "graded 0 closed unit"
rm -rf "$T"

# ---- THE SUBJECT CACHE MUST BE COMPLETE, and a truncated one must REFUSE rather than grade.
# ---- TOOL-aQuenchedHarness-13. The cache is what makes this leg affordable: without it every unit
# ---- re-walks the in-range history reading one subject per commit, measured at 1760 s on main tip
# ---- against a 900 s ceiling. With it, 255 s and byte-identical output.
# ---- The DANGEROUS failure is not slowness, it is a cache that reads SHORT: it then answers "no
# ---- such commit" for every id, every unit grades unbuilt-in-range, and the leg exits 0 with a
# ---- clean bill it never earned. The size assertion is what makes that impossible, so it is armed
# ---- here rather than trusted. The break is staged into a COPY of the leg beside a copy of the
# ---- library, because the leg refuses to run without one.
T=$(mkfixture ok)
D="$T/.brk"; mkdir -p "$D"
# FROM `$KIT`, NOT `$LEG`. `$LEG` is relative to the cwd, so this copied whatever leg the invoking
# shell happened to sit beside - the repo's own from the root, nothing at all from anywhere else - and
# a suite run against a staged COPY of the kit graded the wrong leg here. Found by exactly such a run.
cp "$KIT/check-brief-recorded.sh" "$KIT/lib-unattended.sh" "$KIT/unattended.sh" "$D/" 2>/dev/null
# `#` as the delimiter, because the thing being inserted IS a pipe. The first spelling used `|`
# and `&`, which re-inserts the match and produced `2>/dev/null head -5 |` - making `head` an
# argument to `git log` rather than a stage after it. The fixture guard below is what catches that.
# TRUNCATE BY EXACTLY ONE COMMIT, not to a fixed count. The first spelling used `head -5`, and the
# fixture's history is shorter than five - so it truncated NOTHING, the cache matched history, the
# leg exited 0 and this arm asserted a refusal that had no reason to happen. `head -n -1` drops the
# last line whatever the length, which is also the sharper test: off-by-one is the realistic way a
# cache reads short, and it must refuse just as loudly as an empty one.
# THE FEED IS THE SEAM NOW (TOOL-aWindowedPass-2): the cache reads `read_attribution_tokens HEAD`, and
# the `| tr -c` this arm used to cut sits in the library, so editing the leg for it matched nothing and
# the arm asserted a refusal that could not happen. The edit is asserted as well as its effect.
sed -i 's#done < <(read_attribution_tokens HEAD)#done < <(read_attribution_tokens HEAD | head -n -1)#' "$D/$(basename "$LEG")"
n=$((n+1)); grep -q 'read_attribution_tokens HEAD | head -n -1' "$D/$(basename "$LEG")" \
  || { echo "FAIL fixture no-op: the subject-cache feed was not truncated, so the refusal below has no cause"; st=1; }
# THE GUARD ASSERTS THE EFFECT, not the edit. Checking that the text was inserted is what let the
# no-op through: the pipeline was patched and changed nothing. Two commits are what make a
# one-line truncation observable.
_nc=$(cd "$T" && git rev-list --count HEAD 2>/dev/null || echo 0)
n=$((n+1)); [ "${_nc:-0}" -ge 2 ] || { echo "FAIL fixture no-op: history is $_nc commit(s), so dropping one leaves nothing to detect"; st=1; }
o=$(cd "$T" && bash "$D/$(basename "$LEG")" 2>&1); rc=$?
same "a truncated subject cache REFUSES" "$rc" "2"
has  "a truncated subject cache names the shortfall" "$o" "so the build-commit walk below would miss commits and report every unit unbuilt-in-range"
rm -rf "$T"

# =============================================================================================
# ONLY A UNIT BUILT DURING A RUN IS GRADED. TOOL-dPolishedVitrine-14, owner ruling 2026-09-13.
# Every fixture below records NO brief, so each verdict is decided by the phase the run-state
# record carried at the build commit and by nothing else. Each was observed against the leg as it
# stood before the unit, and the build journal records what each one did there.
# =============================================================================================

# ---- THE RULING'S CASE. The run LANDED, then the unit was built by hand. Announced by id and
# ---- reason, counted, and not graded.
T=$(mkfixture postrun)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "built after the run LANDED: exits 0 with no brief recorded" "$rc" "0"
has   "post-run: the skip ANNOUNCES itself and names the unit" "$o" "NOT GRADED — ARCH-tBrief-1"
has   "post-run: it names the phase the record carried at the build commit" "$o" "read LANDED"
has   "post-run: it says why no brief was owed" "$o" "built outside any run"
has   "post-run: it names the record that still makes the claim at HEAD" "$o" "memory/builds/tBrief/RUN.md still makes that claim at HEAD"
has   "post-run: the population is COUNTED on the liveness line" "$o" "1 unit(s) built after their run finished, not graded"
hasnt "post-run: nothing is reported as a violation" "$o" "FAILED"
rm -rf "$T"

# ---- THE OTHER TERMINAL PHASE, and the set is the DRIVER'S. Staging ABORTED out of the fixture's
# ---- driver must turn the same history RED, which is what shows the leg reads the set rather than
# ---- spelling it. The guard is the effect: if the driver ever spells the line differently the sed
# ---- changes nothing, the fixture stays green, and the assertion that it reds is what fails.
T=$(mkfixture postrun-aborted)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "built after the run ABORTED: exits 0" "$rc" "0"
has   "post-abort: announced, naming the phase" "$o" "read ABORTED"
( cd "$T" && sed -i 's/^PHASES_TERMINAL="LANDED ABORTED"$/PHASES_TERMINAL="LANDED"/' "$DRV" )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "ABORTED staged out of the driver's terminal set: the same history REDS" "$rc" "1"
has   "terminal set staged: graded, and redded for the missing row" "$o" "NO brief row"
( cd "$T" && sed -i '/^PHASES_TERMINAL=/d' "$DRV" )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "driver declares no terminal set: REFUSES rather than grading every unit as live" "$rc" "2"
has   "no terminal set: it says DEAD PROBE and names the declaration" "$o" "DEAD PROBE — the driver's PHASES_TERMINAL"
hasnt "no terminal set: it printed no liveness line" "$o" "graded"
( cd "$T" && printf 'PHASES_TERMINAL="LANDED aborted"\n' >> "$DRV" )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "a terminal set carrying a non-token: REFUSES" "$rc" "2"
rm -rf "$T"

# ---- BUILT DURING THE RUN, with no brief: still RED, exactly as before this unit, and nothing is
# ---- announced about a finished run because none was claimed.
T=$(mkfixture live)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "built while the record read BUILDING, no brief: REDS" "$rc" "1"
has   "during the run: the ordinary violation" "$o" "NO brief row"
hasnt "during the run: no post-run skip" "$o" "NOT GRADED"
hasnt "during the run: no unborne-claim notice" "$o" "GRADED ANYWAY"
has   "during the run: the post-run count stays zero" "$o" "0 unit(s) built after their run finished"
rm -rf "$T"

# ---- THE BOUNDARY, from both sides. LANDING is the last live phase, so a unit built under it is
# ---- graded; the commit that WRITES the terminal phase is the first one outside the run, because
# ---- `--landed`'s witness is already on the remote and that commit's code is not in it.
T=$(mkfixture landing)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "boundary: built while the record read LANDING, no brief: REDS" "$rc" "1"
hasnt "boundary LANDING: no post-run skip" "$o" "NOT GRADED"
rm -rf "$T"
T=$(mkfixture flip)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "boundary: the build commit itself writes LANDED: exits 0" "$rc" "0"
has   "boundary flip: announced and not graded" "$o" "NOT GRADED — ARCH-tBrief-1"
rm -rf "$T"

# ---- A RETIRED RECORD STILL MAKES ITS CLAIM. The unit was built under an ABORTED record that a
# ---- second run's preflight then retired, so HEAD's run-state file is a different, live record.
# ---- The retired one did not exist at the build commit and still carries the claim.
T=$(mkfixture rotated)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "built after an ABORTED run a later run retired: exits 0" "$rc" "0"
has   "rotated: announced and not graded" "$o" "NOT GRADED — ARCH-tBrief-1"
has   "rotated: the retired record is what still makes the claim" "$o" "RUN.ABORTED."
rm -rf "$T"

# ---- THE WRONG PICK. Round 3's R3-4 of build dPolishedVitrine. `build_commit` takes the EARLIEST
# ---- commit that names the id and touches a path outside the record surface, and a hand commit made
# ---- between two runs qualifies. At that commit the record reads the FIRST run's LANDED, and the
# ---- second run's preflight retired that record afterwards, so HEAD still bears the claim out and the
# ---- leg used to skip a unit built during the SECOND run, which was live. The skip is honoured only
# ---- when no later commit the same predicate accepts was made while a run was live.
T=$(mkfixture misselect)
n=$((n+1)); [ "$(cd "$T" && git log --format=%s | grep -c '^docs: ARCH-tBrief-1 approach notes$')" = 1 ] \
  && [ "$(cd "$T" && git show --pretty=format: --name-only HEAD~1 | grep -c '^memory/builds/tBrief/RUN\.LANDED\.')" = 1 ] \
  && echo "ok   misselect: the fixture carries the id-naming hand commit and the retirement after it" \
  || { echo "FAIL fixture no-op: the misselect history did not land, so this arm would test nothing"; st=1; }
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "misselect: a unit built in a live run behind an id-naming hand commit REDS" "$rc" "1"
has   "misselect: graded, and redded for the missing row" "$o" "NO brief row"
hasnt "misselect: never skipped as built after its run finished" "$o" "NOT GRADED"
has   "misselect: it names the later commit it graded at, and why" "$o" "GRADED AT A LATER COMMIT — ARCH-tBrief-1"
has   "misselect: the population is COUNTED" "$o" "1 unit(s) whose earliest commit fell after their run finished"
rm -rf "$T"

# ---- THE CLAIM, NOT THE BYTES. A finished record edited after it finished, the way a kit migration
# ---- edited six real ones, still bears out the claim the build commit read. A byte comparison would
# ---- announce a forgery here; measured on the real tree, it would have done so for 17 of 25 units.
T=$(mkfixture migrated)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
n=$((n+1)); [ "$(cd "$T" && git show HEAD:memory/builds/tBrief/RUN.md | grep -c '^halt-code:')" = 1 ] \
  && echo "ok   migrated: the fixture's record really was edited after it finished" \
  || { echo "FAIL fixture no-op: the migration edit did not land, so this arm would test nothing"; st=1; }
same  "a finished record migrated after the build commit: exits 0" "$rc" "0"
has   "migrated: still announced and not graded" "$o" "NOT GRADED — ARCH-tBrief-1"
rm -rf "$T"

# ---- THE FORGERY, both shapes. A finished claim nothing at HEAD bears out is ANNOUNCED and the unit
# ---- is graded as though its run were live. `reopened` takes the claim back one commit later;
# ---- `copied` forges the claim of a record retired BEFORE the build commit, which HEAD does carry,
# ---- so only the absence test separates it from `rotated` above.
T=$(mkfixture reopened)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "finished at the build commit, live again after it: REDS" "$rc" "1"
has   "reopened: announced as graded anyway, naming the unit" "$o" "GRADED ANYWAY — ARCH-tBrief-1"
has   "reopened: graded, and redded for the missing row" "$o" "NO brief row"
has   "reopened: the population is COUNTED" "$o" "1 unit(s) built under a finished claim HEAD does not bear out, graded"
hasnt "reopened: not skipped" "$o" "NOT GRADED"
rm -rf "$T"
T=$(mkfixture copied)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "a claim copied from a record retired BEFORE the build commit: REDS" "$rc" "1"
has   "copied: announced as graded anyway" "$o" "GRADED ANYWAY — ARCH-tBrief-1"
rm -rf "$T"

# ---- THE CLAIM'S TERMINATOR. A record carrying a base and nothing else, whose base spells a terminal
# ---- phase. Graded as an ordinary live unit; with the terminator gone the phase read returns the base
# ---- and the leg announces a finished run nobody claimed.
T=$(mkfixture baseonly)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "a base-only record at the build commit: graded as live, REDS" "$rc" "1"
hasnt "base-only: the base is never read as a phase" "$o" "GRADED ANYWAY"
hasnt "base-only: and never skips the unit" "$o" "NOT GRADED"
rm -rf "$T"

# ---- THE WAIVER REGISTRY (TOOL-aRepatriatedFork-51), a matched pair plus the uncommitted control.
# ---- A committed row waives a real violation and is COUNTED; the same row over a conforming unit is
# ---- stale and REDS; a row only in the working tree waives nothing, because the leg reads HEAD.
write_waiver() { # fixture root · commit? -> writes the one-row registry naming the fixture's unit
  ( cd "$1" && mkdir -p memory/project \
    && printf 'ARCH-tBrief-1\t1\tabcdef12\tseeded\n' > memory/project/brief-recorded-waiver.txt \
    && if [ "$2" = commit ]; then git add -A >/dev/null && git commit -q -m "records: waive" --no-verify; fi ) >/dev/null 2>&1
}
T=$(mkfixture norow); write_waiver "$T" commit
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "a committed waiver over a missing brief row: green" "$rc" "0"
has   "waived: the waiver is COUNTED, naming the unit" "$o" "1 violation(s) waived by memory/project/brief-recorded-waiver.txt: ARCH-tBrief-1"
hasnt "waived: nothing is reported as a violation" "$o" "FAILED"
rm -rf "$T"
T=$(mkfixture ok); write_waiver "$T" commit
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "a waiver over a conforming unit: REDS as stale" "$rc" "1"
has   "stale waiver: the message names the unit" "$o" "a stale exemption widens the surface it was written to narrow: ARCH-tBrief-1"
rm -rf "$T"
T=$(mkfixture norow); write_waiver "$T" worktree
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "an uncommitted waiver: still REDS" "$rc" "1"
has   "uncommitted waiver: nothing is waived" "$o" "0 violation(s) waived"
rm -rf "$T"

# ---- WHAT HISTORY SETTLES (TOOL-aPunctualBrief-3). A row written by the build commit and committed after it
# ---- settles its unit, and so does a good pass commit behind a records pick. Each has its twins one edit
# ---- away, which must red: no row, a row stamped afterwards, a brief that moved, and a pick that wrote
# ---- product. Staged red by reading every answer as `stands`, then every one as `late`.
# >>> settle-arms
T=$(mkfixture late)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "a late row: the unit is settled and the leg is green" "$rc" "0"
has   "a late row: the summary counts it" "$o" " · 1 unit(s) settled by a late row · 0 unit(s) graded at their own pass commit · "
has   "a late row: one line names the unit" "$o" "SETTLED BY A LATE ROW — written by the build commit and committed after it: ARCH-tBrief-1"
# ...and an exception row over it is stale, with what to do about it
write_waiver "$T" commit
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "a late row under an exception: REDS as stale" "$rc" "1"
has   "a late row under an exception: nothing is waived" "$o" "0 violation(s) waived"
has   "a late row under an exception: the unit is named, and its row is to be deleted" "$o" \
      "narrow: ARCH-tBrief-1"$'\n'"  delete each named row from memory/project/brief-recorded-waiver.txt"
rm -rf "$T"
T=$(mkfixture misread)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "a records pick with a good pass commit: green" "$rc" "0"
has   "a records pick: the summary counts it" "$o" " · 0 unit(s) settled by a late row · 1 unit(s) graded at their own pass commit · "
has   "a records pick: its line names both commits, each short" "$o" "GRADED AT ITS PASS COMMIT — ARCH-tBrief-1: the earliest commit naming it, $(git -C "$T" rev-parse --short HEAD^), carries no Pass: trailer and wrote only under the memory root; $(git -C "$T" rev-parse --short HEAD) carries Pass: ARCH-tBrief-1 and a usable row"
rm -rf "$T"
for m in norow late-after late-moved misread-product; do
  T=$(mkfixture "$m")
  o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
  same "$m: history settles nothing and the leg REDS" "$rc" "1"
  has  "$m: the ordinary violation is the one printed" "$o" "ARCH-tBrief-1 — BUILT at"
  rm -rf "$T"
done

# ---- A SETTLE CALL THAT DID NOT ANSWER IS NO VERDICT. The stub beside the leg fails, answers a line too few,
# ---- a line too many or another unit's; each is exit 2 with no violation and no pass printed. Over a
# ---- conforming tree the failing stub is never started.
T=$(mkfixture norow); ROW="$T/${LEG%/*}/brief_row.py"
for how in "fails|sys.exit(2)|settle exited 2" \
           "answers a line too few|pass|did not answer the 1 violation(s)" \
           "answers a line too many|print(line * 2)|did not answer the 1 violation(s)" \
           "answers for another unit|print(line.replace('tBrief-1', 'tBrief-2'))|did not answer the 1 violation(s)"; do
  IFS='|' read -r h_n h_py h_why <<<"$how"
  printf 'import sys\nunit, _, _, sha = sys.stdin.read().split("\\t")\nline = f"late\\t{unit}\\t{sha}"\n%s\n' "$h_py" > "$ROW"
  o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
  same "a settle that $h_n: exit code" "$rc" "2"
  has  "a settle that $h_n: the reason" "$o" "$h_why"
done
rm -f "$ROW"
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "no brief_row.py beside the leg: exit code" "$rc" "2"
has   "no brief_row.py beside the leg: the reason" "$o" "no brief_row.py beside this script"
rm -rf "$T"
T=$(mkfixture ok)
printf 'import pathlib, sys\npathlib.Path("started").touch()\nsys.exit(2)\n' > "$T/${LEG%/*}/brief_row.py"
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "no violation: settle is never started, and the leg is green" "$rc $([ -e "$T/started" ] && echo started)" "0 "
rm -rf "$T"
# <<< settle-arms

# ---- BUILT BEFORE ITS RUN (TOOL-aRepatriatedFork-56). A commit naming the unit behind the run's base
# ---- means an earlier run built it; the in-range commit with no brief is a later one, not graded.
T=$(mkfixture prebuilt)
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "built before its run, repaired in range with no brief: GREEN" "$rc" "0"
has   "built before its run: the line names it" "$o" "ARCH-tBrief-1 was built before its run"
has   "built before its run: the summary counts it" "$o" "1 unit(s) built before their run, not graded"
rm -rf "$T"
# ...and a probe that reaches its cap answers nothing, so the unit is graded and reds.
T=$(mkfixture prebuilt-far)
( cd "$T" && printf 'PASS_ORDER_PREANCHOR_CAP="1"\n' >> .unattended.conf && git add -A >/dev/null && git commit -q -m "cap one" --no-verify )
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "a truncated probe: the unit is graded and REDS" "$rc" "1"
has   "a truncated probe: the ordinary violation" "$o" "NO brief row"
hasnt "a truncated probe: no built-before-its-run skip" "$o" "built before its run"
rm -rf "$T"

# ---- RANGE MODE (TOOL-dUnstuckLanding-17 S2/S4, AC3). A CLOSED unit already on the tip the remote
# ---- advertises was graded when it landed, so a closing run grades only what it adds. The fixture is
# ---- a clone of a bare origin whose tip carries ARCH-tBR-1 built with NO brief row, and the unpushed
# ---- run adds ARCH-tBR-2 built with one. `write_br_build <n> <row|norow>` makes unit n's build commit.
write_br_build() { # unit number · row|norow -> one build commit for that unit, with or without its brief row
  printf 'the brief for unit %s\n' "$1" > memory/builds/tBR/prompts/b$1.md
  if [ "$2" = row ]; then
    printf '\n2026-06-02T00:00:00Z brief · item ARCH-tBR-%s · reason %s memory/builds/tBR/prompts/b%s.md\n' \
      "$1" "$(git hash-object memory/builds/tBR/prompts/b$1.md | cut -c1-12)" "$1" >> memory/builds/tBR/RUN.md
  fi
  printf 'product %s\n' "$1" > ${PFX}p$1.sh
  git add -A >/dev/null; git commit -q -m "ARCH-tBR-$1: build the thing" --no-verify
}
seed_brange_fixture() { # [row|norow] -> prints the fixture root; the clone is <root>/work, its origin <root>/origin.git
  local T U1="${1:-norow}"
  T=$(mktemp -d) || exit 2
  ( cd "$T" || exit 2
    git init -q --bare origin.git
    git --git-dir=origin.git symbolic-ref HEAD refs/heads/main
    git init -q work && cd work || exit 2
    git config user.email t@t; git config user.name t; git config commit.gpgsign false
    git checkout -q -b main
    mkdir -p ${PFX}${KIT_NAME} memory/builds/tBR/spec memory/builds/tBR/prompts
    cp "$KIT/lib-unattended.sh" "$KIT/unattended.sh" "$KIT/check-brief-recorded.sh" "$KIT/commit_trailers.py" \
       "$KIT/brief_row.py" "$KIT/history_store.py" ${PFX}${KIT_NAME}/
    printf 'MEMORY_ROOT=memory\nBRIEF_RECORDED_CUTOFF="2026-01-01"\nSHARED_RECORDS="memory/DECISIONS.md memory/backlog"\n' > .unattended.conf
    { printf -- '---\nslug: tBR\nnode: t\nopened: 2026-06-01\nstreams: tooling\nroster: ARCH\nids: ARCH-tBR-1\n---\n# tBR\n'
      printf '<!-- gen:build-index -->\n<!-- gen:build-units -->\n| Unit | Order | Tier | Status | Rev | Last change |\n|---|---|---|---|---|---|\n'
      for u in 1 2 3; do printf '| [ARCH-tBR-%s — unit](spec/s%s.md) | %s | 2 | CLOSED | rev-1 | 2026-06-01 |\n' "$u" "$u" "$u"; done
      printf '<!-- /gen:build-units -->\n<!-- /gen:build-index -->\n'; } > memory/builds/tBR/README.md
    git add -A >/dev/null; git commit -q -m "fixture base" --no-verify
    printf '# tBR — run state\n<!-- run:generated -->\n<!-- /run:generated -->\n## Run facts\nbase: %s\n## Parked\n' "$(git rev-parse HEAD)" > memory/builds/tBR/RUN.md
    git add -A >/dev/null; git commit -q -m "run state" --no-verify
    write_br_build 1 "$U1"
    git remote add origin ../origin.git; git push -q origin main
    write_br_build 2 row
  ) >/dev/null 2>&1
  printf '%s' "$T"
}
T=$(seed_brange_fixture)
RG_TIP=$(git -C "$T/work" rev-parse origin/main)
o=$(cd "$T/work" && bash "$LEG" 2>&1); rc=$?
same  "range: a briefless unit on the advertised tip is not re-graded, exit code" "$rc" "0"
has   "range: the summary names the mode and the tip" "$o" "range ${RG_TIP:0:8}.."
hasnt "range: the pushed unit is not named" "$o" "ARCH-tBR-1 — BUILT at"
# ...an UNPUSHED CLOSED unit with no row is graded and named, and the pushed one still is not
( cd "$T/work" && write_br_build 3 norow ) >/dev/null 2>&1
o=$(cd "$T/work" && bash "$LEG" 2>&1); rc=$?
same  "range: an unpushed briefless unit reds, exit code" "$rc" "1"
has   "range: the unpushed unit is named" "$o" "ARCH-tBR-3 — BUILT at"
hasnt "range: the pushed unit is still not named" "$o" "ARCH-tBR-1 — BUILT at"
# ...and an UNRESOLVED tip widens to the whole history: the pushed unit reds as it always did
git --git-dir="$T/origin.git" symbolic-ref HEAD refs/heads/nothing-here
o=$(cd "$T/work" && bash "$LEG" 2>&1); rc=$?
same  "range unresolved: WHOLE mode reds the pushed unit, exit code" "$rc" "1"
has   "range unresolved: the summary says WHOLE and why" "$o" "range whole (the tip did not resolve: "
has   "range unresolved: the pushed unit is graded" "$o" "ARCH-tBR-1 — BUILT at"
rm -rf "$T"
# ...a WAIVER ROW naming the pushed unit is NOT JUDGED stale in RANGE mode, and is counted (rev-2)
T=$(seed_brange_fixture)
( cd "$T/work" && git reset -q --hard origin/main && mkdir -p memory/project \
  && printf 'ARCH-tBR-1\t1\tabcdef12\tseeded\n' > memory/project/brief-recorded-waiver.txt \
  && git add -A >/dev/null && git commit -q -m "waive ARCH-tBR-1" --no-verify && git push -q origin main \
  && write_br_build 2 row ) >/dev/null 2>&1
o=$(cd "$T/work" && bash "$LEG" 2>&1); rc=$?
same  "range waiver: a row naming a pushed unit is not judged stale, exit code" "$rc" "0"
has   "range waiver: the row is counted as not judged" "$o" "1 waivers not judged"
rm -rf "$T"
# ...a unit an EARLIER run built and landed, repaired by THIS run with no brief row, is built before its
# run in RANGE mode exactly as it is in WHOLE mode (TOOL-dUnstuckLanding-27 S1, AC1). The exemption probe
# looks BEHIND the base, and everything behind the base is on the tip by construction, so the `^<tip>`
# the in-range walk carries would empty this probe and red the repair. Run 2's base is the tip itself.
T=$(seed_brange_fixture row)
( cd "$T/work" && git reset -q --hard origin/main \
  && printf '# tBR — run state\n<!-- run:generated -->\n<!-- /run:generated -->\n## Run facts\nbase: %s\n## Parked\n' "$(git rev-parse HEAD)" > memory/builds/tBR/RUN.md \
  && git add -A >/dev/null && git commit -q -m "run 2 state" --no-verify \
  && printf 'product 1, repaired\n' > ${PFX}p1.sh && git add -A >/dev/null \
  && git commit -q -m "fix(tBR): ARCH-tBR-1 — repair the thing" --no-verify ) >/dev/null 2>&1
o=$(cd "$T/work" && bash "$LEG" 2>&1); rc=$?
same  "range prebuilt: a pre-base build repaired in range is not a violation, exit code" "$rc" "0"
has   "range prebuilt: the leg ran in RANGE mode" "$o" "range "
has   "range prebuilt: the unit is named built before its run" "$o" "ARCH-tBR-1 was built before its run"
hasnt "range prebuilt: the repair is not reported as a briefless build" "$o" "ARCH-tBR-1 — BUILT at"
rm -rf "$T"

# ---- TOOL-dQuietDisk-3 AC2 AC3 AC8: THE HISTORY VERDICT STORE serves an outcome only while its key
# ---- holds. A warm store gains a commit naming an unbuilt unit, a commit moving a finished build's
# ---- claim, and a commit adding a retired record that makes the claim again; each reads as a cold leg
# ---- would. Items cut one byte short regrade, so the output equals the run with no store at all.
# ---- Every commit carries its own committer second, since candidates sharing one are never stored.
# ---- Staged red by serving the stored outcome without the key: drop the candidates, HEAD's claim and
# ---- the retired records from the unit item's fields.
T=$(mktemp -d) || exit 2
( cd "$T" || exit 2
  git init -q . && git checkout -q -b main
  git config user.email t@t; git config user.name t; git config commit.gpgsign false; git config core.autocrlf false
  bq=1780000000
  mkdir -p ${PFX}${KIT_NAME} memory/builds/tQ/prompts memory/builds/tP
  cp "$KIT/lib-unattended.sh" "$KIT/unattended.sh" "$KIT/check-brief-recorded.sh" "$KIT/commit_trailers.py" \
     "$KIT/brief_row.py" "$KIT/history_store.py" ${PFX}${KIT_NAME}/
  printf 'MEMORY_ROOT=memory\nBRIEF_RECORDED_CUTOFF="2026-01-01"\nSHARED_RECORDS="memory/DECISIONS.md memory/backlog"\n' > .unattended.conf
  for s in tQ tP; do
    { printf -- '---\nslug: %s\nnode: t\nopened: 2026-06-01\nstreams: tooling\nroster: ARCH\nids: ARCH-%s-1\n---\n# %s\n' "$s" "$s" "$s"
      printf '<!-- gen:build-index -->\n<!-- gen:build-units -->\n| Unit | Order | Tier | Status | Rev | Last change |\n|---|---|---|---|---|---|\n'
      for u in 1 2; do [ "$s$u" = tP2 ] || printf '| [ARCH-%s-%s — unit](spec/s%s.md) | %s | 2 | CLOSED | rev-1 | 2026-06-01 |\n' "$s" "$u" "$u" "$u"; done
      printf '<!-- /gen:build-units -->\n<!-- /gen:build-index -->\n'; } > memory/builds/$s/README.md
  done
  git add -A >/dev/null; bq=$((bq+60)); GIT_COMMITTER_DATE="@$bq +0000" git commit -q -m "fixture base" --no-verify
  B=$(git rev-parse HEAD)
  printf '# tQ\n## Run facts\nbase: %s\nphase: BUILDING\nwitness: %s\n## Parked\n' "$B" "$B" > memory/builds/tQ/RUN.md
  printf '# tP\n## Run facts\nbase: %s\nphase: LANDED\nwitness: %s\n## Parked\n' "$B" "$B" > memory/builds/tP/RUN.md
  git add -A >/dev/null; bq=$((bq+60)); GIT_COMMITTER_DATE="@$bq +0000" git commit -q -m "run state" --no-verify
  printf 'the brief\n' > memory/builds/tQ/prompts/b1.md
  printf '\n2026-06-02T00:00:00Z brief · item ARCH-tQ-1 · reason %s memory/builds/tQ/prompts/b1.md\n' \
    "$(git hash-object memory/builds/tQ/prompts/b1.md | cut -c1-12)" >> memory/builds/tQ/RUN.md
  printf 'q1\n' > ${PFX}q1.sh; git add -A >/dev/null; bq=$((bq+60)); GIT_COMMITTER_DATE="@$bq +0000" git commit -q -m "ARCH-tQ-1: build the thing" --no-verify
  printf 'p1\n' > ${PFX}p1.sh; git add -A >/dev/null; bq=$((bq+60)); GIT_COMMITTER_DATE="@$bq +0000" git commit -q -m "ARCH-tP-1: built by hand after the run" --no-verify
) >/dev/null 2>&1
HS_DIR="$T/.git/history-verdicts/v1/brief-recorded"
( cd "$T" && bash "$LEG" ) >/dev/null 2>&1; o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "store warm: a conforming history stays green, exit code" "$rc" "0"
has   "store warm: the post-run unit is announced from the store" "$o" "NOT GRADED — ARCH-tP-1"
q_n=$(find "$HS_DIR/items" -type f 2>/dev/null | grep -c .)
same  "store warm: the cold run wrote unit items" "$([ "$q_n" -gt 0 ] && echo some)" "some"
# AC3 - one unit's candidates move: the unbuilt unit gains a briefless product commit
( cd "$T" && printf 'q2\n' > ${PFX}q2.sh && git add -A >/dev/null \
  && GIT_COMMITTER_DATE="@1790000000 +0000" git commit -q -m "ARCH-tQ-2: build the thing" --no-verify ) >/dev/null 2>&1
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "store moved candidates: the unit is regraded and reds, exit code" "$rc" "1"
has   "store moved candidates: the briefless unit is named" "$o" "ARCH-tQ-2 — BUILT at"
hasnt "store moved candidates: the unit whose key held is not named" "$o" "ARCH-tQ-1 — BUILT at"
# AC3 - the finished build's claim moves at HEAD, so its unit is graded anyway and reds
( cd "$T" && sed -i 's/^phase: LANDED$/phase: BUILDING/' memory/builds/tP/RUN.md && git add -A >/dev/null \
  && GIT_COMMITTER_DATE="@1790000100 +0000" git commit -q -m "records(tP): live again" --no-verify ) >/dev/null 2>&1
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
same  "store moved claim: exit code" "$rc" "1"
has   "store moved claim: the unit is graded anyway" "$o" "GRADED ANYWAY — ARCH-tP-1"
has   "store moved claim: and redded for the missing row" "$o" "ARCH-tP-1 — BUILT at"
# AC3 - a retired record makes the original claim again, so the unit is built after its run once more
( cd "$T" && B=$(sed -n 's/^base: //p' memory/builds/tP/RUN.md) \
  && printf '# tP\n## Run facts\nbase: %s\nphase: LANDED\nwitness: %s\n## Parked\n' "$B" "$B" > memory/builds/tP/RUN.LANDED.0123abcd.md \
  && git add -A >/dev/null && GIT_COMMITTER_DATE="@1790000200 +0000" git commit -q -m "records(tP): a retired record" --no-verify ) >/dev/null 2>&1
o=$(cd "$T" && bash "$LEG" 2>&1); rc=$?
has   "store moved retired records: the unit is not graded" "$o" "NOT GRADED — ARCH-tP-1"
has   "store moved retired records: the retired record makes the claim" "$o" "RUN.LANDED.0123abcd.md still makes that claim at HEAD"
hasnt "store moved retired records: the unit is no violation" "$o" "ARCH-tP-1 — BUILT at"
# AC8 - every item cut one byte short regrades: the output equals a run with no store at all
o=$(cd "$T" && bash "$LEG" 2>&1)
for f in $(find "$HS_DIR/items" -type f 2>/dev/null); do truncate -s -1 "$f"; done
o2=$(cd "$T" && bash "$LEG" 2>&1)
rm -rf "$HS_DIR"; o3=$(cd "$T" && bash "$LEG" 2>&1)
same  "store torn: items cut short read as a regrade" "$o2" "$o3"
same  "store torn: the warm output equals the storeless one" "$o" "$o3"
rm -rf "$T"

# ---- TOOL-aForeignRunner-3 AC3 AC5: A COLD RUN READS ITS MISSES IN BATCHES, and a batch is trusted only for
# ---- what it answered. The fixture installs no history store, so every run is cold, and it holds one unit
# ---- of each outcome: a CRLF record carrying two rows, an unbuilt unit, no row, a unit an earlier run
# ---- built, a row with no hash, a path ending in a slash, a hash that moved, a path the commit lacks, a
# ---- unit built after its run, one graded at a later commit and one whose claim HEAD takes back. The
# ---- `git` first on PATH then breaks one batch at a time, and the whole output must stay what it was.
# ---- Staged red by reading a missing answer as an empty one. The count arm asks `git` calls of two
# ---- fixture sizes: staged red by one read put back into the grading loop, and by `BINMODE` dropped, where
# ---- GNU awk on Windows then loses its frame at the CRLF record and every later unit is read alone.
seed_batch_fixture() { # conforming units beside the outcomes -> prints the fixture root
  local T i h d=memory/builds/tA ids="1 2 3 4 5 6 7 8"
  T=$(mktemp -d) || exit 2
  for ((i = 9; i < 9 + $1; i++)); do ids+=" $i"; done
  ( cd "$T" || exit 2
    git init -q . ; git config user.email t@t; git config user.name t; git config commit.gpgsign false; git config core.autocrlf false
    mkdir -p ${PFX}${KIT_NAME} $d/prompts memory/builds/tB memory/builds/tC src
    cp "$KIT/lib-unattended.sh" "$KIT/unattended.sh" "$KIT/check-brief-recorded.sh" "$KIT/commit_trailers.py" ${PFX}${KIT_NAME}/
    # The real `brief_row.py` needs the store's module, which would make every run after the first a warm one.
    # These arms read the batches, so a stub says that each violation stands, as the real one does here.
    printf 'import sys\nfor line in sys.stdin:\n    unit, _, _, sha = line.split("\\t")\n    sys.stdout.buffer.write(f"stands\\t{unit}\\t{sha}".encode())\n' > ${PFX}${KIT_NAME}/brief_row.py
    printf 'MEMORY_ROOT=memory\nBRIEF_RECORDED_CUTOFF="2026-01-01"\nSHARED_RECORDS="memory/DECISIONS.md"\n' > .unattended.conf
    write_commit() { git add -A; git commit -q -m "$1" --no-verify; }   # subject -> one commit of the whole tree
    write_state() { printf '# %s\n## Run facts\nbase: %s\nphase: %s\nwitness: %s\n## Parked\n' "$1" "$B" "$2" "$B" > "memory/builds/$1/RUN.md"; }   # slug · phase -> its run-state file
    # unit · hash · path, repeated -> the unit's build commit, its record holding those rows and no other
    write_unit() {
      local u=$1; shift; write_state tA BUILDING
      while [ "$#" -gt 1 ]; do printf '2026-06-02T00:00:00Z brief · item ARCH-tA-%s · reason %s %s\n' "$u" "$1" "$2" >> $d/RUN.md; shift 2; done
      [ "$u" != 1 ] || sed -i 's/$/\r/' $d/RUN.md
      printf '%s\n' "$u" > "src/a$u.sh"; write_commit "ARCH-tA-$u: build it"
    }
    for s in tA tB tC; do
      { printf -- '---\nslug: %s\nopened: 2026-06-01\n---\n# %s\n<!-- gen:build-units -->\n' "$s" "$s"
        case $s in tA) l=$ids ;; tB) l="1 2" ;; tC) l=1 ;; esac
        for i in $l; do printf '| [ARCH-%s-%s — unit](spec/s.md) | 1 | 2 | CLOSED | rev-1 | 2026-06-01 |\n' "$s" "$i"; done
        printf '<!-- /gen:build-units -->\n'; } > memory/builds/$s/README.md
    done
    printf 'the brief\n' > $d/prompts/b1.md; h=$(git hash-object $d/prompts/b1.md); h=${h:0:12}
    printf '4\n' > src/a4.sh; write_commit "ARCH-tA-4: an earlier run builds it"
    printf 'x\n' > src/x.sh; write_commit "the base"; B=$(git rev-parse HEAD)
    write_state tA BUILDING; write_state tB LANDED; write_state tC LANDED; write_commit "run states"
    write_unit 1 000000000000 $d/prompts/b1.md "$h" $d/prompts/b1.md
    write_unit 3
    printf 'again\n' > src/again.sh; write_unit 4
    write_unit 5 nohash $d/prompts/b1.md
    write_unit 6 "$h" $d/prompts/
    write_unit 7 000000000000 $d/prompts/b1.md
    write_unit 8 "$h" $d/prompts/gone.md
    for ((i = 9; i < 9 + $1; i++)); do write_unit "$i" "$h" $d/prompts/b1.md; done
    printf 'b1\n' > src/b1.sh; write_commit "ARCH-tB-1: built by hand after the run"
    printf 'b2\n' > src/b2.sh; write_commit "ARCH-tB-2: built by hand after the run"
    printf 'c1\n' > src/c1.sh; write_commit "ARCH-tC-1: built under a claim taken back"
    git mv memory/builds/tB/RUN.md memory/builds/tB/RUN.LANDED.0123abcd.md
    write_state tB BUILDING; write_state tC BUILDING; write_commit "the next runs open"
    printf 'more\n' >> src/b2.sh; write_commit "ARCH-tB-2: worked on during the next run"
  ) >/dev/null 2>&1
  printf '%s' "$T"
}
FB1=$(seed_batch_fixture 1); FB3=$(seed_batch_fixture 3); FB_GIT=$(command -v git)
o=$(cd "$FB1" && bash "$LEG" 2>&1); rc=$?
same  "batched reads: the fixture's violations red, exit code" "$rc" "1"
has   "batched reads: the unbuilt unit is counted" "$o" "1 unit(s) unbuilt-in-range"
has   "batched reads: the unit with no row is named" "$o" "ARCH-tA-3 — BUILT at"
has   "batched reads: the unit an earlier run built is not graded" "$o" "NOT GRADED — ARCH-tA-4 was built before its run"
has   "batched reads: the row with no hash is named" "$o" "ARCH-tA-5 — its brief row at"
hasnt "batched reads: a path ending in a slash is read as ls-tree reads it" "$o" "ARCH-tA-6 —"
has   "batched reads: the moved hash is named" "$o" "carries hash 000000000000 for memory/builds/tA/prompts/b1.md"
has   "batched reads: the absent path is named" "$o" "names memory/builds/tA/prompts/gone.md, which is not a tracked file"
hasnt "batched reads: the conforming unit is not named" "$o" "ARCH-tA-9 —"
has   "batched reads: the unit built after its run is not graded" "$o" "NOT GRADED — ARCH-tB-1 was BUILT at"
has   "batched reads: the unit worked on in a live run is graded there" "$o" "GRADED AT A LATER COMMIT — ARCH-tB-2"
has   "batched reads: the claim HEAD takes back is graded" "$o" "GRADED ANYWAY — ARCH-tC-1"
mkdir -p "$FB1/.git/fb"
for q in "file lists| show | --stdin " "records| cat-file| --batch=" "paths| cat-file| --batch-check="; do
  for how in "fails|exit 128" "answers nothing|exit 0" "is cut in half|o=\$(\"$FB_GIT\" \"\$@\"); printf '%s' \"\${o:0:\${#o}/2}\"; exit 0"; do
    IFS='|' read -r q_n q_a q_b <<<"$q"
    : > "$FB1/.git/fb/hit"
    printf '#!/usr/bin/env bash\ncase " $* " in *"%s"*"%s"*) echo reached >> "%s"; %s ;; esac\nexec "%s" "$@"\n' \
      "$q_a" "$q_b" "$FB1/.git/fb/hit" "${how#*|}" "$FB_GIT" > "$FB1/.git/fb/git"
    chmod +x "$FB1/.git/fb/git"
    o2=$(cd "$FB1" && PATH="$FB1/.git/fb:$PATH" bash "$LEG" 2>&1)
    same "batched reads: the batch of $q_n ${how%%|*} and no line moves" "$(<"$FB1/.git/fb/hit") $o2" "reached $o"
  done
done
# TOOL-aForeignRunner-1, the closing review's M1: the `awk` between the two gits dies INSIDE the last row it was
# printing, mid-path, where the row still reads as whole and grades its unit `nopath`. The unit is read alone
# instead. Staged red by setting the claim and the row at the `r` line.
: > "$FB1/.git/fb/hit"; rm -f "$FB1/.git/fb/git"
printf '#!/usr/bin/env bash\ncase " $* " in *" BINMODE=3 "*) echo reached >> "%s"; o=$("%s" "$@"); t=${o##* · reason }; printf "%%s" "${o%% · reason *} · reason ${t:0:24}"; exit 0 ;; esac\nexec "%s" "$@"\n' \
  "$FB1/.git/fb/hit" "$(command -v awk)" "$(command -v awk)" > "$FB1/.git/fb/awk"
chmod +x "$FB1/.git/fb/awk"
o2=$(cd "$FB1" && PATH="$FB1/.git/fb:$PATH" bash "$LEG" 2>&1)
same "batched reads: the records' awk is cut inside its last row and no line moves" "$(<"$FB1/.git/fb/hit") $o2" "reached $o"
rm -f "$FB1/.git/fb/awk"
for T in "$FB1" "$FB3"; do
  mkdir -p "$T/.git/fb"
  printf '#!/usr/bin/env bash\necho g >> "%s"\nexec "%s" "$@"\n' "$T/.git/fb/log" "$FB_GIT" > "$T/.git/fb/git"
  chmod +x "$T/.git/fb/git"
  ( cd "$T" && PATH="$T/.git/fb:$PATH" bash "$LEG" ) >/dev/null 2>&1
done
q_n=$(grep -c g "$FB1/.git/fb/log"); q_m=$(grep -c g "$FB3/.git/fb/log")
same  "batched reads: the counting git was reached" "$([ "${q_n:-0}" -gt 0 ] && echo some)" "some"
same  "batched reads: two more conforming units start no more git" "$q_m" "$q_n"
# ...and no more process of ANY kind, with every walk through the candidate map (M7): the `git` count above misses an
# `awk` or a `grep` put back per unit, and a leg that stops opting in, whose walk reads every commit in bash. Staged
# red by a per-unit `awk "$CLAIM_AWK"` in the grading loop, and by the map declared under another name.
_fcdir=$(resolve_kit_dir "$_rkd_py" gate-lint fork-count.sh "$HERE" 2>/dev/null) || _fcdir=""
if [ -n "$_fcdir" ]; then
  o=$(measure_leg_cost "${HERE%"$KIT_REL"}$_fcdir/fork-count.sh" "$LEG" "$FB1" "$FB3")
  read -r _ q_n q_m _ <<<"$o"
  same "batched reads: two more conforming units fork no more at all" "${q_m:-no count}" "$q_n"
  same "batched reads: every walk took the map and visited its unit's candidates alone" "${o##*$'\n'}" "walk ok"
else
  echo "skip batched reads: the whole fork count and the walks' visits — no gate-lint kit holding fork-count.sh resolves here; no arm counted"
fi
# ...and an `opened:` ENDING IN A CR keeps the answer this platform's `sed` gives it (the closing review's L2): graded
# where `sed` drops the CR, as on Windows, and counted under the cutoff where it stays. The unit has no brief row, so a
# graded build names it. Staged red on Windows by dropping the leg's CR branch.
sed -i 's/$/\r/' "$FB1/memory/builds/tC/README.md"
( cd "$FB1" && git add -A && git commit -q -m "a README in CRLF" --no-verify ) >/dev/null 2>&1
q_n=skipped; [ "$(printf 'opened: 2026-06-01\r\n' | sed -n 's/^opened:[[:space:]]*//p' | head -1)" != 2026-06-01 ] || q_n=graded
o=$(cd "$FB1" && bash "$LEG" 2>&1)
case "$(git -C "$FB1" show HEAD:memory/builds/tC/README.md | grep -c $'^opened: 2026-06-01\r$') $o" in
  0*) q_m="no CR in the README" ;; *"ARCH-tC-1 — BUILT at"*) q_m=graded ;; *"1 build(s) skipped by the"*) q_m=skipped ;; *) q_m=neither ;;
esac
same  "a README in CRLF is graded or skipped as this platform's sed reads its date" "$q_m" "$q_n"
rm -rf "$FB1" "$FB3"

echo "--- $n arms, exit $st"
exit $st
