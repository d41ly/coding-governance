#!/usr/bin/env bash
# run-selftests.test.sh — the failing case for every refusal `run-selftests.sh` carries.
#
# IT LANDED WITHOUT ONE. `TOOL-aQuenchedHarness-4` shipped a runner whose whole job is refusing —
# refusing a declaration that misses a held leg, refusing a row naming an untracked file, refusing a
# filter that matched nothing — and nothing in this tree had ever seen any of those refusals fire.
# Charter [gate]: a gate you have only ever watched pass is an assertion about nothing. This is that
# arrears, paid by `TOOL-aQuenchedHarness-6`, which added `--rank` to the same file and would
# otherwise have added a fourth unobserved refusal to three.
#
# IT RUNS ON THE HARNESS IT EXISTS BECAUSE OF. `<prefix>/lib/lib-selftest.sh` is this build's own
# product, and a suite written against it here is the second adopter after the ported one — which is
# the only way to find out whether the three verbs fit a subject nobody designed them around.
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
check_suite_grant "${0##*/}" "the run-selftests self-test leg"
unset CLAUDECODE
# THE FIXTURE KEYS EVERY EVIDENCE ROW ON TAG `t` and the runner short-circuits on GOV_NODE, so an
# inherited `GOV_NODE=a` turned 46 arms red naming node a (aBatchedArm closing review D12) — the
# `fixture-inherits-ambient-machine-state` class; sibling suites scrub with `env -u` for the same
# reason. The one arm that wants GOV_NODE sets it in its own subject.
unset GOV_NODE
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "run-selftests.test: not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
case "$KIT_REL" in */*) PFX="${KIT_REL%/*}/" ;; *) PFX="" ;; esac
# TOOL-aRepatriatedFork-46: a kit is named by the name its directory has in THIS install, never
# as a literal segment: this suite's own from where it sits, a sibling's through the resolver,
# which reads the install receipt first. A fixture mirrors that layout by the resolved NAME.
KIT="${KIT_REL##*/}"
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
_rkd_py=$(resolve_python) || { echo "run-selftests.test: no usable python, so the sibling kits cannot be resolved"; exit 2; }
LIB_DIR=$(resolve_kit_dir "$_rkd_py" lib lib-selftest.sh "$HERE") || exit 2
LIB="${LIB_DIR##*/}"
UNATTENDED_DIR=$(resolve_kit_dir "$_rkd_py" unattended check-unattended.test.sh "$HERE") || exit 2
UNATTENDED="${UNATTENDED_DIR##*/}"
ROOT=$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel 2>/dev/null) || {
  echo "run-selftests.test: not a git work tree"; exit 2; }
cd "$ROOT" || exit 2
. "$ROOT/${LIB_DIR}/lib-selftest.sh"

RUNNER="$ROOT/${PFX}${KIT}/run-selftests.sh"
[ -f "$RUNNER" ] || { echo "run-selftests.test: no runner at $RUNNER"; exit 2; }

# HOISTED ABOVE THE FIXTURE BUILDER so the generated helper below can interpolate them.
# Re-spelling either path inside a printf would add a kit-path literal to this file, and
# the install-prefix checker is a shrink-only BAN rather than a ratchet.
R='bash '"${PFX}${KIT}/run-selftests.sh"''
B=''"${PFX}${KIT}/selftest-budgets.txt"''
LEGS=''"${PFX}gate-legs.json"''
# THE POOLED EVIDENCE and the fixture's copy of the runner, both DERIVED from the lines above so
# neither adds a carried literal (the install-prefix ban pins this file's count).
E=''"${PFX}${KIT}/selftest-pooled-evidence.txt"''
RC=${R#bash }
# THE NO-BASELINE SENTINEL, READ FROM THE RUNNER rather than retyped. The phrase is the unattended
# suite's own; the runner pins it verbatim; and this file's fixture was a THIRD spelling that no
# gate joined to either, so a reword of the owner would make `nobase` never fire while every D3
# arm below stayed green on its own copy (aBatchedArm closing review round 2, R2). The first arm
# grades the pair, and the sentinel fixture below derives its line from this same value. The owner
# is the REAL suite under `$ROOT`, not a fixture copy — a prefixed path, which the install-prefix
# leg reads as derived, so this file's carried count does not move.
NOBASE_RX=$(sed -n "s/^SWEEP_NOBASELINE_RX='\(.*\)'$/\1/p" "$RUNNER")
NOBASE_OWNER="$ROOT/${UNATTENDED_DIR}/check-unattended.test.sh"

# ---- THE SECOND KIT'S PATHS ARE DERIVED, never typed. `--attribute` forwards through
# ---- `run-unattended-gates.sh`, whose own `--kit` filter names that kit's directory, so the
# ---- fixture needs a suite under it — and the comment above applies with full force: a second kit
# ---- path spelled here is a NEW literal, and the install-prefix checker is a shrink-only BAN.
# ---- `git ls-files` names the file, and the directory falls out of it.
U=$(git -C "$ROOT" ls-files --full-name -- '*run-unattended-gates.sh' | head -1)
[ -n "$U" ] || { echo "run-selftests.test: no tracked run-unattended-gates.sh to derive from"; exit 2; }
UDIR=$(dirname -- "$U")
# This script's own repo-relative path, derived the same way the runner derives its own.
RUNNER_REL="$(unset GIT_DIR GIT_WORK_TREE; git -C "$(dirname -- "$RUNNER")" rev-parse --show-prefix 2>/dev/null)$(basename -- "$RUNNER")"
# Where the fixture parks the BASE runner for the byte-parity arm: beside the runner, derived from
# RUNNER_REL rather than spelled, so it adds no carried literal. The build step says why it sits there.
BASE_RUNNER="$(dirname -- "$RUNNER_REL")/base-runner.sh"

# ---- THE BASE THE DEFAULT MODE IS PINNED TO, an immutable sha rather than a moving ref.
# ---- `TOOL-dDerivedDocket-1` added `--attribute` on the promise that the no-flag mode's stdout and
# ---- exit are UNCHANGED, and the parity arm below is that promise rather than an assertion of it.
# ---- Since TOOL-aBatchedArm-4 S2 that mode is spelled `--serial` (a bare run refuses), so the
# ---- arm runs `--serial` here against the BASE runner's bare form: the same loop, two spellings.
# ---- IF YOU CHANGE THE DEFAULT MODE'S OUTPUT ON PURPOSE: re-pin this line in the same commit and
# ---- say so in the message. A red here means the mode the flag agreed not to touch has moved, and
# ---- the arm cannot tell a deliberate move from an accidental one — only you can.
ATTR_BASE=fb07ca25

# THE FLOOR, RE-DERIVED at TOOL-aBatchedArm-5: 55 at BASE, minus the retired factor-absent arm,
# plus the arms that unit added — both counts are in that unit's acceptance ledger. Raised again
# at the aBatchedArm closing fix by the arms it added, and at its round 2 by four more; the
# closing-fix ledger carries both counts.
# MERGED with TOOL-dDerivedDocket-1/-23's floor: base 43, +26 from that build (69), +69 from
# TOOL-aBatchedArm (112), so 43 + 26 + 69.
SELFTEST_FLOOR=150
# RAISED 138 -> 139 by the dDerivedDocket closing diff review's F5: the signalled --attribute arm.
# RAISED 139 -> 141 by TOOL-aGraftedHelix-7: the sweep's memory pause at 95 % and at 10 % used.
# RAISED 141 -> 144 by TOOL-aOrientedCast-12: the three row-shape arms, a hand count, not a run.
# RAISED 144 -> 145 by TOOL-dQuietDisk-37 S11: the serial row under the runner's owned root, a hand count.
# RAISED 145 -> 148 by TOOL-aWarnedSuite-2 S13: the three WS2 AC9 opt-in arms, a hand count, not a run.
# RAISED 148 -> 150 by TOOL-dIndexedDesign-16: the two arms of a floor against its budget row, a hand count, not a run.

# The fixture is a MINIMAL repo the runner can root itself in: two suites it can execute, a manifest
# with one held leg, and a declaration that covers it. Every arm below starts from this green state
# and stages exactly one break into it, which is the only way a refusal can be attributed.
build_repo() {
  mkdir -p ${PFX}${KIT} || return 2
  git init -q . >/dev/null 2>&1 || return 2
  git config user.email t@t && git config user.name t || return 2
  cp "$RUNNER" ${PFX}${KIT}/run-selftests.sh || return 2
  # THE SHARED NORMALISER TRAVELS WITH IT. `--attribute` sources it from beside the runner since
  # TOOL-dDerivedDocket-23 S7, and every other mode runs without it; derived from the runner's own
  # directory rather than spelled, for the install-prefix reason the paths above give.
  cp "$(dirname -- "$RUNNER")/lib-attribute.sh" "$(dirname -- "$RUNNER_REL")/lib-attribute.sh" || return 2

  # EVERY COMPLETING SUITE PRINTS THE HARNESS TRAILER `PASS (`, because under parity
  # (TOOL-aBatchedArm-5 S2/S4) a completed exit with no trailer is not a reading and does not
  # match a baseline that has one; the suites that deliberately print none are named as such.
  printf '#!/usr/bin/env bash\necho "PASS (1 assertions)"\nexit 0\n' > ${PFX}suite-ok.sh
  printf '#!/usr/bin/env bash\necho "FAIL something"\nexit 1\n' > ${PFX}suite-red.sh
  printf '#!/usr/bin/env bash\nsleep 3\necho "PASS (1 assertions)"\nexit 0\n' > ${PFX}suite-slow.sh
  # THE WALL ARM'S PAIR. Its margins have to be SECONDS or the arm is a coin flip: the wall and
  # the per-suite bound both expire near the same instant otherwise, and whichever wins decides
  # whether the row renders WALL or TIMEOUT. A 5s first suite puts the wall 5s clear of the start
  # and 5s clear of the second suite's own bound.
  printf '#!/usr/bin/env bash\nsleep 5\necho "PASS (1 assertions)"\nexit 0\n' > ${PFX}suite-mid.sh
  printf '#!/usr/bin/env bash\nsleep 30\nexit 0\n' > ${PFX}suite-long.sh
  # THE WITNESS THAT A SUITE RAN. The refusal arms claim the runner executed nothing, and a
  # suite's stdout cannot show that -- the serial loop swallows it on a pass and the pool files
  # it. A file it leaves behind can.
  printf '#!/usr/bin/env bash\ntouch ran.marker\necho "PASS (1 assertions)"\nexit 0\n' > ${PFX}suite-mark.sh
  # ---- TOOL-aWarnedSuite-2's carrier: THIS suite's own inline opt-in block, its call, and a body
  # ---- that leaves a witness. Extracted from this file, which the parity table holds to the
  # ---- canonical, so the fixture needs no gov lib dir.
  { printf '#!/usr/bin/env bash\n'
    sed -n '/^# >>> check_suite_grant/,/^# <<< check_suite_grant/p' "$HERE/${0##*/}"
    printf 'check_suite_grant "${0##*/}" "a fixture carrier"\n'
    printf 'touch optin.marker\necho "PASS (1 assertions)"\nexit 0\n'
  } > ${PFX}suite-optin.sh
  # ---- TOOL-aBatchedArm-5's fixtures: the red-by-design shape unit 3's rows have (three FAIL
  # ---- lines, the executed-count trailer, exit 1); a suite that dies at once under `set -u` with
  # ---- no FAIL line and no trailer (the fast-red class the FAIL count exists to catch); and a
  # ---- suite that exits 0 in under a second and prints NOTHING (a completed exit that is not a
  # ---- reading).
  { printf '#!/usr/bin/env bash\n'
    printf 'echo "FAIL one"; echo "FAIL two"; echo "FAIL three"\n'
    printf 'echo "  (81 assertions executed in shard 1/8 against a floor of 78)"\n'
    printf 'exit 1\n'
  } > ${PFX}suite-shard.sh
  printf '#!/usr/bin/env bash\nset -u\necho "$THIS_IS_UNBOUND"\nexit 0\n' > ${PFX}suite-crash.sh
  printf '#!/usr/bin/env bash\nexit 0\n' > ${PFX}suite-quiet.sh
  # ---- the NO-BASELINE SENTINEL shape (aBatchedArm closing D3): a batched group whose expected
  # ---- set is still unwritten prints the refusal, its observed set indented, and the shard's
  # ---- trailer all the same — so by (rc, FAIL, executed) alone it reads as a red-by-design row.
  # ---- The phrase is DERIVED from the runner's pin (R2), never retyped here.
  { printf '#!/usr/bin/env bash\n'
    printf 'echo "FAIL check_emitted: %s — owed at the final pass · call at line 946"\n' "$NOBASE_RX"
    printf 'echo "    observed: UNATTENDED check 3 FAILED a-signature"\n'
    printf 'echo "  (81 assertions executed in shard 1/8 against a floor of 78)"\n'
    printf 'exit 1\n'
  } > ${PFX}suite-sentinel.sh
  # ---- a suite that OUTLIVES TERM (aBatchedArm closing D8): the wall's TERM is ignored, so the
  # ---- worker's `timeout -k 5` KILLs it after the grace and it exits 137 — a kill with a
  # ---- WALL_BREACHED flag and an rc the WALL branch does not key on.
  printf '#!/usr/bin/env bash\ntrap "" TERM\nfor _ in 1 2 3 4 5 6 7 8 9 10; do sleep 2; done\nexit 0\n' > ${PFX}suite-stubborn.sh
  # ---- a suite that ECHOES A CREDENTIAL (aBatchedArm closing R1): the exact line a git call under
  # ---- an operator's global config prints; the kept per-row copy must mask the userinfo and keep
  # ---- the host, the way the sibling runner's durable leg logs already do.
  printf '#!/usr/bin/env bash\necho "fatal: unable to access '"'"'https://u:p@example.com/x'"'"'"\nexit 1\n' > ${PFX}suite-secret.sh

  # THE CHARTER STUB WITH ONE REGISTRY ROW. The runner keys pooled evidence by the charter's
  # node-registry TAG, resolved from USERNAME/USER against the registry table at the repo root; a bare
  # `git init` has no charter, so the fixture writes one mapping the current user to tag `t`.
  # AC2's no-row clause is staged by deleting this row.
  printf '# fixture charter\n\n| Tag | Machine/user | Primary tree |\n|-----|---|---|\n| `t` | `%s` | fixture |\n' \
    "${USERNAME:-$USER}" > AGENTS.md
  # THE MARGIN the pooled bound reads beside the runner: floor 1 s, fraction 1.0 — so a bound is
  # `max(budget, reading) + max(1, that)`, which is 2x the larger term, and every seed below is sized
  # against that: a budget-60 row with a 1 s seed bounds at 120 s, the TIMEOUT arm's budget-1 row
  # at 2 s (against a 3 s sleep), the suite-mid arm's budget-4 row at 8 s (against a 5 s sleep).
  printf '# fixture margin: <floor seconds>\t<fraction of max>\n1\t1.0\tfixture\n' > ${PFX}${KIT}/ceiling-margin.txt
  # THE SEEDED, TRACKED EVIDENCE, under BOTH tokens the arms produce: `pooled@2x1` by default (W
  # falls to 2 with no run-gates.sh in the fixture, so outer 2, inner 1) and `pooled@1x2` under
  # SELFTEST_OUTER_WIDTH=1. Every row an arm appends at run time is seeded in that arm's setup
  # with <prefix>/seed.sh, under the token it runs at.
  {
    printf '# fixture pooled evidence: seconds monotone; rc, fails, executed the latest reading'"'"'s.\n'
    printf '# <row>\t<condition>\t<node>\t<max seconds>\t<rc>\t<fails>\t<executed>\t<readings>\t<date>\n'
    for _tok in pooled@2x1 pooled@1x2; do
      printf 'held one\t%s\tt\t1\t0\t0\t-\t1\t2026-09-14\n' "$_tok"
      printf 'free one\t%s\tt\t1\t0\t0\t-\t1\t2026-09-14\n' "$_tok"
    done
  } > "$E"
  # seed.sh <row> <token> <secs> <rc> <fails> <executed> — upsert ONE evidence row under tag `t`
  # and stage it, so an arm's setup can size a reading without spelling nine tab fields inline.
  { printf '#!/usr/bin/env bash\n'
    printf 'set -u\n'
    printf 'E=%s\n' "$E"
    printf 'k=$(printf "%%s\\t%%s\\tt\\t" "$1" "$2")\n'
    printf 'grep -vF -- "$k" "$E" > "$E.new"; mv "$E.new" "$E"\n'
    printf 'printf "%%s\\t%%s\\tt\\t%%s\\t%%s\\t%%s\\t%%s\\t1\\t2026-09-14\\n" "$1" "$2" "$3" "$4" "$5" "$6" >> "$E"\n'
    printf 'git add -A >/dev/null 2>&1\n'
  } > ${PFX}seed.sh

  # ONE held leg — `subject: kit` is half of the hold predicate — plus one leg the bar does not
  # hold, so the forward direction has something to find and something to correctly ignore.
  printf '%s\n' '[' \
    '  {"name": "held one", "argv": ["bash", "'"${PFX}suite-ok.sh"'"], "subject": "kit"},' \
    '  {"name": "not held", "argv": ["bash", "'"${PFX}suite-ok.sh"'"], "subject": "repo"}' \
    ']' > ${PFX}gate-legs.json

  {
    printf '# a fixture declaration.\n'
    printf '# port-majority-share: 0.50\n'
    printf '# port-minimum-factor: 3.0\n'
    printf 'held one\t60\t\tworst of 3 readings 10s, x1.5\n'
    printf 'free one\t60\tbash '"${PFX}suite-ok.sh"'\tmeasured 2s on node t 2026-09-07, x1.5\n'
  } > ${PFX}${KIT}/selftest-budgets.txt

  # THE ROUND-TRIP SETUP, as a file rather than as an arm string. The capture needs a sed
  # expression, a tab and a newline, and an arm string is eval'd inside a fresh `bash -c` --
  # three quoting layers deep, which is where the first attempt at this arm died.
  {
    printf '#!/usr/bin/env bash\n'
    printf 'set -u\n'
    printf 'B=%s\n' "$B"
    printf 'tag=$(%s --sweep 2>/dev/null |' "$R"
    printf ' sed -n "s/^run-selftests: condition: //p")\n'
    # AN EMPTY CAPTURE IS A REFUSAL, not a row with no tag in it: without this the arm would
    # write an ordinary reading, --rank would rank it, and the arm would red for a reason that
    # has nothing to do with the join it exists to observe.
    printf '[ -n "$tag" ] || { echo "the sweep emitted no condition line"; exit 1; }\n'
    printf 'printf "roundtrip\\t60\\tbash '"${PFX}suite-ok.sh"'\\tmeasured 42s $tag on node t 2026-09-07, x1.5\\n" >> "$B"\n'
    printf 'git add -A >/dev/null 2>&1\n'
  } > ${PFX}roundtrip.sh
  # ---- TOOL-aPooledSweep-3's fixtures: a suite per escape route, and a git that can only fail
  # ---- the one subcommand the fingerprint uses.
  { printf '#!/usr/bin/env bash\n'
    printf 'echo "FAIL tracked-write" >> subject.md\n'
    printf 'echo "FAIL wrote-into-the-checkout"\n'
    printf 'exit 1\n'
  } > ${PFX}suite-dirty.sh
  { printf '#!/usr/bin/env bash\n'
    printf 'echo x > "$(git rev-parse --git-common-dir)/aPooledSweep-probe"\n'
    printf 'echo "FAIL wrote-into-the-git-dir"\n'
    printf 'exit 1\n'
  } > ${PFX}suite-gitdir.sh
  { printf '#!/usr/bin/env bash\n'
    printf '[ -n "${TMPDIR:-}" ] || { echo "FAIL no-tmpdir"; exit 1; }\n'
    printf 'case "$(mktemp -d)" in "$TMPDIR"*) echo "FAIL scratch-under-tmpdir";;'
    printf ' *) echo "FAIL scratch-escaped";; esac\n'
    printf 'exit 1\n'
  } > ${PFX}suite-tmpdir.sh
  # TOOL-dQuietDisk-37 S11: the serial mode's row runs with TMPDIR, TEMP and TMP all naming the
  # runner's owned root, a `gate-work.*` holding its `owner` record; anything else is outside it.
  { printf '#!/usr/bin/env bash\n'
    printf 'case "${TMPDIR##*/}" in gate-work.*) ;; *) echo "FAIL tmp-outside-runner-root"; exit 1 ;; esac\n'
    printf '[ -f "$TMPDIR/owner" ] && [ "${TEMP:-}" = "$TMPDIR" ] && [ "${TMP:-}" = "$TMPDIR" ] && { echo "FAIL tmp-in-runner-root"; exit 1; }\n'
    printf 'echo "FAIL tmp-outside-runner-root"\n'
    printf 'exit 1\n'
  } > ${PFX}suite-tmproot.sh
  # A GIT THAT ANSWERS EVERY SUBCOMMAND THE RUNNER NEEDS AND REFUSES `status`. Deleting the git
  # dir instead would break the runner's own root resolution, so the arm would observe a
  # different refusal than the one it is written for.
  { printf '#!/usr/bin/env bash\n'
    printf 'case "$1" in status) exit 3;; esac\n'
    # THE REAL GIT'S PATH IS RESOLVED AT FIXTURE-BUILD TIME and baked in. Resolving it inside the
    # shim would find the shim, because the arm puts the shim's directory FIRST on PATH.
    printf 'exec %s "$@"\n' "$(command -v git)"
  } > ${PFX}git-nostatus.sh
  # The subject file the dirty suite appends to has to be TRACKED, or --untracked-files=no
  # cannot see it and the arm passes by finding nothing.
  printf 'a tracked subject\n' > subject.md
  # ---- TOOL-aGraftedHelix-7's driver: the sweep's memory pause. It puts the bar's runner beside this
  # ---- one, so `--print-profile` answers the threshold, turns both rows' suite into a 2 s sleeper that
  # ---- stamps its start and end OUTSIDE the tree, and runs the pooled sweep at outer width 2 with the
  # ---- pause at 90 % over a fixture meminfo reading <pct> used. It prints whether the second suite
  # ---- started no earlier than the first ended, and the sweep's `memory:` line. Whole seconds, so a
  # ---- `date` with no %N still answers.
  cat > ${PFX}mempause.sh <<'SH'
#!/usr/bin/env bash
# mempause.sh <pct used> <the bar's runner> <its kit dir here> <the rows' suite> <the self-test runner>
set -u
pct=$1; bar=$2; kd=$3; suite=$4; runner=$5
D=$(cd .. && pwd)/mempause.$$
mkdir -p "$D/cg" || exit 1
cp "$bar" "$kd/run-gates.sh" || exit 1
printf 'MemTotal: 1000 kB\nMemAvailable: %s kB\n' "$(( (100 - pct) * 10 ))" > "$D/mi"
printf '#!/usr/bin/env bash\ns=$(date +%%s); sleep 2\necho "$s $(date +%%s)" >> %s/stamps\necho "PASS (1 assertions)"\n' \
  "$D" > "$suite"
out=$(GATE_JOBS=2 GATE_MEMPAUSE=90 GATE_MEMINFO="$D/mi" GATE_CGROUP_ROOT="$D/cg" bash "$runner" --pooled --calibrate 2>&1); rc=$?
set -- $(sort -n "$D/stamps" 2>/dev/null | tr '\n' ' ')
if [ "$#" != 4 ]; then how="unstamped ($# stamps)"
elif [ "$3" -ge "$2" ]; then how=held
else how=overlapped; fi
echo "AC9 $how | $(printf '%s\n' "$out" | grep '^memory:')"
exit "$rc"
SH

  # ---------------------------------------------------------------- the attribution fixture
  # TOOL-dDerivedDocket-1. TWO COMMITS, and that is the whole shape: commit one is R, the baseline
  # `--attribute` measures against, and commit two is L, which is what the working tree holds. Every
  # arm below passes `HEAD~1` as R and mutates L if it needs to.
  #
  # ONE SUITE PER CONDITION, each with its OWN row, because `--kit` filters on a substring of the
  # argv — so `--kit tools/attr/<file>.sh` selects exactly that suite and no arm pays for the rest.
  # A shared suite mutated per arm would make every arm's cost the population's cost.
  #
  # THE NAMES BELOW MUST STAY MUTUALLY NON-PREFIXING, because a substring filter is exactly the
  # id-matched-as-a-substring shape: `deadl.sh` must not select `deadl9.sh`, and `both.sh` must not
  # select `deadboth.sh` — the `.sh` and the `/` in front are what keep each one alone today. A
  # filter that matched two suites would move the counts, and one that matched none REFUSES, so
  # either mistake is loud; a new suite named as another's prefix is the way to make it quiet.
  #
  # THE ROWS ARE NOT IN L'S DECLARATION. They sit in `rows.txt` and each attribution arm appends
  # them, which leaves the declaration the arms above this line read BYTE-IDENTICAL: the derived
  # run-wall arm computes its number from the budgets present, so two extra rows would red an arm
  # that has nothing to do with this flag.
  mkdir -p ${PFX}attr "$UDIR" || return 2
  attr_suite() { # file · body line...
    local f=$1; shift
    { printf '#!/usr/bin/env bash\n'; printf '%s\n' "$@"; } > "${PFX}attr/$f"
  }
  # R's versions.
  attr_suite inherit.sh   'echo "FAIL arm A"' 'exit 1'
  attr_suite both.sh      'echo "FAIL arm A"' 'exit 1'
  attr_suite fixed.sh     'echo "FAIL arm F"' 'exit 1'
  attr_suite deadl.sh     'echo "arm ran"' 'exit 0'
  # The count line is deliberate: KF14's DEAD PROBE is "non-zero exit and no FAIL line", WITH or
  # WITHOUT one, and a rule that also demanded the count be absent reads this suite as clean.
  attr_suite deadl9.sh    'echo "PASS (2 arms, width 1)"' 'exit 0'
  attr_suite over.sh      'exit 0'
  attr_suite deadr.sh     'exit 3'
  attr_suite deadboth.sh  'exit 3'
  attr_suite absent.sh    'exit 0'
  # Slow enough on the R side that a short outer bound can kill the run mid-measurement, which is
  # the only way to observe that a killed run caches nothing.
  attr_suite cache.sh     'sleep 4' 'exit 0'
  attr_suite variant-deadr-fail.sh 'echo "FAIL arm A"' 'exit 1'
  # THE SIGNALLED SUITE (the closing diff review's F5). At R it ANNOUNCES itself and then HOLDS until
  # released, so the TERM lands inside the R run by construction and not by a sleep (the gotcha
  # `fixed-sleep-does-not-place-a-signal`); unannounced, as in any run not driven by `termrun.sh`,
  # it just fails. At L it fails at once.
  attr_suite term.sh \
    'if [ -n "${ATTR_TERM_READY:-}" ]; then' \
    '  printf "%s\n" "$$" > "$ATTR_TERM_READY"' \
    '  i=0; while [ ! -e "$ATTR_TERM_READY.go" ] && [ "$i" -lt 300 ]; do sleep 0.1; i=$((i + 1)); done' \
    'fi' \
    'echo "FAIL arm T"' 'exit 1'
  printf '#!/usr/bin/env bash\necho "the delegated suite ran"\nexit 0\n' > "$UDIR/attr-u.sh"

  {
    printf 'attr inherit\t60\tbash {prefix}/attr/inherit.sh\tmeasured 2s on node t 2026-09-20, x1.5\n'
    printf 'attr both\t60\tbash {prefix}/attr/both.sh\tmeasured 2s on node t 2026-09-20, x1.5\n'
    printf 'attr fixed\t60\tbash {prefix}/attr/fixed.sh\tmeasured 2s on node t 2026-09-20, x1.5\n'
    printf 'attr deadl\t60\tbash {prefix}/attr/deadl.sh\tmeasured 2s on node t 2026-09-20, x1.5\n'
    printf 'attr deadl9\t60\tbash {prefix}/attr/deadl9.sh\tmeasured 2s on node t 2026-09-20, x1.5\n'
    printf 'attr over\t1\tbash {prefix}/attr/over.sh\tmeasured 2s on node t 2026-09-20, x1.5\n'
    printf 'attr deadr\t60\tbash {prefix}/attr/deadr.sh\tmeasured 2s on node t 2026-09-20, x1.5\n'
    printf 'attr deadboth\t60\tbash {prefix}/attr/deadboth.sh\tmeasured 2s on node t 2026-09-20, x1.5\n'
    printf 'attr cache\t60\tbash {prefix}/attr/cache.sh\tmeasured 2s on node t 2026-09-20, x1.5\n'
    printf 'attr term\t60\tbash {prefix}/attr/term.sh\tmeasured 2s on node t 2026-09-20, x1.5\n'
    printf 'attr unattended\t60\tbash %s/attr-u.sh\tmeasured 2s on node t 2026-09-20, x1.5\n' "$UDIR"
    # LAST, and deliberately excluded from R's declaration below: this is the row that tests the
    # `absent` path, where the baseline declares no such suite at all.
    printf 'attr absent\t60\tbash {prefix}/attr/absent.sh\tmeasured 2s on node t 2026-09-20, x1.5\n'
  } > ${PFX}attr/rows.txt

  # THE DELEGATING WRAPPER, copied so the forwarding arm exercises the real file rather than a
  # description of it. Its `--checks` half is never reached under `--attribute`, which defaults the
  # half selector to the self-tests, so none of those checkers has to exist here.
  cp "$ROOT/$U" "$U" || return 2

  # THE RUNNER AS OF BASE, for the byte-parity arm. An unreachable sha writes nothing and the arm's
  # own liveness line refuses rather than comparing against an empty file. It is written BESIDE the
  # runner, at `$BASE_RUNNER`, because it derives its declaration from its OWN directory: parked in
  # `tools/attr/` it found no declaration there and exited 2 while `--serial` exited 0, so the arm
  # compared a refusal with a run and could never pass (merge-2 skeptic F3).
  git -C "$ROOT" show "$ATTR_BASE:$RUNNER_REL" > "$BASE_RUNNER" 2>/dev/null || : > "$BASE_RUNNER"

  {
    printf '#!/usr/bin/env bash\n'
    printf 'set -u\n'
    # AN ABSENT BASE RUNNER IS A REFUSAL, not a comparison against an empty file: two empty strings
    # are equal, which would certify byte-parity while measuring nothing at all.
    printf '[ -s %s ] || { echo "nope: no BASE runner in the fixture"; exit 1; }\n' "$BASE_RUNNER"
    # DURATIONS NORMALISED ON BOTH SIDES. The serial mode prints each suite's seconds, so an
    # unnormalised comparison is a coin flip on a loaded box and would red for the clock.
    printf 'norm() { sed -E "s/[0-9]+s/Ns/g"; }\n'
    printf 'a=$(%s --serial --kit %ssuite-ok.sh 2>&1); ra=$?\n' "$R" "$PFX"
    printf 'b=$(bash %s --kit %ssuite-ok.sh 2>&1); rb=$?\n' "$BASE_RUNNER" "$PFX"
    printf '[ "$ra" = "$rb" ] || { echo "nope: exit $ra against $rb"; exit 1; }\n'
    printf 'if [ "$(printf "%%s\\n" "$a" | norm)" = "$(printf "%%s\\n" "$b" | norm)" ]; then\n'
    printf '  echo "default mode matches the BASE runner, exit $ra"\n'
    printf 'else\n'
    printf '  echo "nope: the default mode diverged from the BASE runner"\n'
    printf '  diff <(printf "%%s\\n" "$a" | norm) <(printf "%%s\\n" "$b" | norm) | head -20\n'
    printf '  exit 1\n'
    printf 'fi\n'
  } > ${PFX}attr/parity.sh

  {
    printf '#!/usr/bin/env bash\n'
    printf 'set -u\n'
    printf 'b=$(git worktree list | wc -l)\n'
    printf '%s --serial --attribute HEAD~1 --kit %sattr/cache.sh >/dev/null 2>&1\n' "$R" "$PFX"
    printf 'a=$(git worktree list | wc -l)\n'
    printf '[ "$b" = "$a" ] && echo "worktree count unchanged $a" || { echo "nope: $b -> $a"; exit 1; }\n'
  } > ${PFX}attr/wtcount.sh

  # THE SIGNAL DRIVER. It runs `--attribute` in the background, waits for the R run to announce
  # itself alive, TERMs the RUNNER, releases the suite, and grades what the signalled run left.
  {
    printf '#!/usr/bin/env bash\n'
    printf 'set -u\n'
    printf 'rdy="$PWD/term.ready"; out="$PWD/term.out"; rm -f "$rdy" "$rdy.go"\n'
    printf 'ATTR_TERM_READY="$rdy" %s --serial --attribute HEAD~1 --kit %sattr/term.sh > "$out" 2>&1 &\n' "$R" "$PFX"
    printf 'pid=$!; i=0\n'
    printf 'while [ ! -s "$rdy" ] && [ "$i" -lt 600 ]; do sleep 0.1; i=$((i + 1)); done\n'
    printf 'if ! [ -s "$rdy" ] || ! kill -0 "$(cat "$rdy")" 2>/dev/null; then\n'
    printf '  echo "nope: the R run never announced itself alive, so no signal could be placed inside it"\n'
    printf '  : > "$rdy.go"; kill "$pid" 2>/dev/null; wait "$pid"; sed "s/^/    /" "$out"; exit 1\n'
    printf 'fi\n'
    printf 'kill -TERM "$pid"; : > "$rdy.go"; wait "$pid"; rc=$?; bad=0\n'
    printf '[ "$rc" = 143 ] || { echo "nope: a TERM ended the run with exit $rc, not 143"; bad=1; }\n'
    printf '! grep -qE "^attributed |verdict (red|clean)" "$out" || { echo "nope: a signalled run printed a verdict"; bad=1; }\n'
    printf '! grep -q "could not be removed" "$out" || { echo "nope: cleanup ran twice and named a removed worktree as an orphan"; bad=1; }\n'
    printf '[ "$(git worktree list | wc -l)" = 1 ] || { echo "nope: the R worktree outlived the run"; bad=1; }\n'
    printf '[ "$bad" = 0 ] || { sed "s/^/    /" "$out"; exit 1; }\n'
    printf 'echo "signalled run ended 143: no verdict, one cleanup, no worktree left"\n'
  } > ${PFX}attr/termrun.sh

  # ---- COMMIT ONE: R. Its declaration carries every attribution row EXCEPT `attr absent`.
  grep -v '^attr absent' ${PFX}attr/rows.txt >> "$B" || return 2
  git add -A >/dev/null 2>&1 || return 2
  git commit -q -m 'the baseline R' >/dev/null 2>&1 || return 2

  # ---- COMMIT TWO: L. The declaration goes back to exactly what the arms above expect, and the
  # ---- suites take their working-tree behaviour.
  grep -v '^attr ' "$B" > tmp.b && mv tmp.b "$B" || return 2
  attr_suite inherit.sh  'echo "FAIL arm A"' 'echo "FAIL arm B"' 'exit 1'
  attr_suite fixed.sh    'echo "arm ran"' 'exit 0'
  attr_suite deadl.sh    'exit 3'
  attr_suite deadl9.sh   'echo "PASS (2 arms, width 1)"' 'exit 3'
  attr_suite over.sh     'sleep 3' 'exit 0'
  attr_suite deadr.sh    'echo "arm ran"' 'exit 0'
  attr_suite absent.sh   'echo "FAIL arm Z"' 'exit 1'
  attr_suite cache.sh    'exit 0'
  attr_suite term.sh     'echo "FAIL arm T"' 'exit 1'
  git add -A >/dev/null 2>&1 || return 2
  git commit -q -m 'the working tree L' >/dev/null 2>&1 || return 2
}
build_fixture build_repo || exit 2

# The one setup every attribution arm shares: L's declaration gains the rows R already carries.
ATTR_ROWS="cat ${PFX}attr/rows.txt >> $B"

# ---------------------------------------------------------------- the sentinel pair, round 2 R2
# The runner's `SWEEP_NOBASELINE_RX` is a prose pin of a phrase the unattended suite owns, and
# nothing joined them: a one-word reword of the owner's refusal makes `nobase` never fire, the next
# calibrate READS a refusing group as a baseline, and D3 returns silently while every D3 arm below
# stays green on the fixture's copy. This arm reads BOTH real files — the pin extracted at the top
# of this file, the owner's `echo "FAIL check_emitted: …"` line grepped for it verbatim — so a
# reword of either side reds here in seconds. Observed RED on a scratch copy of the owner with one
# word changed.
arm "the runner's no-baseline sentinel is non-empty and the unattended suite's FAIL check_emitted line carries it verbatim" 0 \
    "sentinel pinned: " \
    'true' \
    "[ -n '$NOBASE_RX' ] && grep -qF -- 'echo \"FAIL check_emitted: $NOBASE_RX' '$NOBASE_OWNER' && echo 'sentinel pinned: $NOBASE_RX'"

# ---------------------------------------------------------------- --check, both directions
arm "control · a clean declaration passes --check" 0 "declaration clean" \
    'true' "$R --check"

arm "a HELD leg with no budget row reds, because a suite arriving without one would be exempt by arriving" 1 \
    "these HELD legs carry no budget row" \
    "grep -v '^held one' $B > tmp.b && mv tmp.b $B && git add -A" \
    "$R --check"

arm "a row naming a path git does not track reds" 1 "which git does not track" \
    "printf 'ghost\t60\tbash ${PFX}suite-ghost.sh\tworst of 3 readings 5s, x1.5\n' >> $B" \
    "$R --check"

arm "a row with no argv and no leg of that name reds" 1 "has no argv and no leg of that name" \
    "printf 'orphan\t60\t\tworst of 3 readings 5s, x1.5\n' >> $B" \
    "$R --check"

# ---------------------------------------------------------------- the plant-count token, TOOL-dPlacedRequest-99 S5
# A row running `<tool root>/loop/<module>.py` carries `plants=<n>` equal to the module's PLANTS
# once IMPORTED. The scratch module declares two plants and grows a third by `PLANTS.update`, the
# shape the loop kit's budget module has, so a static count of its literal reads 2. The control
# carries 3 and passes, counting the one row it graded; the token of 2 and a token of 4 each red,
# naming the row and the runtime count. Staged against a runner with no such check, both pass.
# The module sits where the runner's check looks, `<tool root>/loop/`, held in a variable as a fixture
# names a kit directory it lays out.
PT_LOOP="${PFX}loop"
PT_MOD="mkdir -p $PT_LOOP && printf 'PLANTS = {\"a\": 1, \"b\": 2}\nPLANTS.update({\"c\": 3})\n' > $PT_LOOP/zq_plants.py"
arm "TOOL-dPlacedRequest-99 S5 control · a loop-kit row whose plants= token equals its module's runtime PLANTS passes --check" 0 \
    "plant tokens graded 1 row(s), 0 finding(s)" \
    "$PT_MOD && printf 'zq fixtures\t60\tbash ${PFX}suite-ok.sh $PT_LOOP/zq_plants.py\tplants=3 a fixture row\n' >> $B && git add -A" \
    "$R --check"
arm "TOOL-dPlacedRequest-99 S5 a module that grows PLANTS by update after declaring two reds a row whose token reads 2" 1 \
    "row 'zq fixtures' carries plants=2, and $PT_LOOP/zq_plants.py's PLANTS holds 3 plant(s) once imported" \
    "$PT_MOD && printf 'zq fixtures\t60\tbash ${PFX}suite-ok.sh $PT_LOOP/zq_plants.py\tplants=2 a fixture row\n' >> $B && git add -A" \
    "$R --check"
arm "TOOL-dPlacedRequest-99 S5 a mismatched plants= token reds, naming the row and the runtime count" 1 \
    "row 'zq fixtures' carries plants=4, and $PT_LOOP/zq_plants.py's PLANTS holds 3 plant(s) once imported" \
    "$PT_MOD && printf 'zq fixtures\t60\tbash ${PFX}suite-ok.sh $PT_LOOP/zq_plants.py\tplants=4 a fixture row\n' >> $B && git add -A" \
    "$R --check"
# A module that fails to import is a finding naming it, never a row passed over as running no plants.
arm "TOOL-dPlacedRequest-99 S5 a loop-kit module that fails to import reds, naming the row and the module" 1 \
    "row 'zq fixtures' runs $PT_LOOP/zq_plants.py, which did not import" \
    "$PT_MOD && printf 'raise RuntimeError(\"zq import refused\")\n' >> $PT_LOOP/zq_plants.py && printf 'zq fixtures\t60\tbash ${PFX}suite-ok.sh $PT_LOOP/zq_plants.py\tplants=3 a fixture row\n' >> $B && git add -A" \
    "$R --check"

# ---------------------------------------------------------------- the floor against its row, TOOL-dIndexedDesign-16
# A unit that adds arms raises its suite's assertion floor and leaves the budget row, which then prices the smaller suite.
# --check prints each such row and stays green, and a row re-declared beside the raise is not printed. Staged against a
# runner with no such read, neither phrase prints. The commit between is what makes the row older than the floor.
FD_ROW="printf 'zq floor\t60\tbash ${PFX}suite-floor.sh\tmeasured 2s on node t 2026-09-07, x1.5\n' >> $B"
FD_RAISE="printf 'FLOOR_ASSERTIONS=3\n' > ${PFX}suite-floor.sh && $FD_ROW && git add -A && git commit -q -m priced && printf 'FLOOR_ASSERTIONS=5\n' >> ${PFX}suite-floor.sh"
arm "TOOL-dIndexedDesign-16 a suite whose floor rose since its budget row moved is printed by --check, and no red" 0 \
    "where ${PFX}suite-floor.sh had the floor 3, and it has 5 now" \
    "$FD_RAISE" "$R --check"
arm "TOOL-dIndexedDesign-16 control · a row re-declared beside the raise is not" 0 \
    "floors compared with 1 row(s), 0 rose since the row moved" \
    "$FD_RAISE && sed 's/measured 2s on node t/measured 4s on node t/' $B > tmp.b && mv tmp.b $B" "$R --check"

# ---------------------------------------------------------------- the shard token, TOOL-aBatchedArm-4 S1
# `--shard 1/8` carries a slash and is not a path. The predicate that admits it is a REGEX over the
# whole token; a glob's `[0-9]*` is one digit then anything, so the second arm is the direction the
# glob would have lost: a digit-led directory name is still handed to git and still reds.
arm "a numeric-ratio token such as --shard 1/8 is admitted by --check, because it is not a path" 0 \
    "declaration clean" \
    "for i in 1 2 3 4 5 6 7 8; do printf 'sharded %s\t60\tbash ${PFX}suite-ok.sh --shard %s/8\tmeasured 2s on node t 2026-09-07, x1.5\n' \$i \$i; done >> $B && git add -A" \
    "$R --check"

# ---------------------------------------------------------------- the shard join, TOOL-aBatchedArm-3 S4
# Ported from the gov canary's shard contract, FORWARD half only: a script called with `--shard`
# is called at one arity and every index 1..n is declared once. Seven of eight rows report green on
# their own, which is green-by-absence one row at a time — so the arm above stages the COMPLETE set
# and this one deletes a row from it. The second arm is the half deliberately NOT ported: a suite
# that declares `SHARD_ARITY` and is called whole is a declaration this file is right to carry.
arm "a deleted shard row reds the join NAMING the missing index, rather than seven green rows" 1 \
    "no row for index 5" \
    "for i in 1 2 3 4 6 7 8; do printf 'sharded %s\t60\tbash ${PFX}suite-ok.sh --shard %s/8\tmeasured 2s on node t 2026-09-07, x1.5\n' \$i \$i; done >> $B && git add -A" \
    "$R --check"

arm "a suite that declares SHARD_ARITY and is called WHOLE is not graded by the join" 0 \
    "declaration clean" \
    "printf '#!/usr/bin/env bash\nSHARD_ARITY=2\nexit 0\n' > ${PFX}suite-arity.sh && printf 'whole\t60\tbash ${PFX}suite-arity.sh\tmeasured 2s on node t 2026-09-07, x1.5\n' >> $B && git add -A" \
    "$R --check"

arm "a DIGIT-LED untracked path is still refused by name, so the ratio predicate is a regex and not a glob" 1 \
    "names '1abc/2suite.sh', which git does not track" \
    "printf 'digitled\t60\tbash 1abc/2suite.sh\tmeasured 2s on node t 2026-09-07, x1.5\n' >> $B && git add -A" \
    "$R --check"

# An EMPTY declaration passes BOTH directions by finding nothing in either, which is the vacuity the
# runner's own liveness line exists to refuse.
arm "an EMPTY declaration reds rather than passing both directions by finding nothing" 1 \
    "the declaration is EMPTY, so both directions above passed by finding nothing" \
    "printf '# only a comment\n' > $B && printf '%s\n' '[]' > $LEGS && git add -A" \
    "$R --check"

# ---------------------------------------------------------------- --rank
arm "--rank orders the population and names the set carrying the declared share" 0 \
    "the declared share is carried by the TOP" \
    'true' "$R --rank"

arm "--rank REFUSES a reading whose CONDITION it does not recognise, and computes no share at all" 1 \
    "carry no reading whose CONDITION this verb recognises" \
    "printf 'carried\t60\tbash ${PFX}suite-ok.sh\tcarried verbatim from somewhere else\n' >> $B && git add -A" \
    "$R --rank"

arm "--rank REFUSES when the declaration states no share, rather than defaulting one" 1 \
    "the declaration states no port-majority-share" \
    "grep -v 'port-majority-share' $B > tmp.b && mv tmp.b $B" \
    "$R --rank"

arm "--rank REFUSES a declaration that ranks no row at all" 2 \
    "ranked NO row at all, so this verb graded nothing" \
    "grep '^#' $B > tmp.b && mv tmp.b $B" \
    "$R --rank"

# ---------------------------------------------------------------- the declared mode, TOOL-aBatchedArm-4 S2
# A bare run REFUSES. It used to be the serial default, and the one caller that reported cost read
# only the exit code, so a silent pooled default would have printed GREEN with every budget withheld
# and a silent serial one was a contract nobody had written down. The five arms below that used to
# invoke the runner bare now declare --serial; this one is the refusal, and the marker suite is
# what proves "executes no suite" rather than the runner asserting it.
arm "a run with NO mode REFUSES naming both spellings, and executes no suite" 2 \
    "declares --serial or --pooled" \
    "sed -i 's|bash ${PFX}suite-ok.sh|bash ${PFX}suite-mark.sh|' $B" \
    "( $R; rc=\$?; [ -e ran.marker ] && exit 99; exit \$rc )"

# The refusal sits AFTER --check and --list: both execute nothing and take no mode, and --check is
# the unguarded bar leg, so a refusal above it would red every bar. The control arm at the top of
# this file is the --check half; this is --list.
arm "--list takes no mode and is not refused, because it executes nothing" 0 \
    "declared total" \
    'true' "$R --list"

# ---------------------------------------------------------------- the run, and its liveness
# AND IT SITS BEFORE THE FILTER-LIVENESS REFUSAL, which still fires by name under a declared mode:
# the mode is the invocation's shape, the filter its content, and a wrong filter still reds.
arm "a --kit filter matching nothing REFUSES, because an unknown filter and a clean sweep look alike" 2 \
    "so this run graded NOTHING at all" \
    'true' "$R --serial --kit ${PFX}nowhere"

arm "a population whose every suite passes reports GREEN and says none of it runs on the bar" 0 \
    "self-tests GREEN" \
    'true' "$R --serial"

arm "a suite that fails reds the run" 1 "self-tests RED" \
    "sed -i 's|bash ${PFX}suite-ok.sh|bash ${PFX}suite-red.sh|' $B" \
    "$R --serial"

arm "a suite that overruns its declared budget reds and NAMES the number it broke" 1 \
    "OVER BUDGET" \
    "sed -i 's|free one\t60|free one\t1|; s|bash ${PFX}suite-ok.sh|bash ${PFX}suite-slow.sh|' $B" \
    "$R --serial"

# ---------------------------------------------------------------- the owner's opt-in, TOOL-aWarnedSuite-2 S6
# A carrier row beside a plain one, under CLAUDECODE with no grant: the carrier is asked once at the
# population, before any mode reads it, so its body never runs, the plain rows still run, and the
# run exits 77, never 0. With a grant for the carrier both run and the exit is 0. The fixture's
# session id is id-shaped and its grant file sits in the arm copy's own git dir.
WS2_ROW="printf 'optin row\t60\tbash ${PFX}suite-optin.sh\tfixture\n' >> $B && git add -A"
WS2_RUN="CLAUDECODE=1 CLAUDE_CODE_SESSION_ID=ws2fixture $R --serial"
arm "WS2 AC9 under CLAUDECODE with no grant the carrier row is skipped, its body never runs, the run exits 77" 77 \
    "skipped — suite-optin.sh · owner opt-in absent" \
    "$WS2_ROW" "($WS2_RUN; rc=\$?; [ ! -e optin.marker ] || exit 9; exit \$rc)"
arm "WS2 AC9 the plain rows still run beside the skipped carrier, and the summary counts the skip" 77 \
    "1 skipped for want of the owner's opt-in" \
    "$WS2_ROW" "($WS2_RUN; rc=\$?; [ ! -e optin.marker ] || exit 9; exit \$rc)"
arm "WS2 AC9 with a grant for the carrier every row runs and the exit is 0" 0 \
    "self-tests GREEN" \
    "$WS2_ROW && mkdir -p .git/suite-grants && printf '%s\tws2fixture\tsuite-optin.sh\n' \"\$EPOCHSECONDS\" > .git/suite-grants/ws2fixture.tsv" \
    "($WS2_RUN; rc=\$?; [ -e optin.marker ] || exit 9; exit \$rc)"

# ---------------------------------------------------------------- the state field is READ
# The run loop used to ignore `$state` entirely, and the emitter used to accept any budget. Together
# that made a row with an empty budget print a GREEN line at 0s for a suite it never executed: the
# empty column collapsed under IFS=tab, argv read back empty, `eval ""` returned 0, and the budget
# comparison errored into "not over budget". Both halves are armed here, in both readers.
arm "a NON-NUMERIC budget is a named refusal in --check, not a row that cannot be graded" 1     "declares a budget that is not a number"     "printf 'lopsided	lots	bash ${PFX}suite-ok.sh	worst of 3 readings 5s, x1.5
' >> $B && git add -A"     "$R --check"

arm "an EMPTY budget column is caught too, rather than collapsing into the argv" 1     "declares a budget that is not a number"     "printf 'hollow		bash ${PFX}suite-ok.sh	worst of 3 readings 5s, x1.5
' >> $B && git add -A"     "$R --check"

arm "the RUN loop refuses a row it cannot resolve instead of printing ok for a suite it never ran" 1     "this row could not be resolved into a runnable suite"     "printf 'hollow		bash ${PFX}suite-ok.sh	worst of 3 readings 5s, x1.5
' >> $B && git add -A"     "$R --serial"

# ---------------------------------------------------------------- the row's shape, TOOL-aOrientedCast-12
# A row ONE TAB SHORT slid its reading into the argv column, and every reader took that prose as the
# suite's command: --check found no slash in it to look up, and the run loop `eval`'d it to exit 127.
# The live instance was the `roles render selftest` row. A row whose own argv begins with no launcher
# the manifest uses and names no path is the same class written with all four fields.
arm "a row one tab short is a named refusal in --check, because its reading would run as its argv" 1 \
    "does not carry the four tab-separated fields" \
    "printf 'short\t60\tmeasured 2s on node t 2026-09-07, x1.5\n' >> $B && git add -A" \
    "$R --check"

arm "a four-field row whose argv is prose reds --check, because no launcher and no path begins it" 1 \
    "reads as prose rather than a command" \
    "printf 'prosaic\t60\tmeasured 1s\tworst of 3 readings 5s, x1.5\n' >> $B && git add -A" \
    "$R --check"

arm "the RUN loop refuses a row one tab short as BADROW instead of running its reading" 1 \
    "BADROW: this row could not be resolved into a runnable suite" \
    "printf 'short\t60\tmeasured 2s on node t 2026-09-07, x1.5\n' >> $B && git add -A" \
    "$R --serial"

# ---------------------------------------------------------------- --sweep, TOOL-aPooledSweep-1
# The pool answers ONE question and issues no cost verdict, so every arm here reads the sweep
# verdict and none of them reads a budget. The budget arms above still read the serial mode.
arm "--sweep over a green population exits 0 and SAYS it graded no cost" 0 \
    "NO cost verdict was issued" \
    'true' "$R --sweep"

arm "--sweep prints the width pair it chose BEFORE the first verdict, so the invariant is checkable" 0 \
    "(outer " \
    'true' "$R --sweep"

# RE-LABELLED at TOOL-aBatchedArm-5: under parity a suite that exits 1 with one FAIL line and no
# trailer is a MISMATCH against its (0, 0, -) seed, and the row's own output is still printed
# beneath it by the grep S4 preserves — the want-string is that output, unchanged.
arm "--sweep reds a suite whose exit and FAIL count miss its baseline as MISMATCH, and prints that suite's OWN output beneath its row" 1 \
    "FAIL something" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-red.sh|' $B" \
    "$R --sweep"

# A suite past its bound did not FAIL and did not finish, and rendering it as either loses that.
# suite-slow.sh sleeps 3s; a budget of 1 with the fixture's 1 s seed bounds at max(1, 1) + max(1,
# 1.0 x 1) = 2s — the evidence shape (TOOL-aBatchedArm-5 S1), where the factor once gave 1 x 2.
arm "a suite past its evidence bound is TIMEOUT, distinguishable from both ok and MISMATCH" 1 \
    "TIMEOUT" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t1\tbash ${PFX}suite-slow.sh|' $B" \
    "$R --sweep"

# The wall borrowed from run-gates.sh --print-profile was 10800s against a population declaring
# 13600s for one suite, so it would have killed every real sweep for arriving on time. The
# arithmetic is now a refusal rather than a comment; the largest bound it compares against is the
# evidence one, 120s for a budget-60 row with a 1 s seed.
arm "a run wall BELOW the largest per-suite bound REFUSES rather than killing the run on time" 2 \
    "would be killed before its" \
    'true' "SELFTEST_WALL=5 $R --sweep"

# The factor-absent refusal arm that stood here is RETIRED with the `sweep-ceiling-factor:` header
# (TOOL-aBatchedArm-5 S1): nothing derives a bound from a factor any more, so there is no
# absence to refuse. Its successor is the no-reading refusal below.

# The bound is a probed capability. lib-selftest.sh runs UNBOUNDED without it, which is right for
# arms that are seconds long and fatal here, where one hang suppresses every verdict line.
arm "--sweep REFUSES when no timeout binary resolves, instead of running the bound silently inert" 2 \
    "found none of" \
    'true' "SELFTEST_TIMEOUT_BIN=definitely-not-a-binary $R --sweep"

arm "a --sweep filter matching nothing REFUSES, exactly as the serial mode's does" 2 \
    "so this run graded NOTHING at all" \
    'true' "$R --sweep --kit ${PFX}nowhere"

# ---------------------------------------------------------------- the withheld verdict, TOOL-aPooledSweep-2
# The pool's readings are contended by construction, so the budget comparison is WITHHELD rather
# than passed. Withheld is not passed: the count is stated on every run, and the row says so too.
arm "every pooled row carries its cost verdict, and that verdict is 'withheld'" 0 \
    "cost withheld" \
    'true' "$R --sweep"

arm "the sweep STATES how many cost verdicts it withheld, so a green sweep is never budget-clean" 0 \
    "cost verdict(s) WITHHELD under pooled@" \
    'true' "$R --sweep"

arm "the sweep names the SERIAL mode as where a cost verdict comes from" 0 \
    "for a cost verdict, run the serial mode" \
    'true' "$R --sweep"

# ---------------------------------------------------------------- --pooled, TOOL-aBatchedArm-4 S2/S5
# --pooled is the declared spelling of the branch --sweep reaches, so the arms above cover its
# mechanism; these cover the spelling, the pair of verdicts one suite gets under the two modes,
# and the three remedies that now name a mode instead of the bare form (S6).
arm "--pooled over a green population exits 0 and SAYS it graded no cost" 0 \
    "NO cost verdict was issued" \
    'true' "$R --pooled"

# THE PAIR. One suite, one budget, two modes, two verdicts. suite-mid.sh sleeps 5s against a
# budget of 4: --serial grades it OVER BUDGET, --pooled withholds — the bound is max(4, 1 s seed)
# + max(1, 1.0 x 4) = 8s, so the suite finishes and the withholding is the ONLY thing standing
# between it and a verdict. (The factor once gave the same 8 s as 4 x 2; the seed is sized so the
# evidence shape clears the 5 s sleep by the same margin.)
arm "under --serial a breaching suite gets OVER BUDGET, because an uncontended clock can grade it" 1 \
    "OVER BUDGET" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t4\tbash ${PFX}suite-mid.sh|' $B" \
    "$R --serial"

arm "under --pooled the SAME breaching suite is 'cost withheld' and the run is green, not OVER BUDGET" 0 \
    "cost withheld" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t4\tbash ${PFX}suite-mid.sh|' $B" \
    "$R --pooled"

# THE REMEDIES NAME A MODE. Three lines interpolate the runner's own path, so a grep over the
# source could not have caught one still spelling the bare form; each is exercised instead.
arm "the missing-timeout refusal names --serial as the remedy, not the bare form" 2 \
    "Use --serial, which reports each suite" \
    'true' "SELFTEST_TIMEOUT_BIN=definitely-not-a-binary $R --pooled"

arm "a completed pooled run points at --serial for a cost verdict, by its own path" 0 \
    "for a cost verdict, run the serial mode: $R --serial" \
    'true' "$R --pooled"

# RE-CUT at TOOL-aBatchedArm-5 S4 to the parity wording: a pooled RED is a parity red and is not
# told to confirm itself serially; it names the calibrate, by the runner's own path, as what
# takes a repaired suite's new baseline.
arm "a RED pooled run names the calibrate as the remedy for a MISMATCH, by its own path, not a serial re-run" 1 \
    "one calibrate away: $R --pooled --calibrate" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-red.sh|' $B" \
    "$R --pooled"

# --rank sorts by recorded seconds, and a contended reading sorted against serial ones ranks the
# CONDITIONS. Nothing refused one until now: CONDS' second pattern accepts any text after the
# seconds, and a match there is what RANKS a row rather than what refuses it.
arm "--rank REFUSES a pooled reading by name rather than sorting it as a direct one" 1 \
    "carry no reading whose CONDITION this verb recognises" \
    "printf 'contended\t60\tbash ${PFX}suite-ok.sh\tmeasured 42s pooled@8x1 on node t 2026-09-07, x1.5\n' >> $B && git add -A" \
    "$R --rank"

# THE OTHER EDGE. A refusal that also drops the ordinary rows is a blanket, not a predicate, and the
# arm above cannot tell the two apart on its own.
arm "the same file WITHOUT the pooled row still ranks, so the refusal is a predicate not a blanket" 0 \
    "the declared share is carried by the TOP" \
    'true' "$R --rank"

# THE EMITTER AND THE READER, JOINED. The two arms above hand-type the tag on both sides, so they
# observe the refusal and observe nothing about whether it matches what --sweep actually prints.
# This one CAPTURES the tag from a real sweep and feeds that exact string to --rank; a spelling
# drift on either side reds here and nowhere else.
arm "the tag --sweep EMITS is the tag --rank refuses, captured rather than hand-typed" 1 \
    "carry no reading whose CONDITION this verb recognises" \
    'bash '"${PFX}roundtrip.sh"'' \
    "$R --rank"

# ---------------------------------------------------------------- pool safety, TOOL-aPooledSweep-3
# The private TMPDIR is the redirection; the fingerprint is the observation that it held. Neither
# is a sandbox, and the arms below claim no more than that.
# RE-LABELLED at TOOL-aBatchedArm-5: the row is a MISMATCH against its (0, 0, -) seed, and the
# want-string is the suite's own FAIL line, still printed beneath the row.
arm "each pooled suite gets its own TMPDIR, so a mktemp inside it cannot collide with a sibling (a MISMATCH row, its own output beneath)" 1 \
    "FAIL scratch-under-tmpdir" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-tmpdir.sh|' $B" \
    "$R --sweep"

# TOOL-dQuietDisk-37 S11: `--serial` runs its rows under the runner's own root too, so the EXIT trap
# removes their scratch. Red when the export line is dropped, and the row reads the ambient TMPDIR.
arm "each serial suite's TMPDIR, TEMP and TMP name the runner's owned gate-work root" 1 \
    "FAIL tmp-in-runner-root" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-tmproot.sh|' $B" \
    "$R --serial"

arm "a suite that writes into a TRACKED file reds the sweep as UNSOUND after the pool drains" 1 \
    "THE SWEEP IS UNSOUND" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-dirty.sh|' $B" \
    "$R --sweep"

# S4: a whole-run fingerprint CANNOT attribute, so it must not pretend to. The refusal names the
# serial mode as the tool that can, rather than guessing at a culprit.
arm "the unsound verdict refuses to name a culprit suite and names the serial re-run instead" 1 \
    "Re-run the SERIAL mode, which can" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-dirty.sh|' $B" \
    "$R --sweep"

# THE OTHER EDGE, and the reason the git-common-dir arm was deleted rather than narrowed: that
# directory is written by the bar itself and by every sibling worktree, so a fingerprint over it
# reds on innocent runs. This arm pins that it does not.
arm "a suite writing into the GIT COMMON DIR does not red the sweep, which is why that arm was dropped" 1 \
    "tree fingerprint MATCHED" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-gitdir.sh|' $B" \
    "$R --sweep"

# A CLEAN SWEEP SAYS THE CHECK FIRED. A run where the fingerprint never ran and one where it
# passed are the same silence otherwise.
arm "a clean sweep STATES that the fingerprint matched, rather than being silent about it" 0 \
    "tree fingerprint MATCHED before and after" \
    'true' \
    "$R --sweep"

# LIVENESS. `git status --porcelain` is EMPTY on a clean tree, so emptiness cannot be the test:
# what is asserted is that the command SUCCEEDED, and a failure refuses before any suite runs.
arm "a fingerprint that cannot be TAKEN refuses before running anything, rather than reading clean" 2 \
    "a sweep would be UNGRADED" \
    "mkdir -p shim && cp ${PFX}git-nostatus.sh shim/git && chmod +x shim/git" \
    "PATH=\"\$PWD/shim:\$PATH\" $R --sweep"

# THE INVARIANT AS REACHED, not as printed. The width-pair arm reads what the pool was ASKED for; a
# pool that ran wider than its outer bound would satisfy that arm and break the composite invariant
# the whole re-division rests on. This reads the stamps the pool actually produced.
arm "peak concurrency is REPORTED and never exceeds the outer width the run printed" 0     "peak concurrency"     'true' "$R --sweep"

# ---------------------------------------------------------------- the closing review's fold
# THE WALL, SEEN FIRING. Until now its only arm tested the pre-flight refusal, so the kill path had
# never been observed -- and it was dead twice over: the watchdog SIGTERMed the runner itself
# (`$$` in a backgrounded subshell is the PARENT's pid), and a TERMed worker still writes a verdict
# file, so the WALL branch, which only fired on a MISSING one, was unreachable either way.
#
# THE FIXTURE IS BUILT FOR MARGIN. Budget 5 with a 1 s seed under `pooled@1x2` bounds at max(5, 1)
# + max(1, 1.0 x 5) = 10s per suite (the factor once gave the same 10 s as 5 x 2); outer 1 makes
# two waves, so a 10s wall clears the refusal. The first suite sleeps 5s and finishes well inside
# its own bound; the second sleeps 30s, so its own bound would not expire until ~15s. The wall
# lands at 10s -- five seconds clear of both, which is what keeps this arm from being a coin flip.
arm "the run WALL kills an outstanding suite, renders it WALL, and NAMES it" 1 \
    "run wall killed" \
    "sed -i 's|\t60\t|\t5\t|g; s|bash ${PFX}suite-ok.sh|bash ${PFX}suite-long.sh|g' $B && sed -i 's|suite-ok.sh|suite-mid.sh|g' $LEGS" \
    "SELFTEST_WALL=10 SELFTEST_OUTER_WIDTH=1 $R --sweep"

# A POOL OF ONE IS SERIAL, and the peak figure must say so. It said 2, because the overlap test
# used closed intervals on whole-second stamps and every slot handoff double-counted -- which on
# the real population would have redded the peak guard on every green sweep.
arm "a strictly serial pool reports peak 1, not a handoff double-counted as overlap" 0 \
    "peak concurrency 1 of outer 1" \
    'true' \
    "SELFTEST_OUTER_WIDTH=1 $R --sweep"

# A KNOB WITH A TYPO MUST NOT BE SILENTLY DISCARDED. Both of these used to fall through their case
# arms, leaving the operator believing a bound or a width they never got.
arm "a non-numeric SELFTEST_OUTER_WIDTH REFUSES rather than being silently ignored" 2 \
    "which is not a positive" \
    'true' \
    "SELFTEST_OUTER_WIDTH=abc $R --sweep"

arm "a non-numeric SELFTEST_WALL REFUSES rather than being silently ignored" 2 \
    "which is not a number of seconds" \
    'true' \
    "SELFTEST_WALL=soon $R --sweep"

# THE WALL MUST STOP THE DISPATCH, not merely kill what is running. Pointing the watchdog's kill at
# the workers -- which is correct -- removed the only thing that ended the run, because the runner
# used to be the thing being killed. Reproduced at 16 s, 17 s and 23 s against a 10 s wall before
# the guard went in.
# The appended rows `three` and `four` are SEEDED under the token this arm runs at, `pooled@1x2`,
# because an unevidenced row refuses the whole run by name before anything is dispatched.
arm "the wall STOPS the dispatch, so a suite it never reached is reported UNRUN rather than killed" 1 \
    "NEVER RUN and are UNGRADED" \
    "sed -i 's|\t60\t|\t5\t|g; s|bash ${PFX}suite-ok.sh|bash ${PFX}suite-long.sh|g' $B && sed -i 's|suite-ok.sh|suite-mid.sh|g' $LEGS && printf 'three\t5\tbash ${PFX}suite-long.sh\tmeasured 5s on node t 2026-09-07, x1.5\nfour\t5\tbash ${PFX}suite-long.sh\tmeasured 5s on node t 2026-09-07, x1.5\n' >> $B && bash ${PFX}seed.sh three pooled@1x2 1 0 0 - && bash ${PFX}seed.sh four pooled@1x2 1 0 0 - && git add -A" \
    "SELFTEST_WALL=10 SELFTEST_OUTER_WIDTH=1 $R --sweep"

# THE DERIVED WALL IS THE RUN'S STRUCTURAL CEILING, not a multiple of its worst suite. `largest x
# waves` assumed every wave was as slow as the slowest member, which over the real population is
# 2x to 15x the true maximum -- and a backstop that can never fire is not one. Under the evidence
# shape the bounds are (10 + 10) + (60 + 60) = 140 s over one slot — the same 140 s the factor
# once produced as (10 + 60) x 2, which is why the want-string survived the re-cut unchanged.
arm "the derived run wall is the bounded work over the pool, printed so it can be checked" 0 \
    "run wall 140s" \
    "sed -i '0,/\t60\t/{s|\t60\t|\t10\t|}' $B" \
    "SELFTEST_OUTER_WIDTH=1 $R --sweep"

# ---------------------------------------------------------------- --attribute, TOOL-dDerivedDocket-1
# THE QUESTION THIS FLAG ANSWERS is not "did the suite fail" but "did it fail BEFORE this tree
# touched anything". Every arm below runs one fixture suite against `HEAD~1`, and each stages the
# ONE condition it is written for. The fixture's two commits are what make that possible: the arm
# can differ at L, at R, or on both sides, which no single-commit fixture can express.

# S2/AC1. Without the normaliser, A's line carries the scratch worktree's path at R and the working
# tree's at L, compares unequal, and the INHERITED failure reads NEW — which passes the blame for a
# pre-existing failure to the unit that merely ran next.
arm "--attribute separates a failure the BASELINE already had from one only this tree has" 1 \
    "NEW 1 · INHERITED 1 · FIXED 0" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/inherit.sh"

arm "the INHERITED member line NAMES the failure, so a reader can file it rather than re-diagnose it" 1 \
    "INHERITED  FAIL arm A" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/inherit.sh"

arm "the NEW member line names the failure this tree is actually answerable for" 1 \
    "NEW        FAIL arm B" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/inherit.sh"

# S5/AC3. The no-flag loop sets st=1 whenever a suite exits non-zero, and inheriting that is the
# whole defect: it fails every unit for failures filed against other units.
arm "a failure present on BOTH sides is INHERITED and EXITS 0 — inheriting a red is not causing one" 0 \
    "verdict clean" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/both.sh"

arm "that inherited-only suite reads NEW 0, so the token and the counts agree" 0 \
    "NEW 0 · INHERITED 1 · FIXED 0" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/both.sh"

# S3/AC2. An abort produces an EMPTY failure set, which is indistinguishable from a clean run by
# set membership alone — green by absence, and KF14's blocker.
arm "a suite that ABORTS at L with no FAIL line is a DEAD PROBE, never an empty failure set" 1 \
    "DEAD PROBE at L" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/deadl.sh"

arm "a DEAD PROBE at L is EXCLUDED from the attributed count and reds the verdict" 1 \
    "attributed 0 of 1 suite(s)" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/deadl.sh"

arm "the summary counts that dead side separately, so a reader can tell it from a new failure" 1 \
    "DEAD L 1 · DEAD R 0 · OVER 0 · verdict red" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/deadl.sh"

# AC9. The count line is the trap: a rule that also required it to be ABSENT would read a suite
# that printed its count and then died as an empty set.
arm "a suite that prints its COUNT line and then dies is still a DEAD PROBE at L" 1 \
    "DEAD PROBE at L" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/deadl9.sh"

# S1/AC5. A symmetric difference folds FIXED into NEW, which reds a unit for repairing something.
arm "a failure present at R and GONE at L is FIXED, and the exit status is unaffected by it" 0 \
    "FIXED      FAIL arm F" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/fixed.sh"

# F4/AC10. The charter's [cost] says a runner REDS on a cost breach, and the mode every self-test unit
# verifies with is the last place to quietly suspend that.
arm "an L-side budget breach still REDS under --attribute, and names the number it broke" 1 \
    "OVER BUDGET at L" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/over.sh"

arm "that breach is reported APART from NEW, which reads 0, so the two causes never blur" 1 \
    "NEW 0 · INHERITED 0 · FIXED 0 · DEAD L 0 · DEAD R 0 · OVER 1 · verdict red" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/over.sh"

# F5/AC12. A dead R is the baseline being broken, which is exactly the state the unit that FIXES it
# starts from — so failing the run on it leaves that unit unable ever to verify its own fix.
arm "a DEAD PROBE at R alone never reds the run, or the unit fixing that abort could not verify it" 0 \
    "DEAD R 1 · OVER 0 · verdict clean" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/deadr.sh"

arm "that dead baseline is REPORTED rather than silently treated as a clean one" 0 \
    "DEAD PROBE at R" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/deadr.sh"

arm "an L failure over a DEAD R reads NEW and never INHERITED — a dead side has no members" 1 \
    "NEW        FAIL arm A" \
    "$ATTR_ROWS && cp ${PFX}attr/variant-deadr-fail.sh ${PFX}attr/deadr.sh" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/deadr.sh"

arm "a suite dead on BOTH sides reds, or a consumer passes with its own arms never executed" 1 \
    "DEAD L 1 · DEAD R 1" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/deadboth.sh"

# S3. A suite the baseline never declared has no R-side set at all, which reads the same way a dead
# R does: everything at L is this tree's own.
arm "a suite the BASELINE does not declare reads 'absent' at R, and all of its L failures are NEW" 1 \
    " absent" \
    "$ATTR_ROWS" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/absent.sh"

# S4/AC4. The cache is the only reason "each suite once per unit" is affordable across twelve
# units, and the only dangerous way to build it is to write it before the R run returns.
# These three arms need a `timeout` binary for the kill; without one the setup fails LOUDLY as ERR.
arm "a KILLED R run caches nothing, so the next run measures the baseline FRESH" 0 \
    " fresh" \
    "$ATTR_ROWS && timeout -k 1 2 $R --serial --attribute HEAD~1 --kit ${PFX}attr/cache.sh >/dev/null 2>&1; true" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/cache.sh"

arm "a COMPLETED R run is served from the cache next time, which is what bounds the doubled cost" 0 \
    " cached" \
    "$ATTR_ROWS && $R --serial --attribute HEAD~1 --kit ${PFX}attr/cache.sh >/dev/null 2>&1; true" \
    "$R --serial --attribute HEAD~1 --kit ${PFX}attr/cache.sh"

arm "a cached run adds NO worktree entry at all, so the cache is a real saving and not a re-run" 0 \
    "worktree count unchanged" \
    "$ATTR_ROWS && $R --serial --attribute HEAD~1 --kit ${PFX}attr/cache.sh >/dev/null 2>&1; true" \
    "bash ${PFX}attr/wtcount.sh"

# THE CLOSING DIFF REVIEW'S F5. The attribution trap named INT, TERM and HUP beside EXIT and never
# exited, so a signal cleaned up and then RESUMED the suite loop over a deleted scratch root: a false
# verdict, exit 0 or 1 rather than 143, and a second cleanup that reported the removed worktree as
# an orphan. The TERM is placed inside the R run, where the worktree exists, because that is the only
# moment the orphan line can be seen; the worktree must still be gone afterwards.
arm "a TERM mid-suite under --attribute EXITS 143 — no verdict, one cleanup, and no worktree left" 0 \
    "signalled run ended 143" \
    "$ATTR_ROWS" \
    "bash ${PFX}attr/termrun.sh"

# AC8. The flag is additive or it is nothing: every consumer of the no-flag mode predates it. That
# mode is `--serial` since TOOL-aBatchedArm-4 S2, and parity.sh compares it with the BASE bare form.
arm "the SERIAL mode is byte-identical to the runner at BASE, so no attribution path runs without the flag" 0 \
    "default mode matches the BASE runner" \
    'true' \
    "bash ${PFX}attr/parity.sh"

# S6/F2/AC6. The delegating wrapper must forward the flag AND say what it did not attribute — a
# half that runs unattributed and says nothing is the silence this repo keeps filing.
arm "the unattended wrapper FORWARDS --attribute to its self-test half" 0 \
    "attributed 1 of 1 suite(s)" \
    "$ATTR_ROWS" \
    "bash $U --serial --attribute HEAD~1"

arm "and it STATES that its checks half is not attributed, rather than leaving it to be inferred" 0 \
    "the --checks half is NOT attributed" \
    "$ATTR_ROWS" \
    "bash $U --serial --attribute HEAD~1"

# The refusals. An unresolvable baseline must refuse before running anything: running L and calling
# every failure NEW is the worst of both answers.
arm "an --attribute value naming no commit REFUSES before running a single suite" 2 \
    "names no commit in this repository" \
    "$ATTR_ROWS" \
    "$R --serial --attribute deadbeefdeadbeef --kit ${PFX}attr/both.sh"

# A knob accepted and ignored leaves the operator believing a baseline they never got — the same
# shape this file already arms for SELFTEST_WALL and SELFTEST_OUTER_WIDTH.
arm "--attribute combined with a mode that runs nothing REFUSES rather than silently ignoring the flag" 2 \
    "cannot be combined with" \
    'true' \
    "$R --attribute HEAD~1 --list"

# THE MERGE WITH TOOL-aBatchedArm-4. --attribute runs on the serial clock and grades the L side's
# budget, so --pooled, which withholds every cost verdict, is a mode it cannot attribute.
arm "--attribute combined with --pooled REFUSES and names --serial, the clock it runs on" 2 \
    "composes with --serial only" \
    'true' \
    "$R --pooled --attribute HEAD~1"

arm "a bare --attribute with no value REFUSES instead of spinning on a shift that cannot happen" 2 \
    "needs a commit-ish" \
    'true' \
    "$R --attribute"

# ---------------------------------------------------------------- the evidence bound, TOOL-aBatchedArm-5 S1
# Every arm from here to the floor line is that unit's. NONE has been observed RED: owner ruling
# 2026-09-14 (no gate until every unit of the build is built), so each arm's comment states its
# red case from the staged break alone, and the observation is the build's final gate pass.

# THE BOUND IS EVIDENCE. A budget-60 row with a 1 s seed is bounded from the BUDGET: 60 + max(1,
# 60) = 120 s, and the row says which term won and what it read. NOT YET OBSERVED RED — owner
# ruling 2026-09-14; observed at the build's final gate pass. Red when: the bound is budget x
# anything (the factor would print 120 here too, which is why the arm reads the TERM and not only
# the number), or the row names no reading.
arm "a pooled row is bounded from its serial BUDGET when the seeded reading is far below it, and says so" 0 \
    "bounded at 120s: budget won (budget 60s; reading 1s over 1 reading(s) under pooled@2x1 on node t, 2026-09-14)" \
    'true' "$R --pooled"

# A reading ABOVE the budget wins: 200 s seeded against budget 60 bounds at 200 + max(1, 200) =
# 400 s. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: the bound stays at the budget's
# 120 s, i.e. the reading is read and ignored.
arm "a pooled row is bounded from its READING when the seeded reading exceeds its budget, and says so" 0 \
    "bounded at 400s: reading won (budget 60s; reading 200s" \
    "bash ${PFX}seed.sh 'free one' pooled@2x1 200 0 0 -" \
    "$R --pooled"

# THE RUN WALL IS DERIVED FROM THE EVIDENCE BOUNDS: (120 + 400) over 2 slots is 260, floored at the
# largest bound, 400. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: the wall is the
# budget-derived 120 s, or is not floored at the largest bound.
arm "the run wall is ceil(sum of evidence bounds / outer) floored at the largest evidence bound" 0 \
    "run wall 400s" \
    "bash ${PFX}seed.sh 'free one' pooled@2x1 200 0 0 -" \
    "$R --pooled"

# And the below-the-largest refusal compares against THAT bound. NOT YET OBSERVED RED — owner
# ruling 2026-09-14. Red when: a 300 s wall is accepted over a 400 s evidence bound.
arm "a run wall below the largest EVIDENCE bound refuses, naming that bound" 2 \
    "population is 400s (an evidence bound)" \
    "bash ${PFX}seed.sh 'free one' pooled@2x1 200 0 0 -" \
    "SELFTEST_WALL=300 $R --pooled"

# THE FACTOR IS RETIRED, not merely unread: a `sweep-ceiling-factor:` header staged back into the
# declaration changes nothing. 3 rather than 2, because 60 x 2 is the same 120 the evidence bound
# gives and could not discriminate. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: any
# factor-derived bound (180 s) or wall prints.
arm "a sweep-ceiling-factor header staged back in is IGNORED — the bound and the wall are the evidence ones" 0 \
    "bounded at 120s: budget won" \
    "printf '# sweep-ceiling-factor: 3\n' >> $B" \
    "$R --pooled"

# THE ABSENT MARGIN REFUSES, naming the file: a silent zero-margin default is a bound nobody chose.
# NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: the run proceeds with no margin file.
arm "a pooled run with the margin file absent REFUSES naming it, rather than defaulting a headroom" 2 \
    "no margin declared at" \
    "rm ${PFX}${KIT}/ceiling-margin.txt" \
    "$R --pooled"

# ---------------------------------------------------------------- the no-reading refusal, S1 / AC2
# A row with no reading under (row, token, node) REFUSES the run — naming the row, the token and
# --calibrate — and executes NOTHING: the marker suite is the row that DOES have a reading, and it
# must not run either. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: the run proceeds
# under any bound (rc 99 from the marker: a factor wearing a refusal's name).
arm "a row with NO reading under this token and node REFUSES the pooled run by name, naming --calibrate, and executes no suite" 2 \
    "NO pooled reading under pooled@2x1 on node t" \
    "grep -v '^free one' $E > tmp.e && mv tmp.e $E && sed -i 's|suite-ok.sh|suite-mark.sh|' $LEGS && git add -A" \
    "( $R --pooled; rc=\$?; [ -e ran.marker ] && exit 99; exit \$rc )"

# A reading under a FOREIGN node is no reading here: the key carries the node because unit 3
# measured 47 to 60 s on node `a` against ~2 s elsewhere. NOT YET OBSERVED RED — owner ruling
# 2026-09-14. Red when: a row keyed on node `z` bounds a run on node `t`.
arm "a row evidenced only under a FOREIGN node tag refuses the same way" 2 \
    "NO pooled reading under pooled@2x1 on node t" \
    "sed -i 's|\tt\t|\tz\t|' $E && git add -A" \
    "$R --pooled"

# With the registry row deleted, the node cannot be resolved and the run refuses NAMING THE USER —
# never falling back to a hostname the registry does not know. NOT YET OBSERVED RED — owner ruling
# 2026-09-14. Red when: the run resolves a node from anything but the registry, or runs.
arm "with the charter's registry row deleted, a pooled run refuses naming the user, never a hostname" 2 \
    "no registry row matches user" \
    "grep -v '^| \`t\`' AGENTS.md > tmp.a && mv tmp.a AGENTS.md" \
    "$R --pooled"

# ---------------------------------------------------------------- --calibrate, S2 / AC3, AC8
# The bootstrap grades NOTHING: no OVER BUDGET, no TIMEOUT, no sweep verdict — the subject greps
# for each and exits 99 on a hit, so the arm reds on any verdict as well as on a missing summary.
# NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: a calibration prints a verdict.
arm "--pooled --calibrate runs every selected row under the serial-sum wall and grades nothing, saying so" 0 \
    "calibrated 2 row(s), 0 red, graded none" \
    'true' \
    "( out=\$($R --pooled --calibrate); rc=\$?; printf '%s\n' \"\$out\" | grep -qE 'OVER BUDGET|TIMEOUT|sweep (GREEN|RED)' && exit 99; printf '%s\n' \"\$out\"; exit \$rc )"

# The wall is the serial SUM of the selected budgets, undivided, and it says so. NOT YET OBSERVED
# RED — owner ruling 2026-09-14. Red when: the wall is divided by the width (60) or is any bound.
arm "the calibrate wall is the serial SUM of the selected budgets, undivided, and names the term that won" 0 \
    "run wall 120s = the serial sum (serial sum 120s over 2 budget(s))" \
    'true' "$R --pooled --calibrate"

# SELFTEST_WALL TIGHTENS ONLY. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: a
# SELFTEST_WALL above the sum loosens the wall.
arm "SELFTEST_WALL above the serial sum tightens nothing under --calibrate, and says so" 0 \
    "tightens nothing" \
    'true' "SELFTEST_WALL=999 $R --pooled --calibrate"

# EACH COMPLETED ROW'S READING IS WRITTEN after the closing fingerprint, with its token, tag, rc and
# FAIL count, and the tracked file is changed by a run that still reports MATCHED — the write sits
# outside the fingerprinted window. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: the
# file is unchanged (rc 99), or the write landed inside the window and the run reports UNSOUND.
arm "a calibrate over a clean fixture reports the fingerprint MATCHED and has still changed the evidence file" 0 \
    "tree fingerprint MATCHED before and after" \
    'true' \
    "( $R --pooled --calibrate; rc=\$?; git diff --quiet -- $E && exit 99; exit \$rc )"

# The seed is 30 s so a sub-second suite cannot raise it on a slow box; what is asserted is the
# line's shape — row, token, tag, the kept seconds, rc, FAIL count.
arm "a calibrate prints each reading it wrote with its token, tag, rc and FAIL count" 0 \
    "reading free one under pooled@2x1 on node t: 30s (kept at 30s" \
    "bash ${PFX}seed.sh 'free one' pooled@2x1 30 0 0 -" \
    "$R --pooled --calibrate | grep 'rc 0, 0 FAIL, - executed'"

# SECONDS ARE MONOTONE, rc/fails/executed FOLLOW THE LATEST READING. A 50 s seed re-read by the
# red-by-design shard suite (exit 1, 3 FAIL, 81 executed, under a second) keeps 50 s and takes
# the new triple, readings 2. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: seconds
# fall to the new reading, or rc/fails stay at the old ones.
arm "a second calibrate with a LOWER reading and a different rc updates rc, fails and executed and NOT seconds" 0 \
    $'free one\tpooled@2x1\tt\t50\t1\t3\t81\t2\t' \
    "bash ${PFX}seed.sh 'free one' pooled@2x1 50 0 0 - && sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-shard.sh|' $B" \
    "$R --pooled --calibrate > /dev/null; cat $E"

# And a HIGHER reading raises them: a 1 s seed re-read by a 3 s sleep is raised. NOT YET OBSERVED
# RED — owner ruling 2026-09-14. Red when: the seconds stay at 1.
arm "a calibrate with a HIGHER reading raises that row's seconds, and prints the raise" 0 \
    "reading free one under pooled@2x1 on node t: " \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-slow.sh|' $B" \
    "$R --pooled --calibrate | grep 'raised from 1s'"

# A ROW THE WALL KILLED WRITES NO READING, IS NAMED, AND REDS THE CALIBRATE. Its seed is removed
# first so the file's silence about it is the observation. NOT YET OBSERVED RED — owner ruling
# 2026-09-14. Red when: a walled row's seconds land in the file (rc 99), or the run is green.
arm "a row the calibrate wall kills writes NO reading, is named, and the calibrate exits RED counting it walled" 1 \
    "calibrated 1 row(s), 0 red, 1 walled, 0 untrailed, graded none" \
    "grep -v '^free one' $E > tmp.e && mv tmp.e $E && sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-long.sh|' $B && git add -A" \
    "( SELFTEST_WALL=3 $R --pooled --calibrate; rc=\$?; grep -q '^free one' $E && exit 99; exit \$rc )"

# A COMPLETED EXIT WITH NO TRAILER IS NOT A READING: a suite that exits 0 in under a second and
# prints nothing is `untrailed`, writes nothing, reds the calibrate. NOT YET OBSERVED RED — owner
# ruling 2026-09-14. Red when: the quiet exit is recorded as a reading (rc 99) or the run is green.
arm "a suite that exits 0 with no trailer is UNTRAILED at calibrate: no reading written, the run RED" 1 \
    "calibrated 1 row(s), 0 red, 0 walled, 1 untrailed, graded none" \
    "grep -v '^free one' $E > tmp.e && mv tmp.e $E && sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-quiet.sh|' $B && git add -A" \
    "( $R --pooled --calibrate; rc=\$?; grep -q '^free one' $E && exit 99; exit \$rc )"

# A row the header DECLARES trailer-less is read as rc-plus-FAIL, and the gap is printed on the
# row. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: the declared row is untrailed.
arm "a row the evidence header declares trailer-less is read as rc-plus-FAIL, and the gap is printed" 0 \
    "declared trailer-less: completion NOT witnessed" \
    "sed -i '1i # no-trailer: free one' $E && sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-red.sh|' $B && git add -A" \
    "$R --pooled --calibrate"

# --calibrate OFF --pooled REFUSES naming the pair and executes no suite — three spellings, the
# serial one carrying the marker. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: any
# of them runs a row (rc 99) or writes a reading.
arm "--serial --calibrate REFUSES naming the pair and executes no suite" 2 \
    "--calibrate modifies --pooled and nothing else, and was given with '--serial'" \
    "sed -i 's|bash ${PFX}suite-ok.sh|bash ${PFX}suite-mark.sh|' $B" \
    "( $R --serial --calibrate; rc=\$?; [ -e ran.marker ] && exit 99; exit \$rc )"

arm "--check --calibrate REFUSES naming the pair" 2 \
    "--calibrate modifies --pooled and nothing else, and was given with '--check'" \
    'true' "$R --check --calibrate"

# --check takes no --kit either (round 2 R4): its trailer arm iterated the FILTERED population
# against the whole-file pooled-kit declaration, so `--check --kit <dir outside it>` redded with
# `selects NO row` — a false red on a manual invocation. Refused by name, rc 2, never 1.
arm "--check --kit REFUSES by name with rc 2, never a false red for a filter that selects no pooled-kit row" 2 \
    "--check grades the WHOLE declaration and takes no --kit, and was given '--kit ${PFX}suite-ok'" \
    "printf '# pooled-kit: ${PFX}elsewhere/\n' >> $E && git add -A" \
    "$R --check --kit ${PFX}suite-ok"

arm "a bare --calibrate REFUSES naming the pair" 2 \
    "--calibrate modifies --pooled and nothing else, and was given with 'no mode'" \
    'true' "$R --calibrate"

# ---------------------------------------------------------------- --reset, S2 / AC10
# Exactly the reset row's seconds are lowered, the calibrate ran that row and NO other (the other
# row is the marker suite), and the decision is printed. NOT YET OBSERVED RED — owner ruling
# 2026-09-14. Red when: the other row ran (rc 99), or the reset ran silently.
arm "--reset <row> narrows the calibrate to that row, runs no other, and prints the decision" 0 \
    "RESET free one under pooled@2x1 on node t: dropped its 500s reading" \
    "bash ${PFX}seed.sh 'free one' pooled@2x1 500 0 0 - && bash ${PFX}seed.sh 'held one' pooled@2x1 500 0 0 - && sed -i 's|suite-ok.sh|suite-mark.sh|' $LEGS && git add -A" \
    "( $R --pooled --calibrate --reset 'free one'; rc=\$?; [ -e ran.marker ] && exit 99; exit \$rc )"

# The reset row's seconds are LOWERED to the new reading — 500 to a sub-second suite's — with
# readings back at 1; the awk reads the row back rather than pinning a took that a slow box can
# move by a second. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: the row keeps 500
# (monotone won) or readings is not 1.
arm "--reset lowers exactly that row's seconds to the new reading, readings back at 1" 0 \
    "LOWERED free one" \
    "bash ${PFX}seed.sh 'free one' pooled@2x1 500 0 0 - && bash ${PFX}seed.sh 'held one' pooled@2x1 500 0 0 -" \
    "$R --pooled --calibrate --reset 'free one' > /dev/null; awk -F'\t' '\$1 == \"free one\" && \$4 + 0 < 500 && \$8 == 1 { print \"LOWERED \" \$0 }' $E"

# And NO other row moves. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: the other row's
# 500 s is touched.
arm "--reset moves no other row" 0 \
    $'held one\tpooled@2x1\tt\t500\t0\t0\t-\t1\t' \
    "bash ${PFX}seed.sh 'free one' pooled@2x1 500 0 0 - && bash ${PFX}seed.sh 'held one' pooled@2x1 500 0 0 -" \
    "$R --pooled --calibrate --reset 'free one' > /dev/null; cat $E"

# --reset off --calibrate refuses; --reset naming a row the file lacks refuses; each by name.
# NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: either runs silently.
arm "--reset off --calibrate REFUSES by name" 2 \
    "--reset lowers a row's calibrated seconds and is a modifier of --calibrate" \
    'true' "$R --pooled --reset 'free one'"

arm "--reset naming a row the evidence file lacks REFUSES by name" 2 \
    "--reset names 'ghost', and" \
    'true' "$R --pooled --calibrate --reset ghost"

# ---------------------------------------------------------------- the shape gate, S3 / AC9
# `--check` reds a duplicated key, a seven-field row, a foreign-tag row and an orphaned row, each
# naming the line; `--pooled` REFUSES over a file that will not parse rather than defaulting past
# it. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: --check is green over any of the
# four, or --pooled runs past the bad row.
arm "--check reds an evidence row whose (row, token, node) key repeats, naming the line" 1 \
    "the (row, token, node) key repeats" \
    "printf 'free one\tpooled@2x1\tt\t7\t0\t0\t-\t1\t2026-09-14\n' >> $E && git add -A" \
    "$R --check"

arm "--check reds a seven-field evidence row, naming the line" 1 \
    "7 field(s), not 9" \
    "printf 'free one\tpooled@4x2\tt\t7\t0\t0\t-\n' >> $E && git add -A" \
    "$R --check"

arm "--check reds an evidence row whose node is no tag the registry table carries" 1 \
    "no tag the charter's registry table carries" \
    "printf 'free one\tpooled@4x2\tq\t7\t0\t0\t-\t1\t2026-09-14\n' >> $E && git add -A" \
    "$R --check"

arm "--check reds an ORPHAN evidence row naming no declared budget row" 1 \
    "is an ORPHAN" \
    "printf 'nobody\tpooled@2x1\tt\t7\t0\t0\t-\t1\t2026-09-14\n' >> $E && git add -A" \
    "$R --check"

arm "--check over a well-formed evidence file is green and counts its rows" 0 \
    "4 pooled evidence row(s) well-formed" \
    'true' "$R --check"

# ---------------------------------------------------------------- the trailer rule, statically
# aBatchedArm closing review D4: a suite whose only trailer sits behind `[ "$st" = 0 ] &&` is
# UNTRAILED under --pooled the moment it reds, and the calibrate then writes no reading for it.
# --check holds the rule over the rows under each `# pooled-kit:` the evidence header declares.
# Observed RED first on a clone carrying the five kit suites the review named.
arm "--check reds a pooled-kit row whose script prints its trailer only under [ \$st = 0 ], naming the row and the script" 1 \
    "row 'free one': ${PFX}suite-greenonly.sh prints no trailer outside a" \
    "printf '#!/usr/bin/env bash\nst=1\n[ \"\$st\" = 0 ] && echo \"PASS (1 assertions)\"\nexit \$st\n' > ${PFX}suite-greenonly.sh && printf '# pooled-kit: ${PFX}\n' >> $E && sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-greenonly.sh|' $B && git add -A" \
    "$R --check"

arm "--check skips a pooled-kit row declared no-trailer and counts what it graded" 0 \
    "trailer arm graded 1 row(s) under pooled-kit ${PFX} (1 declared no-trailer)" \
    "printf '#!/usr/bin/env bash\nst=1\n[ \"\$st\" = 0 ] && echo \"PASS (1 assertions)\"\nexit \$st\n' > ${PFX}suite-greenonly.sh && printf '# pooled-kit: ${PFX}\n# no-trailer: free one\n' >> $E && sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-greenonly.sh|' $B && git add -A" \
    "$R --check"

arm "--check with no pooled-kit declared says the trailer arm graded NOTHING rather than passing silently" 0 \
    "no pooled-kit declared so the trailer arm graded NOTHING" \
    'true' "$R --check"

# ---------------------------------------------------------------- the no-baseline sentinel, D3
# A row printing `expected set not yet observed` has its trailer and its own exit, and is still
# NOT a reading: both rows are made sentinels so a byte-unchanged evidence file is the whole
# assertion (rc 99 otherwise), and the seeded MISMATCH below is the same refusal under --pooled.
arm "--pooled --calibrate reds a row whose output carries the no-baseline sentinel as UNTRAILED and writes no reading" 1 \
    "a group with no expected set is a refusal, not a reading" \
    "sed -i 's|${PFX}suite-ok.sh|${PFX}suite-sentinel.sh|g' $B $LEGS && git add -A" \
    "( $R --pooled --calibrate; rc=\$?; git diff --quiet -- $E || exit 99; exit \$rc )"

arm "--pooled renders a sentinel-carrying row MISMATCH even when its (rc, fails, executed) equals the baseline" 1 \
    "a group with no expected set is a refusal, never parity" \
    "bash ${PFX}seed.sh 'free one' pooled@2x1 1 1 1 81 && sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-sentinel.sh|' $B" \
    "$R --pooled"

# The row's output outlives the scratch: the `observed:` line the paste is taken from is in the
# kept file, and the row names it. rc 98 if the file lacks it, 99 if the file is absent.
arm "a calibrate keeps each row's output under gate-logs/selftests and names the path on a row that is not ok" 1 \
    "output: " \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-sentinel.sh|' $B && git add -A" \
    "( $R --pooled --calibrate; rc=\$?; f=\$(git rev-parse --git-dir)/gate-logs/selftests/free_one.out; [ -s \"\$f\" ] || exit 99; grep -q '^    observed: ' \"\$f\" || exit 98; exit \$rc )"

# AND THE KEPT COPY IS MASKED (round 2 R1), the shape of the sibling runner's redaction arm: a
# suite that echoes `https://u:p@example.com` leaves a kept file that lacks the userinfo and keeps
# the host. rc 99 if the file is absent, 98 if the credential survived, 97 if the host did not.
# Observed RED against the runner whose copy was a bare `cp`.
arm "a calibrate's kept per-row output masks URL userinfo and keeps the host, like the sibling runner's durable leg logs" 0 \
    "MASKED userinfo, host kept" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-secret.sh|' $B && git add -A" \
    "( $R --pooled --calibrate > /dev/null; f=\$(git rev-parse --git-dir)/gate-logs/selftests/free_one.out; [ -s \"\$f\" ] || exit 99; grep -q 'u:p@' \"\$f\" && exit 98; grep -q 'example.com' \"\$f\" || exit 97; grep -q '\\*\\*\\*:\\*\\*\\*@example.com' \"\$f\" && echo 'MASKED userinfo, host kept' )"

# ---------------------------------------------------------------- an unsound calibrate, D7
# The inverse of the `fingerprint MATCHED` arm: a suite that writes into a tracked file makes the
# run UNSOUND, and an unsound calibrate writes NOTHING — the other row's clean reading included.
arm "an UNSOUND calibrate writes no reading at all and says so, leaving the evidence file byte-unchanged" 1 \
    "readings NOT written: this calibrate was unsound" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-dirty.sh|' $B && git add -A" \
    "( $R --pooled --calibrate; rc=\$?; git diff --quiet -- $E || exit 99; exit \$rc )"

# ---------------------------------------------------------------- a kill is not a completion, D8
# A DECLARED trailer-less row that outlives the 3 s wall's TERM is KILLed by the worker's grace
# and exits 137: the declared-nt clause took any rc as a reading (D8), and the WALL branch then
# keyed on 143 alone, so the wall's own escalated kill was counted `killed` and the summary named
# a bound the row never hit (round 2 R3). The row is WALL, `walled` counts it, and the
# `run wall killed:` line names it (rc 98 otherwise); its seed is removed first so the file's
# silence about it is the observation (rc 99 otherwise).
arm "a declared trailer-less row the wall KILLs at rc 137 is WALL, not read or killed: no reading written, the row named on the wall line" 1 \
    "(killed by the 3s calibrate wall — NO reading written)" \
    "grep -v '^free one' $E > tmp.e && mv tmp.e $E && sed -i '1i # no-trailer: free one' $E && sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-stubborn.sh|' $B && git add -A" \
    "( out=\$(SELFTEST_WALL=3 $R --pooled --calibrate); rc=\$?; printf '%s\n' \"\$out\"; grep -q '^free one' $E && exit 99; printf '%s\n' \"\$out\" | grep -q 'run wall killed: free one' || exit 98; exit \$rc )"

# ---------------------------------------------------------------- GOV_NODE is a registry tag, D11
# The write path trusted GOV_NODE verbatim while --check refused the row it wrote; both now read
# the same table. The evidence file is byte-unchanged (rc 99 otherwise) and nothing ran.
arm "GOV_NODE naming no registry tag is REFUSED by the calibrate, naming the table, with the evidence file unchanged" 2 \
    "GOV_NODE is 'zz', which is no tag the charter's" \
    'true' \
    "( GOV_NODE=zz $R --pooled --calibrate; rc=\$?; git diff --quiet -- $E || exit 99; exit \$rc )"

# AND THE COMPARISON IS ANCHORED (round 2 R5): the validator was a substring match over the
# space-joined tag list, so two ADJACENT registered tags passed as a node and were written. The
# setup registers a second tag `u` beside `t`, because the fixture's one tag cannot stage the
# adjacency the substring match accepted. Refused by name, rc 2, the file unchanged (rc 99).
arm "GOV_NODE spelling two adjacent registered tags with a space between is REFUSED — the tag match is anchored, not a substring" 2 \
    "GOV_NODE is 't u', which is no tag the charter's" \
    "printf '| \`u\` | someone-else | fixture |\n' >> AGENTS.md" \
    "( GOV_NODE='t u' $R --pooled --calibrate; rc=\$?; git diff --quiet -- $E || exit 99; exit \$rc )"

# THE USER IS MATCHED BY EQUALITY, never as a substring (TOOL-dPlacedRequest-99 S2, the resolver arm
# TOOL-dPlacedRequest-43 S20 owed): a row whose user token is the user's first character, tag `s`, is
# written ABOVE the exact row `t`, and the pooled run still keys its evidence on `t`. Staged against
# the pre-S20 substring `case`, the run resolves `s` and refuses with no reading on node s.
_s2_u=${USERNAME:-$USER}
arm "TOOL-dPlacedRequest-99 S2 a registry row whose user token is a strict substring of the user, tag s, above the exact row t, leaves the pooled evidence keyed on t" 0 \
    "under pooled@2x1 on node t" \
    "printf '# fixture charter\n\n| Tag | Machine/user | Primary tree |\n|-----|---|---|\n| \`s\` | \`%s\` | fixture |\n| \`t\` | \`%s\` | fixture |\n' '${_s2_u:0:1}' '$_s2_u' > AGENTS.md" \
    "$R --pooled"

arm "--pooled over an evidence file that will not parse REFUSES naming the file, rather than defaulting past the row" 2 \
    "will not parse" \
    "printf 'free one\tpooled@4x2\tt\t7\t0\t0\t-\n' >> $E && git add -A" \
    "$R --pooled"

# ---------------------------------------------------------------- AC4: --rank is untouched
# Pooled readings live in their own file, never in the budget file's fourth column, so --rank's
# refusal of `pooled@` has nothing to refuse after a calibrate. NOT YET OBSERVED RED — owner
# ruling 2026-09-14. Red when: a calibrate writes a `pooled@` token into the budget file.
arm "--rank still exits 0 after a calibrate, because pooled readings never enter the budget file" 0 \
    "the declared share is carried by the TOP" \
    'true' "$R --pooled --calibrate > /dev/null; $R --rank"

# ---------------------------------------------------------------- parity, S4 / AC11
# A red-by-design row whose (rc, FAIL, executed) MATCHES its baseline is `ok` and the run is GREEN.
# NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: a matching red-by-design row exits 1.
arm "a red-by-design row whose (rc, fails, executed) matches its baseline renders ok ... matched and the run exits 0" 0 \
    "ok (rc 1, 3 FAIL, 81 executed matched)" \
    "bash ${PFX}seed.sh 'free one' pooled@2x1 1 1 3 81 && sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-shard.sh|' $B" \
    "$R --pooled"

# One whose triple differs is MISMATCH naming both and the acceptance, exit 1. NOT YET OBSERVED
# RED — owner ruling 2026-09-14. Red when: a mismatching triple exits 0 or names one triple only.
arm "a row whose triple differs from its baseline renders MISMATCH naming both triples and the acceptance, and exits 1" 1 \
    "(rc 1, 3 FAIL, 81 executed) against baseline (rc 1, 2 FAIL, 81 executed); --calibrate to take the new baseline, --reset <row> to lower seconds" \
    "bash ${PFX}seed.sh 'free one' pooled@2x1 1 1 2 81 && sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-shard.sh|' $B" \
    "$R --pooled"

# THE FAST RED: exit 1 in under a second on an unbound variable, zero FAIL lines, no trailer,
# against a baseline of three — MISMATCH, never matched. NOT YET OBSERVED RED — owner ruling
# 2026-09-14. Red when: the crash reads as matched, which an rc-only oracle would say.
arm "a row exiting 1 in under a second with zero FAIL lines against a baseline of three is MISMATCH" 1 \
    "(rc 1, 0 FAIL, - executed) against baseline (rc 1, 3 FAIL, 81 executed), and NO trailer in its output" \
    "bash ${PFX}seed.sh 'free one' pooled@2x1 1 1 3 81 && sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-crash.sh|' $B" \
    "$R --pooled"

# A trailer-less completion at GRADE against a seeded green row is MISMATCH too. NOT YET OBSERVED
# RED — owner ruling 2026-09-14. Red when: the quiet exit 0 matches (0, 0, -) by numbers alone.
arm "a suite that exits 0 with no trailer is MISMATCH at grade against a seeded green row" 1 \
    "(rc 0, 0 FAIL, - executed) against baseline (rc 0, 0 FAIL, - executed), and NO trailer in its output" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-quiet.sh|' $B" \
    "$R --pooled"

# THE GREEN SUMMARY names every count at zero. NOT YET OBSERVED RED — owner ruling 2026-09-14.
# Red when: any of the five words is absent from a green summary.
arm "a GREEN pooled summary prints killed, walled, unrun, unstarted and mismatched, each 0" 0 \
    "killed 0 · walled 0 · unrun 0 · unstarted 0 · mismatched 0" \
    'true' "$R --pooled"

# EACH NON-COMPLETION OUTCOME COUNTED UNDER ITS OWN WORD, one fixture row staged into each class,
# the run RED on every one. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: the count
# sits under another word, or the run is green.
arm "the summary counts a row killed at its own bound under 'killed'" 1 \
    "killed 1 · walled 0 · unrun 0 · unstarted 0 · mismatched 0" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t1\tbash ${PFX}suite-slow.sh|' $B" \
    "$R --pooled"

arm "the summary counts a row the wall killed under 'walled'" 1 \
    "killed 0 · walled 1 · unrun 0 · unstarted 0 · mismatched 0" \
    "sed -i 's|\t60\t|\t5\t|g; s|bash ${PFX}suite-ok.sh|bash ${PFX}suite-long.sh|g' $B && sed -i 's|suite-ok.sh|suite-mid.sh|g' $LEGS" \
    "SELFTEST_WALL=10 SELFTEST_OUTER_WIDTH=1 $R --pooled"

arm "the summary counts rows the wall never dispatched under 'unrun'" 1 \
    "killed 0 · walled 1 · unrun 2 · unstarted 0 · mismatched 0" \
    "sed -i 's|\t60\t|\t5\t|g; s|bash ${PFX}suite-ok.sh|bash ${PFX}suite-long.sh|g' $B && sed -i 's|suite-ok.sh|suite-mid.sh|g' $LEGS && printf 'three\t5\tbash ${PFX}suite-long.sh\tmeasured 5s on node t 2026-09-07, x1.5\nfour\t5\tbash ${PFX}suite-long.sh\tmeasured 5s on node t 2026-09-07, x1.5\n' >> $B && bash ${PFX}seed.sh three pooled@1x2 1 0 0 - && bash ${PFX}seed.sh four pooled@1x2 1 0 0 - && git add -A" \
    "SELFTEST_WALL=10 SELFTEST_OUTER_WIDTH=1 $R --pooled"

# THE WORKER-DEATH CLASS: an unbound variable under `set -u` inside the fixture's copy of the
# runner's own worker, staged on the line before it makes its scratch directory, so every worker
# dies before its verdict file exists — the class the runner's own `run_sweep_one` comment records.
# Read as `unstarted`, the run RED. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: a
# row with no verdict file and no wall breach reads GREEN or is counted under another word.
arm "a worker dying under set -u before its verdict file is counted under 'unstarted', the run RED" 1 \
    "killed 0 · walled 0 · unrun 0 · unstarted 2 · mismatched 0" \
    "sed -i 's|^    mkdir -p \"\$d/tmp\" \|\| return\$|    : \"\$SELFTEST_STAGED_UNBOUND\"; mkdir -p \"\$d/tmp\" \|\| return|' $RC && grep -q SELFTEST_STAGED_UNBOUND $RC" \
    "$R --pooled"

arm "the summary counts a completed row that missed its baseline under 'mismatched'" 1 \
    "killed 0 · walled 0 · unrun 0 · unstarted 0 · mismatched 1" \
    "sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-red.sh|' $B" \
    "$R --pooled"

# THE WITHHELD LINE THE KIT RUNNER PARSES SURVIVES parity, because §3's first non-goal keeps the
# cost verdict withheld. NOT YET OBSERVED RED — owner ruling 2026-09-14. Red when: a matched
# red-by-design row is not counted as a withheld cost verdict.
arm "a matched red-by-design row still counts as a WITHHELD cost verdict" 0 \
    "2 cost verdict(s) WITHHELD under pooled@2x1" \
    "bash ${PFX}seed.sh 'free one' pooled@2x1 1 1 3 81 && sed -i 's|free one\t60\tbash ${PFX}suite-ok.sh|free one\t60\tbash ${PFX}suite-shard.sh|' $B" \
    "$R --pooled"

# ---- THE SWEEP'S MEMORY PAUSE. TOOL-aGraftedHelix-7 AC9. The sweep makes the bar's decision before
# ---- each suite it dispatches, with its own count of suites running, and prints the same `memory:`
# ---- line. Red when: the pooled sweep starts its second suite under pressure while the first runs.
MP_DRIVE="bash ${PFX}mempause.sh %s \"$(dirname -- "$RUNNER")/run-gates.sh\" \"$(dirname -- "$RUNNER_REL")\" ${PFX}suite-ok.sh ${RUNNER_REL}"
arm "AC9 at 95 % used the pooled sweep holds its second suite until the first ends, and says so" 0 \
    "AC9 held | memory: 1 pause(s)" '' "$(printf "$MP_DRIVE" 95)"
arm "AC9 at 10 % used both suites start together and the line reads no pause" 0 \
    "AC9 overlapped | memory: no pause" '' "$(printf "$MP_DRIVE" 10)"

run_arms run-selftests.test.sh
