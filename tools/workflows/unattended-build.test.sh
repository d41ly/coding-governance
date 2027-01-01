#!/usr/bin/env bash
# unattended-build.test.sh - arms for the build harness. TOOL-dBriefedPass-4.
#
# WHAT CAN AND CANNOT BE ARMED HERE, said first because the boundary is unusual. A workflow script is
# not executable outside the Workflow runtime: it has no filesystem and its `agent`, `phase`, `log`
# and `workflow` hooks are injected by that runtime. So the GUARDS are driven by evaluating the file
# as the runtime does — the AsyncFunction shape `check-workflow-syntax.js` documents, with stub hooks
# — and the STRUCTURAL claims are asserted over the file's own text.
#
# Asserting over text is weaker than executing and is used only where executing cannot reach: whether
# an `agent(` sits inside a loop is a property of the source, and it is the property the review kit's
# fan-out gate itself judges from the source.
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
check_suite_grant "${0##*/}" "the unattended-build self-test leg"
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "unattended-build.test: not inside a git repository"; exit 2; }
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
_rkd_py=$(resolve_python) || { echo "unattended-build.test: no usable python, so the sibling kits cannot be resolved"; exit 2; }
UNATTENDED_DIR=$(resolve_kit_dir "$_rkd_py" unattended unattended.sh "$HERE") || exit 2
UNATTENDED="${UNATTENDED_DIR##*/}"
HOOKS_DIR=$(resolve_kit_dir "$_rkd_py" hooks scratch-guard.js "$HERE") || exit 2
HOOKS="${HOOKS_DIR##*/}"
ROLES_DIR=$(resolve_kit_dir "$_rkd_py" roles spawn-guard.js "$HERE") || exit 2
POLICY_KIT_DIR=$(resolve_kit_dir "$_rkd_py" policy policy.py "$HERE") || exit 2
POLICY_KIT="${POLICY_KIT_DIR##*/}"
MT_KIT_DIR=$(resolve_kit_dir "$_rkd_py" memory-tree gotchas.py "$HERE") || exit 2
MT_KIT="${MT_KIT_DIR##*/}"
# The run-gates kit, by the pass-leg runner the harness names in `dispatch.args.passLegs`
# (TOOL-aNimbleMend-7): a layout below holds that file under this directory's resolved name.
RUN_GATES_DIR=$(resolve_kit_dir "$_rkd_py" run-gates pass-legs.sh "$HERE") || exit 2
RUN_GATES="${RUN_GATES_DIR##*/}"
# The runtime kit, whose `run.py` and `next.py` the unattended Skill cites: the RA6 and RA7 layouts place both
# behind a receipt, and their absence counts read its own name as `RTK`.
RT_DIR=$(resolve_kit_dir "$_rkd_py" runtime run.py "$HERE") || exit 2
RTK="${RT_DIR##*/}"
# In this suite KIT_REL names the TOOL ROOT, not the kit dir: the prefix without its slash.
KIT_REL="${PFX%/}"; KIT_REL="${KIT_REL:-.}"
# ROOTPFX is a ROOT install's prefix, empty by definition: a fixture that models a root install,
# or a key relative to the tool root, is spelled through it rather than bare (TOOL-aRepatriatedFork-28 S2).
ROOTPFX=""
set -u
st=0; n=0
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)"
F="$HERE/unattended-build.js"
[ -f "$F" ] || { echo "FAIL cannot find unattended-build.js beside this test"; exit 2; }
# THE CHILD IS IN THIS SUITE'S SCOPE, and it has no suite of its own. The parent hands out a roster
# and the child builds one unit off it, so the two halves of the mode contract — the parent PUTTING
# the mode in `dispatch.args` and the child BRANCHING on it — are one property split across two
# files. Arming only the parent's half is what let the child go mode-blind. Both paths are derived
# from `$HERE`, so nothing here spells an install prefix.
C="$HERE/unattended-unit.js"
[ -f "$C" ] || { echo "FAIL cannot find unattended-unit.js beside this test"; exit 2; }
# The driver, for the DERIVED refusal set the child arms read. `$KIT_REL` above is the one knob.
DRV="$ROOT/${UNATTENDED_DIR}/unattended.sh"

same() { n=$((n+1)); if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1 -- got '$2' want '$3'"; st=1; fi }
has()  { n=$((n+1)); case "$2" in *"$3"*) echo "ok   $1" ;; *) echo "FAIL $1 -- output lacked '$3'"; st=1 ;; esac }
hasnt_(){ n=$((n+1)); case "$2" in *"$3"*) echo "FAIL $1 -- output carried '$3' and must not"; st=1 ;; *) echo "ok   $1" ;; esac }

# ---------------------------------------------------------------------------------------------
# THE RUNNER. Evaluates the script the way its runtime does, with stub hooks that RECORD rather than
# spawn. `$1` is a JS expression for `args`; `$2` is a JS object literal mapping a stage prefix, or
# one agent's whole label, to the value its agent returns, or the string `null` to simulate a dead stage.
# `$3` is the SCRIPT, defaulting to the parent — the child runs on the same runtime with the same
# stubs, so pointing this at `$C` is the whole child-side harness.
run_wf() { # args-expr · returns-expr · [script] -> prints the trace, then RESULT/THROW
  node -e '
    const fs = require("fs")
    const src = fs.readFileSync(process.argv[1], "utf8").replace(/^\s*export\s+const\s+meta\s*=/m, "const meta =")
    const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
    const trace = []
    const returns = JSON.parse(process.argv[3])
    // TOOL-dBoundRoles-5 - a returns value `{"__seq": [v1, v2, ...]}` answers the spawns of its key in turn, the
    // last value repeating, so one stage can return null twice and then an object; any other value
    // answers every spawn, as before. TOOL-dBoundRoles-90 - an element `{"__wroteThenNull": "<row>"}` is an
    // agent that died after its write: the spawn traces `wrote:<row>` and answers null.
    const seqAt = {}
    const readSeq = (k) => {
      const v = returns[k]
      if (!v || typeof v !== "object" || !Array.isArray(v.__seq)) return v
      seqAt[k] = (seqAt[k] || 0) + 1
      const s = v.__seq[Math.min(seqAt[k], v.__seq.length) - 1]
      if (!s || Object.keys(s).join() !== "__wroteThenNull") return s
      trace.push("wrote:" + s.__wroteThenNull)
      return null
    }
    const agent = async (prompt, opts) => {
      // TOOL-aOrientedCast-27 - a label is `<slug> · <scope> · <stage>`. The whole one is traced on a
      // `label:` line before its `agent:` line; every other line and the returns lookup key on the
      // stage after its last ` · `, so a read names the stage and the `label:` line tells two spawns of
      // one stage apart. A returns key spelling a whole label answers that one spawn, before any prefix.
      // TOOL-dWellOiledMachine-90 S17 - a spawn label carries its input print as the ` · #<8 hex>` segment before
      // the stage; the trace keys on the label without it, so a `label:` line and a whole-label returns key
      // spell no print.
      const full = ((opts && opts.label) || "(unlabelled)").replace(/ · #[0-9a-f]{8}(?= · [^·]*$)/, "")
      const label = full.split(" · ").pop()
      trace.push("label:" + full)
      trace.push("agent:" + label)
      // TOOL-aOrientedCast-4 S11 - the agent type each spawn asked for, `-` for none: a stage named in
      // `roles` spawns typed and every other one exactly as before, and only the options can tell.
      trace.push("type:" + label + ":" + ((opts && opts.agentType) || "-"))
      // TOOL-aOrientedCast-10 - the effort a spawn asked for, traced ONLY when its options carry the
      // key, so every trace written before `efforts` existed stays byte for byte what it was.
      if (opts && Object.prototype.hasOwnProperty.call(opts, "effort")) trace.push("effort:" + label + ":" + opts.effort)
      // TOOL-aTwinnedPass-1 - the worktree isolation a spawn asked for, traced as `effort` is: ONLY
      // when its options carry the key, so every trace written before `passBase` stays what it was.
      if (opts && Object.prototype.hasOwnProperty.call(opts, "isolation")) trace.push("isolation:" + label + ":" + opts.isolation)
      // TOOL-dFurnishedOrders-19 - what the schema of a spawn requires, and its row ids, traced as `effort` is: ONLY when
      // the schema carries the rows field, so every trace written before `returnRows` stays what it was.
      const rowsProps = opts && opts.schema && opts.schema.properties
      if (rowsProps && rowsProps.establishes) trace.push("rows:" + label + ":" + opts.schema.required.join(",") + ":" +
        (rowsProps.upstream ? rowsProps.upstream.items.properties.id.enum.join(",") : "-"))
      // TOOL-aStagedLane-2 - THE PROMPT IS TRACED, not just the label. The whole defect this unit
      // closes is what the agent is TOLD to run: the unattended BUILD prompt names three driver verbs
      // that refuse without a run-state file, and no gate downstream of here reads a prompt. A double
      // recording only labels cannot see the difference between the two modes at all.
      trace.push("prompt:" + label + ":" + String(prompt).replace(/\n/g, " "))
      // TOOL-aGraftedHelix-16 S7 - the SAME prompt a second time, JSON-encoded on one line, because the
      // flattened line above holds no block that can run: the spec commit arm decodes its fenced git
      // block from here. The `prompt:` line stays byte-identical, so every `^prompt:<label>:` read
      // reads what it read before; a scan over the WHOLE trace drops these lines, or it reads every
      // prompt twice and JSON escapes besides.
      trace.push("promptjson:" + label + ":" + JSON.stringify(String(prompt)))
      if (Object.prototype.hasOwnProperty.call(returns, full)) return schemaShaped(readSeq(full), opts && opts.schema)
      for (const k of Object.keys(returns)) if (label.indexOf(k) === 0) return schemaShaped(readSeq(k), opts && opts.schema)
      return null
    }
    // TOOL-dMergedTally-1 - `RUN_WF_SCHEMA=strict` makes the double answer AS ITS SCHEMA ALLOWS: a
    // value missing a key the schema requires comes back null, which is how a validation failure in
    // the runtime reaches a script, and a top-level key the schema does not declare is dropped. Without
    // it a double returns a field the callee never asked for, and an arm passes over a schema that
    // was reverted (closing review, T1). Opt-in, because older fixtures predate the schemas they meet.
    const schemaShaped = (v, schema) => {
      if (process.env.RUN_WF_SCHEMA !== "strict" || !schema || !v || typeof v !== "object") return v
      if ((schema.required || []).some((k) => !(k in v))) return null
      const out = {}
      for (const k of Object.keys(v)) if (schema.properties && k in schema.properties) out[k] = v[k]
      return out
    }
    const phase = (t) => trace.push("phase:" + t)
    const log = (m) => trace.push("log:" + m)
    // TOOL-aStagedLane-3 - `parallel` must RUN its thunks. The stub returned [] and recorded a
    // trace line, which was harmless while nothing in this file fanned out; with a real fan it would
    // make every spec arm grade a stage that never spawned an agent, and they would all pass. A
    // double that cannot perform the thing under test is the fixture-passes-by-finding-nothing class
    // one level up, in the harness rather than in the subject.
    const parallel = async (thunks) => {
      trace.push("parallel:" + (Array.isArray(thunks) ? thunks.length : 0))
      return Promise.all((thunks || []).map((t) => t()))
    }
    const pipeline = async () => { trace.push("pipeline"); return [] }
    // TOOL-dRatifiedSeam-1. The AUDIT verdict now comes from a SUB-WORKFLOW rather than from an
    // agent, so this double has to be able to return one. It returned a bare `{}` while `workflow`
    // was unreachable, and a double that cannot produce the value under test grades nothing.
    // THE ARGS ARE TRACED TOO (closing review round 2, cluster E). The double recorded `ref` alone,
    // so nothing could see which ROUND the callee was handed; the harness passed the invocation
    // round and every promoted-spec audit was primed as a fold review of a spec nobody had read.
    const workflow = async (ref, wargs) => {
      trace.push("workflow:" + ((ref && ref.scriptPath) || String(ref)))
      trace.push("wargs:" + JSON.stringify(wargs))
      // TOOL-aOrientedCast-4 S11 - the review roles the call forwards, keys sorted, `-` for none.
      trace.push("wfroles:" + (wargs && wargs.roles ? JSON.stringify(wargs.roles, Object.keys(wargs.roles).sort()) : "-"))
      // TOOL-aOrientedCast-10 - the review levels the call forwards, traced only when it forwards any.
      if (wargs && wargs.efforts) trace.push("wfefforts:" + JSON.stringify(wargs.efforts, Object.keys(wargs.efforts).sort()))
      return returns["workflow"] || {}
    }
    const budget = { total: null, spent: () => 0, remaining: () => Infinity }
    const fn = new AsyncFunction("args", "agent", "parallel", "pipeline", "phase", "log", "budget", "workflow", src)
    fn(JSON.parse(process.argv[2]), agent, parallel, pipeline, phase, log, budget, workflow)
      .then((r) => { console.log(trace.join("\n")); console.log("RESULT " + JSON.stringify(r)) })
      .catch((e) => { console.log(trace.join("\n")); console.log("THROW " + e.message) })
  ' "${3:-$F}" "$1" "$2" 2>&1
}

# TOOL-aGraftedHelix-36 S3: a declared `specAudit` beside no pinned 7-40 hex `base` is refused before any
# agent spawns, so every audit-route fixture carries this one fixed base, and an audit-OFF fixture made
# by stripping `specAudit` strips it with it. A builder that sets a base strips this one first.
FIX_B=5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed
UNITS='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1},{"path":"s2","blob":"def5678","id":"A-tBFix-2","rev":1}],"units":[{"id":"A-tBFix-1","order":1,"specPath":"s1","briefPath":"b1"},{"id":"A-tBFix-2","order":1,"specPath":"s2","briefPath":"b2"},{"id":"A-tBFix-3","order":2,"specPath":"s3","briefPath":"b3"}]}'
# TOOL-dDeclaredLoop-20 S5 - `UNITS` under `review.unverified block`, today's route for an UNVERIFIED finding: the
# stage adjudicates it and may promote it. Every arm whose disposal promotes one passes this; the default `ask`
# files it as an ask instead and refuses its promotion by name.
UNITS_BLOCK=${UNITS%\}}',"reviewPolicy":{"findings":"blocker-high-own","unverified":"block","leftShift":"second-occurrence","blocks":"yes"}}'
SPEC_OK='{"authored":["A-tBFix-1"],"alreadyPresent":["A-tBFix-2","A-tBFix-3"],"refused":[],"summary":"ok"}'
# TOOL-aGraftedHelix-15 - the spec COMMIT stage's double. The stage runs whenever the writers authored a
# unit of the roster and the caller pinned no `subjects`, so every fixture that strips `subjects` meets
# it. It names the authored unit's committed path and returns no `checklist`, so the arms written before
# the stage keep reading the resolver's checklist unmerged. `SPEC_C` is `SPEC_OK` with the double riding
# beside it, for the maps spelled out by hand: `{"spec-write":<SPEC_OK>,"commit":<COMMIT_OK>,...}`.
CSHA=89abcdef0123456789abcdef0123456789abcdef
CPATH=memory/builds/tBFix/spec/2026-10-04-spec-A-tBFix-1.md
COMMIT_OK='{"committed":true,"sha":"'$CSHA'","why":"","specs":[{"id":"A-tBFix-1","path":"'$CPATH'"}],"summary":"ok"}'
SPEC_C="$SPEC_OK"',"commit":'"$COMMIT_OK"
# TOOL-aHoistedPass-6 - the BUILD double is gone with the stage. What a terminal verdict now
# reaches is the DISPOSAL stage, and past it the roster hand-out, which is a return rather than an
# agent. `returns` takes an optional THIRD argument so an arm can hand back a FAILED disposal.
DISPOSE_OK='{"disposed":true,"standing":[],"promoted":0,"folded":0,"promotedIds":[],"edges":[],"placements":[],"summary":"ok"}'
# THE DOUBLE RETURNS THE CALLEE'S REAL KEYS, and the first version of it did not. It invented
# `verdict` and `reportPath`, so all 28 arms passed on two fields `tier2-review.js` has never
# returned — the harness and its callee had never met. Its actual returns carry `blockers`,
# `report`, `highs`, `note`, `precision` and `confirmed`; there is no `verdict` anywhere but
# per-FINDING. TOOL-aProbedUnit-7: `confirmed` was the one real key it omitted, and the disposal
# stage now decides on it — `review_out <blockers> [confirmed] [highs] [unverified]`, `confirmed`
# defaulting to the blocker count and `highs` and `unverified` to 0, so every existing call site
# keeps a return that reconciles. `unverified` joined at the closing review's cluster F, because the
# harness now refuses a synthesis return without it and disposes it beside `confirmed`.
review_out() { printf -v _review_out '{"blockers":%s,"confirmed":%s,"highs":%s,"unverified":%s,"report":"r.md","precision":1,"note":"n"}' "$1" "${2:-$1}" "${3:-0}" "${4:-0}"; printf '%s' "$_review_out"; }
# The CONVERGENCE token is the driver's, recorded by an agent, so it is a separate fixture. Keeping
# them separate is the point: a run can produce a clean review and still not converge.
rec() { printf -v _rec '{"token":"%s","exitCode":0}' "$1"; printf '%s' "$_rec"; }
# `audit <token> <blockers>` still reads as one thing at the call sites, but it now feeds the two
# halves their own shapes. The DEFAULT disposal double is built from the count it is paired with —
# `promoted` equal to the blockers, `folded` 0, and one `promotedIds` entry whenever it promoted —
# so the arms that pair `NON-CONVERGENT 2` with it still reconcile against the reconciling guard,
# in sum and in severity split, and still receive the full roster.
returns() { local dflt ids='[]' places='[]'
  # A PROMOTING DEFAULT PLACES ITS UNIT, because TOOL-cMendedVintage-19 refuses a promotion that
  # declares no placement. `A-tBFix-3` is the last unit of `$UNITS` at order 2, so a repair of it sits
  # at 3 — one above, the rule's own arithmetic rather than a number picked to pass.
  # TOOL-aEvidencedLens-8 S10 - ONE UNIT PER PROMOTED BLOCKER, because the disposal guard's unit floor
  # is one per blocker and high; the first keeps the name `A-tBFix-p`, so a one-blocker arm is unchanged.
  local i u
  if [ "${2:-0}" -gt 0 ]; then ids=''; places=''
    for i in $(seq 1 "$2"); do u="A-tBFix-p$([ "$i" -gt 1 ] && echo "$i")"
      ids="$ids${ids:+,}\"$u\""; places="$places${places:+,}{\"unit\":\"$u\",\"repairs\":\"A-tBFix-3\",\"order\":3}"
    done; ids="[$ids]"; places="[$places]"; fi
  printf -v dflt '{"disposed":true,"standing":[],"promoted":%s,"folded":0,"promotedIds":%s,"edges":[],"placements":%s,"summary":"ok"}' "${2:-0}" "$ids" "$places"
  review_out "${2:-0}" >/dev/null; rec "$1" >/dev/null; printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
  "$SPEC_C" "$_review_out" "$_rec" "${3:-$dflt}"; }
audit() { _audit=$1; printf '%s' "$_audit"; }
# `review_out`, `rec` and `audit` each leave their answer in a fixed global, `_review_out`, `_rec` or
# `_audit`, and still print it: a call site reads the global and forks no subshell for a printf
# (TOOL-aSparedSpawn-8 S10). Two calls of one helper in one statement keep the first in its own name.

# ---- AC2: THE ARGS GUARD, BOTH DIRECTIONS. The first cut of the guard this ports from tested
# ---- `typeof a !== "object"` and refused every legitimate caller, so the PASSING case is armed.
# A PROSE STRING and a JSON-STRING-CARRYING-AN-OBJECT take DIFFERENT refusal paths, and both are
# armed: the first cannot be parsed at all, the second parses and then fails the repo check. An arm
# over only one of them would leave the other's branch unexercised.
o=$(run_wf '"just a prose string"' '{}')
has "args: unparseable prose is REFUSED at the parse" "$o" "could not parse the string given"
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${st:-0}" = 0 ] && echo "PASS (${n:-1} assertions)" || echo "FAIL (${n:-1} assertions)"; [ "${st:-0}" = 0 ] && exit 0; exit 1; fi
o=$(run_wf '"{\"slug\":\"tBFix\"}"' '{}')
has "args: a JSON STRING with no repo parses, then is REFUSED" "$o" "must carry an explicit \`repo\`"
o=$(run_wf '{"slug":"tBFix","units":[{"id":"A-tBFix-1"}]}' '{}')
has "args: an object with no repo is REFUSED" "$o" "must carry an explicit \`repo\`"
o=$(run_wf '{"repo":"/tmp/r","units":[{"id":"A-tBFix-1"}]}' '{}')
has "args: an object with no slug is REFUSED" "$o" "must carry an explicit \`slug\`"
o=$(run_wf '{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","units":[]}' '{}')
has "args: an empty unit set is REFUSED rather than reported clean" "$o" "carries no \`units\`"
# AC14 - and the refusal names the MODE that can supply a spec path. The bare `--plan` it used to
# name resolves each unit's path internally and discards it, so a caller following the message
# literally could not build the array the next line refuses it for missing.
has "args: the empty-set refusal names --plan <slug> --paths" "$o" "--plan <slug> --paths"
o=$(run_wf "$UNITS" "$(returns CONVERGED 0)")
has "args: a VALID object is accepted — the passing case" "$o" "RESULT"

# ---- TOOL-aProbedUnit-4: `scratch` IS REQUIRED, refused by SHAPE, folded ONCE, and carried to every
# ---- prompt and to the hand-out. The absent and relative fixtures are `$UNITS` with the key deleted
# ---- or rewritten, so the one landed fixture is the source of all three and cannot drift from it.
o=$(run_wf "${UNITS/'"scratch":"/tmp/s",'/}" "$(returns CONVERGED 0)")
has "scratch: the parent REFUSES args with no scratch" "$o" "THROW"
has "scratch: ...and the refusal names the key" "$o" "must carry an explicit \`scratch\`"
o=$(run_wf "${UNITS/'"scratch":"/tmp/s"'/'"scratch":"tmp/s"'}" "$(returns CONVERGED 0)")
has "scratch: the parent REFUSES a relative scratch" "$o" "must carry an explicit \`scratch\`"
# TWO backslashes each in the JSON, ONE each once parsed. `hasnt_` hunts the two spellings an
# unfolded value takes: bare in a prompt line, JSON-escaped in the RESULT.
o=$(run_wf "$(printf '%s' "$UNITS" | sed 's#"scratch":"/tmp/s"#"scratch":"C:\\\\tmp\\\\s"#')" "$(returns CONVERGED 0)")
p=$(printf '%s\n' "$o" | grep '^prompt:spec-write:')
has    "scratch: a backslash scratch is folded before it reaches a prompt" "$p" "goes under C:/tmp/s"
hasnt_ "scratch: no backslash spelling reaches a prompt" "$p" 'C:\tmp'
d=$(printf '%s\n' "$o" | grep '^RESULT ' | sed 's/.*"dispatch"://')
has    "scratch: the folded path is what dispatch.args carries" "$d" '"scratch":"C:/tmp/s"'
hasnt_ "scratch: no backslash spelling reaches the hand-out" "$d" 'C:\\tmp'
# TOOL-aEvidencedLens-21 AC2 (closing review M1, replay id 38) - the prelude keeps the review harness's
# answer: a relative `repo`, either MSYS spelling and a `..` segment refuse before any stage spends work.
# Each pair reached `agent:spec:` on the base render, `agent:spec-write` since TOOL-aOrientedCast-27; `/tmp/r` beside `/tmp/s` is the control above.
for u21 in '.|C:/projects/x/tmp' 'C:/p/x|/c/p/x/t' '/c/p/x|C:/p/x/t' '/tmp/r|/tmp/q/../r/x'; do
  o=$(run_wf "$(printf '%s' "$UNITS" | sed "s#\"repo\":\"/tmp/r\"#\"repo\":\"${u21%%|*}\"#; s#\"scratch\":\"/tmp/s\"#\"scratch\":\"${u21#*|}\"#")" "$(returns CONVERGED 0)")
  has    "scratch: repo ${u21%%|*} beside scratch ${u21#*|} is REFUSED at the prelude" "$o" "THROW unattended-build:"
  hasnt_ "scratch: ...repo ${u21%%|*} reaches no stage" "$o" "agent:spec-write"
done
# THE SENTENCE IS IN GROUND, so every parent-side prompt carries it: each spec writer, the audit
# recorder, and — on the verdict that spawns it — the disposal agent. OTHER is the load-bearing
# word: the scratchpad is itself outside the repository. The rev-3 `core.longpaths` clause is armed
# ABSENT, because the exception replaced it and two clone instructions in one sentence disagree.
o=$(run_wf "$UNITS" "$(returns CONVERGED 0)")
for lbl in 'tBFix · A-tBFix-1 A-tBFix-2 · spec-write' 'tBFix · A-tBFix-3 · spec-write' 'tBFix · audit round 1 · record'; do
  p=$(printf '%s\n' "$o" | grep -A4 -Fx "label:$lbl" | grep '^prompt:')
  has    "scratch: $lbl names the scratch root" "$p" "goes under /tmp/s"
  has    "scratch: $lbl forbids any OTHER path outside the repository" "$p" "a bare mktemp, or any OTHER path outside the repository"
  has    "scratch: $lbl carries the clone exception" "$p" 'goes under %TEMP%/<short-name>, never inside the worktree'
  hasnt_ "scratch: $lbl does not forbid its own destination" "$p" "any path outside"
  hasnt_ "scratch: $lbl carries no longpaths clause" "$p" "core.longpaths"
done
d=$(printf '%s\n' "$o" | grep '^RESULT ' | sed 's/.*"dispatch"://')
has "scratch: dispatch.args carries the scratch root" "$d" '"scratch":"/tmp/s"'
o=$(run_wf "$UNITS" "$(returns NON-CONVERGENT 2 '{"disposed":false,"standing":["b1"],"summary":"x"}')")
p=$(printf '%s\n' "$o" | grep '^prompt:dispose:')
has "scratch: the disposal prompt names the scratch root" "$p" "goes under /tmp/s"
has "scratch: the disposal prompt carries the clone exception" "$p" 'goes under %TEMP%/<short-name>, never inside the worktree'

# ---- AC3: THE STAGE ORDER, asserted on the emitted sequence. A reordering reds this.
o=$(run_wf "$UNITS" "$(returns CONVERGED 0)")
seq=$(printf '%s\n' "$o" | grep '^phase:' | tr '\n' ' ')
same "stage order is Spec then Audit then Disposal" "$seq" "phase:Spec phase:Audit phase:Disposal "

# ---- AC7: THE GATE ON THE VERDICT, over all five driver states. A gate tested only on the state
# ---- that OPENS it is a gate nothing proved closes.
o=$(run_wf "$UNITS" "$(returns CONVERGING 3)")
has "CONVERGING: BUILD is not reached" "$o" "HELD AT AUDIT"
n=$((n+1)); case "$o" in *"phase:Disposal"*) echo "FAIL CONVERGING reached the Disposal phase, which is the one thing this gate exists to stop"; st=1 ;; *) echo "ok   CONVERGING: the Disposal phase never ran" ;; esac
has "CONVERGING: the caller is told what to do next" "$o" "re-invoke this harness with round"
# A POSITIVE COUNT FOR THE THREE EXITS THE DRIVER ONLY REACHES ON ONE. `review_state` returns
# CONVERGED for a count of 0 and for nothing else, so NON-CONVERGENT, CEILING and BOUNDED beside 0
# was a pairing no driver prints; the harness refuses it both ways since closing review round 2,
# cluster B, and this fixture used to hand the harness the impossible shape.
for v in CONVERGED NON-CONVERGENT CEILING BOUNDED; do
  o=$(run_wf "$UNITS" "$(returns "$v" "$([ "$v" = CONVERGED ] && echo 0 || echo 1)")")
  n=$((n+1)); case "$o" in *'"roster":[{'*) echo "ok   $v: hands out a roster" ;; *) echo "FAIL $v handed out no roster, so a terminal verdict cannot land a build"; st=1 ;; esac
done

# ---- TOOL-dRatifiedSeam-1. THE STAGE THAT COULD NEVER COMPLETE ------------------------------
# The AUDIT stage used to order a SIDECHAIN agent to invoke the Workflow tool, which a sidechain
# does not hold. The stage could not complete, BUILD was unreachable, and the harness named a
# route that did not run. These arms grade the fixed shape: the spawn happens in the SCRIPT.

# S1 — the sub-workflow is invoked BY THIS SCRIPT, and the trace names which one. Without this,
# every arm below could pass over a harness that reached BUILD by some other path entirely.
o=$(run_wf "$UNITS" "$(returns CONVERGED 0)")
has "S1 the AUDIT stage invokes tier2-review as a SUB-WORKFLOW from the script" "$o" \
    "workflow:${PFX}${KIT}/tier2-review.js"
# TOOL-aMendedFleet-111 AC8: the spec-audit call passes `workerType: 'none'`, so every judge writes its
# file and the deferred `next`'s promise that a re-run reuses them holds. Staged red by deleting it.
has "aMF-111 AC8 the spec-audit call passes workerType none" "$(printf '%s\n' "$o" | grep '^wargs:')" '"workerType":"none"'
# TOOL-dFairHearing-3 AC9: the caller's `optIn` and `preset` reach the review call unchanged, and a caller
# that passes neither sends neither key. Red against the base harness, which forwards neither.
w=$(printf '%s\n' "$o" | grep '^wargs:')
hasnt_ "FH3 AC9 a call with no optIn sends no optIn key" "$w" '"optIn"'
hasnt_ "FH3 AC9 ...and no preset key" "$w" '"preset"'
# TOOL-dFairHearing-9 AC8: a caller's per-preset `lensNotes` reaches the review call unchanged, and a call
# without it sends no `lensNotes` key. Red against the base harness, which forwards none.
hasnt_ "FH9 AC8 a call with no lensNotes sends no lensNotes key" "$w" '"lensNotes"'
o=$(run_wf "${UNITS%\}}"',"optIn":{"topology":"blast-radius"},"preset":"design-audit"}' "$(returns CONVERGED 0)")
w=$(printf '%s\n' "$o" | grep '^wargs:')
has "FH3 AC9 the review call receives optIn unchanged" "$w" '"optIn":{"topology":"blast-radius"}'
has "FH3 AC9 ...and preset unchanged" "$w" '"preset":"design-audit"'
o=$(run_wf "${UNITS%\}}"',"lensNotes":{"unit-spec":{"reuse":"N1"},"design-audit":{"alternatives-and-cost":"N2"}}}' "$(returns CONVERGED 0)")
w=$(printf '%s\n' "$o" | grep '^wargs:')
has "FH9 AC8 the review call receives a per-preset lensNotes unchanged" "$w" '"lensNotes":{"unit-spec":{"reuse":"N1"},"design-audit":{"alternatives-and-cost":"N2"}}'
# TOOL-dFairHearing-43 AC3: `twin`, `unclassed`, `fixJudge` and `walk` reach the review call unchanged, and
# a call passing none sends none. Then the population is review_pin.py's own output, never typed here: each
# key a whole-design pin prints reaches the call with its value, so a key a later pin prints reds this arm
# until it is given a route. RED against the harness at unit 40, whose audit call carries none of the four.
w=$(run_wf "$UNITS" "$(returns CONVERGED 0)" | grep '^wargs:')
for k in twin unclassed fixJudge walk; do
  hasnt_ "FH43 AC3 a call passing none of the four sends no $k key" "$w" "\"$k\":"
done
FH43_WALK='{"runs":2,"run":1,"seed":"reverted-escapes"}'
w=$(run_wf "${UNITS%\}}"',"twin":"always","unclassed":"reason","fixJudge":"instance","walk":'"$FH43_WALK"'}' "$(returns CONVERGED 0)" | grep '^wargs:')
has "FH43 AC3 the review call receives twin unchanged" "$w" '"twin":"always"'
has "FH43 AC3 ...and unclassed unchanged" "$w" '"unclassed":"reason"'
has "FH43 AC3 ...and fixJudge unchanged" "$w" '"fixJudge":"instance"'
has "FH43 AC3 ...and walk unchanged" "$w" "\"walk\":$FH43_WALK"
pin_file=$(mktemp) || exit 2
"$_rkd_py" -B "$HERE/review_pin.py" --subject memory/builds/tBFix/build/d.md --design-record-preset whole-design \
    --twin always --unclassed reason --opt-in '{"whole-design": {"topology": "blast-radius"}}' | "$_rkd_py" -c '
import json, sys
for line in sys.stdin:
    for k, v in json.loads(line).items():
        print(k + "\t" + json.dumps(v, separators=(",", ":")))' | tr -d '\r' | sort -u >"$pin_file"
has "FH43 AC3 the pin prints a walk, so the population below is real" "$(<"$pin_file")" 'walk'
while IFS=$'\t' read -r k v; do
  [ -n "$k" ] || continue
  w=$(run_wf "${UNITS%\}}"",\"$k\":$v}" "$(returns CONVERGED 0)" | grep '^wargs:')
  has "FH43 AC3 the pin's $k reaches the review call with its value" "$w" "\"$k\":$v"
done <"$pin_file"
rm -f "$pin_file"

# S3 — CONVERGING paired with 0 blockers is REFUSED BY NAME. A loop with nothing left to
# converge on has converged, so the pairing is this repo's signature for a record no verb
# produced — and it is exactly what the dead stage returned.
o=$(run_wf "$UNITS" "$(returns CONVERGING 0)")
has "S3 CONVERGING with 0 blockers THROWS" "$o" "THROW"
has "S3 ...and the refusal names the pairing rather than a generic failure" "$o" \
    "CONVERGING paired with 0 blockers"
n=$((n+1)); case "$o" in
  *"phase:Disposal"*) echo "FAIL S3 the impossible pairing still reached DISPOSAL"; st=1 ;;
  *) echo "ok   S3 ...and DISPOSAL is not reached" ;;
esac

# S2 — A NON-INTEGER BLOCKER COUNT IS A DEGRADED RUN AND IS REPORTED AS ONE. tier2-review yields
# `null` there BY DESIGN, never 0, so reading it as 0 would make every degraded audit look clean:
# unattended.sh emits CONVERGED only on a count of 0.
rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":{"blockers":null,"report":"r.md"},"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_rec" "$DISPOSE_OK")")
has "S2 a null blocker count THROWS rather than rounding to zero" "$o" "non-integer blocker count"
n=$((n+1)); case "$o" in
  *"phase:Disposal"*) echo "FAIL S2 a degraded audit reached DISPOSAL"; st=1 ;;
  *) echo "ok   S2 ...and a degraded audit does not reach DISPOSAL" ;;
esac

# TOOL-dFairHearing-48 S4 — A GAPPED WALK STOPS AS A BLOCKED AUDIT. The callee's walk-red return holds
# `blockers: null` beside an integer `confirmed`, and no agent died, so it is no DEGRADED run and no round.
rec CONVERGED >/dev/null; printf -v wr_ret '{"spec-write":%s,"workflow":{"blockers":null,"confirmed":2,"highs":null,"unverified":0,"report":"r.md","walkGaps":["x"]},"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_rec" "$DISPOSE_OK"; o=$(run_wf "$UNITS" "$wr_ret")
has "FH48 AC4 a gapped walk returns exit walk-red" "$o" 'RESULT '
has "FH48 AC4 ...naming the exit" "$o" '"exit":"walk-red"'
has "FH48 AC4 ...and its gaps" "$o" '"walkGaps":["x"]'
hasnt_ "FH48 AC4 ...and it throws nothing" "$o" "THROW "
hasnt_ "FH48 AC4 ...and it spawns no record" "$o" "agent:record"

# THE SUBJECT GUARD. An unpinned subject audits whatever the file happens to say when the lens
# reads it, which is not a review of anything in particular — and tier2-review would refuse it
# downstream with a message about its own arguments rather than about which stage failed.
o=$(run_wf "${UNITS/\"blob\":\"abc1234\"/\"blob\":\"nothex\"}" "$(returns CONVERGED 0)")
has "an unpinned subject blob is REFUSED before the sub-workflow runs" "$o" "7-40 hex blob"

# ---- AC9: A DEAD AUDIT STAGE IS A REFUSAL, never a silent pass to BUILD. This is the absence that
# ---- would otherwise let the harness build on an unreviewed spec set.
o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"dispose":%s}' "$SPEC_OK" "$DISPOSE_OK")")
has "a dead AUDIT stage THROWS" "$o" "THROW"
has "the throw says an absent verdict is not a convergence" "$o" "must never read as CONVERGED"
review_out 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"workflow":%s,"record":%s,"dispose":%s}' "$_review_out" "$_rec" "$DISPOSE_OK")")
# The message moved with TOOL-aStagedLane-3: the stage is a FAN now, so the refusal is keyed on
# the live WRITER COUNT rather than on a falsy return. The arm follows the message rather than
# the message being frozen for the arm — `arm-literal-strands-on-message-edit`, met head on.
has "a dead SPEC stage THROWS rather than auditing nothing" "$o" "EVERY spec writer returned nothing"

# ---- AC6: A DEGRADED RUN SAYS SO. `degradation-known-but-unreported` is the class where a pipeline
# ---- computes how badly it degraded and does not report it.
review_out 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    '{"authored":[],"alreadyPresent":["A-tBFix-1"],"refused":["A-tBFix-2","A-tBFix-3"],"summary":"s"}' \
    "$_review_out" "$_rec" "$DISPOSE_OK")")
has "a degraded run reports DEGRADED, not complete" "$o" "DEGRADED"
has "the refused units are NAMED, not merely counted" "$o" "A-tBFix-2"

# ---- AC4: NO agent() IN A LOOP AND NO FAN-OUT PRIMITIVE, asserted over the file's own text. This is
# ---- the property the fan-out gate judges, and the shape TOOL-cBriefedPilot-21's ratified
# ---- `parallelism route: none` requires. The hook's own verdict is the second arm.
# NO no-op arm here. A counted `n=$((n+1))` with an empty body was written first and removed: it
# incremented the total and asserted nothing, which is `memory/gotchas/fixture-passes-by-finding-
# nothing` in the very suite that grades a harness. Whether a loop encloses an `agent(` is judged by
# the hook below, which is the authority on that predicate, rather than by a regex here that would be
# a second and weaker implementation of it.
# SCOPED AT TOOL-aStagedLane-3, which made the SPEC stage a bounded fan. The blanket ban encoded
# the pre-unit-3 design. `TOOL-cBriefedPilot-21`'s ratified `parallelism route: none` is about
# BUILD DISPATCH: it failed on E4, two passes COMMITTING without racing one index, and the spec
# writers author and never commit. What must still hold is that any fan-out is MARKED and BOUNDED,
# which the hook below judges, and that this file starts no builder, whose calls are the caller's.
n=$((n+1)); if grep -q "out.push(...(await parallel(" "$F"; then
  echo "ok   the only fan-out primitive is the marked slice inside boundedParallel"
else
  echo "FAIL a fan-out primitive is called outside the bounded helper"; st=1
fi
# TURNED ROUND AT TOOL-aCountedHours-39. Two units may build at once, each on a branch of its own, so the
# old sentence is false wherever it stands, and the header states what replaced it. RED-first: the
# template at dcfa9270 carries the sentence twice and the new one nowhere.
same "CH39 AC5 the harness no longer calls dispatch strictly sequential" "$(grep -c "STRICTLY SEQUENTIAL" "$F")" "0"
same "CH39 AC5 ...and its header says who names the units that build at once" "$(grep -c 'AT MOST TWO UNITS BUILD AT ONCE, AND THE `start:` LINE' "$F")" "1"
if [ -f "$ROOT/${ROLES_DIR}/spawn-guard.js" ]; then
  # `roles` in `args` (TOOL-aOrientedCast-7 S11): where a role index exists, the roles kit's spawn guard admits
  # a harness call only when it hands the harness a known role. TOOL-dBoundRoles-25 S3 answers first where the
  # harness differs from its blob at the landed revision, as it does on every branch that edits it before it
  # lands: that run is SAID, never counted, since the role check then never ran.
  o=$(printf '{"tool_name":"Workflow","tool_input":{"scriptPath":"'"${PFX}${KIT}/unattended-build.js"'","args":{"roles":{"specWriter":"gov-spec-writer"}}}}' \
      | (cd "$ROOT" && node ${ROLES_DIR}/spawn-guard.js 2>&1); echo "rc=$?")
  case "$o" in
    *"differs from its blob at the landed revision"*|*"is not landed at"*)
      echo "SKIP spawn guard admission — the harness is not at its landed blob here, so S3 answered first and the role check was NOT exercised" ;;
    *"rc=0"*) n=$((n+1)); echo "ok   the spawn guard ADMITS the harness" ;;
    *) n=$((n+1)); echo "FAIL the spawn guard denied the harness -- $o"; st=1 ;;
  esac
else
  echo "SKIP spawn guard admission — no pack at $ROOT/${ROLES_DIR}/spawn-guard.js, so this arm was NOT exercised"
fi

# ---- AC5: the AUDIT stage must name the spec-audit kind. `tier2-review.js` DEFAULTS an absent kind
# ---- to `diff-review`, which primes code-shaped lenses at a spec and reports it as a review.
n=$((n+1)); grep -qE "kind: ['\"]spec-audit['\"]" "$F" \
  && echo "ok   the audit prompt names kind: \"spec-audit\"" \
  || { echo "FAIL the audit prompt does not name the spec-audit kind, so tier2-review would default to diff-review"; st=1; }

# ======================================================= TOOL-aStagedLane-2 — THE ATTENDED MODE
# The two modes differ in WHAT THEY TELL THEIR AGENTS and in which driver calls they make. Both are
# properties of the composed prompt and the call trace, which is why these arms read the trace rather
# than a return value.

# ---- AC2: the DEFAULT is unchanged. Every existing caller keeps the contract it had.
o=$(run_wf "$UNITS" '{"spec":{"authored":["A-tBFix-1"],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"},"record":{"token":"CONVERGED"},"dispose":{"disposed":true,"standing":[],"summary":"d"}}')
has  "default mode: the round IS recorded through the driver" "$o" "agent:record"
has  "default mode: the return names the child the caller dispatches" "$o" '"scriptPath":"'"${PFX}${KIT}/unattended-unit.js"'"'
has  "default mode: hands out a roster" "$o" '"roster":[{'
# TOOL-aLightenedLoop-3 AC1: the first --dispatch is the main loop's, so the unattended hand-out tells
# it so in `dispatch.declare`, and the attended one, with no run-state file to record against, carries
# no such key. Staged break: the mode test on the field dropped, which reds the attended arm below.
has  "LL3 AC1 default mode: the hand-out carries dispatch.declare" "$o" '"declare":"Before each unit'"'"'s Workflow call, run `'
# TOOL-aCountedHours-39 AC5: the unattended hand-out orders the units `start:` names, and both of its
# instructions leave the build's own README undeclared. The attended one carries no such key, since the line
# and the merge back both need a run-state file. Staged breaks: the key cut, or its mode test dropped.
case "$o" in *'"startGroup":"'*) ch39_sg=${o#*'"startGroup":"'}; ch39_sg=${ch39_sg%%'"'*} ;; *) ch39_sg="(no startGroup)" ;; esac
has  "CH39 AC5 default mode: startGroup reads the plan" "$ch39_sg" '--plan tBFix --paths`'
has  "CH39 AC5 ...and starts what its line names" "$ch39_sg" 'start every unit its `start:` line names'
has  "CH39 AC5 ...with the records commit as passBase" "$ch39_sg" 'as `passBase`'
has  "CH39 AC5 ...and the declared paths as writes" "$ch39_sg" 'as `writes`'
has  "CH39 AC5 ...and leaves the build README undeclared" "$ch39_sg" "A pass does not declare the build's own README"
has  "CH39 AC5 declare leaves the build README out too" "$o" "the build's own README left out even where the spec names it"
# The closing review's H4: a pass that ended with no commit stays in flight on the line, so the text says what
# in flight means, whom the run waits for, and that the pass branch is read before the unit is built again.
has  "CH39 H4 ...and startGroup says what in flight means" "$ch39_sg" 'dispatched with no pass commit on the run'"'"'s branch yet'
has  "CH39 H4 ...and waits only for a running call" "$ch39_sg" 'wait only for a unit with a running call in this session'
has  "CH39 H4 ...and reads the pass branch of any other first" "$ch39_sg" 'look at its pass branch first: where it holds a commit, bring it back with `--merge`, then start its pass legs'
has  "CH39 H4 ...and only then dispatches or defers it" "$ch39_sg" 'then dispatch the unit again or defer it with `--rescope --act defer`'
# Round 2 of that review, M2 and M3: a pass built in the run's own tree has no branch to look at, and neither a
# recovered commit nor one merged before the session died has a return that starts its check.
has  "CH39 H4 M2 ...and names the run's own tree where there is no branch" "$ch39_sg" 'where it holds none, take it away with `--remove`; where there is no branch, because the pass was built in the run'"'"'s own tree or never started, read that tree and settle what it left'
has  "CH39 H4 M3 ...and starts the legs of a recovered commit" "$ch39_sg" 'pass-legs.sh --base <its fork point> --at <that commit>`, since no return carries them'
has  "CH39 H4 M3 ...and of a pass commit already on the run's branch with no verdict" "$ch39_sg" 'pass-legs.sh --base <the commit the pass started from> --at <the pass commit>`, before any unit that consumes from it or shares a declared file with it'
# ONE RULE IN FOUR TEXTS: the three written ones, line wraps joined, hold the same cases as `startGroup`. The help
# page is this repository's own, so an install without it is said and not counted.
check_ch39_recovery() { # <name> <text>
  local _t _k _miss=""
  _t=$(printf '%s' "$2" | tr -s ' \n' ' ')
  for _k in 'pass-legs.sh --base <its fork point> --at <that commit>`, since no return carries them' \
            'the pass was built in the run'"'"'s own tree or never started' \
            'cannot show a verdict' \
            'pass-legs.sh --base <the commit the pass started from> --at <the pass commit>`, before any unit that consumes from it or shares a declared file with it'; do
    case "$_t" in *"$_k"*) ;; *) _miss="$_miss [$_k]" ;; esac
  done
  same "CH39 H4 M2 M3 $1 states the same recovery" "$_miss" ""
}
ch39_v="$ROOT/${UNATTENDED_DIR}/VERBS.template.md"
check_ch39_recovery "the between-dispatches bullet" "$(sed -n '/\*\*Between dispatches re-read/,/^- /p' "$ch39_v")"
check_ch39_recovery "Resume step 7" "$(sed -n '/^7\. \*\*Then settle each unit in flight/,/^### /p' "$ch39_v")"
if [ -f "$ROOT/help/parallel-passes.md" ]; then check_ch39_recovery "the help page" "$(<"$ROOT/help/parallel-passes.md")"
else echo "SKIP CH39 H4 M2 M3 the help page — no help/parallel-passes.md here, so its row was NOT exercised"; fi

# ---- AC1: attended mode reaches BUILD and spawns NO recorder agent.
A_UNITS='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","mode":"attended","subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1}],"units":[{"id":"A-tBFix-1","order":1,"specPath":"s1","briefPath":"b1","planState":"READY"}]}'
o=$(run_wf "$A_UNITS" '{"spec":{"authored":[],"alreadyPresent":["A-tBFix-1"],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"},"dispose":{"disposed":true,"standing":[],"summary":"d"}}')
has   "attended: hands out a roster" "$o" '"roster":[{'
hasnt_ "attended: no round is recorded through the driver" "$o" "agent:record"
has   "attended: it SAYS the round was not recorded" "$o" "no round was recorded"
hasnt_ "LL3 AC1 attended: the hand-out carries no dispatch.declare" "$o" '"declare"'
hasnt_ "CH39 AC5 attended: the hand-out carries no dispatch.startGroup" "$o" '"startGroup"'
has   "CH39 M7 attended: ...and nextAction names no such key" "$o" '"nextAction":"dispatch the roster below, one main-loop Workflow call per unit"'

# ---- AC8: the BUILD prompt drops the verbs that refuse without a run-state file — AND still carries
# ---- the surrounding instruction. The paired positive is the point: an absence assertion passes just
# ---- as well when the whole clause is empty.
hasnt_ "attended: NO agent prompt carries a --dispatch INSTRUCTION" "$o" "--dispatch tBFix"
# The verbs are NAMED in the attended preamble, to say they are unavailable. The assertion must
# therefore target the INSTRUCTION form `--brief <slug>`, not the word — an absence arm aimed at
# the word fails on the sentence explaining the absence.
hasnt_ "attended: NO agent prompt carries a --brief INSTRUCTION" "$o" "--brief tBFix"
# TOOL-aHoistedPass-6 - the per-unit build INSTRUCTION left with the BUILD prompt and is now the
# child's, so the arm that graded it is gone rather than re-pointed at a weaker witness. What
# survives is the preamble sentence, which is where the attended honesty statement actually lives.
has   "attended preamble: it says why the recording verbs are absent" "$o" "recording verbs are unavailable"

# ---- AC9: no agent is told it holds a mandate. In this repo a mandate IS the authority to merge and
# ---- push with no owner turn, so the unattended preamble is a falsehood in attended mode.
hasnt_ "attended preamble: the word 'mandate' does not reach any agent" "$o" "under a mandate"
has   "attended preamble: it says an owner is in the loop" "$o" "OWNER in the loop"

# ---- AC10: both live verdict branches. A branch mapping a positive count to terminal would reach
# ---- BUILD over open blockers and satisfy every other criterion here.
o=$(run_wf "$A_UNITS" '{"spec":{"authored":[],"alreadyPresent":["A-tBFix-1"],"refused":[],"summary":"s"},"workflow":{"blockers":2,"confirmed":2,"highs":0,"unverified":0,"report":"r.md"}}')
has   "attended, 2 blockers: CONVERGING" "$o" "CONVERGING"
hasnt_ "attended, 2 blockers: NO roster is handed out" "$o" '"roster":[{'

# ---- AC3: a null blocker count REFUSES in attended mode too. tier2-review.js yields null on its
# ---- degraded paths BY DESIGN, and reading it as 0 would make every degraded audit look clean.
o=$(run_wf "$A_UNITS" '{"spec":{"authored":[],"alreadyPresent":["A-tBFix-1"],"refused":[],"summary":"s"},"workflow":{"blockers":null,"report":"r.md"}}')
has  "attended, null blockers: REFUSES" "$o" "THROW"
has  "attended, null blockers: names the degraded return" "$o" "DEGRADED"

# ---- AC4: a FORKED unit refuses, and the message names both the id and the state. The bare token is
# ---- supplied directly: --plan rewrites a terminal unit's grade to `DONE (FORKED)`, so a bare FORKED
# ---- and a real closed build's roster are jointly unsatisfiable.
F_UNITS='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","mode":"attended","subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1}],"units":[{"id":"A-tBFix-1","order":1,"specPath":"s1","planState":"FORKED"}]}'
o=$(run_wf "$F_UNITS" '{"spec":{"authored":[],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"}}')
has  "attended, FORKED unit: refuses" "$o" "THROW"
has  "attended, FORKED unit: names the id" "$o" "A-tBFix-1"
has  "attended, FORKED unit: names the state" "$o" "FORKED"

# ---- AC11: the terminal-unit SKIP, with the vocabulary --plan actually emits. `DONE (FORKED)` is
# ---- what a closed build reports for a unit whose underlying grade was not READY, and a five-token
# ---- allow-list halts on it — round-1's halt-at-unit-one, for the third time.
D_UNITS='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","mode":"attended","subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1}],"units":[{"id":"A-tBFix-1","order":1,"specPath":"s1","planState":"DONE (FORKED)"},{"id":"A-tBFix-2","order":2,"specPath":"s2","planState":"READY"}]}'
o=$(run_wf "$D_UNITS" '{"spec":{"authored":[],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"}}')
has  "attended, DONE (FORKED): SKIPPED, not refused" "$o" "SKIPPING 1 terminal unit"
has  "attended, terminal units: still hands out a roster" "$o" '"roster":[{'
# H4 - the skip must reach the ROSTER, not only the log line. It used to be read off the composed
# build prompt; the roster is now a RETURNED array and is read there. AC25: `roster` and
# `skippedTerminal` are different arrays, and a roster built from `ordered` would hand every
# already-terminal unit out for dispatch — the same defect one layer over.
ob=$(printf '%s
' "$o" | grep '^RESULT ' | sed 's/.*"roster"://; s/,"dispatch".*//')
hasnt_ "attended: a SKIPPED unit is absent from the ROSTER" "$ob" "A-tBFix-1"
has   "attended: a surviving unit is still IN the ROSTER" "$ob" "A-tBFix-2"
has   "AC25: units still counts the WHOLE ordered set, not the roster" "$o" '"units":2'
has   "AC25: the skipped unit is still reported in skippedTerminal" "$o" '"skippedTerminal":["A-tBFix-1"]'

# ---- AC13: a state outside every arm refuses BY NAME. Neither building nor skipping an unknown state
# ---- is safe, and this vocabulary has been mis-transcribed twice already.
X_UNITS='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","mode":"attended","subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1}],"units":[{"id":"A-tBFix-1","order":1,"specPath":"s1","planState":"WOBBLE"}]}'
o=$(run_wf "$X_UNITS" '{"spec":{"authored":[],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"}}')
has  "attended, unknown state: refuses" "$o" "THROW"
has  "attended, unknown state: names the value it did not recognise" "$o" "WOBBLE"

# ---- AC12: a missing planState refuses rather than defaulting. A defaulted state puts the refusal
# ---- predicate to work on a value nobody supplied.
M_UNITS='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","mode":"attended","subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1}],"units":[{"id":"A-tBFix-1","order":1,"specPath":"s1"}]}'
o=$(run_wf "$M_UNITS" '{"spec":{"authored":[],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"}}')
has  "attended, no planState: refuses" "$o" "THROW"
has  "attended, no planState: names the field" "$o" "planState"

# ---- AC14: the FRESH-BUILD path. A unit stage 1 authors reports MISSING at entry — there is no point
# ---- between the stages at which a caller could re-run --plan — so the entry-time value is stale by
# ---- construction and the stage must not refuse the build it just specced.
N_UNITS='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","mode":"attended","subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1}],"units":[{"id":"A-tBFix-1","order":1,"specPath":"s1","planState":"MISSING"}]}'
o=$(run_wf "$N_UNITS" '{"spec":{"authored":["A-tBFix-1"],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"}}')
has  "attended, unit AUTHORED this invocation: rostered despite entry-time MISSING" "$o" '"roster":[{'
# and the control: the same MISSING state, NOT specced by stage 1, must still refuse.
o=$(run_wf "$N_UNITS" '{"spec":{"authored":[],"alreadyPresent":[],"refused":["A-tBFix-1"],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"}}')
has  "attended, MISSING and NOT specced: still refuses" "$o" "THROW"
# M1 - `alreadyPresent` must NOT exempt. Those are the units the stage did NOT touch, so their
# entry-time grade is current; exempting them bypassed the THIN/FORKED refusal on an agent's
# say-so. Only `authored` is stale by construction.
o=$(run_wf "$N_UNITS" '{"spec":{"authored":[],"alreadyPresent":["A-tBFix-1"],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"}}')
has  "attended, MISSING but only alreadyPresent: still refuses" "$o" "THROW"

# ---- S1: the mode is a CLOSED pair. A typo must not fall back to a default that hands the caller
# ---- fewer checks than they asked for.
B_UNITS='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","mode":"attnded","units":[{"id":"A-tBFix-1","order":1}]}'
o=$(run_wf "$B_UNITS" '{}')
has  "bad mode: refuses rather than defaulting" "$o" "THROW"
has  "bad mode: names the closed set" "$o" "unattended, attended"

# ---- S7: the warning depends on a CALLER-SUPPLIED fact, because this script has no filesystem. A
# ---- caller that supplies nothing gets no warning, which is a hole the header names rather than one
# ---- a reader has to infer.
W_UNITS='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","mode":"attended","runStateExists":true,"subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1}],"units":[{"id":"A-tBFix-1","order":1,"specPath":"s1","planState":"READY"}]}'
o=$(run_wf "$W_UNITS" '{"spec":{"authored":[],"alreadyPresent":["A-tBFix-1"],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"}}')
has  "attended + run-state file: WARNS" "$o" "WARNING: attended mode was requested"
has  "attended + run-state file: names the slug" "$o" "tBFix"
has  "attended + run-state file: CONTINUES to the hand-out" "$o" '"roster":[{'

# ---- The run-integrity note must SAY the run was attended. A pipeline that computes how weak its own
# ---- run was and returns a bare "complete" is the degradation-known-but-unreported class, and the
# ---- caller cannot otherwise tell an attended run from an unattended one by its return.
has  "attended: the note says which guarantee the caller actually got" "$o" "NOT the guarantee an unattended run gives"
has  "attended: the return carries the mode" "$o" "\"mode\":\"attended\""

# ---- AC6: the header names all five losses separately, and does not conflate a record with a
# ---- refusal. Asserted over the file's own text, which is where the honesty statement lives.
HDR=$(sed -n '1,110p' "$F")
has "header: names the --review round record" "$HDR" "ROUND RECORD"
has "header: names dispatch's order refusal" "$HDR" "ORDER REFUSAL"
has "header: names dispatch's write-set record" "$HDR" "WRITE-SET RECORD"
has "header: names --brief" "$HDR" "--brief"
has "header: names --rescope" "$HDR" "--rescope"
has "header: says M4's disposal clause is REACHABLE attended since unit 7" "$HDR" "REACHABLE HERE SINCE"
has "header: says the S7 warning is caller-supplied, not detected" "$HDR" "DEPENDS ON THE CALLER AND NOT ON DETECTION"

# ================================================== TOOL-aStagedLane-3 — THE SLICED SPEC FAN
# The spec stage fans one writer per GROUP of slices. Slices come from the caller, grouped by the
# `order` verb; the groups are what the cap bounds.

# ---- AC1: three slices at a cap of five chunk to groups of ONE, so three writers spawn and the
# ---- total never exceeds the cap.
S3='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1}],"units":[
  {"id":"A-tBFix-1","order":1,"specPath":"s1","specBriefPath":"bf1"},
  {"id":"A-tBFix-2","order":2,"specPath":"s2","specBriefPath":"bf2"},
  {"id":"A-tBFix-3","order":3,"specPath":"s3","specBriefPath":"bf3"}]}'
o=$(run_wf "$S3" '{"spec":{"authored":["A-tBFix-1"],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"},"record":{"token":"CONVERGED"}}')
has "fan: three slices spawn three writers" "$o" "3 slice(s) -> 3 writer(s)"
has "fan: writer 0 spawned" "$o" "label:tBFix · A-tBFix-1 · spec-write"
has "fan: writer 2 spawned" "$o" "label:tBFix · A-tBFix-3 · spec-write"

# ---- AC2: a writer's prompt carries ITS OWN group's briefs and no brief from outside it.
has   "brief: writer 0 is handed its own unit's brief" "$o" "A-tBFix-1 -> bf1"
o0=$(printf '%s\n' "$o" | grep -A4 -Fx 'label:tBFix · A-tBFix-1 · spec-write' | grep '^prompt:')
hasnt_ "brief: writer 0 is NOT handed another group's brief" "$o0" "bf2"
hasnt_ "brief: writer 0 is NOT handed a third group's brief" "$o0" "bf3"

# ---- AC8: ABOVE the cap. Seven slices chunk to five groups, two of them carrying two slices, so a
# ---- writer legitimately holds MORE THAN ONE slice. AC1's three-slice case never leaves the regime
# ---- where "one writer per slice" and "one writer per group" agree, so without this arm the shape
# ---- that actually runs at the build sizes motivating the unit is untested.
S7='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1}],"units":[
  {"id":"A-tBFix-1","order":1,"specPath":"s1"},{"id":"A-tBFix-2","order":2,"specPath":"s2"},
  {"id":"A-tBFix-3","order":3,"specPath":"s3"},{"id":"A-tBFix-4","order":4,"specPath":"s4"},
  {"id":"A-tBFix-5","order":5,"specPath":"s5"},{"id":"A-tBFix-6","order":6,"specPath":"s6"},
  {"id":"A-tBFix-7","order":7,"specPath":"s7"}]}'
o=$(run_wf "$S7" '{"spec":{"authored":["A-tBFix-1"],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"},"record":{"token":"CONVERGED"}}')
# FOUR, not five, and not seven. `chunk(x, ceil(N/K))` chunks by SIZE, so 7 slices at a cap of 5
# give groups of 2 and therefore 4 groups. The RULE is that the writer total never EXCEEDS the
# cap, not that it equals it; asserting 5 would have been asserting my arithmetic, not the bound.
has   "above cap: seven slices become four writers, never seven" "$o" "7 slice(s) -> 4 writer(s)"
same  "above cap: no writer beyond the cap is ever spawned" "$(printf '%s\n' "$o" | grep -c '^agent:spec-write$')" "4"
has   "above cap: one wave, and it is at or under the cap" "$o" "parallel:4"

# ---- AC3: a unit with no specBriefPath falls back, and the fallback is LOGGED. A silent fallback and
# ---- a deliberate omission are indistinguishable, and a mistyped key would hand back the old
# ---- behaviour with no signal.
has "fallback: the unit with no brief is named" "$o" "A-tBFix-1 has no specBriefPath"

# ---- TOOL-dDerivedDocket-20 S8: a unit's `closes` ids reach ITS writer's SPEC prompt, and only its.
# ---- Two slices at a cap of five are two writers, one unit each, so the per-unit claim is visible as
# ---- a per-writer one. The control is the SAME args with no `closes` anywhere: the writer of the unit
# ---- that carries none must be handed a byte-identical prompt, or the new clause leaked into a group
# ---- that asked for nothing.
# ---- `specAudit` IS DECLARED in all three fixtures (VERIFYING, dDerivedDocket): they carry `subjects`,
# ---- and TOOL-aBlindedTrial-3 refuses `subjects` beside no `specAudit` before any stage runs, so
# ---- without it both controls threw and the byte comparison compared two empty prompts.
CL_RET='{"spec":{"authored":["A-tBFix-1"],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"},"record":{"token":"CONVERGED"}}'
CL_WITH='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1}],"units":[
  {"id":"A-tBFix-1","order":1,"specPath":"s1","closes":["EXMP-aFoo-3","EXMP-aFoo-4"]},
  {"id":"A-tBFix-2","order":2,"specPath":"s2"}]}'
CL_NONE='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1}],"units":[
  {"id":"A-tBFix-1","order":1,"specPath":"s1"},
  {"id":"A-tBFix-2","order":2,"specPath":"s2"}]}'
o=$(run_wf "$CL_WITH" "$CL_RET")
cw0=$(printf '%s\n' "$o" | grep -A4 -Fx 'label:tBFix · A-tBFix-1 · spec-write' | grep '^prompt:')
cw1=$(printf '%s\n' "$o" | grep -A4 -Fx 'label:tBFix · A-tBFix-2 · spec-write' | grep '^prompt:')
o=$(run_wf "$CL_NONE" "$CL_RET")
cn0=$(printf '%s\n' "$o" | grep -A4 -Fx 'label:tBFix · A-tBFix-1 · spec-write' | grep '^prompt:')
cn1=$(printf '%s\n' "$o" | grep -A4 -Fx 'label:tBFix · A-tBFix-2 · spec-write' | grep '^prompt:')
has    "closes: the unit's ids reach its own writer" "$cw0" "A-tBFix-1: \`this\` unit closes EXMP-aFoo-3 EXMP-aFoo-4"
hasnt_ "closes: the other unit's writer is not handed them" "$cw1" "EXMP-aFoo-3"
same   "closes: a unit with no closes gets its prompt unchanged" "$cw1" "$cn1"
hasnt_ "closes: with no closes anywhere, no writer is told of any" "$cn0" "unit closes"
n=$((n+1)); if [ -n "$cw1" ] && [ -n "$cn1" ]; then echo "ok   closes: both controls captured a prompt"; else echo "FAIL closes: a control captured no prompt, so the byte comparison above compared two empty strings"; st=1; fi
o=$(run_wf '{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1}],"units":[{"id":"A-tBFix-1","order":1,"specPath":"s1","closes":"EXMP-aFoo-3"}]}' "$CL_RET")
has "closes: a string in place of a list THROWS by name" "$o" "carries a \`closes\` that is not a non-empty array of ask ids"

# ---- AC4: one dead writer is REFUSED, not dropped, and its siblings still return.
o=$(run_wf "$S3" '{"tBFix · A-tBFix-1 · spec-write":null,"spec":{"authored":["A-tBFix-1"],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"},"record":{"token":"CONVERGED"}}')
has "one dead writer: reported as DEGRADED" "$o" "DEGRADED — 1 of 3 writer(s) returned nothing"
has "one dead writer: its unit lands in refused" "$o" "A-tBFix-1"
has "one dead writer: the run still reaches the hand-out" "$o" '"roster":[{'

# ---- AC4, second half: EVERY writer dead must THROW. The old guard was `if (!specced)` on a falsy
# ---- return, and a merged object is always truthy — so without this an entirely dead spec stage
# ---- reaches AUDIT and BUILD on whatever specs already existed, with the refusal this file spends
# ---- six lines justifying silently deleted.
o=$(run_wf "$S3" '{"spec":null,"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"},"record":{"token":"CONVERGED"}}')
has   "ALL writers dead: THROWS" "$o" "THROW"
has   "ALL writers dead: says every writer returned nothing" "$o" "EVERY spec writer returned nothing"
hasnt_ "ALL writers dead: no roster is ever handed out" "$o" '"roster"'

# ---- AC7/S3c: the writers are told to AUTHOR and never COMMIT, and not to run the generator. That is
# ---- half of clause 3 of the disjointness proof, and no gate downstream of here reads a prompt.
o=$(run_wf "$S3" '{"spec":{"authored":["A-tBFix-1"],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"},"record":{"token":"CONVERGED"}}')
has "writers: told to author and NOT commit" "$o" "AUTHOR ONLY — DO NOT COMMIT"
has    "writers: told one committer commits once after them" "$o" "one committer commits once after all of you return"
hasnt_ "writers: ...and never the old answer beside it" "$o" "the caller commits once after all of you"
# AC9 - S4's generator prohibition, which had no criterion at all before this arm.
has "writers: told not to run the index generator" "$o" "do not run the build-index generator"

# ---- AC10/S3d: the file's own header no longer claims every stage is one agent, and says why the
# ---- ratified `parallelism route: none` verdict does not reach this fan.
HDR3=$(sed -n '1,120p' "$F")
has "header: the one-agent claim names the stage it still applies to" "$HDR3" "THE DISPOSAL STAGE IS ONE AGENT"
has "header: it names the ratified verdict it does not contradict" "$HDR3" "parallelism route:"
has "header: it says why — the writers do not commit" "$HDR3" "author and never commit"

# ============================ TOOL-aHoistedPass-6 — DISPOSAL, AND THE ROSTER HAND-OUT
# The BUILD stage is gone. What a terminal verdict now reaches is a whole-set DISPOSAL stage and
# then a RETURN carrying an ordered roster, which the caller dispatches one main-loop `Workflow`
# call per unit. Every arm below reads a return or the trace, because that is where the change is.

# ---- AC4: a CONFIRMED COUNT OF ZERO skips disposal and SAYS SO. A skip that looks like a pass is
# ---- indistinguishable from coverage, so the announcement is the arm — an absence alone would pass
# ---- over a stage that was never written at all. TOOL-aProbedUnit-7 moved the predicate off the
# ---- verdict and onto the count, so this arm now observes the count: CONVERGED with zero confirmed.
o=$(run_wf "$UNITS" "$(returns CONVERGED 0)")
hasnt_ "AC4 zero confirmed: no disposal agent is spawned" "$o" "agent:dispose"
has    "AC4 zero confirmed: the skip is ANNOUNCED in the log" "$o" "disposal: skipped"
has    "AC4 zero confirmed: and the roster is still handed out" "$o" '"roster":[{'
# V2 — the skip path carries STATED ZEROS, never a missing key standing in for one.
has    "V2 zero confirmed: the hand-out carries promoted 0 and folded 0 out loud" "$o" '"promoted":0,"folded":0'

# ======================= TOOL-aProbedUnit-7 — DISPOSAL BY SEVERITY, ON ANY CONFIRMED FINDING
# The stage ran on the VERDICT and disposed by NATURE, so a round that CONVERGED with highs, mediums
# and lows standing disposed nothing. Every arm below reads the trace or the RESULT line; each was
# observed RED against the unchanged render, one arm at a time, before the harness moved.
# ---- V1: CONVERGED with four confirmed, one of them HIGH, RUNS the stage, announces the severity
# ---- rule, spells the promotion verb with --reason, and hands out the roster with both counts.
# TOOL-aEvidencedLens-8 - every confirmed finding is PROMOTED: the high to its own unit, the three
# minors batched into one, so this double is the accepted shape over `review_out 0 4 1`.
# `build_dispose_units <promoted> <units> [folded]` - an otherwise-accepted disposal of <promoted> findings
# into <units> units A-tBFix-4.., each placed past the roster end, which `repairs: none` admits.
build_dispose_units() { local i ids='' pl=''
  for i in $(seq 4 $(( $2 + 3 ))); do ids="$ids${ids:+,}\"A-tBFix-$i\""; pl="$pl${pl:+,}{\"unit\":\"A-tBFix-$i\",\"repairs\":\"none\",\"order\":3}"; done
  printf '{"disposed":true,"standing":[],"promoted":%s,"folded":%s,"promotedIds":[%s],"edges":[],"placements":[%s],"summary":"d"}' "$1" "${3:-0}" "$ids" "$pl"; }
DISPOSE_HIGH_BATCH='{"disposed":true,"standing":[],"promoted":4,"folded":0,"promotedIds":["A-tBFix-4","A-tBFix-5"],"edges":[],"placements":[{"unit":"A-tBFix-4","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-5","repairs":"none","order":3}],"summary":"d"}'
review_out 0 4 1 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" "$DISPOSE_HIGH_BATCH")")
has "V1 CONVERGED with confirmed findings: the disposal agent RUNS" "$o" "agent:dispose"
has "V1 ...and the log says the rule, on CONVERGED too" "$o" "disposing by severity, on CONVERGED too"
has "V1 ...and the prompt names the one high" "$o" "1 at HIGH"
has "V1 ...and the prompt spells the promotion verb" "$o" "--rescope tBFix --act add --item"
has "V1 ...with --reason, which verb_rescope requires" "$o" "--reason"
has "V1 ...and the hand-out carries the stage's counts" "$o" '"promoted":4,"folded":0'
has "V1 ...and the roster is handed out" "$o" '"roster":[{'
# ---- V3: counts that do NOT reconcile — 2 + 0 + 0 standing over 3 confirmed — hand out NO roster,
# ---- carry the counts, and are never logged done. The `{disposed:true, standing:['b1']}` defect
# ---- with the contradiction moved into two integers.
review_out 0 3 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" '{"disposed":true,"standing":[],"promoted":2,"folded":0,"summary":"x"}')")
has    "V3 unreconciled counts: the roster is EMPTY" "$o" '"roster":[]'
has    "V3 unreconciled counts: the note says the counts do not reconcile" "$o" "do not reconcile"
has    "V3 unreconciled counts: the counts still travel out" "$o" '"promoted":2,"folded":0'
hasnt_ "V3 unreconciled counts: disposal is NOT logged done" "$o" "disposal: done"
# ---- V4: a `confirmed` that cannot be read as the contract REFUSES, in both shapes — the key
# ---- missing, and blockers exceeding confirmed. `undefined > 0` is false, so a missing key would
# ---- otherwise skip the stage on every round, the false-clean shape.
o=$(run_wf "$UNITS" '{"spec":{"authored":["A-tBFix-1"],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"report":"r.md"},"record":{"token":"CONVERGED"}}')
has    "V4 no confirmed key: REFUSES" "$o" "THROW"
has    "V4 no confirmed key: the message names confirmed" "$o" "returned confirmed"
hasnt_ "V4 no confirmed key: the stage is never reached" "$o" "phase:Disposal"
o=$(run_wf "$UNITS" '{"spec":{"authored":["A-tBFix-1"],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":2,"confirmed":1,"highs":0,"unverified":0,"report":"r.md"},"record":{"token":"CONVERGED"}}')
has    "V4 blockers above confirmed: REFUSES" "$o" "THROW"
has    "V4 blockers above confirmed: the message names confirmed" "$o" "returned confirmed"
hasnt_ "V4 blockers above confirmed: the stage is never reached" "$o" "phase:Disposal"
# ---- V5: ATTENDED mode reaches the stage at zero blockers with two confirmed, and its prompt
# ---- promotes through the README's roster table, never through --rescope, which fail 48s with no
# ---- run-state file. The RESULT is the attended MAIN return, since A_UNITS is READY.
o=$(run_wf "$A_UNITS" '{"spec":{"authored":[],"alreadyPresent":["A-tBFix-1"],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":2,"highs":0,"unverified":0,"report":"r.md"},"dispose":{"disposed":true,"standing":[],"promoted":2,"folded":0,"promotedIds":["A-tBFix-2"],"edges":[],"placements":[{"unit":"A-tBFix-2","repairs":"none","order":2}],"summary":"d"}}')
has    "V5 attended with confirmed findings: the disposal agent RUNS" "$o" "agent:dispose"
has    "V5 attended: the prompt promotes through the README roster" "$o" "authored Units table"
hasnt_ "V5 attended: the prompt never orders --rescope" "$o" "--rescope tBFix"
has    "V5 attended: the main return carries the stage's counts" "$o" '"promoted":2,"folded":0'

# ======================= TOOL-dMergedTally-1 — THE SEVERITY SPLIT IS COUNTED IN THE UNIT `confirmed` IS
# The guard computed `confirmed - (blockers + highs)` as the folds it demanded; since TOOL-aEvidencedLens-8
# that difference is the confirmed minors it batches, and blockers + highs is the unit floor. `confirmed` counts RAW findings, and
# the synthesis typed `blockers` and `highs` over the ITEMS it merged raw findings into. Measured on
# dLoggedFlight's round-1 spec audit of units 14 and 15: 48 raw, 13 confirmed, merged into 10 items —
# 1 BLOCKER and 5 HIGH by item, 3 and 6 by raw finding, 4 MEDIUM either way. The harness got blockers
# 1 and highs 5, demanded 7 folds of 4 MEDIUMs, and refused the only honest disposal, 9 promoted and
# 4 folded. Every `review_out` fixture above hands the harness integers it chose, which is why no arm
# could see this: the two numbers were never produced by the callee. So these arms RUN the callee,
# with only its agents doubled, and feed the harness the callee's own RESULT line. The SYNTHESIS
# double merges the way the measured one did and carries both halves of what it could return: the
# two integers the old schema demanded, as the measured synthesis typed them, and the item list the
# new one demands. One fixture therefore runs against either revision — observed RED on every arm
# below against the unchanged render and callee, GREEN after.
MT_T2="$HERE/tier2-review.js"
# TOOL-dTrueNorth-13 S5: the subject's path holds a builds/<slug>/spec/ segment, because the callee classes a
# subject by its path and refuses a `rev` on any other.
MT_ARGS='{"repo":"/tmp/r","kind":"spec-audit","subjects":[{"path":"memory/builds/tBFix/spec/s1.md","blob":"abc1234","id":"A-tBFix-1","rev":1}],"round":1,"reviewDir":"r/","scratch":"/tmp/s"}'
# `build_merged_returns <items-json|absent> [judged] [shape-json]`: four lenses of twelve findings each
# are ids 1-48, and the fifth spec lens, `failure-envelope` (TOOL-aEvidencedLens-1), returns none, so
# every measured id range and merge keeps its place; the skeptic double judges ids 1 to `judged` (default 48), confirming the thirteen below
# and refuting the rest, so an id above `judged` comes back UNVERIFIED; the synthesis double returns
# the given items, or no `items` key at all for `absent`. `shape` replaces the measured audit the
# double replays: `confirmed` ids, `lenses` as label prefix to finding count in the order the double
# matches them, `typed` as the blockers and highs that audit's synthesis typed, and its `summary`.
# `run_merged_review <returns>` runs the callee with its doubles answering as their SCHEMAS allow, so
# a synthesis schema that stopped requiring `items` drops the key and reds the counting arms.
# The lens and verdict doubles carry `path` because TOOL-dDerivedDocket-29 S1 made it REQUIRED on
# both finding schemas and the verdict schema: under the strict runner a double without it comes back
# null, every lens reads as dead, and the callee DEFERS before a single count is derived.
build_merged_returns() {
  node -e '
    const shape = process.argv[3] ? JSON.parse(process.argv[3]) : {
      confirmed: [1, 4, 7, 9, 11, 14, 16, 20, 22, 26, 30, 33, 40],
      lenses: { "find:failure-envelope": 0, "find:": 12 }, typed: [1, 5], summary: "13 confirmed in 10 items" }
    const confirmed = new Set(shape.confirmed)
    const finding = { file: "s1", where: "section 2", severity: "high", claim: "c", impact: "i", fix: "f" }
    const verdicts = Array.from({ length: Number(process.argv[2]) }, (_, i) =>
      ({ id: i + 1, verdict: confirmed.has(i + 1) ? "confirmed" : "refuted", reason: "r" }))
    const out = {}
    for (const [prefix, count] of Object.entries(shape.lenses))
      out[prefix] = { lens: "l", path: "/cd/find.json", findings: Array.from({ length: count }, () => finding) }
    out["verify:"] = { path: "/cd/verify.json", verdicts }
    // TOOL-dFairHearing-23 S50 - each item of an array gains `grades`, every id it holds at its own severity, read
    // after the arm edited the list, so the counting arms run the graded path; and `dispositions`, which the synthesis
    // schema requires, one `new:merged-double` per id the skeptic double confirms, so the strict runner keeps it.
    const items = process.argv[1] === "absent" ? undefined : JSON.parse(process.argv[1])
    if (Array.isArray(items))
      for (const it of items) if (it && typeof it === "object" && Array.isArray(it.ids)) it.grades = Object.fromEntries(it.ids.map((id) => [String(id), it.severity]))
    const dispositions = shape.confirmed.filter((id) => id <= verdicts.length).map((id) => ({ id, disposition: "new:merged-double" }))
    // TOOL-dFairHearing-1 S9 - `twinFlags`, which the synthesis schema requires since `addressTwins` defaults to shown.
    out.synth = { path: "r/merged.md", summary: shape.summary, blockers: shape.typed[0], highs: shape.typed[1],
      items, twinFlags: [], dispositions }
    console.log(JSON.stringify(out))
  ' "$1" "${2:-48}" "${3:-}"
}
# The measured record's two merges are B1 (14, 26, 40) and H2 (16, 4); every other item holds one id.
MT_MERGED='[{"severity":"BLOCKER","ids":[14,26,40]},{"severity":"HIGH","ids":[1]},{"severity":"HIGH","ids":[16,4]},{"severity":"HIGH","ids":[7]},{"severity":"HIGH","ids":[9]},{"severity":"HIGH","ids":[11]},{"severity":"MEDIUM","ids":[20]},{"severity":"MEDIUM","ids":[22]},{"severity":"MEDIUM","ids":[30]},{"severity":"MEDIUM","ids":[33]}]'
# Every promoted unit is PLACED (TOOL-cMendedVintage-19): `A-tBFix-3` is the last roster unit at order 2,
# so a repair of it sits at 3 — the doubles below were written before that rule and never re-fed it.
# TOOL-aEvidencedLens-8 - every confirmed finding is promoted: one unit per raw blocker and high, and
# the four MEDIUMs batched into one, so 13 promoted into 10 units.
MT_DISPOSE='{"disposed":true,"standing":[],"promoted":13,"folded":0,"refuted":0,"promotedIds":["A-tBFix-16","A-tBFix-17","A-tBFix-18","A-tBFix-19","A-tBFix-20","A-tBFix-21","A-tBFix-22","A-tBFix-23","A-tBFix-24","A-tBFix-25"],"edges":[],"placements":[{"unit":"A-tBFix-16","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-17","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-18","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-19","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-20","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-21","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-22","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-23","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-24","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-25","repairs":"none","order":3}],"summary":"13 promoted into 10 units: 3 blockers, 6 highs, 1 minors batch"}'
run_merged_review() { RUN_WF_SCHEMA=strict run_wf "$MT_ARGS" "$1" "$MT_T2"; }
run_merged_build() { # callee RESULT json · [driver token] · [disposal double] · [args] -> the build harness run over it
  rec "${2:-BOUNDED}" >/dev/null; run_wf "${4:-$UNITS}" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "${1:-null}" "$_rec" "${3:-$MT_DISPOSE}")"
}
t2=$(run_merged_review "$(build_merged_returns "$MT_MERGED")")
au=$(printf '%s\n' "$t2" | sed -n 's/^RESULT //p')
# LIVENESS FIRST. Without it a fixture that broke into an empty review would skip the disposal stage
# and hand out a roster, and the roster arm below would pass over a stage that never ran.
has    "MT the callee ran over the measured shape — 48 raw, 13 confirmed" "$au" '"raw":48,"confirmed":13'
has    "MT the callee counts blockers and highs over RAW confirmed findings, not over items" "$au" '"blockers":3,"highs":6'
o=$(run_merged_build "$au")
has    "MT the disposal stage RAN over the callee's counts" "$o" "agent:dispose"
has    "MT promoted 13 into 10 units, by raw id, is ACCEPTED" "$o" "disposal: done — promoted 13 · folded 0"
hasnt_ "MT ...and is not refused at the unit floor" "$o" "below the floor of"
has    "MT ...and the roster is handed out" "$o" '"roster":[{'
# THE REFUSAL, both ways. A confirmed id the item list places nowhere, or in two items, leaves the
# raw split unknowable; the callee returns NEITHER count and names the id, and the harness refuses
# the null as a degraded run rather than reading it as zero.
t2=$(run_merged_review "$(build_merged_returns "$(printf '%s' "$MT_MERGED" | sed 's/,{"severity":"MEDIUM","ids":\[33\]}//')")")
au=$(printf '%s\n' "$t2" | sed -n 's/^RESULT //p')
has    "MT a confirmed id in NO item returns neither count" "$au" '"blockers":null,"highs":null'
has    "MT ...and the note names the id" "$au" "confirmed id(s) 33 sit in no item"
t2=$(run_merged_review "$(build_merged_returns "$(printf '%s' "$MT_MERGED" | sed 's/"ids":\[20\]/"ids":[20,4]/')")")
au=$(printf '%s\n' "$t2" | sed -n 's/^RESULT //p')
has    "MT a confirmed id in TWO items returns neither count" "$au" '"blockers":null,"highs":null'
has    "MT ...and the note names the id" "$au" "confirmed id(s) 4 sit in more than one item"
o=$(run_merged_build "$au")
has    "MT the harness REFUSES the null count" "$o" "non-integer blocker count"
hasnt_ "MT ...before the disposal stage" "$o" "phase:Disposal"
# AND ONLY CONFIRMED IDS ARE COUNTED. The prompt lets the synthesis list an UNVERIFIED id, which the
# disposal stage adjudicates itself, so id 48 left unjudged and listed at BLOCKER moves neither count.
t2=$(run_merged_review "$(build_merged_returns "$(printf '%s' "$MT_MERGED" | sed 's/\[14,26,40\]/[14,26,40,48]/')" 47)")
au=$(printf '%s\n' "$t2" | sed -n 's/^RESULT //p')
has    "MT an UNVERIFIED id listed in an item is left uncounted" "$au" '"unverified":1,'
has    "MT ...so the raw counts stay 3 and 6" "$au" '"blockers":3,"highs":6'
# A SEVERITY OUTSIDE THE CLOSED FOUR places nothing, and a lowercase one is the same word: the
# finders' schema spells all four that way.
t2=$(run_merged_review "$(build_merged_returns "$(printf '%s' "$MT_MERGED" | sed 's/"MEDIUM","ids":\[33\]/"CRITICAL","ids":[33]/')")")
au=$(printf '%s\n' "$t2" | sed -n 's/^RESULT //p')
has    "MT a severity outside the closed four leaves its ids unplaced" "$au" "confirmed id(s) 33 sit in no item"
t2=$(run_merged_review "$(build_merged_returns "$(printf '%s' "$MT_MERGED" | sed 's/"HIGH","ids":\[1\]/"high","ids":[1]/')")")
au=$(printf '%s\n' "$t2" | sed -n 's/^RESULT //p')
has    "MT a lowercase severity is the same word" "$au" '"blockers":3,"highs":6'
# THE SCHEMA IS ASKED FOR, and the strict runner is live (closing review T1). The synthesis prompt
# names `items`, and a synthesis double with no `items` key is refused the way the runtime refuses a
# return missing a required key: the callee reads a dead synthesis, so neither count is invented.
t2=$(run_merged_review "$(build_merged_returns "$MT_MERGED")")
has    "MT the synthesis prompt asks for the item list" "$(printf '%s\n' "$t2" | grep '^prompt:synth:')" 'Return JSON {path, items, summary, `twinFlags`}'
t2=$(run_merged_review "$(build_merged_returns absent)")
au=$(printf '%s\n' "$t2" | sed -n 's/^RESULT //p')
has    "MT a synthesis return without items is refused by its schema" "$au" 'the synthesis agent died'
has    "MT ...and neither count is invented" "$au" '"blockers":null,"highs":null'
# NOTHING CONFIRMED, EVERYTHING UNVERIFIED (closing review T3). The counts are derived here too, and
# an empty item list over an empty confirmed set is a RESULT at 0, never a fault: the harness must
# reach the disposal stage for the 48 findings no skeptic judged, record the round after it, and
# accept a disposal that promotes them all into one batch unit (TOOL-aEvidencedLens-8: nothing folds).
t2=$(run_merged_review "$(build_merged_returns '[]' 0)")
au=$(printf '%s\n' "$t2" | sed -n 's/^RESULT //p')
has    "MT zero confirmed and 48 unverified reaches the synthesis" "$au" '"confirmed":0,"refuted":0,"merged":0,"unverified":48'
has    "MT ...and an empty item list counts 0 and 0, not null" "$au" '"blockers":0,"highs":0'
o=$(run_merged_build "$au" CONVERGED '{"disposed":true,"standing":[],"promoted":48,"folded":0,"refuted":0,"promotedIds":["A-tBFix-16"],"edges":[],"placements":[{"unit":"A-tBFix-16","repairs":"none","order":3}],"summary":"s"}' "$UNITS_BLOCK")
has    "MT ...and the harness disposes the unverified population" "$o" "disposal: done — promoted 48 · folded 0"
has    "MT ...and the record counts the 48 promoted UNVERIFIED findings as minors" "$(printf '%s\n' "$o" | grep '^prompt:record:')" "--blockers 0 --highs 0 --minors 48 --disposition promote"
# THE SECOND MEASURED AUDIT, dLoggedFlight's round-1 spec audit of units 14, 16 and 20, ran on the
# unfixed harness and failed the same way with a wider gap. 46 raw, 16 confirmed, merged into 9 items:
# 2 BLOCKER, 3 HIGH, 3 MEDIUM and 1 LOW by item, 4, 6, 5 and 1 by raw finding. The synthesis typed
# blockers 2 and highs 3, so the guard demanded 11 folds where only 6 raw findings sit at MEDIUM or
# LOW, and no honest disposal passed, by raw id (10 and 6) or by item (5 and 4). The arms below replay
# that record's own merges, B1 (38, 29), B2 (39, 30), H1 (1, 20, 43), H3 (40, 31), M1 (25, 9) and
# M2 (41, 6), with H2, M3 and L1 one id each. One lens returns 10 findings, three return 12, and the fifth, `failure-envelope`, none.
MT20_SHAPE='{"confirmed":[1,2,6,9,10,16,20,25,29,30,31,38,39,40,41,43],"lenses":{"find:coherence":10,"find:failure-envelope":0,"find:":12},"typed":[2,3],"summary":"16 confirmed in 9 items"}'
MT20_MERGED='[{"severity":"BLOCKER","ids":[38,29]},{"severity":"BLOCKER","ids":[39,30]},{"severity":"HIGH","ids":[1,20,43]},{"severity":"HIGH","ids":[2]},{"severity":"HIGH","ids":[40,31]},{"severity":"MEDIUM","ids":[25,9]},{"severity":"MEDIUM","ids":[41,6]},{"severity":"MEDIUM","ids":[16]},{"severity":"LOW","ids":[10]}]'
# Every promoted unit is PLACED (TOOL-cMendedVintage-19), as MT_DISPOSE is: this double predates that
# rule, and without a placement the accepted disposal never prints and no roster is handed out.
# TOOL-aEvidencedLens-8 - 16 promoted into 11 units: one per raw blocker and high, one minors batch.
MT20_DISPOSE='{"disposed":true,"standing":[],"promoted":16,"folded":0,"refuted":0,"promotedIds":["A-tBFix-21","A-tBFix-22","A-tBFix-23","A-tBFix-24","A-tBFix-25","A-tBFix-26","A-tBFix-27","A-tBFix-28","A-tBFix-29","A-tBFix-30","A-tBFix-31"],"edges":[],"placements":[{"unit":"A-tBFix-21","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-22","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-23","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-24","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-25","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-26","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-27","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-28","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-29","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-30","repairs":"A-tBFix-3","order":3},{"unit":"A-tBFix-31","repairs":"none","order":3}],"summary":"16 promoted into 11 units: 4 blockers, 6 highs, 1 minors batch"}'
t2=$(run_merged_review "$(build_merged_returns "$MT20_MERGED" 46 "$MT20_SHAPE")")
au=$(printf '%s\n' "$t2" | sed -n 's/^RESULT //p')
# LIVENESS, and the MERGE is part of it: a double that put one id in each item would count 4 and 6
# too, and would reproduce nothing the record measured.
has    "MT20 the callee ran over the measured shape — 46 raw, 16 confirmed, 30 refuted" "$au" '"raw":46,"confirmed":16,"refuted":30,"merged":0,"unverified":0'
has    "MT20 ...over nine items that split differently by item and by raw finding" "$t2" "by item 2/3/3/1, by raw confirmed finding 4/6/5/1"
has    "MT20 the callee counts blockers and highs over RAW confirmed findings, not over items" "$au" '"blockers":4,"highs":6'
# THE MEASURED REFUSAL, reproduced as a control: the same RESULT carrying the integers that audit's
# synthesis typed refuses the raw-id disposal, so the arms after it can tell the counts apart.
o=$(run_merged_build "$(printf '%s' "$au" | sed 's/"blockers":4,"highs":6/"blockers":2,"highs":3/')" BOUNDED "$MT20_DISPOSE")
has    "MT20 control: item-typed counts refuse the raw-id disposal, as measured" "$o" "11 unit(s) where at most 7 fit"
o=$(run_merged_build "$au" BOUNDED "$MT20_DISPOSE")
has    "MT20 the disposal stage RAN over the callee's counts" "$o" "agent:dispose"
has    "MT20 promoted 16 into 11 units, by raw id, is ACCEPTED" "$o" "disposal: done — promoted 16 · folded 0"
hasnt_ "MT20 ...and is not refused at the unit floor" "$o" "below the floor of"
has    "MT20 ...and the roster is handed out" "$o" '"roster":[{'
# ONE BASIS BOTH WAYS. A disposal counted by ITEM no longer reconciles, and one that promotes every
# finding into the item count of units has batched raw HIGH or BLOCKER findings with others.
o=$(run_merged_build "$au" BOUNDED '{"disposed":true,"standing":[],"promoted":9,"folded":0,"refuted":0,"promotedIds":["A-tBFix-21"],"summary":"by item"}')
has    "MT20 a disposal counted by item is REFUSED" "$o" "promoted 9 + folded 0 + refuted 0 + standing 0 is not confirmed 16 + unverified 0"
o=$(run_merged_build "$au" BOUNDED '{"disposed":true,"standing":[],"promoted":16,"folded":0,"refuted":0,"promotedIds":["A-tBFix-21","A-tBFix-22","A-tBFix-23","A-tBFix-24","A-tBFix-25"],"summary":"item promotions"}')
has    "MT20 promoting into only the item count of units is REFUSED by the raw floor" "$o" "5 unit(s) for 4 blocker(s), 6 high(s) and 6 minor(s), below the floor of 11"
hasnt_ "MT20 ...and hands out no roster" "$o" '"roster":[{'

# ---- AC5: a disposal that did NOT finish hands out NO roster. There is no partial hand-out: a
# ---- roster minus the units a blocker touches is a judgement this runtime cannot make, having no
# ---- filesystem.
o=$(run_wf "$UNITS" "$(returns NON-CONVERGENT 2 '{"disposed":false,"standing":["b1"],"summary":"x"}')")
has "AC5 failed disposal: the disposal agent DID run" "$o" "agent:dispose"
has "AC5 failed disposal: the roster is EMPTY" "$o" '"roster":[]'
has "AC5 failed disposal: the note is DEGRADED and says what stood" "$o" "DEGRADED — findings were not disposed"
# NAMED IN THE NOTE, not merely present in the output. A bare `b1` is satisfied by the fixture's own
# `"briefPath":"b1"`, which is the fixture-passes-by-finding-nothing class inside the arm itself —
# observed here, green against the unchanged source, before it was tightened.
has "AC5 failed disposal: the standing blocker is NAMED in the note" "$o" "were not disposed: b1"
n=$((n+1)); case "$(printf '%s\n' "$o" | grep '^agent:' | tail -1)" in
  "agent:dispose") echo "ok   AC5 no agent runs after a failed disposal" ;;
  *) echo "FAIL AC5 an agent ran after the failed disposal"; st=1 ;;
esac

# ---- AC5b: a DEAD disposal stage is the same refusal as a negative one. `d.disposed !== true`
# ---- covers both, and a double returning null is how the stage dies in practice.
o=$(run_wf "$UNITS" "$(returns NON-CONVERGENT 2 'null')")
has "AC5b dead disposal stage: the roster is EMPTY" "$o" '"roster":[]'
has "AC5b dead disposal stage: it says the stage returned nothing" "$o" "returned nothing at all"

# ---- AC6: EVERY non-throwing exit carries `roster`, so `roster.length === 0` is the caller's whole
# ---- stop condition. NEITHER of these two carried the key before this unit, and a caller reading
# ---- `roster.length` would have read a property of `undefined` and thrown.
o=$(run_wf "$UNITS" "$(returns CONVERGING 3)")
has "AC6 the CONVERGING exit carries an empty roster" "$o" '"roster":[]'
T_UNITS='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","mode":"attended","subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1}],"units":[{"id":"A-tBFix-1","order":1,"specPath":"s1","planState":"DONE"}]}'
o=$(run_wf "$T_UNITS" '{"spec":{"authored":[],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"}}')
has "AC6 the attended every-unit-terminal exit carries an empty roster" "$o" '"roster":[]'
has "R2F1 the attended every-unit-terminal exit says what stood" "$o" '"standing":'
# V7 (TOOL-aProbedUnit-7) — the one return no other arm reaches carries both counts as stated zeros.
has "V7 the attended every-unit-terminal exit carries promoted 0 and folded 0" "$o" '"promoted":0,"folded":0'
has "AC6 ...and still says why" "$o" "every unit was already terminal"

# ---- AC7/AC8: the hand-out itself. The roster is asserted WHOLE — key set, key order, values and
# ---- sequence in one comparison — because an arm that greps for an id passes over a roster whose
# ---- entries carry the wrong fields.
o=$(run_wf "$UNITS" "$(returns NON-CONVERGENT 2)")
has "AC7 the roster is the ordered array of {id, order, specPath, briefPath}" "$o" \
  '"roster":[{"id":"A-tBFix-1","order":1,"specPath":"s1","briefPath":"b1"},{"id":"A-tBFix-2","order":1,"specPath":"s2","briefPath":"b2"},{"id":"A-tBFix-3","order":2,"specPath":"s3","briefPath":"b3"}]'
has "AC7 dispatch names the child script by its repo-relative path" "$o" \
  '"scriptPath":"'"${PFX}${KIT}/unattended-unit.js"'"'
has "AC7 dispatch names the command that resolves the rest of the paths" "$o" '--plan tBFix --paths'
has "AC7 the note names the hand-out" "$o" "prologue complete"
# `dispatch` is sliced out and asserted on its own: the child receives its own unit and never the
# list, which is the whole shape change.
d=$(printf '%s\n' "$o" | grep '^RESULT ' | sed 's/.*"dispatch"://')
has    "AC8 dispatch.args carries the repo" "$d" '"repo":"/tmp/r"'
has    "AC8 dispatch.args carries the slug" "$d" '"slug":"tBFix"'
has    "AC8 dispatch.args carries the driver" "$d" '"driver":"bash '"${PFX}${UNATTENDED}/unattended.sh"'"'
hasnt_ "AC8 dispatch.args hands out no bug-class command, the spec naming its classes (TOOL-dFurnishedOrders-4)" "$d" '"checklist":'
has    "AC8 dispatch names the three per-unit fields and only those" "$d" '"perUnit":["unitId","specPath","briefPath"]'
hasnt_ "AC8 the child never receives the roster list" "$d" '"roster"'

# ---- S4: the keys the old BUILD return carried are GONE, not left reading zero. A caller that
# ---- still read `built` would see a number that means nothing.
# SINGLE-QUOTED LABELS, and that is not style. Double-quoted, the backticks below are COMMAND
# SUBSTITUTION: the shell ran `built` and `unbuilt` while composing the label, printed two
# `command not found` lines to stderr and left both verdicts naming nothing. The suite still exited
# 0, which is why it survived a landing. The same trap is recorded against `_bm31` in
# check-unattended.test.sh, where it cost a 50-minute run to find.
hasnt_ 'S4 the return no longer carries a `built` count' "$o" '"built":'
hasnt_ 'S4 the return no longer carries an `unbuilt` list' "$o" '"unbuilt":'
# ...and the run-integrity fields every return at BASE carried are still on it.
has "S4 the mode still travels on the hand-out" "$o" '"mode":"unattended"'
has "S4 skippedTerminal still travels on the hand-out" "$o" '"skippedTerminal":'


# ========================= F2 (closing review, BLOCKER) — THE MODE REACHES THE CHILD
# The child was MODE-BLIND and ordered `--dispatch` and `--brief` unconditionally, both of which
# `fail 49` without a run-state file — which is the state attended mode is DEFINED by — while
# telling the child a refusal is BINDING. So every attended dispatch halted at unit one. That is the
# failure the plan-state grading twelve screens up was moved forward to prevent, arriving one layer
# down.
o=$(run_wf "$UNITS" "$(returns NON-CONVERGENT 2)")
d=$(printf '%s\n' "$o" | grep '^RESULT ' | sed 's/.*"dispatch"://')
has "F2 dispatch.args carries the mode — unattended" "$d" '"mode":"unattended"'
# TOOL-aNimbleMend-7 — the pass-leg runner's invocation travels in BOTH modes, unconditionally.
# TOOL-aNimbleMend-15 — with NO base: the closing quote sits right after the script, so a relative rev
# restored in the template reds both rows. The child appends the commit its builder started from.
has "passLegs: dispatch.args carries the runner's invocation — unattended" "$d" '/pass-legs.sh"'
has "passLegs: ...under the key the child reads — unattended" "$d" '"passLegs":"bash '
o=$(run_wf "$A_UNITS" '{"spec":{"authored":[],"alreadyPresent":["A-tBFix-1"],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"},"dispose":{"disposed":true,"standing":[],"summary":"d"}}')
d=$(printf '%s\n' "$o" | grep '^RESULT ' | sed 's/.*"dispatch"://')
has "F2 dispatch.args carries the mode — attended" "$d" '"mode":"attended"'
has "passLegs: dispatch.args carries the runner's invocation — attended" "$d" '/pass-legs.sh"'
has "passLegs: ...under the key the child reads — attended" "$d" '"passLegs":"bash '

# THE GENERAL FORM, not a substring arm. The refusal set is DERIVED from the driver itself, by two
# readings of it joined: pass one records every top-level function whose body, up to the next
# top-level definition, holds `check_run_state "`; pass two reads each `--<flag>)` case arm up to its
# `;;` and keeps the flag when the arm calls a recorded function. So a verb dispatched to a handler
# not named `verb_*` (`--hold` → `run_hold`) is in the set, and an arm spanning lines (`--phase` in
# the argument loop) is read whole. Two arms pin the derivation: a LIVENESS arm that three
# helper-dispatched verbs are in it, and a REACH arm that every recorded function is some derived
# flag's handler, naming any that is not. A hand-typed list of two would not keep holding when a
# verb joins; this does. The needle is the INSTRUCTION form
# `--<verb> <slug>` and never the bare word: the attended text NAMES three of these verbs in the
# sentence explaining that they are unavailable, and an arm aimed at the word would fail on the
# explanation. That trap is already recorded against the attended preamble arm above.
CHILD_ARGS='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","unitId":"A-tBFix-1","specPath":"s1","briefPath":"b1","driver":"bash drv.sh","ground":"G. goes under /tmp/s. ","mode":"%s"}'
printf -v _wfj "$CHILD_ARGS" unattended; childU=$(run_wf "$_wfj" '{}' "$C")
printf -v _wfj "$CHILD_ARGS" attended; childA=$(run_wf "$_wfj" '{}' "$C")
norun_out=''
[ -f "$DRV" ] && norun_out=$(awk '
  FNR == NR && /^[A-Za-z_][A-Za-z0-9_]*\(\)/ { f = $0; sub(/\(\).*/, "", f); next }
  FNR == NR { if (f != "" && /check_run_state "/) { r[f] = 1; f = "" }; next }
  arm == "" && /^[ \t]*--[a-z][a-z-]*\)/ { arm = $0; sub(/^[ \t]*/, "", arm); sub(/\).*/, "", arm); body = "" }
  arm != "" { body = body " " $0
    if (/;;/) { k = split(body, w, /[^A-Za-z0-9_]+/)
      for (i = 1; i <= k; i++) if (w[i] in r) { print arm; seen[w[i]] = 1 }
      arm = "" } }
  END { for (g in r) if (!(g in seen)) print "unreached " g }
' "$DRV" "$DRV")
norun_verbs=$(printf '%s\n' "$norun_out" | grep '^--' | sort -u)
norun_miss=$(printf '%s\n' "$norun_out" | sed -n 's/^unreached //p' | sort | tr '\n' ' ')
# A DERIVED SET THAT CAME BACK EMPTY IS NOT A CLEAN PASS. Without this the loop below iterates zero
# times and every absence arm silently ceases to exist — the vacuous-selector shape, inside the arm.
n=$((n+1)); nv=$(printf '%s\n' "$norun_verbs" | grep -c .)
if [ "$nv" -ge 3 ]; then echo "ok   F2 the no-run-state refusal set derived $nv verb(s) from the driver"
else echo "FAIL F2 the no-run-state refusal set derived $nv verb(s) — the absence arms below would be vacuous"; st=1; fi
# LIVENESS: three verbs whose handler is not named `verb_*`. A predicate that keys on that name reds here.
for verb in --hold --settle --audit; do
  has "F2 the refusal set holds the helper-dispatched $verb" "$(printf '\n%s\n' "$norun_verbs")" "
$verb
"
done
# REACH: every refusing handler is dispatched by some derived flag. An arm reader that stops at the
# arm's first line misses `verb_phase` and reds here, naming it.
n=$((n+1))
if [ -z "$norun_miss" ]; then echo "ok   F2 every handler refusing through check_run_state is reached by a derived flag"
else echo "FAIL F2 no derived flag reaches the refusing handler(s): $norun_miss"; st=1; fi

# THE POSITIVE HALF FIRST. An absence assertion over the attended prompt passes just as well when
# the whole clause is empty, so the unattended prompt is armed for the same instructions BEING there.
has "F2 the UNATTENDED child prompt orders --dispatch" "$childU" "--dispatch tBFix"
has "F2 the UNATTENDED child prompt orders --brief" "$childU" "--brief tBFix"
has "F2 the UNATTENDED child prompt still says a refusal is BINDING" "$childU" "A REFUSAL FROM IT IS BINDING"
# TOOL-aLightenedLoop-3 AC2: the main loop ran the first --dispatch before the spawn, so the child is
# told its write set is declared. TOOL-aCountedHours-38 AC7: and to declare nothing for a path it adds,
# since the commit check admits one nothing holds and names the holder of any other. Against the texts
# at dcfa9270 the three CH38 rows here red.
has    "CH38 AC7 the UNATTENDED child prompt says what the commit check does with an added path" "$childU" "names such a path and admits it, or refuses it naming its holder"
has    "CH38 AC7 ...and that a held path is handed back with its holder" "$childU" "naming each such path and its holder"
hasnt_ "CH38 AC7 ...and orders no declaration for it" "$childU" "naming only the paths you add"
has "LL3 AC2 the UNATTENDED child prompt says the main loop declared its write set" "$childU" "The main loop declared this unit's write set"
hasnt_ "LL3 AC2 the UNATTENDED child prompt no longer orders the first declaration" "$childU" "Declare the write set with"
has "F2 the ATTENDED child prompt says the recording verbs are unavailable" "$childA" "recording verbs are unavailable"
has "F2 the ATTENDED child prompt orders the paths written down instead" "$childA" "Write down the paths"
# TOOL-aLighterUnit-3 AC4 — the bug-class check comes before the commit, in both modes, over the classes the spec names
# (TOOL-dFurnishedOrders-4). RED on a prompt that orders it before the return alone.
for m in childU childA; do
  has    "LU3 AC4 $m checks the bug classes before its commit" "${!m}" 'Before that commit, check your change against each bug class in the `### bug-classes` block'
  hasnt_ "LU3 AC4 ...and not only before it returns" "${!m}" 'Before you return, check your change against each bug class'
done
has "aProbedUnit-1 the child prompt forbids a gate, suite or bar inside the pass" "$childU" "NO GATE, SUITE OR BAR RUNS INSIDE THIS PASS"
has "aProbedUnit-2 the child prompt bounds every command and names a skipped one" "$childU" "YOUR PRIMARY OBJECTIVE IS CODE WRITTEN AND COMMITTED"
for verb in $norun_verbs; do
  hasnt_ "F2 the ATTENDED child prompt issues no $verb instruction" "$childA" "$verb tBFix"
done
# AND THE MODE IS A CLOSED SET IN THE CHILD TOO. A typo silently selecting the unattended text by
# default is this same defect wearing a different hat, so the child refuses rather than defaults.
o=$(run_wf '{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","unitId":"A-tBFix-1","specPath":"s1","briefPath":"b1","driver":"bash drv.sh","ground":"G. goes under /tmp/s. ","mode":"atttended"}' '{}' "$C")
has "F2 the child REFUSES a mode outside the closed set" "$o" "THROW"
has "F2 ...and names the value it was given" "$o" '"atttended"'
o=$(run_wf '{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","unitId":"A-tBFix-1","specPath":"s1","briefPath":"b1","driver":"bash drv.sh","ground":"G. goes under /tmp/s. "}' '{}' "$C")
has "F2 the child REFUSES an absent mode rather than defaulting one" "$o" "THROW"
# TOOL-aProbedUnit-4 — the child refuses without `scratch`, and refuses a `ground` that does not
# NAME the scratch it was handed: the sentence reaches the unit agent through the parent's ground
# text, so a hand-composed dispatch that drops or swaps either key meets a refusal naming the other.
# Both fixtures derive from CHILD_ARGS, so they cannot drift from the landed one.
o=$(run_wf "$(printf "$CHILD_ARGS" unattended | sed 's#"scratch":"/tmp/s",##')" '{}' "$C")
has "scratch: the child REFUSES args with no scratch" "$o" "must carry an explicit \`scratch\`"
o=$(run_wf "$(printf "$CHILD_ARGS" unattended | sed 's#"ground":"G. goes under /tmp/s. "#"ground":"G. "#')" '{}' "$C")
has "scratch: the child REFUSES a ground that names no scratch" "$o" "names no \`/tmp/s\`"
has "scratch: the child prompt opens with the ground that names it" "$childU" "prompt:build:G. goes under /tmp/s. "

# ---- TOOL-dFurnishedOrders-4 AC5: the two retired keys are refused before any spawn, each naming itself and the upgrade
# ---- step that retires it, and the prompt orders the change checked against the spec's named classes. The failing case is
# ---- a child that ignores the key, under which all six refusal rows red. The join row pins the no-gate paragraph right
# ---- after the driver steps' value lines (spec 968 R3), where the retired paragraph stood.
for v in checklist:unattended/retire-pass-checklist prebuild:review-harness/retire-prebuild; do
  o=$(run_wf "$(printf "$CHILD_ARGS" unattended | sed "s#^{#{\"${v%%:*}\":\"CK\",#")" '{}' "$C")
  has "FO4 the child REFUSES the retired key ${v%%:*}" "$o" "THROW unattended-unit: args \`${v%%:*}\` is retired"
  has "FO4 ...naming the upgrade step ${v#*:}" "$o" "the upgrade step ${v#*:} finds every caller"
  hasnt_ "FO4 ...before any spawn for ${v%%:*}" "$o" "agent:build"
done
has "FO4 the UNATTENDED prompt names the work order's bug-class block, else the spec's classes" "$childU" "in the \`### bug-classes\` block of your work order, or, where you were handed no such block, against each class your spec names under \`### Bug classes\`"
has "FO4 ...and so does the ATTENDED prompt" "$childA" "in the \`### bug-classes\` block of your work order"
has "FO4 the no-gate paragraph follows the driver steps" "$childU" "--path b1\`. bash drv.sh tBFix A-tBFix-1 b1 NO GATE, SUITE OR BAR RUNS"

# TOOL-aNimbleMend-7 — `passLegs` is OPTIONAL and reaches the RETURN, never the prompt. With it and a
# commit, the return's `nextAction` names the command and the sha and a log line names the command;
# with no commit, a divergence included, there is no `nextAction`; absent, nothing appears. The
# builder's prompt and spawn options are the same with and without it, so the pass stays gate-free.
CHILD_PL='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","unitId":"A-tBFix-1","specPath":"s1","briefPath":"b1","driver":"bash drv.sh","ground":"G. goes under /tmp/s. ","passLegs":%s,"mode":"unattended"}'
# TOOL-aNimbleMend-15 — the command arrives with NO base and the child appends the commit the builder
# says it started from, as a THIRD sha here so neither the pass commit nor a relative rev can pass for it.
PL_OK='{"build":{"committed":true,"sha":"abc1234","base":"def5678","why":"","summary":"s"}}'
read_next_action() { printf '%s\n' "$1" | sed -n 's/^RESULT .*"nextAction":"\([^"]*\)".*/\1/p'; }
o=$(run_wf "$(printf "$CHILD_PL" '"PL"')" "$PL_OK" "$C")
has "passLegs: the return's nextAction names the command in backticks, with the builder's base" "$o" '"nextAction":"Run `PL --base def5678 --at abc1234` in the background at the main loop'
hasnt_ "passLegs: ...and no relative rev" "$(read_next_action "$o")" 'HEAD~'
hasnt_ "passLegs: ...and orders no wait before the next dispatch (CH37 AC7)" "$(read_next_action "$o")" 'before the next dispatch'
has "passLegs: ...but the wait of a dependent unit (CH37 AC7)" "$(read_next_action "$o")" 'A unit that consumes from this one, or declares a file this one declared, waits for the verdict'
has "passLegs: ...and a red waits for a pass being built in the run's own tree (CH37 M5)" "$(read_next_action "$o")" "While a pass is being built in the run's own tree, a red is fixed after that pass returns."
has "passLegs: the log names the unit and the command" "$o" 'log:unit A-tBFix-1: pass legs `PL`'
has "passLegs: the builder is asked for the commit it started from — unattended" "$o" 'return what it prints as `base`'
printf -v _wfj "$CHILD_ARGS" unattended; pl_none=$(run_wf "$_wfj" "$PL_OK" "$C")
hasnt_ "passLegs absent: a committed pass returns no nextAction" "$pl_none" '"nextAction"'
hasnt_ "passLegs absent: no log line" "$pl_none" "pass legs"
same "passLegs: the builder's prompt and options are the same with and without it" \
  "$(printf '%s\n' "$o" | grep -E '^(prompt|promptjson|type|effort):')" "$(printf '%s\n' "$pl_none" | grep -E '^(prompt|promptjson|type|effort):')"
printf -v _wfj "$CHILD_ARGS" attended
has "passLegs: the builder is asked for the commit it started from — attended" "$(run_wf "$_wfj" "$PL_OK" "$C")" 'return what it prints as `base`'
# No base, a base that IS the pass commit (one a prefix of the other) and an ill-shaped base all fall
# back to one sentence, which hands the main loop the rev it read before the dispatch.
PL_FALLBACK=', where the builder returned no usable base, so `<rev>` is the commit HEAD named before the dispatch, in the background at the main loop'
o=$(run_wf "$(printf "$CHILD_PL" '"PL"')" '{"build":{"committed":true,"sha":"abc1234","why":"","summary":"s"}}' "$C")
has "passLegs: a return with no base spells the fallback sentence" "$o" "Run \`PL --base <rev> --at abc1234\`$PL_FALLBACK"
o=$(run_wf "$(printf "$CHILD_PL" '"PL"')" '{"build":{"committed":true,"sha":"abc1234ff","base":"abc1234","why":"","summary":"s"}}' "$C")
has "passLegs: a base that is the pass commit itself is not used" "$o" "$PL_FALLBACK"
o=$(run_wf "$(printf "$CHILD_PL" '"PL"')" '{"build":{"committed":true,"sha":"abc1234","base":"HEAD~1 x","why":"","summary":"s"}}' "$C")
has "passLegs: an ill-shaped base is not used" "$o" "$PL_FALLBACK"
hasnt_ "passLegs: ...and never reaches nextAction" "$(read_next_action "$o")" 'HEAD~1 x'
# AC1 — a sha holding a space and a backtick names no commit in nextAction; the return's own field keeps it.
o=$(run_wf "$(printf "$CHILD_PL" '"PL"')" '{"build":{"committed":true,"sha":"a b`c","base":"def5678","why":"","summary":"s"}}' "$C")
hasnt_ "passLegs: an ill-shaped sha is absent from nextAction" "$(read_next_action "$o")" 'a b`c'
has "passLegs: ...which says the sha is unusable (CH37 AC7)" "$(read_next_action "$o")" 'Run `PL --base def5678 --at <commit>`, where `<commit>` is the pass commit, whose sha the builder returned unusable, in the background'
has "passLegs: ...and the return's own sha field keeps the raw value" "$o" '"sha":"a b`c"'
o=$(run_wf "$(printf "$CHILD_PL" '"PL"')" '{"build":{"committed":false,"sha":"","why":"w","summary":"s"}}' "$C")
hasnt_ "passLegs: a pass that committed nothing returns no nextAction" "$o" '"nextAction"'
o=$(run_wf "$(printf "$CHILD_PL" '"PL"')" '{"build":{"committed":false,"sha":"","why":"DIVERGENCE: x","summary":"s"}}' "$C")
has "passLegs: a divergence is still a divergence" "$o" '"diverged":true'
hasnt_ "passLegs: ...and returns no nextAction" "$o" '"nextAction"'
for v in 7 '""' '"a\nb"' '"a`b"'; do
  o=$(run_wf "$(printf "$CHILD_PL" "$v")" "$PL_OK" "$C")
  has "passLegs: the child REFUSES $v" "$o" "THROW unattended-unit: args \`passLegs\`"
  hasnt_ "passLegs: ...before any spawn for $v" "$o" "agent:build"
done

# TOOL-dFreeFlow-3 AC6 AC7 AC8 — `fold` is returned on a committed pass whose `sha` is a commit and whose
# `specPath` lies in its own build folder, and never otherwise. Its range opens at `passFrom`, the base
# `nextAction` reads, so `nextAction` keeps every byte. RED with `fold` deleted from the return.
CHILD_FF3='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","unitId":"A-tBFix-1","specPath":"%s","briefPath":"b1","driver":"bash drv.sh","ground":"G. goes under /tmp/s. ","mode":"unattended"%s}'
FF3_SHA=1111111111111111111111111111111111111111
FF3_BASE=2222222222222222222222222222222222222222
FF3_SPEC='mem/builds/tBFix/spec/s1.md'
FF3_OK='{"build":{"committed":true,"sha":"'$FF3_SHA'","base":"'$FF3_BASE'","why":"","summary":"s"}}'
read_fold() { printf '%s\n' "$1" | sed -n 's/^RESULT .*"fold":"\([^"]*\)".*/\1/p'; }
o=$(run_wf "$(printf "$CHILD_FF3" "$FF3_SPEC" '')" "$FF3_OK" "$C")
f=$(read_fold "$o")
has    "FF3 AC6 fold lists the records the pass added, over its own build folder" "$f" "\`git diff --name-only --diff-filter=A $FF3_BASE $FF3_SHA -- ':(glob)mem/builds/tBFix/build/*-build-A-tBFix-1-deviation-*.md'\`"
has    "FF3 AC6 ...orders a record whose Goal opens FOLD:" "$f" 'Its `### Goal` opens `FOLD:`'
has    "FF3 AC6 ...renders the spec writer on the unit's own spec" "$f" "\`--input spec=$FF3_SPEC --input prompt=<that record>\`"
has    "FF3 AC6 ...in a commit that ends under Pass: none" "$f" 'and ends in the trailer block `Pass: none` beside `Co-Authored-By:`'
has    "FF3 AC6 ...just before the next records commit" "$f" 'into its spec just before the next records commit, or'
# TOOL-dFreeFlow-14 AC3: the last unit's route. RED with the clause cut from the fold text.
has    "FF14 AC3 ...or before the build's close where no dispatch follows" "$f" "next records commit, or before the build's close where no dispatch follows. List them"
hasnt_ "FF3 AC6 ...with no merge-back clause where no passBase travels" "$f" 'merged back'
has    "FF3 AC6 the log says the fold is ordered" "$o" 'log:unit A-tBFix-1: fold: ordered'
# TOOL-dQuickFold-2 AC1 — the kit's fold verb runs first, right after the listing. RED on the BASE harness.
# Its AC2 rows gave way to the QF5 rows below (TOOL-dQuickFold-5 S8).
has    "QF2 AC1 the verb runs first, right after the listing" "$f" "there is nothing to fold. Otherwise run the memory-tree kit's fold verb over every listed record first, \`build_records.py fold <each listed record>\`"
# TOOL-dQuickFold-5 AC6 AC7 — the order names the build README once, exit 3 alone owes nothing, exits 1 and
# 2 take the spec writer's route, which survives whole to the order's end, and the branches keep their order.
# RED on the BASE harness, and on one byte of "numbered `-fold-2`" changed.
QF5_ROUTE="Where it exits 1, its lines saying the spec writer folds the records, or exits 2, its \`refused\` line naming what it could not fold, or the kit has no \`fold\` verb, write a fold record at \`mem/builds/tBFix/prompts/<date>-prompt-A-tBFix-1-fold.md\`, numbered \`-fold-2\` and on past the first. It holds \`**Serves:** research A-tBFix-1\`, \`**Caused-by:** A-tBFix-1\`, a \`## The prompt\` section quoting the lines the fold command printed, and \`## The brief\`. Its \`### Goal\` opens \`FOLD:\` and names each listed record by its path; every other sub-head of the build's brief is copied from it, \`### Items\`, \`### Acceptance\`, \`### Gates\` and \`### Non-goals\` among them, since the render refuses a record without them. Render the spec writer on it as a revision's is rendered, with \`--input spec=$FF3_SPEC --input prompt=<that record>\`, and spawn it in the background, beside the next dispatch. Every later render of the build passes \`--input prompt=<the build's own brief>\`, never that record, since a render without the option refuses once two records hold both headings, and only a later fold's or revision's own render passes the record it names. When it returns, the spec and the fold record ride the next records commit. The records commit renders the build index with \`gen_build_index.py --write\`, stages the build README with the rest, and ends in the trailer block \`Pass: none\` beside \`Co-Authored-By:\`."
has    "QF5 AC6 the exit-0 branch puts the spec in the records commit" "$f" "it spawns no agent. Where it exits 0, the spec it changed rides that records commit. Where it exits 3"
has    "QF5 AC7 the exit-0, exit-3 and route spans are adjacent and in order" "$f" ' rides that records commit. Where it exits 3, every listed record is already folded, so nothing is owed and no agent is spawned. Where it exits 1, '
has    "QF5 AC7 the route survives whole, to the order's end" "$f|" "$QF5_ROUTE|"
has    "QF5 AC7 the opening survives through the verb sentence" "|$f" "|Fold this pass's deviation records into its spec just before the next records commit, or before the build's close where no dispatch follows. List them with \`git diff --name-only --diff-filter=A $FF3_BASE $FF3_SHA -- ':(glob)mem/builds/tBFix/build/*-build-A-tBFix-1-deviation-*.md'\`. When it lists none, there is nothing to fold. Otherwise run the memory-tree kit's fold verb over every listed record first, \`build_records.py fold <each listed record>\`"
has    "QF5 AC7 the verb comes before the spec writer's render" "$([[ $f == *"build_records.py fold"*"--input spec="* ]] && echo ordered)" 'ordered'
has    "QF5 AC7 the exit-0 branch comes before the route" "$([[ $f == *"Where it exits 0"*"Where it exits 1, "* ]] && echo ordered)" 'ordered'
# TOOL-aLighterUnit-3 AC2 — a fold orders no commit of its own, on either route. RED on the BASE harness.
hasnt_ "LU3 AC2 the fold orders no commit of the spec and the README alone" "$f" 'commit those two alone'
hasnt_ "LU3 AC2 ...nor one of the spec, the fold record and the README" "$f" 'commit those three alone'
hasnt_ "LU3 AC2 ...and spells no git commit" "$f" 'git commit'
o=$(run_wf "$(printf "$CHILD_FF3" "$FF3_SPEC" '')" '{"build":{"committed":false,"sha":"","why":"w","summary":"s"}}' "$C")
hasnt_ "FF3 AC7 a pass that committed nothing carries no fold" "$o" '"fold":'
has    "FF3 AC7 ...and the log says why" "$o" 'log:unit A-tBFix-1: fold: none — the builder committed nothing'
o=$(run_wf "$(printf "$CHILD_FF3" "$FF3_SPEC" '')" '{"build":{"committed":true,"sha":"a b`c","base":"'$FF3_BASE'","why":"","summary":"s"}}' "$C")
hasnt_ "FF3 AC7 a sha that names no commit carries no fold" "$o" '"fold":'
o=$(run_wf "$(printf "$CHILD_FF3" 's1' '')" "$FF3_OK" "$C")
hasnt_ "FF3 AC7 a spec in no build folder carries no fold" "$o" '"fold":'
has    "FF3 AC7 ...and the log says fold: none" "$o" 'log:unit A-tBFix-1: fold: none — the spec path "s1" lies under no builds/tBFix/ folder'
o=$(run_wf "$(printf "$CHILD_FF3" 'mem/builds/tOther/spec/s1.md' '')" "$FF3_OK" "$C")
hasnt_ "FF3 AC7 a spec in another build's folder carries no fold" "$o" '"fold":'
o=$(run_wf "$(printf "$CHILD_FF3" "$FF3_SPEC" ',"passBase":"fedcba9","writes":"w"')" "$FF3_OK" "$C")
has    "FF3 AC7 with passBase the range opens at passBase" "$(read_fold "$o")" "--diff-filter=A fedcba9 $FF3_SHA -- "
has    "FF3 AC7 ...once the pass's worktree is merged back" "$(read_fold "$o")" "where no dispatch follows, once the pass's worktree is merged back."
# AC8: inside a build folder, where `fold` and `nextAction` share `passFrom`, each base case reads as it
# did before the share: the builder's base, the fallback for none and for one prefixing the pass
# commit, and passBase.
o=$(run_wf "$(printf "$CHILD_FF3" "$FF3_SPEC" ',"passLegs":"PL"')" "$PL_OK" "$C")
has    "FF3 AC8 nextAction opens at the builder's usable base" "$(read_next_action "$o")" 'Run `PL --base def5678 --at abc1234` in the background at the main loop'
o=$(run_wf "$(printf "$CHILD_FF3" "$FF3_SPEC" ',"passLegs":"PL"')" '{"build":{"committed":true,"sha":"abc1234","why":"","summary":"s"}}' "$C")
has    "FF3 AC8 ...the fallback for no base" "$o" "$PL_FALLBACK"
has    "FF3 AC8 ...which the fold's range names too" "$(read_fold "$o")" '--diff-filter=A <rev> abc1234 -- '
o=$(run_wf "$(printf "$CHILD_FF3" "$FF3_SPEC" ',"passLegs":"PL"')" '{"build":{"committed":true,"sha":"abc1234ff","base":"abc1234","why":"","summary":"s"}}' "$C")
has    "FF3 AC8 ...the fallback for a base prefixing the pass commit" "$o" "$PL_FALLBACK"
o=$(run_wf "$(printf "$CHILD_FF3" "$FF3_SPEC" ',"passLegs":"PL","passBase":"fedcba9","writes":"w"')" "$FF3_OK" "$C")
has    "FF3 AC8 ...and passBase where it travels" "$(read_next_action "$o")" "Run \`PL --base fedcba9 --at $FF3_SHA\` in the background at the main loop"

# TOOL-aTwinnedPass-1 — `passBase` IS OPTIONAL: the commit a pass starts from. With it the one spawn
# asks for a runtime-cut worktree, the prompt's first order is the hard reset to it, the unattended
# driver steps name the main loop's declared `writes` and order no recording verb, and the return
# carries the shape-checked `branch` and `worktree`, which `nextAction` names. Without it nothing moves.
printf -v _wfj "$CHILD_ARGS" unattended
TP_U=${_wfj%\}}',"passBase":"fedcba9","writes":"P1 P2"}'
TP_PB=${_wfj%\}}',"writes":"w","passBase":%s}'
TP_WR=${_wfj%\}}',"passBase":"fedcba9","writes":%s}'
TP_OK='{"build":{"committed":true,"sha":"abc1234","base":"def5678","why":"","summary":"s","branch":"worktree-agent-x1","worktree":"/w/.claude/worktrees/agent-x1"}}'
# T1 — the unattended prompt, the spawn options, the return and the log.
o=$(run_wf "$TP_U" "$TP_OK" "$C")
tp_pr=$(printf '%s\n' "$o" | grep '^prompt:build:'); tp_rs=$(printf '%s\n' "$o" | grep '^RESULT')
has "TP1 T1 the unattended prompt opens the worktree paragraph" "$tp_pr" 'THIS PASS BUILDS IN A WORKTREE OF ITS OWN'
has "TP1 T1 ...orders the hard reset to passBase" "$tp_pr" '`git reset --hard fedcba9`'
has "TP1 T1 ...names the declared write set" "$tp_pr" 'The declared write set is `P1 P2`'
hasnt_ "TP1 T1 ...and orders no --dispatch" "$tp_pr" '--dispatch tBFix'
hasnt_ "TP1 T1 ...and orders no --brief" "$tp_pr" '--brief tBFix'
has "TP1 T1 the spawn asks for a worktree" "$o" 'isolation:build:worktree'
has "TP1 T1 the result carries the branch" "$tp_rs" '"branch":"worktree-agent-x1"'
has "TP1 T1 the result carries the worktree" "$tp_rs" '"worktree":"/w/.claude/worktrees/agent-x1"'
has "TP1 T1 the log names passBase and the declared writes" "$o" 'log:unit A-tBFix-1: own worktree from `fedcba9`, declared writes `P1 P2`'
# T2 — the attended prompt moves by its one paragraph alone, cut out by a fixed-string sed: the
# paragraph's regex metacharacters are escaped first, so the pattern matches only its own bytes.
# TOOL-dWellOiledMachine-972 - the paragraph is the rendered `worktree` section, its value line `fedcba9` last
# (spec 968 R3); its R4 cut reads as a space here. Staged break: a paragraph that loses a line reds both arms.
TP_PARA="  THIS PASS BUILDS IN A WORKTREE OF ITS OWN, which the runtime cut for this agent and which may sit on another commit. BEFORE ANY OTHER COMMAND, run \`git reset --hard fedcba9\` there, then confirm \`git rev-parse HEAD\` prints a sha beginning with \`fedcba9\`, the commit this pass was dispatched from; if it does not, commit nothing and return committed:false with a why naming what it printed. Run every shell command with its working directory there, resolve every relative path in this message under it, the brief and the spec included, and write and commit only there, on the branch it has checked out, never in any other tree. Return that branch as \`branch\`, as \`git branch --show-current\` prints it, and the worktree's path as \`worktree\`, as \`git rev-parse --show-toplevel\` prints it. fedcba9"
tp_re=$(printf '%s' "$TP_PARA" | sed 's/[][\.*^$/]/\\&/g')
printf -v _wfj "$CHILD_ARGS" attended
o=$(run_wf "${_wfj%\}}"',"passBase":"fedcba9"}' "$TP_OK" "$C")
tp_pr=$(printf '%s\n' "$o" | grep '^prompt:build:')
has "TP1 T2 the attended prompt carries the worktree paragraph" "$tp_pr" "$TP_PARA"
same "TP1 T2 ...and without it equals the default attended prompt" \
  "$(printf '%s\n' "$tp_pr" | sed "s/$tp_re//")" "$(printf '%s\n' "$childA" | grep '^prompt:build:')"
same "TP1 T2 the attended spawn's type is the default's" \
  "$(printf '%s\n' "$o" | grep '^type:')" "$(printf '%s\n' "$childA" | grep '^type:')"
has "TP1 T2 the attended spawn asks for a worktree" "$o" 'isolation:build:worktree'
# T3 — the default carries none of it; T1 is the positive control on the same fixture, and the
# paragraph's absence reads the very opening T1 reads present (TOOL-aTwinnedPass-5 S1: the needle was
# `OWN WORKTREE`, which the harness never emits, since the matcher is case-sensitive). Staged break:
# the paragraph's `cfg.passBase` condition made `false` emits the shipped paragraph on every call, and
# both runs of that arm go red. Not checked: the other `hasnt_` needles of this suite.
for m in childU childA; do
  hasnt_ "TP1 T3 $m asks for no isolation" "${!m}" 'isolation:'
  hasnt_ "TP1 T3 $m has no worktree paragraph" "${!m}" 'THIS PASS BUILDS IN A WORKTREE OF ITS OWN'
  hasnt_ "TP1 T3 $m returns no branch" "${!m}" '"branch"'
done
# T4 — the nextAction takes its base from passBase, names no worktree path and merges back without
# waiting (TOOL-aCountedHours-37 AC7).
o=$(run_wf "${TP_U%\}}"',"passLegs":"PL"}' "$TP_OK" "$C")
has "TP1 T4 nextAction runs from passBase in the background" "$(read_next_action "$o")" 'Run `PL --base fedcba9 --at abc1234` in the background at the main loop'
has "TP1 T4 ...and a red waits for a pass being built in the run's own tree (CH37 M5)" "$(read_next_action "$o")" "While a pass is being built in the run's own tree, a red is fixed after that pass returns."
has "TP1 T4 ...and merges the worktree back without waiting" "$(read_next_action "$o")" "Merge the pass's worktree back without waiting for it."
hasnt_ "TP1 T4 ...naming no worktree path" "$(read_next_action "$o")" '.claude/worktrees'
hasnt_ "TP1 T4 ...and never the builder's base" "$(read_next_action "$o")" 'def5678'
# T5 — an ill-shaped branch and worktree reach neither the return nor the nextAction.
o=$(run_wf "${TP_U%\}}"',"passLegs":"PL"}' '{"build":{"committed":true,"sha":"abc1234","base":"def5678","why":"","summary":"s","branch":"a b","worktree":"rel/w"}}' "$C")
has "TP1 T5 an ill-shaped branch returns empty" "$(printf '%s\n' "$o" | grep '^RESULT')" '"branch":""'
has "TP1 T5 an ill-shaped worktree returns empty" "$(printf '%s\n' "$o" | grep '^RESULT')" '"worktree":""'
hasnt_ "TP1 T5 ...and nextAction carries neither" "$(read_next_action "$o")" 'rel/w'
# T6 — the refusals, each before any spawn, and the full sha as the positive control.
for v in 7 '""' '"abc"' '"ABC1234"' '"fedcba9`"'; do
  o=$(run_wf "$(printf "$TP_PB" "$v")" "$TP_OK" "$C")
  has "TP1 T6 the child REFUSES passBase $v" "$o" "THROW unattended-unit: args \`passBase\`"
  hasnt_ "TP1 T6 ...before any spawn for passBase $v" "$o" "agent:build"
done
has "TP1 T6 a forty-digit passBase spawns" "$(run_wf "$(printf "$TP_PB" '"0123456789abcdef0123456789abcdef01234567"')" "$TP_OK" "$C")" "agent:build"
for v in 7 '""' '"a\nb"' '"a`b"'; do
  o=$(run_wf "$(printf "$TP_WR" "$v")" "$TP_OK" "$C")
  has "TP1 T6 the child REFUSES writes $v" "$o" "THROW unattended-unit: args \`writes\`"
  hasnt_ "TP1 T6 ...before any spawn for writes $v" "$o" "agent:build"
done
printf -v _wfj "$CHILD_ARGS" unattended; tp_un1=${_wfj%\}}',"passBase":"fedcba9"}'; tp_un2=${_wfj%\}}',"writes":"w"}'
printf -v _wfj "$CHILD_ARGS" attended; tp_un3=${_wfj%\}}',"passBase":"fedcba9","writes":"w"}'
for a in "$tp_un1" "$tp_un2" "$tp_un3"; do
  o=$(run_wf "$a" "$TP_OK" "$C")
  has "TP1 T6 the child REFUSES an unpaired key: ${a#*\"mode\":}" "$o" "THROW unattended-unit: args \`writes\`"
  hasnt_ "TP1 T6 ...before any spawn: ${a#*\"mode\":}" "$o" "agent:build"
done

# TOOL-aTwinnedPass-4 — THE PASS IDENTITY ONLY IN THE RUNTIME'S SPELLING: `worktree-agent-<id>` at
# `<primary>/.claude/worktrees/agent-<id>`. Each hostile worktree carries its payload in an EARLIER
# segment, where only the segment class or the `..` lookahead refuses it; past the id, the id's own
# class would refuse it and the arm could not tell a loosened class from a strict one. The values are
# JSON-escaped in single quotes, and `printf %s` passes them through without reading a backslash.
# The absence reads the whole RESULT line, not `read_next_action`, which stops at the first `"`.
TP4_ARGS=${TP_U%\}}',"passLegs":"PL"}'
render_pass_returns() { # branch · worktree, both JSON-escaped -> the returns map
  printf '{"build":{"committed":true,"sha":"abc1234","base":"def5678","why":"","summary":"s","branch":"%s","worktree":"%s"}}' "$1" "$2"
}
tp4_hostile=(
  '$(id)'        'worktree-agent-x1$(id)'  '/w/$(id)/.claude/worktrees/agent-x1'
  'double quote' 'worktree-agent-x1\"'     '/w/a\"b/.claude/worktrees/agent-x1'
  ';'            'worktree-agent-x1;id'    '/w/a;id/.claude/worktrees/agent-x1'
  '..'           'worktree-agent-x1/../x'  '/w/../.claude/worktrees/agent-x1'
  'backtick'     'worktree-agent-x1`id`'   '/w/a`id`/.claude/worktrees/agent-x1'
  'newline'      'worktree-agent-x1\nb'    '/w/a\nb/.claude/worktrees/agent-x1'
)
for ((i = 0; i < ${#tp4_hostile[@]}; i += 3)); do
  o=$(run_wf "$TP4_ARGS" "$(render_pass_returns "${tp4_hostile[i+1]}" "${tp4_hostile[i+2]}")" "$C")
  tp_rs=$(printf '%s\n' "$o" | grep '^RESULT')
  has "TP4 a ${tp4_hostile[i]} branch returns empty (AC2)" "$tp_rs" '"branch":""'
  has "TP4 a ${tp4_hostile[i]} worktree returns empty (AC2)" "$tp_rs" '"worktree":""'
  hasnt_ "TP4 ...and the ${tp4_hostile[i]} worktree reaches no part of the result (AC2)" "$tp_rs" 'worktrees/agent-x1'
  has "TP4 ...and nextAction still orders the check under the ${tp4_hostile[i]} path (AC2)" "$(read_next_action "$o")" 'Run `PL --base fedcba9 --at abc1234` in the background'
done
tp_rs=$(run_wf "$TP4_ARGS" "$(render_pass_returns 'agent-x1' '/w/agent-x1')" "$C" | grep '^RESULT')
has "TP4 the old branch spelling returns empty (AC2)" "$tp_rs" '"branch":""'
has "TP4 the old worktree spelling returns empty (AC2)" "$tp_rs" '"worktree":""'
tp_rs=$(run_wf "$TP4_ARGS" "$(render_pass_returns 'worktree-agent-x1' '/w/.claude/worktrees/agent-x1/sub')" "$C" | grep '^RESULT')
has "TP4 a segment past the id returns an empty worktree (AC2)" "$tp_rs" '"worktree":""'
tp_rs=$(run_wf "$TP4_ARGS" "$(render_pass_returns 'worktree-agent-x1' 'C:\\w\\.claude\\worktrees\\agent-x1')" "$C" | grep '^RESULT')
has "TP4 the backslash form of the runtime's place is admitted (AC2)" "$tp_rs" '"worktree":"C:\\w\\.claude\\worktrees\\agent-x1"'

# TOOL-aTwinnedPass-11 — THE WORKFLOW RUNTIME'S SPELLING: `worktree-wf_<run id>-<n>` at
# `<primary>/.claude/worktrees/wf_<run id>-<n>`, the name the bench observed. The hostile payload sits
# AFTER the name, where only the `wf_` alternative's own class and anchor refuse it. The values carry
# no backslash and no double quote, so `printf %s` passes them as written.
o=$(run_wf "$TP4_ARGS" "$(render_pass_returns 'worktree-wf_0d688c69-edb-1' '/w/.claude/worktrees/wf_0d688c69-edb-1')" "$C")
tp_rs=$(printf '%s\n' "$o" | grep '^RESULT')
has "TP11 the wf_ branch is carried unchanged (AC2)" "$tp_rs" '"branch":"worktree-wf_0d688c69-edb-1"'
has "TP11 the wf_ worktree is carried unchanged (AC2)" "$tp_rs" '"worktree":"/w/.claude/worktrees/wf_0d688c69-edb-1"'
hasnt_ "TP11 ...and nextAction names no wf_ path (AC2)" "$(read_next_action "$o")" 'wf_0d688c69-edb-1'
o=$(run_wf "$TP4_ARGS" "$(render_pass_returns 'worktree-wf_0d688c69-edb-1$(id)' '/w/.claude/worktrees/wf_0d688c69-edb-1;id')" "$C")
tp_rs=$(printf '%s\n' "$o" | grep '^RESULT')
has "TP11 a hostile wf_ tail's branch returns empty (AC2)" "$tp_rs" '"branch":""'
has "TP11 a hostile wf_ tail's worktree returns empty (AC2)" "$tp_rs" '"worktree":""'
hasnt_ "TP11 ...and the hostile wf_ name reaches no part of the result (AC2)" "$tp_rs" 'wf_0d688c69-edb-1'
has "TP11 ...and nextAction still orders the check (AC2)" "$(read_next_action "$o")" 'Run `PL --base fedcba9 --at abc1234` in the background'
tp_rs=$(run_wf "$TP4_ARGS" "$(render_pass_returns 'worktree-wf_x' '/w/.claude/worktrees/wf_x')" "$C" | grep '^RESULT')
has "TP11 a wf_ branch off the runtime's structure returns empty (AC2)" "$tp_rs" '"branch":""'
has "TP11 a wf_ worktree off the runtime's structure returns empty (AC2)" "$tp_rs" '"worktree":""'
tp_rs=$(run_wf "$TP4_ARGS" "$(render_pass_returns 'worktree-foo' '/w/.claude/worktrees/foo')" "$C" | grep '^RESULT')
has "TP11 a branch under neither prefix returns empty (AC2)" "$tp_rs" '"branch":""'
has "TP11 a worktree under neither prefix returns empty (AC2)" "$tp_rs" '"worktree":""'

# ========================= F4 (closing review, HIGH) — DISPOSED-BUT-STANDING IS NOT DISPOSED
# `{disposed:true, standing:['b1']}` validated against DISPOSAL_SCHEMA, cleared a guard that tested
# only `disposed !== true`, logged `disposal: done` and handed out the FULL roster over an undisposed
# blocker — under a prompt whose own words are NAME in `standing` every blocker you did NOT dispose.
# Reachable on any confirmed finding since TOOL-aProbedUnit-7; these arms keep the NON-CONVERGENT shape.
o=$(run_wf "$UNITS" "$(returns NON-CONVERGENT 2 '{"disposed":true,"standing":["b1"],"summary":"x"}')")
has "F4 disposed:true with a standing blocker: the roster is EMPTY" "$o" '"roster":[]'
has "F4 disposed:true with a standing blocker: the note is DEGRADED" "$o" "DEGRADED — findings were not disposed"
has "F4 disposed:true with a standing blocker: the blocker is NAMED" "$o" "were not disposed: b1"
# ROUND 2, finding 1: the DEGRADED return is the ONE path where `stood` can be non-empty, and it
# carried no `standing` key at all. The arm below asserts the payload, not the empty case. The
# hand-out arm further down asserts `[]` and passes on a fixture that could not have produced
# anything else, so it proves the key is PRESENT there and nothing about its value.
has "F4 the DEGRADED return names what stood, as a key and not only in prose" "$o" '"standing":["b1"]'
hasnt_ "F4 disposed:true with a standing blocker: disposal is NOT logged done" "$o" "disposal: done"
# CEILING is the other verdict that reaches the stage, and it takes the same path.
o=$(run_wf "$UNITS" "$(returns CEILING 4 '{"disposed":true,"standing":["b2"],"summary":"x"}')")
has "F4 the same pairing under CEILING hands out no roster" "$o" '"roster":[]'
# AND WHAT STOOD TRAVELS OUT. `standing` never reached the hand-out at all, which is
# degradation-known-but-unreported — a class this harness names three times in its own comments. It
# is a REQUIRED field and never an absence: an empty list said out loud is not the same fact as a
# missing key, which is indistinguishable from a stage that never ran.
o=$(run_wf "$UNITS" "$(returns NON-CONVERGENT 2)")
has "F4 the hand-out carries what stood, empty and explicit" "$o" '"standing":[]'

# ==================== CLOSING REVIEW ROUND 1 — CLUSTERS B, C, D, E, F (spec 7 rev-4)
# Every arm below was observed RED against a frozen copy of the base render, one arm at a time, with
# this suite's preamble sourced, before the harness moved.

# ---- B (ids 10, 5): the review subject is keyed per spec-set GENERATION, so a promoted unit has an
# ---- audit route. The literal `<slug>-spec-set` was terminal after its one round and `verb_review`
# ---- refused a second; the promoted spec was built unaudited.
o=$(run_wf "$UNITS" "$(returns BOUNDED 1)")
p=$(printf '%s\n' "$o" | grep '^prompt:record:')
has    "B round 1 records under the generation key" "$p" "--subject tBFix-spec-set-r1 --verdict"
hasnt_ "B ...and never under the bare literal" "$p" "--subject tBFix-spec-set --verdict"
has    "B a BOUNDED exit with a promotion carries promotedIds out" "$o" '"promotedIds":["A-tBFix-p"]'
has    "B ...and orders the audit of the promoted specs BEFORE any is dispatched" "$o" "AUDIT the promoted specs before any of them is dispatched"
has    "B ...naming the re-invocation's round and auditIds" "$o" 'round: 2, auditIds: [\"A-tBFix-p\"] and no subjectRound'
has    "B ...and still hands out the roster" "$o" '"roster":[{'
# The round-2 re-invocation over the promoted id: a fresh subject, no throw, and the resolver sees
# ONLY the promoted unit. `subjects` is stripped because the harness REFUSES the pair (closing
# review round 2, cluster C, armed below): this fixture used to strip it "so the resolver stage
# actually runs", which was the arm working around a seam the code let through.
NOSUBJ=$(printf '%s' "$UNITS" | sed 's#"subjects":\[[^]]*\],##' | sed 's#"slug":"tBFix",#"slug":"tBFix","round":2,"auditIds":["A-tBFix-3"],#')
# TOOL-aWokenSentinel-15 - the stubbed RESOLVER return carries a full 40-hex `blob` and an equal
# `tree`, because the resolver branch refuses anything shorter by name before it compares the two.
# The supplied-subject fixtures in `$UNITS` keep their 7-hex blobs: they never enter that branch.
B40=0123456789abcdef0123456789abcdef01234567
T40=fedcba9876543210fedcba9876543210fedcba98
review_out 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$NOSUBJ" "$(printf '{"spec-write":%s,"subjects":{"subjects":[{"path":"s3","blob":"%s","tree":"%s","rev":1}]},"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$B40" "$B40" "$_review_out" "$_rec" "$DISPOSE_OK")")
has    "B round 2 over the promoted id does not throw" "$o" "RESULT"
p=$(printf '%s\n' "$o" | grep '^prompt:record:')
has    "B round 2 records under its own generation key" "$p" "--subject tBFix-spec-set-r2 --verdict"
p=$(printf '%s\n' "$o" | grep '^prompt:subjects:')
has    "B round 2 the resolver is scoped to the promoted unit" "$p" "A-tBFix-3"
hasnt_ "B round 2 ...and sees no unit outside auditIds" "$p" "A-tBFix-1"
has    "B round 2 the scoping is logged with the subject" "$o" "scoped to 1 promoted unit(s) — A-tBFix-3 · subject tBFix-spec-set-r2"
# A fold re-invoke keeps the SAME subject: `subjectRound` names the generation's first round, and
# the CONVERGING return hands it back so the caller copies rather than derives it.
o=$(run_wf "${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","round":3,"subjectRound":2,'}" "$(returns CONVERGING 3)")
p=$(printf '%s\n' "$o" | grep '^prompt:record:')
has    "B a fold re-invoke at round 3 with subjectRound 2 records under -r2" "$p" "--subject tBFix-spec-set-r2 --verdict"
has    "B ...and the CONVERGING return carries subjectRound" "$o" '"subjectRound":2'
has    "B ...and its nextAction names it" "$o" "round: 4, subjectRound: 2"
o=$(run_wf "${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","round":2,"subjectRound":3,'}" "$(returns CONVERGED 0)")
has    "B a subjectRound above round is REFUSED" "$o" "is above \`round\`"
o=$(run_wf "${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","round":2,"auditIds":["A-tBFix-9"],'}" "$(returns CONVERGED 0)")
has    "B an auditIds entry outside units is REFUSED by name" "$o" 'names A-tBFix-9, which `units` does not carry'
# The terminal-subject refusal is its own outcome, and the throw names the remedy.
review_out 0 >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":{"terminalSubject":true,"exitCode":1,"stderr":"fail 37"},"dispose":%s}' "$SPEC_OK" "$_review_out" "$DISPOSE_OK")")
has    "B a terminal-subject refusal THROWS by name" "$o" "the subject is terminal, re-key it"
has    "B ...naming the subject it refused" "$o" '`tBFix-spec-set-r1` already carries a terminal review round'
hasnt_ "B ...and not as an unrecorded round" "$o" "the round was not recorded"
# The prompt's promise is now routed: `auditIds` is a line of the program.
o=$(run_wf "$UNITS" "$(returns NON-CONVERGENT 2)")
p=$(printf '%s\n' "$o" | grep '^prompt:dispose:')
hasnt_ "B the disposal prompt no longer promises an audit nothing routes" "$p" "audited once as a spec"
has    "B ...and names the route that does" "$p" 'audits it as a spec, under `auditIds`, before it is built'
has    "B ...and asks for promotedIds" "$p" 'name every promoted unit id in `promotedIds`'

# ---- C (harness end): `--disposition promote` rides the record command at a CONVERGED exit with
# ---- highs, so the merge bar demands the units the highs became.
# ---- TOOL-aEvidencedLens-8 S4/S5: at zero blockers the exit is CONVERGED, so the record carries
# ---- `--highs` and `--minors` from the start, and needs no retry.
review_out 0 4 1 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" "$DISPOSE_HIGH_BATCH")")
p=$(printf '%s\n' "$o" | grep '^prompt:record:')
has    "C zero blockers with a high: the record command carries the counts and --disposition promote" "$p" "--blockers 0 --highs 1 --minors 3 --disposition promote"
# Nothing stands once the stage refuted both UNVERIFIED findings, so the record carries zero counts
# and no disposition — never `promote` beside zero standing.
review_out 0 0 0 2 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" '{"disposed":true,"standing":[],"promoted":0,"folded":0,"refuted":2,"promotedIds":[],"edges":[],"placements":[],"summary":"d"}')")
p=$(printf '%s\n' "$o" | grep '^prompt:record:')
has    "C zero blockers, nothing standing: the record carries zero counts" "$p" "--blockers 0 --highs 0 --minors 0  Return"
hasnt_ "C ...and no disposition" "$p" "--disposition"
hasnt_ "C ...and no retry, because zero blockers is the terminal exit" "$p" "run the SAME command once more"
# A zero-blocker record WITHOUT counts is the break the next arm reds: the clean audit records them too.
o=$(run_wf "$UNITS" "$(returns CONVERGED 0)")
has    "C a clean zero-blocker record carries --highs 0 --minors 0" "$(printf '%s\n' "$o" | grep '^prompt:record:')" "--blockers 0 --highs 0 --minors 0"
# At a POSITIVE count the first command carries NO counts, which a CONVERGING round would refuse, and
# the retry names all three flags as its trigger and appends every one of them.
review_out 2 5 1 >/dev/null; rec BOUNDED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" "$(build_dispose_units 5 4)")")
p=$(printf '%s\n' "$o" | grep '^prompt:record:')
has    "C two blockers: the first command ends at --blockers 2" "$p" "--blockers 2  \`Return\`"
has    "C ...and the retry appends --highs, --minors and --disposition" "$p" "run the SAME command once more with --highs 1 --minors 2 --disposition promote appended"
has    "C ...triggered by a refusal naming any of the three" "$p" "REFUSES naming --disposition, --highs or --minors"

# ---- D (id 2): the reconciliation SPLITS by severity, not only sums. `promoted 0, folded 5` over
# ---- confirmed 5 with two blockers and three highs reconciled, and two blockers went out as prose.
# TOOL-aEvidencedLens-8 S3: the split is now on UNITS, one per blocker and high, and the counts all
# promote. Five findings promoted into ONE unit over 2 blockers + 3 highs is refused at the floor.
review_out 2 5 3 >/dev/null; rec BOUNDED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" "$(build_dispose_units 5 1)")")
has    "D one unit beside 2 blockers + 3 highs: the roster is EMPTY" "$o" '"roster":[]'
has    "D ...and the note names the floor" "$o" "1 unit(s) for 2 blocker(s), 3 high(s) and 0 minor(s), below the floor of 5"
has    "D ...and the disposal is NOT done" "$o" "disposal: NOT done"
# ---- TOOL-aEvidencedLens-8 S2: a non-zero `folded` is refused BY NAME, even where the sum reconciles.
review_out 0 3 1 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" "$(build_dispose_units 2 2 1)")")
has    "D8 folded 1 over a reconciling sum: REFUSED by name" "$o" "folded 1 — a spec audit's MEDIUM and LOW are PROMOTED, batched, never folded"
has    "D8 ...with an empty roster" "$o" '"roster":[]'
# ---- S3's floor: one unit for one high and two minors is refused; two are accepted.
review_out 0 3 1 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" "$(build_dispose_units 3 1)")")
has    "D8 one unit for one high and two minors: REFUSED at the floor" "$o" "1 unit(s) for 0 blocker(s), 1 high(s) and 2 minor(s), below the floor of 2"
review_out 0 3 1 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" "$(build_dispose_units 3 2)")")
has    "D8 ...two units are ACCEPTED" "$o" "disposal: done — promoted 3 · folded 0"
has    "D8 ...and the roster is handed out" "$o" '"roster":[{'
# ---- S3's ceiling: five minors promoted into five units is the measured shape it exists to refuse.
review_out 0 5 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" "$(build_dispose_units 5 5)")")
has    "D8 five units for five minors: REFUSED at the ceiling" "$o" "5 unit(s) where at most 2 fit — the minors are batched into one unit or two, never one per minor"
review_out 0 5 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" "$(build_dispose_units 5 2)")")
has    "D8 ...two disjoint batches are ACCEPTED" "$o" "disposal: done — promoted 5 · folded 0"
# ---- S1: the disposal prompt PROMOTES the minors, batched, and carries its four pinned sentences.
p=$(printf '%s\n' "$o" | grep '^prompt:dispose:')
for d8 in 'PROMOTE every MEDIUM and every LOW' 'never one unit per minor' 'disjoint write sets' \
  'never through the `closes` verb' '`repairs` names the one unit every minor in the batch lands on, or `none`' \
  'names every finding by report id in its §1' 'return `folded` as 0'; do
  has  "D8 the disposal prompt carries: $d8" "$p" "$d8"
done
hasnt_ "D8 ...and no longer orders a fold" "$p" "FOLD every MEDIUM"
# ---- S6: the hand-record note names both counts and the UNVERIFIED rule.
review_out 0 3 1 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" '{"disposed":true,"standing":["m1"],"promoted":2,"folded":0,"promotedIds":["A-tBFix-4"],"edges":[],"placements":[],"summary":"x"}')")
has    "D8 the DEGRADED note's hand-record command carries the counts" "$o" '--blockers 0 --highs 1 --minors 2`'
has    "D8 ...and adds every promoted UNVERIFIED finding to --minors" "$o" 'adding to `--minors` every promoted UNVERIFIED finding'
# FOUR: `refuted` joined `promoted` and `folded` at closing review round 2, cluster F, and `routed`
# with TOOL-dDeclaredLoop-20. Each key is read by name, so a pin that moved to another key is a red.
n=$((n+1)); pins=0; for k in promoted folded refuted routed; do grep -qF "$k: { type: 'integer', minimum: 0 }" "$F" && pins=$((pins+1)); done
if [ "$pins" = 4 ] && [ "$(grep -c "type: 'integer', minimum: 0" "$F")" = 4 ]; then echo "ok   D promoted, folded, refuted and routed carry minimum 0 in DISPOSAL_SCHEMA"; else echo "FAIL D DISPOSAL_SCHEMA does not pin minimum 0 on all four counts"; st=1; fi
review_out 1 1 0 >/dev/null; rec BOUNDED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" '{"disposed":true,"standing":[],"promoted":1,"folded":0,"promotedIds":[],"summary":"x"}')")
has    "D a promotion naming no unit is REFUSED, at the unit floor since TOOL-aEvidencedLens-8" "$o" '0 unit(s) for 1 blocker(s), 0 high(s) and 0 minor(s), below the floor of 1'
has    "D ...with an empty roster" "$o" '"roster":[]'
# ---- TOOL-aEvidencedLens-21 AC3 (closing review M2): two raw HIGH ids the report merged into one item.
# The prompt and the floor agree on RAW ids, and no count changes basis.
review_out 0 2 2 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" "$(build_dispose_units 2 1)")")
has    "D21 the disposal prompt makes each merged raw id its own unit" "$(printf '%s\n' "$o" | grep '^prompt:dispose:')" "even where the report merged several ids into one item"
has    "D21 one unit for two raw HIGH ids in one item: REFUSED at the floor" "$o" "1 unit(s) for 0 blocker(s), 2 high(s) and 0 minor(s), below the floor of 2"
has    "D21 ...naming raw ids, merged items included" "$o" "one unit per RAW blocker and high id, merged items included"
has    "D21 ...with an empty roster" "$o" '"roster":[]'
review_out 0 2 2 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" "$(build_dispose_units 2 2)")")
has    "D21 ...two units are ACCEPTED" "$o" "disposal: done — promoted 2 · folded 0"
has    "D21 ...and the record counts stay raw" "$(printf '%s\n' "$o" | grep '^prompt:record:')" "--highs 2 --minors 0"

# ---- P (TOOL-cMendedVintage-19): AN EDGE IS A PAIR, AND A REPAIR SITS BESIDE WHAT IT REPAIRS.
# The round-1 audit of `cMendedVintage` promoted seven findings into units, appended every one past
# the whole roster, and wrote consumes-from bullets whose reciprocals the hygiene join then named.
# Two orders and seven bullets were repaired by hand. Both halves are now the stage's own return and
# both refuse the hand-out, so the arms below stage each break and watch it red.
#
# `$UNITS` is A-tBFix-1 and A-tBFix-2 at order 1 and A-tBFix-3 at order 2, so a repair of A-tBFix-1 belongs at
# order 2 and the end of this roster is anything above 2. Those two numbers are what make the
# beside-it case and the past-the-end case distinguishable at all; picking a repair target at the
# END of the roster would have made them the same integer and graded nothing.
build_dispose() { # edges-json · placements-json
  printf '{"disposed":true,"standing":[],"promoted":1,"folded":0,"promotedIds":["A-tBFix-4"],"edges":%s,"placements":%s,"summary":"d"}' "$1" "$2"
}
PAIRED='[{"from":"A-tBFix-4","verb":"consumes-from","to":"A-tBFix-1"},{"from":"A-tBFix-1","verb":"hands-off","to":"A-tBFix-4"}]'
ONEWAY='[{"from":"A-tBFix-4","verb":"consumes-from","to":"A-tBFix-1"}]'
BESIDE='[{"unit":"A-tBFix-4","repairs":"A-tBFix-1","order":2}]'
run_dispose() { # dispose-json -> the trace and the RESULT
  review_out 0 1 1 >/dev/null; rec CONVERGED >/dev/null; run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" "$1")"
}

# THE PASSING CASE FIRST, so every refusal below is known to differ from it by one field.
o=$(run_dispose "$(build_dispose "$PAIRED" "$BESIDE")")
has "P paired edge + a repair at one above its target: the roster is handed out" "$o" '"roster":[{'
has "P ...and the log names the pairing and the placement" "$o" "edges 2 paired · placed A-tBFix-4 at order 2"

# ONE END ONLY. The mirror is dropped and nothing else changes.
o=$(run_dispose "$(build_dispose "$ONEWAY" "$BESIDE")")
has "P a one-way §3 edge: the roster is EMPTY" "$o" '"roster":[]'
has "P ...and the note NAMES the unpaired bullet" "$o" 'A-tBFix-4 **consumes-from** A-tBFix-1'
has "P ...and the disposal is NOT done" "$o" "disposal: NOT done"
# A MALFORMED BULLET JOINS THE SAME BUCKET, because an edge naming no verb is unpaired in the only
# sense this stage can see.
o=$(run_dispose "$(build_dispose '[{"from":"A-tBFix-4","verb":"depends-on","to":"A-tBFix-1"}]' "$BESIDE")")
has "P an edge carrying a verb outside the two: the roster is EMPTY" "$o" '"roster":[]'
# ASSERTED ON THE NOTE'S OWN PAYLOAD, never on the phrase alone: the prompt two screens up carries
# the words "written at one end only" verbatim, so an arm matching those bytes passes while the
# guard is disarmed — the gate-satisfied-by-its-own-prose class, in a test file.
has "P ...and it is reported as written at one end only" "$o" 'A-tBFix-4 **depends-on** A-tBFix-1'
# AN ABSENT LIST IS NOT A DECLARED EMPTY ONE.
o=$(run_dispose '{"disposed":true,"standing":[],"promoted":1,"folded":0,"promotedIds":["A-tBFix-4"],"placements":'"$BESIDE"',"summary":"d"}')
has "P no edges key at all: the roster is EMPTY" "$o" '"roster":[]'
has "P ...and the note says the list itself is missing" "$o" 'returned no `edges` list'

# THE PLACEMENT HALF. Same fixture, only the order moves.
o=$(run_dispose "$(build_dispose "$PAIRED" '[{"unit":"A-tBFix-4","repairs":"A-tBFix-1","order":3}]')")
has "P a repair appended PAST the roster end: the roster is EMPTY" "$o" '"roster":[]'
has "P ...and the note names the unit, its order and its target" "$o" 'A-tBFix-4 at order 3 repairing "A-tBFix-1"'
# SHARING the target's own order is not "after" it — units at one order are candidates for one parallel group.
o=$(run_dispose "$(build_dispose "$PAIRED" '[{"unit":"A-tBFix-4","repairs":"A-tBFix-1","order":1}]')")
has "P a repair sharing its target's order is REFUSED" "$o" 'not placed beside the unit it repairs'
# `none` IS THE ONLY ROUTE PAST THE END, and it has to actually be past it.
o=$(run_dispose "$(build_dispose "$PAIRED" '[{"unit":"A-tBFix-4","repairs":"none","order":3}]')")
has "P a promotion repairing none, above every unit: the roster is handed out" "$o" '"roster":[{'
o=$(run_dispose "$(build_dispose "$PAIRED" '[{"unit":"A-tBFix-4","repairs":"none","order":2}]')")
has "P ...but one repairing none INSIDE the roster is REFUSED" "$o" '"roster":[]'
# A TARGET THIS ROSTER DOES NOT CARRY is the `auditIds` stray, one stage later.
o=$(run_dispose "$(build_dispose "$PAIRED" '[{"unit":"A-tBFix-4","repairs":"A-tBFix-99","order":2}]')")
has "P a repairs naming no unit of this roster is REFUSED" "$o" 'A-tBFix-4 at order 2 repairing "A-tBFix-99"'
# AND THE TWO LISTS NAME THE SAME UNITS, in both directions.
o=$(run_dispose "$(build_dispose "$PAIRED" '[{"unit":"A-tBFix-5","repairs":"none","order":3}]')")
has "P promotedIds and placements naming different units: REFUSED" "$o" 'name different units (A-tBFix-4, A-tBFix-5)'

# THE INSTRUCTION, not just the guard. A stage told nothing about either rule would return a
# compliant-looking answer only by accident, and the guard alone would grade the accident.
p=$(printf '%s\n' "$o" | grep '^prompt:dispose:')
has "P the disposal prompt carries the placement rule" "$p" "IMMEDIATELY AFTER THE UNIT IT REPAIRS"
has "P ...and names the append-past-the-end default for a promotion repairing nothing" "$p" "ABOVE EVERY unit in this build"
has "P the disposal prompt carries the both-ends rule" "$p" "EVERY §3 EDGE YOU WRITE GETS BOTH OF ITS ENDS"
has "P ...and asks for both lists back" "$p" "Return in \`placements\` one \`{unit, repairs, order}\` per promoted unit"

# ---- E (id 11): BOUNDED is a by-design exit, not a degradation.
o=$(run_wf "$UNITS" "$(returns BOUNDED 1)")
nt=$(printf '%s\n' "$o" | grep '^RESULT ' | sed 's/.*"note":"//')
hasnt_ "E the BOUNDED hand-out's note does not open DEGRADED" "$nt" "DEGRADED"
has    "E ...and still reads prologue complete" "$nt" "prologue complete"
o=$(run_wf "$UNITS" "$(returns CEILING 1)")
nt=$(printf '%s\n' "$o" | grep '^RESULT ' | sed 's/.*"note":"//')
has    "E the CEILING hand-out's note still opens DEGRADED" "$nt" "DEGRADED — 0 spec(s) refused, verdict CEILING"
o=$(run_wf "$UNITS" "$(returns NON-CONVERGENT 1)")
nt=$(printf '%s\n' "$o" | grep '^RESULT ' | sed 's/.*"note":"//')
has    "E ...and so does NON-CONVERGENT" "$nt" "DEGRADED — 0 spec(s) refused, verdict NON-CONVERGENT"

# ---- F (ids 14, 15): the callee's two null-blocker RESULTS are read as clean rounds, its unverified
# ---- population is disposed, and the dead-lens shape keeps the throw.
rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":{"confirmed":[],"report":null,"blockers":null,"highs":null,"lensesRun":4,"lensesDead":0,"skepticsDead":0,"unverified":0,"note":"all findings adjudicated and refuted"},"record":%s,"dispose":%s}' "$SPEC_OK" "$_rec" "$DISPOSE_OK")")
has    "F all-refuted: a RESULT, not a throw" "$o" "RESULT"
has    "F all-refuted: read as a clean round at 0" "$o" "a clean round at 0"
has    "F all-refuted: the round is recorded CLEAN at 0" "$o" '--verdict "CLEAN" --blockers 0'
has    "F all-refuted: the disposal skip is announced" "$o" "disposal: skipped"
has    "F all-refuted: unverified travels out as a stated 0" "$o" '"unverified":0'
# ROUND 2, CLUSTER D (ids 3, 15): the clean round used to hand out the roster — this arm asserted
# `"roster":[{` here — and the callee writes no `**Serves:** spec-audit` record on either clean path,
# so every unit built after it failed `specs-audited` at --close with nothing to point the override
# at. Unattended mode now WITHHOLDS the roster and names, in nextAction, the ids the record must
# carry, the path grammar at the SUBJECT's round, and the resume route; `dispatch` stays on the
# return so the caller can take it. Attended mode keeps the hand-out: an owner is in the loop.
has    "D all-refuted, unattended: the roster is WITHHELD" "$o" '"roster":[]'
has    "D ...and nextAction demands the record BEFORE any dispatch" "$o" "WRITE the spec-audit record this clean round left unwritten, BEFORE any unit is dispatched"
# ROUND 3, CLUSTER B (ids 1, 6): OWED is what the callee READ — the units whose spec path is among the
# subjects it was handed — never the roster. `s3` is no subject in UNITS, so A-tBFix-3 is NOT named on
# the demanded line and is called out as uncovered instead.
has    "D ...naming the ids the binding line must carry, each pinned — the AUDITED set" "$o" '**Serves:** spec-audit A-tBFix-1@rev-1 A-tBFix-2@rev-1`'
hasnt_ "D ...and never a unit no subject covered" "$o" 'A-tBFix-3@rev-'
# TOOL-dTrueNorth-13 AC3: the subjects line is the literal the callee's own record carries,
# `Reviewed: <path>@<blob>, ...`, because the memory tree's pin grading reads its paths. Against the
# harness TOOL-dTrueNorth-5 left, the instruction asks for an unprefixed line and both arms red.
has    "TN13 ...and the subjects line it demands is exactly Reviewed: over the callee's subjects" "$o" 'a line that is exactly `Reviewed: s1@abc1234, s2@def5678`'
hasnt_ "TN13 ...and it asks for no unprefixed subjects line" "$o" 'a line naming the reviewed subjects'
has    "D ...and the uncovered unit is named as owing a later audit" "$o" 'NOT covered by this round and NOT to be named on that line: A-tBFix-3'
# ROUND 3, CLUSTER C (id 10): the record hygiene check 22 reads needs a `## Verdict:` heading, and the
# hand-out prescribes the callee's own opening order so the file it demands is one the bar accepts.
has    "D ...and the demanded record carries the Verdict heading check 22 reads" "$o" '## Verdict: CLEAN'
has    "D ...and the record path at the subject round" "$o" 'memory/builds/tBFix/reviews/<date>-review-A-tBFix-1-spec-audit-round1.md'
has    "D ...and the resume route" "$o" 'Commit the record, then start the units as `dispatch.startGroup` says, one main-loop Workflow call each, with `dispatch` below. '
hasnt_ "CH39 M7 ...and nextAction names no unit by its READY grade" "$(printf '%s\n' "$o" | sed -n 's/^RESULT .*"nextAction":"\([^"]*\)".*/\1/p')" 'lists as READY'
has    "D ...and the note opens HELD" "$o" '"note":"HELD AT HAND-OUT — a clean round with no tracked spec-audit record'
has    "D ...and dispatch still travels, for the resume route" "$o" '"dispatch":{"scriptPath":"'"${PFX}${KIT}/unattended-unit.js"'"'
has    "D ...and the withholding is logged" "$o" "hand-out: WITHHELD"
rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":{"confirmed":[],"report":null,"root":"/tmp/r","blockers":null,"highs":null,"lensesRun":4,"lensesDead":0,"note":"clean: 0 findings"},"record":%s,"dispose":%s}' "$SPEC_OK" "$_rec" "$DISPOSE_OK")")
has    "F zero findings, no unverified key: a RESULT too" "$o" "RESULT"
has    "D zero findings, unattended: the roster is WITHHELD too" "$o" '"roster":[]'
has    "D ...and the callee's note is quoted into the demand" "$o" "the callee said: clean: 0 findings"
o=$(run_wf "$A_UNITS" '{"spec":{"authored":[],"alreadyPresent":["A-tBFix-1"],"refused":[],"summary":"s"},"workflow":{"confirmed":[],"report":null,"blockers":null,"highs":null,"lensesRun":4,"lensesDead":0,"skepticsDead":0,"unverified":0,"note":"all findings adjudicated and refuted"}}')
has    "D attended clean round: the roster is still handed out — an owner is in the loop" "$o" '"roster":[{'
hasnt_ "D ...and nothing is withheld" "$o" "hand-out: WITHHELD"
rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":{"confirmed":[],"report":null,"blockers":null,"highs":null,"lensesRun":0,"lensesDead":4,"note":"UNVERIFIED: no lens completed"},"record":%s,"dispose":%s}' "$SPEC_OK" "$_rec" "$DISPOSE_OK")")
has    "F every lens dead: still THROWS" "$o" "non-integer blocker count"
has    "F ...naming the lens deaths" "$o" "lensesDead 4"
rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":{"confirmed":[],"report":null,"blockers":null,"highs":null,"lensesRun":3,"lensesDead":1,"skepticsDead":0,"unverified":0,"note":"all findings refuted, but 1/4 lenses died"},"record":%s,"dispose":%s}' "$SPEC_OK" "$_rec" "$DISPOSE_OK")")
has    "F all-refuted beside a dead lens: THROWS" "$o" "non-integer blocker count"
# ---- TOOL-dDerivedDocket-29 AC8: a DEFERRED callee return is recognised BEFORE the clean-round test
# ---- and the non-integer refusal. The two arms above keep a return that carries NO `exit` field on
# ---- the throw, which is still how a callee predating the field reads. A deferral records no round,
# ---- builds nothing, and tells the caller to re-run once and then hold with the Workflow runId.
DEF='{"exit":"deferred-platform","key":"spec-audit-r1-x-y","pending":["find:security","find:seams"],"confirmed":[],"report":null,"blockers":null,"highs":null,"lensesRun":2,"lensesDead":2,"note":"DEFERRED: 2/4 lenses died"}'
rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_OK" "$DEF" "$_rec" "$DISPOSE_OK")")
has    "DP a deferred audit is a RESULT, not a throw" "$o" "RESULT"
hasnt_ "DP ...and the non-integer refusal does not fire first" "$o" "non-integer blocker count"
has    "DP ...returning exit deferred-platform" "$o" '"exit":"deferred-platform"'
has    "DP ...naming the Audit stage" "$o" '"stage":"Audit"'
has    "DP ...and the pending labels" "$o" '"pending":["find:security","find:seams"]'
has    "DP ...with the empty roster every non-throwing exit carries" "$o" '"roster":[]'
hasnt_ "DP ...and no review round is recorded" "$o" "agent:record"
hasnt_ "DP ...and the Disposal stage is not reached" "$o" "phase:Disposal"
has    "DP ...and the next step re-runs once, then holds naming the runId" "$o" "--pending-run <that Workflow runId>"
printf -v _wfj '{"spec":{"authored":[],"alreadyPresent":["A-tBFix-1"],"refused":[],"summary":"s"},"workflow":%s}' "$DEF"; o=$(run_wf "$A_UNITS" "$_wfj")
has    "DP attended: deferred too, and told to stop rather than hold" "$o" "an attended run has no driver to hold"
# id 14: unverified findings are OUTSTANDING and run the stage. The three arms promoting one take `review.unverified
# block`, today's adjudication route, since the default `ask` files an unverified finding and never promotes it
# (TOOL-dDeclaredLoop-20 S5).
review_out 0 0 0 2 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS_BLOCK" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" "$(build_dispose_units 2 1)")")
has    "F 0 confirmed + 2 unverified: the disposal agent RUNS" "$o" "agent:dispose"
has    "F ...and the prompt hands it the unverified population" "$o" "and 2 unverified. Open the report"
has    "F ...and says an unverified finding is OUTSTANDING, not cleared" "$o" "OUTSTANDING, not cleared"
has    "F ...and the hand-out carries unverified 2" "$o" '"unverified":2'
has    "F ...and the roster is handed out" "$o" '"roster":[{'
review_out 0 1 1 1 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS_BLOCK" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" "$(build_dispose_units 2 2)")")
has    "F confirmed 1 + unverified 1: reconciles against their sum" "$o" '"roster":[{'
review_out 0 1 1 1 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" '{"disposed":true,"standing":[],"promoted":1,"folded":0,"promotedIds":["A-tBFix-4"],"summary":"d"}')")
has    "F ...and one short of the sum is refused naming both populations" "$o" "is not confirmed 1 + unverified 1"
o=$(run_wf "$UNITS" '{"spec":{"authored":["A-tBFix-1"],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"report":"r.md"},"record":{"token":"CONVERGED"}}')
has    "F a synthesis return with no unverified key is REFUSED" "$o" "THROW"
has    "F ...and the message names unverified" "$o" "unverified undefined"
hasnt_ "F ...and the stage is never reached" "$o" "phase:Disposal"

# ==================== CLOSING REVIEW ROUND 2 — CLUSTERS B, C, E, F, G (spec 7 rev-5)
# Every arm below was observed RED against a frozen copy of the round-1 render, one arm at a time,
# with this suite's preamble sourced, before the harness moved. Cluster D's arms sit with the
# round-1 F arms above, because they flip the two clean-round hand-out arms in place.

# ---- B (ids 2, 7, 11, 17): the CONVERGED disposition is derived from what was PROMOTED, not
# ---- predicted from `auHighs`. `blockers 0, highs 0, unverified 2` and a disposal that promotes
# ---- one of the unverified findings used to record a bare CONVERGED row the merge bar reads as
# ---- demanding nothing. At zero blockers with something outstanding the DISPOSAL stage now runs
# ---- FIRST and the record carries `promote` iff `promotedIds` is non-empty.
review_out 0 0 0 2 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS_BLOCK" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" '{"disposed":true,"standing":[],"promoted":1,"folded":0,"refuted":1,"promotedIds":["A-tBFix-9"],"edges":[],"placements":[{"unit":"A-tBFix-9","repairs":"A-tBFix-3","order":3}],"summary":"d"}')")
p=$(printf '%s\n' "$o" | grep '^prompt:record:')
has    "R2-B zero blockers, zero highs, a promoted UNVERIFIED finding: the record carries --disposition promote" "$p" "--blockers 0 --highs 0 --minors 1 --disposition promote"
ag=$(printf '%s\n' "$o" | grep '^agent:' | tr '\n' ' ')
has    "R2-B ...because the disposal ran BEFORE the record" "$ag" "agent:dispose agent:record"
has    "R2-B ...and the log says the record follows the disposal" "$o" "the driver records this exit AFTER the disposal"
has    "R2-B ...and the hand-out still carries the promoted unit" "$o" '"promotedIds":["A-tBFix-9"]'
# The control: at a POSITIVE count the driver decides whether the loop even ended, so the record
# comes first and the disposal after it — the order every existing NON-CONVERGENT arm was written to.
o=$(run_wf "$UNITS" "$(returns NON-CONVERGENT 2)")
ag=$(printf '%s\n' "$o" | grep '^agent:' | tr '\n' ' ')
has    "R2-B control: at two blockers the record precedes the disposal" "$ag" "agent:record agent:dispose"
# The pairing guard runs BOTH ways: CONVERGED beside a positive count is a token no driver printed.
o=$(run_wf "$UNITS" "$(returns CONVERGED 3)")
has    "R2-B CONVERGED paired with 3 blockers THROWS" "$o" "returned CONVERGED paired with 3 blockers"
hasnt_ "R2-B ...and DISPOSAL is not reached" "$o" "phase:Disposal"
# A disposal that does not finish at zero blockers has nothing to record yet, and says so rather than
# writing a bare CONVERGED row over findings nobody disposed.
review_out 0 3 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" '{"disposed":true,"standing":[],"promoted":2,"folded":0,"summary":"x"}')")
hasnt_ "R2-B a DEGRADED disposal at zero blockers records NO round" "$o" "agent:record"
has    "R2-B ...and the note says so, with the hand-record command" "$o" 'The round was NOT recorded: at zero blockers the driver'
# The needle carries the RESULT line's JSON-escaped quotes, one backslash each.
has    "R2-B ...naming the subject the caller records under" "$o" '--review tBFix --subject tBFix-spec-set-r1 --verdict \"CLEAN\" --blockers 0 --highs 0 --minors 3`'

# ---- C (ids 8, 12, 13): `auditIds` beside a caller-supplied `subjects` is REFUSED by name. The
# ---- supplied set skipped the resolver, which is the only place the scoping applies, while the
# ---- log claimed the scoping happened; the promoted unit was rostered with its spec never audited.
o=$(run_wf "${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","round":2,"auditIds":["A-tBFix-3"],'}" "$(returns CONVERGED 0)")
has    "R2-C auditIds beside subjects: THROWS" "$o" "THROW"
has    "R2-C ...naming the pair" "$o" 'pass `auditIds` OR `subjects`, never both'
has    "R2-C ...and why a runtime with no filesystem cannot intersect them" "$o" "cannot be scoped to the promoted units by a runtime that cannot read their specs"
hasnt_ "R2-C ...and the scoping is NOT logged as applied" "$o" "scoped to 1 promoted unit(s)"
hasnt_ "R2-C ...and no agent was spawned before the refusal" "$o" "agent:"
o=$(run_wf "$UNITS" "$(returns BOUNDED 1)")
has    "R2-C the post-disposal nextAction names subjects among what NOT to pass" "$o" 'and no subjectRound and no `subjects`, so they take a fresh subject'

# ---- E (id 14): the callee is handed the SUBJECT's round, not the invocation's. Under the kit
# ---- default every promoted-spec audit lands at invocation round 2, and `tier2-review.js` primed
# ---- it as a FOLD review of a spec nobody had reviewed.
review_out 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$NOSUBJ" "$(printf '{"spec-write":%s,"subjects":{"subjects":[{"path":"s3","blob":"%s","tree":"%s","rev":1}]},"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$B40" "$B40" "$_review_out" "$_rec" "$DISPOSE_OK")")
w=$(printf '%s\n' "$o" | grep '^wargs:')
has    "R2-E a post-disposal re-invoke at round 2 hands the callee round 1" "$w" '"round":1'
has    "R2-E ...as a spec-audit" "$w" '"kind":"spec-audit"'
o=$(run_wf "${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","round":3,"subjectRound":2,'}" "$(returns CONVERGING 3)")
w=$(printf '%s\n' "$o" | grep '^wargs:')
has    "R2-E a fold re-invoke at round 3 on a subject first audited at 2 hands the callee round 2" "$w" '"round":2'
has    "R2-E ...while the harness keeps its own round for the record" "$o" "label:tBFix · audit round 3 · record"

# ---- TOOL-aWokenSentinel-15: the resolver pins at a blob and the lenses read the tree, so the
# ---- stage compares the two hashes the resolver returned and refuses to dispatch over a dirty
# ---- subject. INSIDE the resolver branch only: the supplied-subject fixtures above carry no
# ---- `tree` and never enter it. Each arm read RED first against the render at 12513c25, where
# ---- the first and third proceed to the sub-workflow and the second finds no `tree` to strip.
review_out 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$NOSUBJ" "$(printf '{"spec-write":%s,"subjects":{"subjects":[{"path":"s3","blob":"%s","tree":"%s","rev":1}]},"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$B40" "$T40" "$_review_out" "$_rec" "$DISPOSE_OK")")
has    "WS15 a resolved subject whose tree differs from its blob THROWS" "$o" "THROW"
has    "WS15 ...naming the path and both hashes" "$o" "s3 HEAD $B40 tree $T40"
has    "WS15 ...and the remedy" "$o" "Commit the fold"
same   "WS15 ...and no lens was dispatched" "$(printf '%s\n' "$o" | grep -c '^workflow:')" "0"
review_out 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$NOSUBJ" "$(printf '{"spec-write":%s,"subjects":{"subjects":[{"path":"s3","blob":"%s","tree":"%s","rev":1}]},"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$B40" "$B40" "$_review_out" "$_rec" "$DISPOSE_OK")")
same   "WS15 an agreeing pair reaches the sub-workflow" "$(printf '%s\n' "$o" | grep -c '^workflow:')" "1"
w=$(printf '%s\n' "$o" | grep '^wargs:')
has    "WS15 ...handed {path, blob, id, rev}, the id the roster's" "$w" "\"subjects\":[{\"path\":\"s3\",\"blob\":\"$B40\",\"id\":\"A-tBFix-3\",\"rev\":1}]"
same   "WS15 ...with tree stripped" "$(printf '%s' "$w" | grep -c '"tree"')" "0"
review_out 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$NOSUBJ" "$(printf '{"spec-write":%s,"subjects":{"subjects":[{"path":"s3","blob":"%s"}]},"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$B40" "$_review_out" "$_rec" "$DISPOSE_OK")")
has    "WS15 a resolved subject with no tree THROWS naming the field" "$o" "40-hex tree"
hasnt_ "WS15 ...and not as a dirty tree" "$o" "Commit the fold"

# ---- TOOL-aGraftedHelix-3 S9: the spec audit is handed a checklist. The resolver returns the checker's
# ---- stdout over the specs' Files-touched paths, the stage forwards it as `checklist`, a caller's own
# ---- wins, and an absence is a WARNING with no `checklist` key passed. Each arm read RED first on a
# ---- staged break: the forward dropped, the precedence reversed, the prompt's instruction deleted.
# ---- MERGED onto TOOL-aEvidencedLens-5's mechanism (the merge of origin/main into aGraftedHelix): a
# ---- checklist is forwarded only when it carries a `- ` item, so the doubles carry one; the absence
# ---- WARNING is that unit's text; its prompt spells `--for-paths <paths>`. The caller's precedence and
# ---- the `checklist from` line are this unit's and survive it.
GH3_RES='"subjects":{"subjects":[{"path":"s3","blob":"%s","tree":"%s","rev":1}],"checklist":"- [ ] RESOLVERCLX","checklistPaths":["a.sh","b.sh"]}'
review_out 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$NOSUBJ" "$(printf '{"spec-write":%s,'"$GH3_RES"',"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$B40" "$B40" "$_review_out" "$_rec" "$DISPOSE_OK")")
w=$(printf '%s\n' "$o" | grep '^wargs:')
has    "GH3 the resolver's checklist reaches the spec audit as checklist" "$w" '"checklist":"- [ ] RESOLVERCLX"'
has    "GH3 ...and the stage says where it came from" "$o" "log:audit round 2: checklist from --for-paths over 2 path(s)"
review_out 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$NOSUBJ" "$(printf '{"spec-write":%s,"subjects":{"subjects":[{"path":"s3","blob":"%s","tree":"%s","rev":1}]},"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$B40" "$B40" "$_review_out" "$_rec" "$DISPOSE_OK")")
has    "GH3 a resolver returning no checklist is a WARNING naming the gap" "$o" 'log:WARNING: no `checklist` for the audit: the resolver returned neither `checklist` nor `checklistError`'
hasnt_ "GH3 ...and no checklist key is passed" "$(printf '%s\n' "$o" | grep '^wargs:')" '"checklist"'
review_out 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$(printf '%s' "$NOSUBJ" | sed 's#"slug":"tBFix",#"slug":"tBFix","checklist":"- [ ] CALLERCLX",#')" \
    "$(printf '{"spec-write":%s,'"$GH3_RES"',"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$B40" "$B40" "$_review_out" "$_rec" "$DISPOSE_OK")")
w=$(printf '%s\n' "$o" | grep '^wargs:')
has    "GH3 a caller checklist beside the resolver's is the one the audit receives" "$w" '"checklist":"- [ ] CALLERCLX"'
hasnt_ "GH3 ...and the resolver's is not passed" "$w" "RESOLVERCLX"
p=$(printf '%s\n' "$o" | grep '^prompt:subjects:')
has    "GH3 the rendered resolver prompt runs --for-paths through the rendered memory-tree path" "$p" \
    "python ${PFX}${MT_KIT}/gotchas.py --for-paths --base $FIX_B <paths>"
has    "GH3 ...over the paths under the specs' Files touched sub-heads" "$p" '### Files touched'
# A caller checklist with no `- ` item is no checklist: the callee's parser refuses one, so it never
# reaches the audit, and the resolver's stands in for it.
review_out 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$(printf '%s' "$NOSUBJ" | sed 's#"slug":"tBFix",#"slug":"tBFix","checklist":"CALLERCLX",#')" \
    "$(printf '{"spec-write":%s,'"$GH3_RES"',"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$B40" "$B40" "$_review_out" "$_rec" "$DISPOSE_OK")")
w=$(printf '%s\n' "$o" | grep '^wargs:')
hasnt_ "GH3 a caller checklist with no - item never reaches the audit" "$w" "CALLERCLX"
has    "GH3 ...and the resolver's reaches it instead" "$w" '"checklist":"- [ ] RESOLVERCLX"'

# ---- TOOL-aGraftedHelix-29 S9: the audit's checker reads invariants AT THE PINNED BASE. A 7-40 hex
# ---- `base` reaches the resolver's command as `--for-paths --base <sha>` and is named on the
# ---- `checklist from` line; no `base`, or a value of another shape, is refused beside a declared audit
# ---- (TOOL-aGraftedHelix-36 S3), where it forwarded nothing and WARNED that the block was read from the
# ---- working tree, a line `GH29_WT` spells so no run prints it. Each arm read RED on a scratch copy of the render with one
# ---- break staged: the forward cut, the log suffix cut, the WARNING deleted or made unconditional,
# ---- and the shape test dropped so any `base` is forwarded.
GH29_B=a1b2c3d4e5f60718293a4b5c6d7e8f9012345678
GH29_WT="log:WARNING: the audit's checklist reads invariants from the working tree — no pinned \`base\` was passed"
build_gh29_args() { printf '%s' "$NOSUBJ" | sed 's#,"base":"'"$FIX_B"'"##; s#"slug":"tBFix",#"slug":"tBFix","base":"'"$1"'",#'; }
review_out 0 >/dev/null; rec CONVERGED >/dev/null; printf -v GH29_RET '{"spec-write":%s,'"$GH3_RES"',"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$B40" "$B40" "$_review_out" "$_rec" "$DISPOSE_OK"
o=$(run_wf "$(build_gh29_args "$GH29_B")" "$GH29_RET")
p=$(printf '%s\n' "$o" | grep '^prompt:subjects:')
has    "GH29 a pinned base reaches the resolver's checker as --for-paths --base" "$p" \
    "python ${PFX}${MT_KIT}/gotchas.py --for-paths --base $GH29_B <paths>"
has    "GH29 ...and the checklist line names the base" "$o" \
    "log:audit round 2: checklist from --for-paths over 2 path(s) at base ${GH29_B:0:12}"
hasnt_ "GH29 ...and no working-tree WARNING prints" "$o" "$GH29_WT"
# TOOL-aGraftedHelix-36 S3: no `base`, or a value of another shape, beside a declared audit is REFUSED
# before any agent spawns, naming where the value comes from, where it was a working-tree read and a
# WARNING. Each absence rides beside the positive THROW read of the same run. RED on a scratch copy of
# the render with the refusal cut: the run spawned its agents and printed no THROW.
for c in "none|$(printf '%s' "$NOSUBJ" | sed 's#,"base":"'"$FIX_B"'"##')" "origin/main|$(build_gh29_args origin/main)"; do
  o=$(run_wf "${c#*|}" "$GH29_RET")
  has    "GH29 audit on, base [${c%%|*}]: THROWS" "$o" "THROW"
  has    "GH29 audit on, base [${c%%|*}]: ...naming the pairing" "$o" '`specAudit` is declared beside no pinned `base`'
  same   "GH29 audit on, base [${c%%|*}]: ...before any agent spawns" "$(printf '%s\n' "$o" | grep -c '^prompt:')" "0"
  hasnt_ "GH29 audit on, base [${c%%|*}]: ...and no working-tree WARNING prints" "$o" "$GH29_WT"
done
has    "GH29 the refusal names the value it was handed" "$o" '(got "origin/main")'

# ---- TOOL-aGraftedHelix-15: THE SPEC COMMIT STAGE, its path fill, its refusals and the one remedy. The
# ---- fixture carrying the weight is a PATHLESS authored unit: it is what `--plan <slug> --paths` hands a
# ---- caller for a MISSING spec, and the unit the resolver could not pin before the stage existed. Each
# ---- arm read RED on a staged copy of the render: the stage call deleted, the fill deleted, the
# ---- `notAtHead` branch deleted, the resolver's instruction deleted.
P_UNITS='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","units":[{"id":"A-tBFix-1","order":1,"briefPath":"b1"}]}'
P_OFF=$(printf '%s' "$P_UNITS" | sed 's#"specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed",##')
P_SPEC='{"authored":["A-tBFix-1"],"alreadyPresent":[],"refused":[],"summary":"ok"}'
# Each checklist states its read point on the line after its first header, as the checker does since
# TOOL-aGraftedHelix-29; TOOL-aGraftedHelix-35 keeps the first's and drops the second's.
P_SUBJ='"subjects":{"subjects":[{"path":"'$CPATH'","blob":"'$B40'","tree":"'$B40'","rev":1}],"checklist":"# r-head\n# invariants are read at r-point\n- [ ] alpha (universal)\n      a\n- [ ] beta\n      b\n# by design — 1 invariant(s) this selection touches\n- inv-one — x → y (D-1)","checklistPaths":["a.sh"]}'
P_CCL='# c-head\n# invariants are read at c-point\n- [ ] alpha (universal)\n      a\n- [ ] gamma\n      g\n# by design — 1 invariant(s) this selection touches\n- inv-two — x → y (D-2)'
P_COMMIT='{"committed":true,"sha":"'$CSHA'","why":"","specs":[{"id":"A-tBFix-1","path":"'$CPATH'"}],"summary":"ok","checklist":"'$P_CCL'"}'
run_pathless() { # args · spec double · commit double · resolver map entry, or '' -> the run, audit and disposal doubled clean
  review_out 0 >/dev/null; rec CONVERGED >/dev/null; run_wf "$1" "$(printf '{"spec-write":%s,"commit":%s%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$2" "$3" "${4:+,$4}" "$_review_out" "$_rec" "$DISPOSE_OK")"
}
# AC1 - placement, prompt, log, and the checklist merged after the resolver's under ONE by-design head.
o=$(run_pathless "$P_UNITS" "$P_SPEC" "$P_COMMIT" "$P_SUBJ")
ag=$(printf '%s\n' "$o" | grep '^agent:' | tr '\n' ' ')
has    "GH15 the commit stage runs after the writers and before the resolver" "$ag" "agent:spec-write agent:commit agent:subjects"
same   "GH15 ...exactly once" "$(printf '%s\n' "$o" | grep -c '^agent:commit$')" "1"
p=$(printf '%s\n' "$o" | grep '^prompt:commit:')
has    "GH15 its prompt runs the rendered build-index generator" "$p" "python -B ${PFX}${MT_KIT}/gen_build_index.py --write"
has    "GH15 ...commits with the Pass: none trailer" "$p" '`Pass: none`'
has    "GH15 ...names the authored id" "$p" "spec(tBFix): A-tBFix-1"
has    "GH15 ...locates a spec by its H1 line" "$p" "whose H1 line opens"
has    "GH15 ...never stages a path listed before staging" "$p" "is FOREIGN, and is never staged by this stage"
FIX_PIN="python ${PFX}${MT_KIT}/gotchas.py --for-paths --base $FIX_B \$(git diff --no-renames --name-only HEAD~1..HEAD)"   # gov:literal-python — an expected prompt string, never run
has    "GH15 ...and runs the checklist over its commit, pinned at the run's base" "$p" "$FIX_PIN"
has    "GH15 the commit is logged with its sha" "$o" "log:spec stage: committed 1 spec(s) at $CSHA"
w=$(printf '%s\n' "$o" | grep '^wargs:')
has    "GH15 the audit's checklist opens with both heads and the label between them" "$w" '"checklist":"# r-head\n# invariants are read at r-point\n# the spec commit '"$CSHA"' — '"$FIX_PIN"'\n# c-head\n- [ ] alpha'
has    "GH15 ...carries the commit's new item after the resolver's" "$w" '- [ ] beta\n      b\n- [ ] gamma'
same   "GH15 ...and a repeated item once" "$(printf '%s' "$w" | grep -o 'alpha' | wc -l | tr -d ' ')" "1"
# TOOL-aGraftedHelix-35 S1 - the merged block is the FIRST input's alone and states one read point: the
# spec commit's block and its read-point line are left out. RED on the parent render, which printed
# `# by design — 2` over both entries and both read-point lines.
has    "GH15 ...under ONE by-design head counting the first input's block alone" "$w" '# by design — 1 invariant(s) this selection touches\n- inv-one — x → y (D-1)"'
hasnt_ "GH15 ...with the spec commit's entry nowhere" "$w" "inv-two"
hasnt_ "GH15 ...nor its read-point line" "$w" "c-point"
same   "GH15 ...and no second head" "$(printf '%s' "$w" | grep -o 'by design' | wc -l | tr -d ' ')" "1"
# The head is a COPY of the review harness's, because workflow scripts cannot import, so the pair is
# compared here: a head one of them re-spells would merge into a block the other no longer cuts out.
same   "GH15 the merged head is the review harness's own head, byte for byte" \
  "$(grep -o 'BY_DESIGN_HEAD = .*' "$F")" "$(grep -o 'BY_DESIGN_HEAD = .*' "$HERE/tier2-review.js")"
has    "GH15 the checklist source names the merge" "$o" "checklist from --for-paths over 1 path(s) at base ${FIX_B:0:12}, merged with the spec commit ${CSHA:0:12}'s --for-paths at base ${FIX_B:0:12}"
# AC1 - audit OFF: the stage still runs once, and the hand-out carries the commit and its checklist.
o=$(run_pathless "$P_OFF" "$P_SPEC" "$P_COMMIT" '')
same   "GH15 OFF: the commit stage runs once" "$(printf '%s\n' "$o" | grep -c '^agent:commit$')" "1"
has    "GH15 OFF: the roster is handed out" "$o" '"roster":[{"id":"A-tBFix-1"'
has    "GH15 OFF: the hand-out carries specCommit with the sha and the checklist" "$o" '"specCommit":{"sha":"'"$CSHA"'","checklist":"# c-head'
has    "GH15 OFF: ...and says to act on it before the first dispatch" "$o" 'ACT on `specCommit.checklist`'
# AC2 - the path fill reaches the resolver's roster and the hand-out's, and wins over a caller path.
o=$(run_pathless "$P_UNITS" "$P_SPEC" "$COMMIT_OK" "$P_SUBJ")
p=$(printf '%s\n' "$o" | grep '^prompt:subjects:')
has    "GH15 the resolver's roster carries the committed path" "$p" "A-tBFix-1 | spec $CPATH"
has    "GH15 ...and the hand-out's roster too" "$o" '"specPath":"'"$CPATH"'"'
o=$(run_pathless "$(printf '%s' "$P_UNITS" | sed 's#"order":1,#"order":1,"specPath":"s1",#')" "$P_SPEC" "$COMMIT_OK" "$P_SUBJ")
p=$(printf '%s\n' "$o" | grep '^prompt:subjects:')
has    "GH15 a differing caller path loses to the committed one" "$p" "A-tBFix-1 | spec $CPATH"
hasnt_ "GH15 ...and is gone from the resolver's roster" "$p" "| spec s1 |"
has    "GH15 ...and one log line names both" "$o" "log:spec stage: A-tBFix-1 specPath s1 -> $CPATH"
# AC3 - the two skips, each logged, neither spawning the stage.
review_out 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$NOSUBJ" "$(printf '{"spec-write":%s,"subjects":{"subjects":[{"path":"s3","blob":"%s","tree":"%s","rev":1}]},"workflow":%s,"record":%s,"dispose":%s}' '{"authored":[],"alreadyPresent":["A-tBFix-1","A-tBFix-2","A-tBFix-3"],"refused":[],"summary":"s"}' "$B40" "$B40" "$_review_out" "$_rec" "$DISPOSE_OK")")
hasnt_ "GH15 nothing authored: no commit stage" "$o" "agent:commit"
has    "GH15 ...and the skip says why" "$o" "log:spec stage: no commit — the writers authored no unit of this roster"
o=$(run_wf "$UNITS" "$(returns CONVERGED 0)")
hasnt_ "GH15 caller subjects beside an authored id: no commit stage" "$o" "agent:commit"
has    "GH15 ...and the log leaves the id to the caller" "$o" "so A-tBFix-1 is left to the caller to commit"
# AC4 - the five refusals, each before the resolver and the sub-workflow, each ending in the remedy.
for c in 'null|the spec commit stage returned nothing' \
         '{"committed":false,"sha":"","why":"hook said no","specs":[],"summary":"x"}|hook said no' \
         '{"committed":true,"sha":"abc1234","why":"","specs":[{"id":"A-tBFix-1","path":"'$CPATH'"}],"summary":"x"}|returned `sha` "abc1234"' \
         '{"committed":true,"sha":"'$CSHA'","why":"","specs":[],"summary":"x"}|named no committed spec for A-tBFix-1' \
         '{"committed":true,"sha":"'$CSHA'","why":"","specs":[{"id":"A-tBFix-1","path":"memory/builds/tXFix/spec/x.md"}],"summary":"x"}|A-tBFix-1 at "memory/builds/tXFix/spec/x.md"'; do
  o=$(run_pathless "$P_UNITS" "$P_SPEC" "${c%%|*}" "$P_SUBJ")
  has    "GH15 refusal [${c##*|}]: THROWS naming it" "$o" "${c##*|}"
  has    "GH15 refusal [${c##*|}]: ...with a fresh re-invoke and the --plan rebuild" "$(printf '%s\n' "$o" | grep '^THROW')" 'WITHOUT `resumeFromRunId`'
  has    "GH15 refusal [${c##*|}]: ...naming --plan" "$o" "--plan tBFix --paths"
  hasnt_ "GH15 refusal [${c##*|}]: ...before the resolver" "$o" "agent:subjects"
  hasnt_ "GH15 refusal [${c##*|}]: ...and before the sub-workflow" "$o" "workflow:"
done
o=$(run_pathless "$P_OFF" "$P_SPEC" 'null' '')
has    "GH15 OFF refusal: names a fresh re-invoke" "$o" 'WITHOUT `resumeFromRunId`.'
hasnt_ "GH15 OFF refusal: ...and offers no resume with subjects" "$o" "git ls-tree"
# AC5 - notAtHead, partial, pathless and all-refused refusals, and the resolver's instruction.
o=$(run_pathless "$P_UNITS" "$P_SPEC" "$COMMIT_OK" '"subjects":{"subjects":[],"notAtHead":[{"path":"'$CPATH'"}]}')
has    "GH15 notAtHead: THROWS naming the path" "$o" "not at HEAD, so no blob pins them: $CPATH"
has    "GH15 notAtHead: ...with a fresh re-invoke" "$o" 'WITHOUT `resumeFromRunId`'
has    "GH15 notAtHead: ...or a resume with pinned subjects" "$o" "git ls-tree HEAD"
p=$(printf '%s\n' "$o" | grep '^prompt:subjects:')
has    "GH15 the resolver prompt names notAtHead" "$p" '`notAtHead`'
has    "GH15 ...for a path in the working tree that does not resolve at HEAD" "$p" "EXISTS in the working tree and does NOT resolve at HEAD"
review_out 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$NOSUBJ" "$(printf '{"spec-write":%s,"subjects":{"subjects":[],"notAtHead":[{"path":"s3"}]},"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$_review_out" "$_rec" "$DISPOSE_OK")")
has    "GH15 notAtHead under auditIds: THROWS" "$o" "not at HEAD, so no blob pins them: s3"
has    "GH15 ...saying subjects cannot stand beside auditIds" "$o" '`subjects` cannot stand beside `auditIds`'
hasnt_ "GH15 ...and offering no git ls-tree" "$o" "git ls-tree"
o=$(run_pathless "$P_UNITS" "$P_SPEC" "$COMMIT_OK" '"subjects":{"subjects":[{"path":"'$CPATH'","blob":"'$B40'","tree":"'$B40'","rev":1}],"notAtHead":[{"path":"x.md"}]}')
has    "GH15 a partial set THROWS" "$o" "not at HEAD, so no blob pins them: x.md"
hasnt_ "GH15 ...and audits no half of it" "$o" "workflow:"
o=$(run_pathless "$P_UNITS" '{"authored":[],"alreadyPresent":["A-tBFix-1"],"refused":[],"summary":"ok"}' "$COMMIT_OK" "$P_SUBJ")
has    "GH15 a pathless unit no writer refused THROWS" "$o" 'A-tBFix-1 carry no `specPath`'
has    "GH15 ...naming the --plan re-read" "$o" "--plan tBFix --paths\` while the spec was MISSING"
hasnt_ "GH15 ...before the resolver" "$o" "agent:subjects"
o=$(run_pathless "$P_UNITS" '{"authored":[],"alreadyPresent":[],"refused":["A-tBFix-1"],"summary":"cannot"}' "$COMMIT_OK" "$P_SUBJ")
has    "GH15 every audit unit refused THROWS naming the refusals" "$o" "refused every audit unit (A-tBFix-1"
hasnt_ "GH15 ...before the resolver" "$o" "agent:subjects"
# AC6 - the empty refusal keeps its words and gains the cause; the dirty and clean-round refusals end
# in the remedy, with and without auditIds and with caller subjects.
o=$(run_pathless "$P_UNITS" "$P_SPEC" "$COMMIT_OK" '"subjects":{"subjects":[]}')
has    "GH15 empty: keeps the refusal operators grep" "$o" "no spec subjects could be pinned at round 1"
has    "GH15 empty: ...states the cause" "$o" "none resolved at HEAD or exists on disk"
has    "GH15 empty: ...and ends in the remedy" "$o" 'WITHOUT `resumeFromRunId`'
review_out 0 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$NOSUBJ" "$(printf '{"spec-write":%s,"subjects":{"subjects":[{"path":"s3","blob":"%s","tree":"%s","rev":1}]},"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$B40" "$T40" "$_review_out" "$_rec" "$DISPOSE_OK")")
has    "GH15 dirty: keeps Commit the fold" "$o" "Commit the fold"
has    "GH15 dirty: ...and names a fresh re-invoke" "$o" 'WITHOUT `resumeFromRunId`'
hasnt_ "GH15 dirty: ...and never the same arguments again" "$o" "re-invoke with the same arguments"
CLEAN='{"blockers":null,"confirmed":[],"lensesDead":0,"unverified":0,"report":null,"note":"clean"}'
rec CONVERGED >/dev/null; o=$(run_wf "$P_UNITS" "$(printf '{"spec-write":%s,"commit":%s,"subjects":{"subjects":[{"path":"zz.md","blob":"%s","tree":"%s","rev":1}]},"workflow":%s,"record":%s}' "$P_SPEC" "$COMMIT_OK" "$B40" "$B40" "$CLEAN" "$_rec")")
has    "GH15 a resolved subject no unit's path matches: THROWS, naming it (TOOL-dTrueNorth-5)" "$o" "no id can pin them: zz.md"
has    "GH15 ...with the --plan rebuild and a fresh re-invoke" "$o" 'WITHOUT `resumeFromRunId`'
rec CONVERGED >/dev/null; o=$(run_wf "$NOSUBJ" "$(printf '{"spec-write":%s,"subjects":{"subjects":[{"path":"zz.md","blob":"%s","tree":"%s","rev":1}]},"workflow":%s,"record":%s}' "$SPEC_C" "$B40" "$B40" "$CLEAN" "$_rec")")
has    "GH15 ...and under auditIds: THROWS, naming it" "$o" "no id can pin them: zz.md"
hasnt_ "GH15 ...offering no git ls-tree" "$o" "git ls-tree"
rec CONVERGED >/dev/null; o=$(run_wf '{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","subjects":[{"path":"s9","blob":"abc1234","id":"A-tBFix-1","rev":1}],"units":[{"id":"A-tBFix-1","order":1}]}' \
    "$(printf '{"spec-write":%s,"workflow":%s,"record":%s}' '{"authored":[],"alreadyPresent":["A-tBFix-1"],"refused":[],"summary":"s"}' "$CLEAN" "$_rec")")
has    "GH15 caller subjects over pathless units reach the same clean-round THROW" "$o" "covered NO unit"
has    "GH15 ...with the remedy" "$o" "--plan tBFix --paths"

# ---- TOOL-dTrueNorth-5 AC3: every spec audit pins the revision it read. The resolver returns each spec's
# ---- header `rev`, the stage maps each subject to its ROSTER unit's id, and the clean round's demanded
# ---- line pins `<id>@rev-<rev>`; a resolver entry or a caller subject without the pin is refused by
# ---- field before the callee is spawned. Against the base harness the callee is handed `{path, blob}`,
# ---- the demanded line binds the bare id, and both pinless subjects proceed.
# The subjects array cut by parameter expansion, its literal held in a variable (TOOL-dTrueNorth-27 S3).
TN5_S=${UNITS#*'"subjects":['}; TN5_S='"subjects":['"${TN5_S%%]*}],"; TN5_NS=${UNITS/"$TN5_S"/}
printf -v TN5_R '{"spec-write":%s,"subjects":{"subjects":[{"path":"s2","blob":"%s","tree":"%s","rev":2}]},"workflow":%s,"record":%s}' "$SPEC_C" "$B40" "$B40" "$CLEAN" "$_rec"
rec CONVERGED >/dev/null; o=$(run_wf "$TN5_NS" "$TN5_R")
has    "TN5-AC3 the callee's subject carries the roster's id and the resolver's rev" "$(printf '%s\n' "$o" | grep '^wargs:')" "\"subjects\":[{\"path\":\"s2\",\"blob\":\"$B40\",\"id\":\"A-tBFix-2\",\"rev\":2}]"
has    "TN5-AC3 ...and the clean round's demanded line pins it" "$o" 'line 1 exactly `**Serves:** spec-audit A-tBFix-2@rev-2`'
printf -v TN5_R '{"spec-write":%s,"subjects":{"subjects":[{"path":"s2","blob":"%s","tree":"%s"}]},"workflow":%s,"record":%s}' "$SPEC_C" "$B40" "$B40" "$CLEAN" "$_rec"
rec CONVERGED >/dev/null; o=$(run_wf "$TN5_NS" "$TN5_R")
has    "TN5-AC3 a resolver entry with no rev is refused naming the field" "$o" 'THROW unattended-build: resolved subject 0 does not carry `rev`'
TN5_P=',"id":"A-tBFix-1","rev":1}'; TN5_U=${UNITS/"$TN5_P"/"}"}
rec CONVERGED >/dev/null; o=$(run_wf "$TN5_U" "$(returns CONVERGED 0)")
has    "TN5-AC3 a caller subject with no id is refused naming the field" "$o" 'THROW unattended-build: subject 0'"'"'s `id` is not a unit id'
TN5_P='"id":"A-tBFix-2","rev":1}'; TN5_U=${UNITS/"$TN5_P"/'"id":"A-tBFix-2"}'}
rec CONVERGED >/dev/null; o=$(run_wf "$TN5_U" "$(returns CONVERGED 0)")
has    "TN5-AC3 a caller subject with no rev is refused naming the field" "$o" 'THROW unattended-build: subject 1'"'"'s `rev` is not an integer revision'

# ---- TOOL-aEvidencedLens-5: the audit is handed its context, sibling specs, bug-class checklist and
# ---- scratch, and on a fold re-invoke the previous round's pins and confirmed set. Each input it could
# ---- not produce is announced, never passed empty. Read RED first against the render at 5baf3465,
# ---- whose audit call carried none of them, ignored `prevSubjects` and accepted a scratch under repo.
o=$(run_wf "$UNITS" "$(returns CONVERGED 0)")
w=$(printf '%s\n' "$o" | grep '^wargs:')
has    "EL5-AC1 the callee is handed scratch" "$w" '"scratch":"/tmp/s"'
has    "EL5-AC1 ...a context naming the build README" "$w" 'memory/builds/tBFix/README.md'
has    "EL5-AC1 ...and the run mandate's directory" "$w" 'memory/builds/tBFix/prompts/'
has    "EL5-AC1 ...and specs: the format, then the siblings not under audit" "$w" '"specs":["memory/TEMPLATE-SPEC.md","s3"]'
hasnt_ "EL5-AC3 a caller-pinned subject set passes no checklist key" "$w" '"checklist"'
has    "EL5-AC3 ...and announces that no resolver ran" "$o" 'log:WARNING: no `checklist` for the audit: a caller-pinned `subjects` skipped the resolver, so no resolver ran'
EL5_NOSUBJ=$(printf '%s' "$UNITS" | sed 's#"subjects":\[[^]]*\],##')
# `$SPEC_C`, not `$SPEC_OK`, since the merge with aGraftedHelix: with no caller `subjects` the spec commit
# stage runs for the authored unit, and with no double for it the call refuses before the resolver.
build_el5_res() { review_out 0 >/dev/null; rec CONVERGED >/dev/null; printf '{"spec-write":%s,"subjects":%s,"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$1" "$_review_out" "$_rec" "$DISPOSE_OK"; }
o=$(run_wf "$EL5_NOSUBJ" "$(build_el5_res '{"subjects":[{"path":"s2","blob":"'"$B40"'","tree":"'"$B40"'","rev":1}],"checklist":"# h\n- [ ] a\n- [ ] b\n","checklistPaths":["x"]}')")
has    "EL5-AC2 the resolver's checklist reaches the callee verbatim" "$(printf '%s\n' "$o" | grep '^wargs:')" '"checklist":"# h\n- [ ] a\n- [ ] b\n"'
p=$(printf '%s\n' "$o" | grep '^prompt:subjects:')
has    "EL5-AC2 the resolver is told to run gotchas.py --for-paths" "$p" 'gotchas.py --for-paths'
has    "EL5-AC2 ...over the subjects' Files touched (estimate) paths" "$p" 'Files touched (estimate)'
o=$(run_wf "$EL5_NOSUBJ" "$(build_el5_res '{"subjects":[{"path":"s2","blob":"'"$B40"'","tree":"'"$B40"'","rev":1}],"checklistError":"no path declared"}')")
has    "EL5-AC3 a checklistError is announced by its reason" "$o" 'log:WARNING: no `checklist` for the audit: no path declared'
hasnt_ "EL5-AC3 ...and no checklist key reaches the callee" "$(printf '%s\n' "$o" | grep '^wargs:')" '"checklist"'
o=$(run_wf "$EL5_NOSUBJ" "$(build_el5_res '{"subjects":[{"path":"s2","blob":"'"$B40"'","tree":"'"$B40"'","rev":1}],"checklist":"# one\n# two\n"}')")
has    "EL5-AC3 a header-only checklist is announced as no bug class selected" "$o" 'log:WARNING: no `checklist` for the audit: no bug class selected'
hasnt_ "EL5-AC3 ...and never reaches the callee, whose parseChecklist refuses it" "$(printf '%s\n' "$o" | grep '^wargs:')" '"checklist"'
EL5_FOLD='"slug":"tBFix","round":3,"subjectRound":2,'
o=$(run_wf "$(printf '%s' "$UNITS" | sed "s#\"slug\":\"tBFix\",#${EL5_FOLD}\"prevSubjects\":[{\"path\":\"s1\",\"blob\":\"1234abc\"}],\"priorFindings\":[{\"ref\":\"r1\",\"claim\":\"c\"}],#")" "$(returns CONVERGED 0)")
w=$(printf '%s\n' "$o" | grep '^wargs:')
has    "EL5-AC4 a fold re-invoke hands the previous pin to its subject" "$w" '{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1,"prevBlob":"1234abc"}'
has    "EL5-AC4 ...and none to a subject the previous round did not pin" "$w" '{"path":"s2","blob":"def5678","id":"A-tBFix-2","rev":1}'
has    "EL5-AC4 ...and passes priorFindings through" "$w" '"priorFindings":[{"ref":"r1","claim":"c"}]'
o=$(run_wf "$(printf '%s' "$UNITS" | sed "s#\"slug\":\"tBFix\",#${EL5_FOLD}#")" "$(returns CONVERGED 0)")
w=$(printf '%s\n' "$o" | grep '^wargs:')
hasnt_ "EL5-AC5 a fold re-invoke with neither fold arg does not throw" "$o" 'THROW'
has    "EL5-AC5 ...and announces a degraded fold review" "$o" 'log:WARNING: a degraded fold review'
hasnt_ "EL5-AC5 ...passing no prevBlob" "$w" 'prevBlob'
hasnt_ "EL5-AC5 ...and no priorFindings" "$w" 'priorFindings'
o=$(run_wf "$(printf '%s' "$UNITS" | sed "s#\"slug\":\"tBFix\",#${EL5_FOLD}\"prevSubjects\":[{\"path\":\"s1\",\"blob\":\"1234abc\"}],#")" "$(returns CONVERGED 0)")
has    "EL5-AC5 prevSubjects alone announces the missing priorFindings" "$o" 'with no `priorFindings`'
hasnt_ "EL5-AC5 ...and not as a degraded fold review" "$o" 'degraded fold review'
o=$(run_wf "$(printf '%s' "$UNITS" | sed "s#\"slug\":\"tBFix\",#${EL5_FOLD}\"priorFindings\":[{\"ref\":\"r1\"}],#")" "$(returns CONVERGED 0)")
has    "EL5-AC5 priorFindings alone announces prevSubjects and a whole-file review" "$o" 'no `prevSubjects` matching a subject, so the callee runs a whole-file review of each subject'
hasnt_ "EL5-AC5 ...and not as a degraded fold review" "$o" 'degraded fold review'
for el5 in \
  "${EL5_FOLD}\"prevSubjects\":[{\"path\":\"s1\",\"blob\":\"xyz\"}],|\`prevSubjects\` must be an array of {path, blob} with a 7 to 40 hex blob" \
  "${EL5_FOLD}\"priorFindings\":\"x\",|\`priorFindings\` must be an array of finding objects" \
  "\"slug\":\"tBFix\",\"prevSubjects\":[{\"path\":\"s1\",\"blob\":\"1234abc\"}],|\`prevSubjects\` is present at callee round 1, a fresh generation" \
  "\"slug\":\"tBFix\",\"priorFindings\":[{}],|\`priorFindings\` is present at callee round 1, a fresh generation"; do
  o=$(run_wf "$(printf '%s' "$UNITS" | sed "s#\"slug\":\"tBFix\",#${el5%%|*}#")" "$(returns CONVERGED 0)")
  has    "EL5-AC6 refused by name: ${el5#*|}" "$o" "THROW unattended-build: ${el5#*|}"
  same   "EL5-AC6 ...before the sub-workflow: ${el5#*|}" "$(printf '%s\n' "$o" | grep -c '^workflow:')" "0"
  hasnt_ "EL5-AC6 ...and before any agent: ${el5#*|}" "$o" 'agent:'
done
rec CONVERGING >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":{"blockers":3,"confirmed":3,"highs":0,"unverified":0,"report":"r.md","precision":1,"note":"n","confirmedFindings":[{"ref":"f1","claim":"c"}]},"record":%s,"dispose":%s}' "$SPEC_OK" "$_rec" "$DISPOSE_OK")")
has    "EL5-AC7 the CONVERGING return hands back the pinned {path, blob} set" "$o" '"prevSubjects":[{"path":"s1","blob":"abc1234"},{"path":"s2","blob":"def5678"}]'
has    "EL5-AC7 ...and the callee's confirmedFindings as priorFindings" "$o" '"priorFindings":[{"ref":"f1","claim":"c"}]'
has    "EL5-AC7 ...and nextAction names both as the args to copy back" "$o" "copy this return's prevSubjects and priorFindings as those args"
o=$(run_wf "$UNITS" "$(returns CONVERGING 3)")
has    "EL5-AC7 a callee return with no confirmedFindings is announced" "$o" 'log:WARNING: the review returned no `confirmedFindings` array'
hasnt_ "EL5-AC7 ...and priorFindings is omitted, never handed back as []" "$(printf '%s\n' "$o" | grep '^RESULT ')" '"priorFindings":'
o=$(run_wf "$(printf '%s' "$UNITS" | sed 's#"specPath":"s3"#"specPath":"","parents":[]#; s#}]}$#},{"id":"A-tBFix-4","order":3,"briefPath":"b4","parents":[]}]}#')" "$(returns CONVERGED 0)")
has    "EL5-AC9 an empty or absent specPath never reaches specs" "$(printf '%s\n' "$o" | grep '^wargs:')" '"specs":["memory/TEMPLATE-SPEC.md"]'
hasnt_ "EL5-AC9 ...and the audit proceeds" "$o" 'THROW'
for el5 in 's#"scratch":"/tmp/s"#"scratch":"/tmp/s\\nX"#' 's#"scratch":"/tmp/s"#"scratch":"/tmp/r/sub"#' \
           's#"repo":"/tmp/r"#"repo":"c:/r"#; s#"scratch":"/tmp/s"#"scratch":"C:\\\\R\\\\x"#'; do
  o=$(run_wf "$(printf '%s' "$UNITS" | sed "$el5")" "$(returns CONVERGED 0)")
  has    "EL5-AC10 the prelude refuses a scratch the callee would ($el5)" "$o" 'THROW unattended-build: `scratch` must carry no control character and must not be equal to or under `repo`'
  same   "EL5-AC10 ...before the sub-workflow ($el5)" "$(printf '%s\n' "$o" | grep -c '^workflow:')" "0"
  hasnt_ "EL5-AC10 ...and before any spec-stage agent ($el5)" "$o" 'agent:'
done
o=$(run_wf "${UNITS/'"scratch":"/tmp/s"'/'"scratch":"/tmp/rs"'}" "$(returns CONVERGED 0)")
same   "EL5-AC10 a sibling of repo sharing its prefix proceeds" "$(printf '%s\n' "$o" | grep -c '^workflow:')" "1"
hdr=$(sed -n '/^\/\/ --- inputs (via Workflow `args`)/,/^\/\/ }$/p' "$F")
has    "EL5-AC8 the args header documents prevSubjects" "$hdr" '//   prevSubjects:'
has    "EL5-AC8 the args header documents priorFindings" "$hdr" '//   priorFindings:'
ad=$(grep -m1 "title: 'Audit'" "$F")
for el5 in '`context`' '`specs`' '`checklist`' '`scratch`'; do
  has  "EL5-AC8 the meta Audit phase detail names $el5" "$ad" "$el5"
done
cl=$(grep '^const AUDIT_CHECKLIST = ' "$F")
has    "EL5-AC8 the render spells the --for-paths command" "$cl" 'gotchas.py --for-paths'
hasnt_ "EL5-AC8 ...with no render token left on its line" "$cl" '{{'

# ---- F (id 16): an UNVERIFIED finding the stage judges not a defect has a route. `refuted` is
# ---- optional, bounded by `unverified`, in the sum, and the severity floors stand.
review_out 0 2 0 1 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" '{"disposed":true,"standing":[],"promoted":2,"folded":0,"refuted":1,"promotedIds":["A-tBFix-4"],"edges":[],"placements":[{"unit":"A-tBFix-4","repairs":"none","order":3}],"summary":"r1 refuted: not reachable"}')")
has    "R2-F promoted 2 + folded 0 + refuted 1 over confirmed 2 + unverified 1: the roster is handed out" "$o" '"roster":[{'
has    "R2-F ...and refuted travels out" "$o" '"folded":0,"refuted":1'
has    "R2-F ...and the log counts it" "$o" "promoted 2 · folded 0 · refuted 1"
p=$(printf '%s\n' "$o" | grep '^prompt:dispose:')
has    "R2-F the prompt permits refuting an UNVERIFIED finding" "$p" "You may REFUTE an UNVERIFIED finding — never a CONFIRMED one"
has    "R2-F ...with a one-line reason in summary" "$p" "with a one-line reason per refuted finding in \`summary\`, and count it in \`refuted\`"
review_out 0 2 0 1 >/dev/null; rec CONVERGED >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' \
    "$SPEC_OK" "$_review_out" "$_rec" '{"disposed":true,"standing":[],"promoted":1,"folded":0,"refuted":2,"promotedIds":[],"summary":"x"}')")
has    "R2-F refuted 2 above unverified 1 is REFUSED by name" "$o" "refuted 2 is above the 1 unverified"
has    "R2-F ...with an empty roster" "$o" '"roster":[]'
o=$(run_wf "$UNITS" "$(returns CONVERGED 0)")
has    "R2-F the skip path carries refuted 0 out loud" "$o" '"folded":0,"refuted":0'

# ---- G (id 9): a present-but-wrong-typed `round`, `subjectRound` or `auditIds` REFUSES by name
# ---- with the received JSON, like `mode`, `scratch` and `units`, instead of folding to a default.
o=$(run_wf "${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","round":2,"subjectRound":"2",'}" "$(returns CONVERGED 0)")
has    "R2-G a string subjectRound is REFUSED" "$o" "THROW"
has    "R2-G ...naming the field and the received JSON" "$o" '`subjectRound` must be a positive integer when present, got "2"'
o=$(run_wf "$(printf '%s' "$UNITS" | sed 's#"subjects":\[[^]]*\],##' | sed 's#"slug":"tBFix",#"slug":"tBFix","round":2,"auditIds":"A-tBFix-3",#')" "$(returns CONVERGED 0)")
has    "R2-G a string auditIds is REFUSED" "$o" '`auditIds` must be an array of unit ids when present, got "A-tBFix-3"'
o=$(run_wf "${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","round":"2",'}" "$(returns CONVERGED 0)")
has    "R2-G a string round is REFUSED too — the same class, one guard" "$o" '`round` must be a positive integer when present, got "2"'
hasnt_ "R2-G ...before any agent is spawned" "$o" "agent:"

# ==================================== TOOL-aBlindedTrial-3 — THE SPEC AUDIT IS OPT-IN
# The AUDIT stage runs only when `specAudit` is declared. Absent, the stage announces itself OFF by
# declaration, awaits no sub-workflow, spawns no resolver and no disposal agent, and hands the roster
# out on SPEC completion with a verdict that says NOT-OWED — never a zero it did not count and never a
# clean bill. `UNITS` carries the key, so every arm above stays on the ON branch; the OFF fixture is
# `UNITS` minus the key AND minus `subjects`, because a caller-pinned subject set beside no audit is
# the re-invoke pairing AC5 refuses. Every OFF arm was observed RED against the pre-edit render.
OFF_UNITS=$(printf '%s' "$UNITS" | sed 's#"specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed",##; s#"subjects":\[[^]]*\],##')
# ---- AC2: no `workflow` double at all, so a harness that still awaits the sub-workflow gets `{}`
# ---- back and throws; the OFF harness never asks. A RESOLVER double IS supplied, on purpose: without
# ---- one the pre-edit harness threw at the resolver before it could await the sub-workflow, and the
# ---- `workflow:` absence arm passed over a harness that had not been reached — the vacuous pass,
# ---- observed here. With subjects on offer, the pre-edit harness awaits and the arm reds.
printf -v _wfj '{"spec-write":%s,"subjects":{"subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1}]}}' "$SPEC_C"; o=$(run_wf "$OFF_UNITS" "$_wfj")
has    "BT3-AC2 OFF: the audit stage announces itself OFF by declaration" "$o" "log:audit stage: OFF by declaration"
hasnt_ "BT3-AC2 OFF: the sub-workflow is never awaited" "$o" "workflow:"
hasnt_ "BT3-AC2 OFF: ...and its args are never composed" "$o" "wargs:"
hasnt_ "BT3-AC2 OFF: no subject resolver is spawned" "$o" "label:tBFix · audit round "
# ---- AC3: the roster follows SPEC completion; DISPOSAL still runs, over nothing, and says why.
has    "BT3-AC3 OFF: the run completes with a RESULT" "$o" "RESULT"
has    "BT3-AC3 OFF: the roster is handed out" "$o" '"roster":[{'
hasnt_ "BT3-AC3 OFF: the roster is not withheld for a spec-audit record" "$o" "HELD AT HAND-OUT"
has    "BT3-AC3 OFF: the DISPOSAL phase still runs" "$o" "phase:Disposal"
seq=$(printf '%s\n' "$o" | grep '^phase:' | tr '\n' ' ')
same   "BT3-AC3 OFF: the stage order is unchanged" "$seq" "phase:Spec phase:Audit phase:Disposal "
has    "BT3-AC3 OFF: the disposal skip names the real reason" "$o" "disposal: skipped — the spec audit is OFF by declaration"
hasnt_ "BT3-AC3 OFF: no disposal agent is spawned" "$o" "agent:dispose"
# ---- AC4: the return says the audit was NOT OWED, with stated nulls, and the note reads neither
# ---- DEGRADED nor clean.
has    "BT3-AC4 OFF: the verdict is NOT-OWED" "$o" '"verdict":"NOT-OWED"'
has    "BT3-AC4 OFF: the audit object says it did not run" "$o" '"audit":{"ran":false,"verdict":"NOT-OWED","blockers":null,"highs":null,"unverified":null}'
has    "BT3-AC4 OFF: blockers travel out as a stated null" "$o" '"blockers":null'
hasnt_ "BT3-AC4 OFF: never a blocker count of zero on a path that reviewed nothing" "$o" '"blockers":0'
hasnt_ "BT3-AC4 OFF: never a clean round at 0 either" "$o" "a clean round at 0"
nt=$(printf '%s\n' "$o" | grep '^RESULT ' | sed 's/.*"note":"//')
hasnt_ "BT3-AC4 OFF: the note does not read DEGRADED" "$nt" "DEGRADED"
has    "BT3-AC4 OFF: ...and does not read clean — it says the audit was off" "$nt" "spec audit OFF by declaration"
has    "BT3-AC4 OFF: ...and still hands out the prologue" "$nt" "prologue complete"
# ---- AC1: a present-but-wrong-typed `specAudit` refuses by name, with the date shape, before any
# ---- agent runs. A truthy non-string must never switch the audit on.
o=$(run_wf "${UNITS/'"specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed"'/'"specAudit":1'}" "$(returns CONVERGED 0)")
has    "BT3-AC1 specAudit 1: THROWS" "$o" "THROW"
has    "BT3-AC1 ...naming the key and the date shape" "$o" '`specAudit` must be a YYYY-MM-DD date string when present, got 1'
hasnt_ "BT3-AC1 ...before any agent is spawned" "$o" "agent:"
o=$(run_wf "${UNITS/'"specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed"'/'"specAudit":true'}" "$(returns CONVERGED 0)")
has    "BT3-AC1 specAudit true: THROWS rather than switching the audit on" "$o" "THROW"
hasnt_ "BT3-AC1 ...and the sub-workflow never ran" "$o" "wargs:"
o=$(run_wf "${UNITS/'"specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed"'/'"specAudit":"2026-9-1"'}" "$(returns CONVERGED 0)")
has    "BT3-AC1 a malformed date string is refused by the same row" "$o" 'got "2026-9-1"'
# ---- AC5: an audit-shaped argument beside no `specAudit` is a re-invoke of an audit that never
# ---- ran, refused by name like every other impossible pairing in the file.
o=$(run_wf "${UNITS/'"specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed",'/}" "$(returns CONVERGED 0)")
has    "BT3-AC5 subjects beside no specAudit: THROWS" "$o" "THROW"
has    "BT3-AC5 ...naming the pairing" "$o" '`subjects` is present beside no `specAudit`'
hasnt_ "BT3-AC5 ...before any agent is spawned" "$o" "agent:"
_wfu=${OFF_UNITS/'"slug":"tBFix",'/'"slug":"tBFix","round":2,"auditIds":["A-tBFix-3"],'}; o=$(run_wf "$_wfu" "$(returns CONVERGED 0)")
has    "BT3-AC5 auditIds beside no specAudit: THROWS by the same guard" "$o" '`auditIds` and `round` is present beside no `specAudit`'
_wfu=${OFF_UNITS/'"slug":"tBFix",'/'"slug":"tBFix","round":2,"subjectRound":2,'}; o=$(run_wf "$_wfu" "$(returns CONVERGED 0)")
has    "BT3-AC5 subjectRound beside no specAudit: THROWS by the same guard" "$o" '`subjectRound` and `round` is present beside no `specAudit`'
# ---- ...and `round > 1` ALONE (closing review of units 2–5, F6): the fourth audit-shaped argument.
# ---- Only an audit re-invoke is ever told to pass it, so beside no declaration it names a round that
# ---- never ran; before this arm the OFF path handed the roster out under `"round":2` without a word.
_wfu=${OFF_UNITS/'"slug":"tBFix",'/'"slug":"tBFix","round":2,'}; o=$(run_wf "$_wfu" "$(returns CONVERGED 0)")
has    "BT3-AC5 round 2 beside no specAudit: THROWS by the same guard" "$o" "THROW"
has    "BT3-AC5 ...naming round" "$o" '`round` is present beside no `specAudit`'
hasnt_ "BT3-AC5 ...before any agent is spawned" "$o" "agent:"
o=$(run_wf "${OFF_UNITS/'"slug":"tBFix",'/'"slug":"tBFix","round":1,'}" "$(returns CONVERGED 0)")
hasnt_ "BT3-AC5 round 1 beside no specAudit is the first round and is NOT refused" "$o" "THROW"
# ---- AC6: the DECLARED build keeps its audit exactly as before — the control for every arm above.
o=$(run_wf "$UNITS" "$(returns CONVERGED 0)")
has    "BT3-AC6 declared: the sub-workflow is awaited" "$o" "workflow:"
has    "BT3-AC6 declared: ...as a spec-audit" "$o" '"kind":"spec-audit"'
has    "BT3-AC6 declared: the audit object says it ran, with the counts it read" "$o" '"audit":{"ran":true,"verdict":"CONVERGED","blockers":0,"highs":0,"unverified":0}'
hasnt_ "BT3-AC6 declared: nothing announces the audit off" "$o" "OFF by declaration"
# The attended every-unit-terminal exit is the one other return the OFF path can reach, and it says so.
o=$(run_wf "$(printf '%s' "$T_UNITS" | sed 's#"specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed",##; s#"subjects":\[[^]]*\],##')" '{"spec":{"authored":[],"alreadyPresent":[],"refused":[],"summary":"s"}}')
has    "BT3 attended, OFF, every unit terminal: the exit carries the audit object" "$o" '"audit":{"ran":false,"verdict":"NOT-OWED"'
has    "BT3 ...with an empty roster, by filtering" "$o" '"roster":[]'
# ---- AC7: both carriers read 1.8 — the render is byte-compared to the template by the parity leg,
# ---- so the marker moving in one file and not the other reds there; this arm reads the render.
has    "BT3-AC7 the render carries the engine version 1.13" "$(sed -n '3p' "$F")" "version: '1.13', // gov:kit unattended-build@1.13"

# ================================== TOOL-dPolishedVitrine-1 — THE HARNESS IS RENDERED AT INSTALL
# The harness shipped as an ENGINE file, and apply writes those verbatim, so every install path it
# spelled reached a tree installed at another prefix naming files that tree does not have: the
# driver, the spec commit's checklist, the review sub-workflow it awaits and the child it hands out.
# Both adopters measured when this landed install at `scripts`, and both install the memory-tree kit
# FLAT. So the fixture carrying the weight is the flat one: a fix that derived only the prefix passes
# a nested layout and still names a checklist script the flat one does not have.
#
# EACH LAYOUT IS A REAL REPOSITORY built from this kit's own files, and it is rendered by the
# fixture's OWN copy of the parity script, which is the command the kit's `[[regenerate]]` block runs
# in an adopter. The expected values are TYPED per layout and never read back out of a render: an
# expectation derived by the same derivation it grades agrees with whatever that derivation did.
#
# ARM (iv) READS THE RENDERED SCRIPT, not its return (TOOL-dFurnishedOrders-4): the hand-out carries no checklist, and
# the one command naming the memory-tree kit on every route is the spec commit's own, spelled in the file.
#
# ARM (v) IS THE CLASS ARM and the independent oracle. Every `.js`, `.sh` and `.py` path the harness
# emits, in its trace, its return or arm (iv)'s command, has to be one `git ls-files` answers for in the fixture. The
# other four arms name the four sites this unit knows about; this one catches a fifth nobody named.
#
# TWO NEGATIVE CONTROLS keep the five arms honest on every run, because an arm only ever seen to pass
# is an assertion about nothing. The harness spelled for this repo's own install — which is what
# apply wrote before this unit — reds all five. A template whose checklist is `{{TOOL_ROOT}}memory-tree/`
# reds (iv) and (v) and passes the rest, which is the prefix-only fix measured in one line.
# The layouts type their PREFIX and take every kit segment from the directory the resolver found,
# so a foreign layout spells no kit name (TOOL-aRepatriatedFork-30 S8). This suite's own directory is
# the workflows kit.
WFK=${HERE##*/}; UNK=${UNATTENDED_DIR##*/}; MTK=${MT_KIT_DIR##*/}
LAY=$(mktemp -d) || exit 2
trap 'rm -rf "$LAY"' EXIT

# THE RENDERER ASKS THE MEMORY-TREE KIT BESIDE THE CHECKLIST FOR THE SLUG CLASS (TOOL-dTotalRecall-5
# S5) and refuses to render when it answers nothing, so a layout with a checklist carries the export's
# closure: the hygiene script and every python module of the kit, so a sibling the export comes to
# reach through `load_sibling` is copied with no edit here (TOOL-aMendedHold-28, -31). Not caught: a
# module outside the kit, or a non-python kit file the export comes to read. A caller seeds BEFORE it
# writes its stub checklist, since the kit's own `gotchas.py` is one of the files copied.
seed_slug_grammar() { # dir -> the hygiene script and the memory-tree kit's *.py, copied into it
  cp "$ROOT/$MT_KIT_DIR/check-memory-hygiene.sh" "$ROOT/$MT_KIT_DIR"/*.py "$1/"
}
build_layout() { # dir · kit dir · unattended dir, or '-' for none · checklist script, or '' for none -> a git repo
  local d=$1 kd=$2 ud=$3 gp=$4 gd
  mkdir -p "$d/$kd" "$d/memory/guides"
  ( cd "$d" && git init -q -b main . && git config user.email t@t.test && git config user.name t \
      && git config core.autocrlf false )
  # The by-design checker rides the parity leg's check mode (TOOL-aGraftedHelix-28), so a layout without
  # it reds every check-mode run with a missing shipped copy.
  cp "$HERE/unattended-build.template.js" "$HERE/check-protocol-parity.test.sh" "$HERE/check_by_design_parity.py" \
     "$HERE/REVIEW-PROTOCOL.template.md" "$HERE/tier2-review.js" "$HERE/unattended-unit.js" "$d/$kd/"
  # The parity render fills `{{LENS_SLOTS}}` from the lens catalogue, so a layout carries it and its renderer
  # beside the parity script (TOOL-dFairHearing-23 S24); without them every render of the review harness refuses.
  cp "$HERE/lenses.toml" "$HERE/render_lenses.py" "$d/$kd/"
  # THE RENDERER ASKS THE POLICY READER FOR FANOUT_CAP (TOOL-dGroundRules-10, which re-pointed it from
  # the agent-cap hook): `policy.py get runtime.agents-in-flight --rev HEAD`, the policy kit a
  # directory up where the inlined resolver's second probe finds it, and it refuses to render when
  # nothing answers. `requires = ["agent-cap", "policy"]`, so a real install has the reader, the hook
  # and the fan-out gate beside the parity script; the layout is committed so HEAD names a commit.
  cp "$HERE/check-verifier-fanout.sh" "$HERE/check-verifier-fanout.js" "$HERE/script-views.js" "$d/$kd/"
  mkdir -p "$d/$kd/../${POLICY_KIT}"; cp "$ROOT/${POLICY_KIT_DIR}/policy.py" "$ROOT/${POLICY_KIT_DIR}/catalogue.toml" "$d/$kd/../${POLICY_KIT}/"
  # The three pairs S7 made rendered: the renderer refuses a set with a template missing, and
  # `--tracked-only` would SKIP an absent live copy, so an install carries both halves of each.
  cp "$HERE/tier2-review.template.js" "$HERE/drift-audit-code.template.js" "$HERE/drift-audit-code.js" \
     "$HERE/drift-audit-state.template.js" "$HERE/drift-audit-state.js" \
     "$HERE/experiment.template.js" "$HERE/experiment.js" "$HERE/plan-streams.template.js" "$HERE/plan-streams.js" "$d/$kd/"
  mkdir -p "$d/$kd/../${HOOKS}"; cp "$ROOT/${HOOKS_DIR}/scratch-guard.js" "$d/$kd/../${HOOKS}/"
  # `-` IS A REVIEW-HARNESS-ONLY INSTALL, which `requires` permits: this kit requires agent-cap and
  # policy and nothing else, so neither the unattended kit nor the memory-tree kit has to be there.
  if [ "$ud" != - ]; then mkdir -p "$d/$ud"; printf '#!/usr/bin/env bash\n' > "$d/$ud/unattended.sh"; fi
  # THE PASS-LEG RUNNER, a stub as the driver is (TOOL-aNimbleMend-15): the harness names it in
  # `dispatch.args.passLegs` since TOOL-aNimbleMend-7, so arm (v) asks the layout for it. It sits a
  # directory up from this kit, where the render's probe for the citation looks, under the name the
  # resolver printed for the run-gates kit. No layout types that name.
  if [ "$ud" != - ]; then mkdir -p "$d/$kd/../${RUN_GATES}"; printf '#!/usr/bin/env bash\n' > "$d/$kd/../${RUN_GATES}/pass-legs.sh"; fi
  if [ -n "$gp" ]; then gd=$d/$gp; gd=${gd%/*}; mkdir -p "$gd"; seed_slug_grammar "$gd"; printf '# a stub checklist\n' > "$d/$gp"; fi
  ( cd "$d" && git add -A && git commit -q --no-verify -m layout )
}
run_layout() { # dir · kit dir · [--render] -> the parity script's output, then `rc=<exit>`
  ( cd "$1" && bash "$2/check-protocol-parity.test.sh" ${3:-} 2>&1; echo "rc=$?" )
}
read_field() { # json · dotted key -> the value, or an empty line
  node -e 'let v = JSON.parse(process.argv[1]); for (const k of process.argv[2].split(".")) v = v == null ? v : v[k]; console.log(v == null ? "" : v)' "$1" "$2"
}
check_layout() { # label · dir · kit dir · tool root · checklist dir · five expected verdicts, G or R
  local label=$1 d=$2 kd=$3 tr=$4 mt=$5 want=$6 o res cl toks tok miss="" pop got="" k g w
  o=$(run_wf "$UNITS" "$(returns CONVERGED 0)" "$d/$kd/unattended-build.js")
  res=$(printf '%s\n' "$o" | sed -n 's/^RESULT //p')
  # A HARNESS THAT DID NOT RETURN CANNOT BE GRADED. Five reds from a throw would satisfy a negative
  # control while grading nothing, which is the vacuous-selector shape one level inside the arm.
  n=$((n+1))
  if [ -z "$res" ]; then
    echo "FAIL $label -- the harness did not return: $(printf '%s\n' "$o" | tail -1)"; st=1; return
  fi
  echo "ok   $label -- the harness ran to its hand-out"
  printf '%s\n' "$o" | grep -qxF "workflow:$kd/tier2-review.js" && got="${got}G" || got="${got}R"
  [ "$(read_field "$res" dispatch.scriptPath)" = "$kd/unattended-unit.js" ] && got="${got}G" || got="${got}R"
  [ "$(read_field "$res" dispatch.args.driver)" = "bash ${tr}${UNATTENDED}/unattended.sh" ] && got="${got}G" || got="${got}R"
  cl=$(sed -n "s/^  : '\\(python [^ ]*gotchas\\.py --for-diff HEAD~1\\.\\.HEAD\\)'\$/\\1/p" "$d/$kd/unattended-build.js")
  [ "$cl" = "python $mt/gotchas.py --for-diff HEAD~1..HEAD" ] && got="${got}G" || got="${got}R"
  # The population is every path-shaped token in the whole output, NOT the four sites above, and its
  # size is asserted: fewer than four means the extraction found nothing to grade.
  toks=$(printf '%s\n%s\n' "$o" "$cl" | grep -v '^promptjson:' | grep -oE '(^|[^A-Za-z0-9_./~-])[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)+\.(js|sh|py)' \
         | sed -E 's#^[^A-Za-z0-9_.-]##' | sort -u)
  pop=$(printf '%s\n' "$toks" | grep -c . || true)
  while IFS= read -r tok; do
    [ -n "$tok" ] || continue
    git -C "$d" ls-files --error-unmatch -- ":(literal)$tok" >/dev/null 2>&1 || miss="$miss $tok"
  done <<EOF
$toks
EOF
  [ "$pop" -ge 4 ] && [ -z "$miss" ] && got="${got}G" || got="${got}R"
  set -- "(i) the AUDIT stage awaits $kd/tier2-review.js" \
         "(ii) dispatch.scriptPath is $kd/unattended-unit.js" \
         "(iii) dispatch.args.driver runs ${tr}${UNATTENDED}/unattended.sh" \
         "(iv) the spec commit's checklist runs $mt/gotchas.py" \
         "(v) all $pop emitted js/sh/py path(s) are tracked in the layout"
  for k in 1 2 3 4 5; do
    g=${got:k-1:1}; w=${want:k-1:1}; n=$((n+1))
    if [ "$g" = "$w" ]; then
      [ "$w" = G ] && echo "ok   $label $1" || echo "ok   $label $1 -- REDS, as this control requires"
    else
      echo "FAIL $label $1 -- got $g, want $w"; st=1
    fi
    shift
  done
  if [ "$got" != "$want" ]; then
    echo "     driver    '$(read_field "$res" dispatch.args.driver)'"
    echo "     checklist '$cl'"
    echo "     untracked:${miss:- none}"
  fi
}

# ---- AC2: the FLAT layout, which is what both measured adopters are.
FL="$LAY/flat"; build_layout "$FL" scripts/$WFK scripts/$UNK scripts/gotchas.py
o=$(run_layout "$FL" scripts/$WFK)
has "PV-AC5 --check before any render: a missing live copy is a red" "$o" "missing live copy scripts/$WFK/unattended-build.js"
has "PV-AC5 ...and it exits 1" "$o" "rc=1"
o=$(run_layout "$FL" scripts/$WFK --render)
has "PV-AC5 --render creates the missing live copy" "$o" "rendered scripts/$WFK/unattended-build.js from"
has "PV-AC5 ...at exit 0" "$o" "rc=0"
check_layout "PV-AC2 flat:" "$FL" scripts/$WFK scripts/ scripts GGGGG
o=$(run_layout "$FL" scripts/$WFK)
has "PV-AC2 flat: the parity leg passes on its own render" "$o" "rc=0"
has "PV-AC2 flat: ...and names the directory it probed" "$o" "MEMORY_TREE_DIR 'scripts'"

# ---- TOOL-dGroundRules-10: the `{{FANOUT_CAP}}` width is the agent limit as the POLICY READER answers it,
# ---- and the renderer refuses, naming why, when no policy kit answers or the answer is not a positive
# ---- integer. Every layout above renders through a real reader; these two take it away and stub it.
PK="$LAY/nopolicy"; build_layout "$PK" scripts/$WFK scripts/$UNK scripts/gotchas.py
rm -rf "$PK/scripts/$POLICY_KIT"
o=$(run_layout "$PK" scripts/$WFK --render)
has "DGR10 no policy kit: --render refuses" "$o" "rc=2"
has "DGR10 ...naming the reader it could not find" "$o" "no policy kit answers the agent limit"
PN="$LAY/nonint"; build_layout "$PN" scripts/$WFK scripts/$UNK scripts/gotchas.py
# The stub answers `abc` to that one question. Every other one reaches the real reader, the memory-tree kit's own
# among them, whose slug class the renderer asks for first (TOOL-dRedeemedHarness-6).
{ printf 'import sys\nif sys.argv[1:3] == ["get", "runtime.agents-in-flight"]:\n    print("abc")\n    sys.exit(0)\n'
  cat "$ROOT/$POLICY_KIT_DIR/policy.py"; } > "$PN/scripts/$POLICY_KIT/policy.py"
o=$(run_layout "$PN" scripts/$WFK --render)
has "DGR10 a reader answering a non-integer: --render refuses" "$o" "rc=2"
has "DGR10 ...naming the answer" "$o" "answered 'abc' for runtime.agents-in-flight, not a positive integer"
absent_harness=yes; [ -e "$PN/scripts/$WFK/unattended-build.js" ] && absent_harness=no
same "DGR10 ...and writes no harness" "$absent_harness" "yes"

# ---- TOOL-dFairHearing-23 AC15: a layout's copy set renders the review harness's lens slots, and refuses with no lens
# ---- catalogue. RED against the parent suite, whose layout copies neither lenses.toml nor render_lenses.py.
LC="$LAY/lenses"; build_layout "$LC" scripts/$WFK scripts/$UNK scripts/gotchas.py
o=$( (cd "$LC/scripts/$WFK" && "$_rkd_py" render_lenses.py lenses.toml < tier2-review.template.js >/dev/null 2>&1; echo "rc=$?") )
has "FH23 AC15 a layout's copy set renders the review harness template" "$o" "rc=0"
rm -f "$LC/scripts/$WFK/lenses.toml"
o=$( (cd "$LC/scripts/$WFK" && "$_rkd_py" render_lenses.py lenses.toml < tier2-review.template.js 2>&1; echo "rc=$?") )
has "FH23 AC15 ...and without lenses.toml it refuses naming the catalogue" "$o" "rule 1: the lens catalogue lenses.toml could not be read"
has "FH23 AC15 ...at exit 2" "$o" "rc=2"

# ---- TOOL-dGroundRules-74: THE WRITER-SPLIT FALLBACK, from an adopter's side. A hook that refuses the
# ---- writer bound denies the split, and --render writes the verifier-bounded fallback with one
# ---- stderr notice; a hook that denies the fallback too exits 2 and writes nothing. Gov's own tree
# ---- always takes the split, so only a layout reaches this path. No layout carries the policy mirror,
# ---- so its hook bounds the split at MAX_VERIFIERS and every layout above takes the fallback too, with
# ---- nothing asserted. The bound is staged here, never left to that accident (TOOL-dFairHearing-50 S8):
# ---- the fan-out rule reads `readWriterBound` and MAX_VERIFIERS from the review kit's script-views.js since
# ---- TOOL-dBoundRoles-25, and asks the hook it names, the hooks kit's scratch-guard.js, for the policy helper
# ---- alone, so a stub hook exports nothing it can ask, and is refused before any rule runs.
WS="$LAY/old-hook"; build_layout "$WS" scripts/$WFK scripts/$UNK scripts/gotchas.py
sed -i "s/^function readWriterBound(repo, helper) {\$/function readWriterBound(repo, helper) { return { why: 'a staged hook that bounds no writer split' }/" "$WS/scripts/$WFK/script-views.js"
same "DGR74 LIVENESS the layout's hook refuses the writer bound" "$(grep -c "a staged hook that bounds no writer split" "$WS/scripts/$WFK/script-views.js")" "1"
o=$( (cd "$WS" && bash scripts/$WFK/check-protocol-parity.test.sh --render 2>"$LAY/old-hook.err"; echo "rc=$?") ); e=$(<"$LAY/old-hook.err")
has "DGR74 a hook that refuses the writer bound: --render still renders" "$o" "rc=0"
has "DGR74 ...and stderr carries the hook's own reason" "$e" "does not admit the writer split: BLOCKED by agent-cap:"
has "DGR74 ...and names the update" "$e" "Update it: govkit update --kits agent-cap"
h=; [ -f "$WS/scripts/$WFK/unattended-build.js" ] && h=$(<"$WS/scripts/$WFK/unattended-build.js")
has "DGR74 ...and the harness bounds its pool at the verify total" "$h" "async function boundedParallel(thunks, cap = 5)"
has "DGR74 ...and its spec writers too" "$h" "const SPEC_WRITERS = 5"
has "DGR74 ...and judges the split under the verifiers marker" "$h" "Math.ceil(slices.length / SPEC_WRITERS)) // gov:fixed-verifiers"
cp "$WS/scripts/$WFK/unattended-build.js" "$LAY/old-hook.js" 2>/dev/null
sed -i 's/^const MAX_VERIFIERS = 5$/const MAX_VERIFIERS = 4/' "$WS/scripts/$WFK/script-views.js"
same "DGR74 LIVENESS the layout's hook holds a total below the fallback's" "$(grep -c '^const MAX_VERIFIERS = 4$' "$WS/scripts/$WFK/script-views.js")" "1"
o=$( (cd "$WS" && bash scripts/$WFK/check-protocol-parity.test.sh --render 2>"$LAY/old-hook.err"; echo "rc=$?") ); e=$(<"$LAY/old-hook.err")
has "DGR74 a hook that denies the fallback too: --render refuses" "$o" "rc=2"
has "DGR74 ...naming the fallback" "$o" "denies unattended-build.js's verifier-bounded fallback too, so nothing was rendered or graded"
has "DGR74 ...after a stderr notice carrying that hook's reason" "$e" "does not admit the writer split: BLOCKED by agent-cap: a verify/fan-out stage spawns one agent per item. The review protocol caps verify-stage agents at 4 TOTAL"
same "DGR74 ...and leaves the harness it rendered before unchanged" "$(cmp -s "$LAY/old-hook.js" "$WS/scripts/$WFK/unattended-build.js" && echo same || echo changed)" "same"
# ---- TOOL-dGroundRules-83: A GATE THAT COULD NOT ASK THE HOOK IS NO VERDICT. A hook that denies
# ---- printing nothing is said as one. With no hook at all the fan-out gate exits 2 naming why, and
# ---- --render refuses at once with that answer on stderr, never as the hook's denial.
printf '%s\n' "process.exit(1)" > "$WS/scripts/$HOOKS/scratch-guard.js"
( cd "$WS" && bash scripts/$WFK/check-protocol-parity.test.sh --render >/dev/null 2>"$LAY/old-hook.err" ); e=$(<"$LAY/old-hook.err")
has "DGR83 a hook that denies printing nothing: the notice says so" "$e" "does not admit the writer split: the agent-cap hook denied it and printed no reason"
# TOOL-dFairHearing-50 S8 - a hook the rule cannot load is no verdict: the fan-out gate exits 2 with the rule's
# own reason, and --render refuses at once, never as the hook's denial.
printf '%s\n' "module.exports = {}" > "$WS/scripts/$HOOKS/scratch-guard.js"
o=$( (cd "$WS" && bash scripts/$WFK/check-protocol-parity.test.sh --render 2>"$LAY/old-hook.err"; echo "rc=$?") ); e=$(<"$LAY/old-hook.err")
has "FH50 AC8 a hook the rule cannot load: --render refuses" "$o" "rc=2"
has "FH50 AC8 ...naming the gate that could not ask the hook" "$e" "the fan-out gate exited 2 and could not ask the agent-cap hook"
has "FH50 AC8 ...and the rule's own reason" "$e" "it exports no resolvePolicyHelper"
hasnt_ "FH50 AC8 ...never as the hook's denial" "$e" "does not admit the writer split"
rm -f "$WS/scripts/$HOOKS/scratch-guard.js"
o=$( (cd "$WS" && bash scripts/$WFK/check-protocol-parity.test.sh --render 2>"$LAY/old-hook.err"; echo "rc=$?") ); e=$(<"$LAY/old-hook.err")
has "DGR83 no hook at all: --render refuses" "$o" "rc=2"
has "DGR83 ...naming the gate that could not ask the hook" "$e" "the fan-out gate exited 2 and could not ask the agent-cap hook"
has "DGR83 ...and the gate's own reason" "$e" "has no policy helper locator"
hasnt_ "DGR83 ...never as the hook's denial" "$e" "does not admit the writer split"

# ---- AC3: the NESTED layout, and two ROOT installs, one of each memory-tree shape.
NE="$LAY/nested"; build_layout "$NE" scripts/$WFK scripts/$UNK scripts/$MTK/gotchas.py
run_layout "$NE" scripts/$WFK --render >/dev/null
check_layout "PV-AC3 nested:" "$NE" scripts/$WFK scripts/ scripts/$MTK GGGGG
RT="$LAY/root"; build_layout "$RT" "$KIT" "$UNATTENDED" "${ROOTPFX}${MT_KIT}/gotchas.py"   # the ROOT-install layout PV-AC3 builds on purpose
run_layout "$RT" "$KIT" --render >/dev/null
check_layout "PV-AC3 root:" "$RT" "$KIT" "" "$MT_KIT" GGGGG
RF="$LAY/rootflat"; build_layout "$RF" "$KIT" "$UNATTENDED" gotchas.py
run_layout "$RF" "$KIT" --render >/dev/null
check_layout "PV-AC3 root, flat memory-tree:" "$RF" "$KIT" "" . GGGGG

# ---- AC4: no checklist script anywhere the probe looks SKIPS the harness pair out loud, and no
# ---- harness is written. rev-5: this was a whole-run exit 2 until round 1's F3 scoped it to the pair
# ---- whose template carries the token; the review-harness-only arms below are why.
NO="$LAY/none"; build_layout "$NO" scripts/$WFK scripts/$UNK ""
o=$(run_layout "$NO" scripts/$WFK --render)
has "PV-AC4 no gotchas.py: --render skips the harness pair by name" "$o" "SKIP scripts/$WFK/unattended-build.js"
has "PV-AC4 ...at exit 0, because the protocol pair still rendered" "$o" "rc=0"
has "PV-AC4 ...and names the override" "$o" "set MEMORY_TREE_DIR="
absent_harness=yes; [ -e "$NO/scripts/$WFK/unattended-build.js" ] && absent_harness=no
same "PV-AC4 ...and writes no harness" "$absent_harness" "yes"
# The OVERRIDE, both directions: honoured where it names a tracked script, refused where it does not.
OV="$LAY/override"; build_layout "$OV" scripts/$WFK scripts/$UNK vendor/mt/gotchas.py
o=$( (cd "$OV" && MEMORY_TREE_DIR=vendor/mt bash scripts/$WFK/check-protocol-parity.test.sh --render 2>&1; echo "rc=$?") )
has "PV-AC4 override: --render honours MEMORY_TREE_DIR" "$o" "rc=0"
check_layout "PV-AC4 override:" "$OV" scripts/$WFK scripts/ vendor/mt GGGGG
o=$( (cd "$OV" && MEMORY_TREE_DIR=vendor/nowhere bash scripts/$WFK/check-protocol-parity.test.sh --render 2>&1; echo "rc=$?") )
has "PV-AC4 override naming an untracked script is refused" "$o" "rc=2"
# A TRACKED override that holds a space still refuses: the value lands in a shell command an agent
# runs, where the space splits it. The tracked test passes first, so only the charset arm can stop it.
mkdir -p "$OV/vendor/m t" && seed_slug_grammar "$OV/vendor/m t" && printf '# stub\n' > "$OV/vendor/m t/gotchas.py" && ( cd "$OV" && git add -A )
o=$( (cd "$OV" && MEMORY_TREE_DIR='vendor/m t' bash scripts/$WFK/check-protocol-parity.test.sh --render 2>&1; echo "rc=$?") )
has "PV-AC4 a tracked override holding a space is refused" "$o" "holds a character outside"
has "PV-AC4 ...at exit 2" "$o" "rc=2"

# ---- ROUND 1 F3: A REFUSAL THAT BELONGS TO ONE PAIR'S TOKEN NEVER BLOCKS A PAIR WITHOUT IT. This
# ---- kit requires agent-cap and policy and nothing else, so an install with no memory-tree kit and no
# ---- unattended kit is legal, and in it nothing tracks a `gotchas.py`. The probe used to exit 2
# ---- before any pair was graded, so that install lost `REVIEW-PROTOCOL.md` too: the document that
# ---- states the concurrency cap could be neither rendered nor graded, over a harness it never runs.
RO="$LAY/review-only"; build_layout "$RO" scripts/$WFK - ""
o=$(run_layout "$RO" scripts/$WFK --render)
has "PV-F3 review-harness only: --render still renders the protocol" "$o" "rendered memory/guides/REVIEW-PROTOCOL.md from"
has "PV-F3 ...at exit 0" "$o" "rc=0"
has "PV-F3 ...and SKIPS the harness pair out loud, naming why" "$o" "SKIP scripts/$WFK/unattended-build.js"
has "PV-F3 ...and names the override that would render it" "$o" "set MEMORY_TREE_DIR="
absent_harness=yes; [ -e "$RO/scripts/$WFK/unattended-build.js" ] && absent_harness=no
same "PV-F3 ...and writes no harness" "$absent_harness" "yes"
o=$(run_layout "$RO" scripts/$WFK)
has "PV-F3 --check grades the protocol and passes" "$o" "in parity"
has "PV-F3 ...at exit 0" "$o" "rc=0"
has "PV-F3 ...and the green line says a pair went ungraded" "$o" "1 pair(s) SKIPPED"
has "GH28 review-harness only: the leg says the by-design arm did NOT run, and why" "$o" "the by-design arm did NOT run — neither"
# THE PROTOCOL IS GRADED, NOT MERELY UNBLOCKED. A skip that also swallowed the protocol pair would pass
# every arm above, so its drift has to still red.
printf 'a hand edit\n' >> "$RO/memory/guides/REVIEW-PROTOCOL.md"
o=$(run_layout "$RO" scripts/$WFK)
has "PV-F3 a drifted protocol still reds in that install" "$o" "DRIFT"
has "PV-F3 ...at exit 1" "$o" "rc=1"

# ---- ROUND 2 R2-3: THE REGENERATE REFRESHES AN INSTALL, IT NEVER CREATES ONE. govkit runs the argv
# ---- `kit.toml` declares on every update unless GOVKIT_RERENDER=0, captures its output and prints one
# ---- line, and rows nothing it writes. So a render mode that creates a missing live copy put a
# ---- second review protocol into a consumer that keeps its own extract on purpose, and nothing named
# ---- the file. The argv is read out of `kit.toml` and run exactly as declared, because a mode this
# ---- arm chose for itself would pass while the descriptor still asked for the other one.

RG="$LAY/regenerate"; build_layout "$RG" scripts/$WFK scripts/$UNK scripts/gotchas.py
run_layout "$RG" scripts/$WFK --render >/dev/null
( cd "$RG" && git add scripts/$WFK/unattended-build.js ) && rm -f "$RG/memory/guides/REVIEW-PROTOCOL.md"
printf '// a stale render\n' >> "$RG/scripts/$WFK/unattended-build.js"
rg_argv=$(sed -n '/^\[\[regenerate\]\]/,/^argv/s/^argv = //p' "$HERE/kit.toml")
rg_cmd=$(node -e 'console.log(JSON.parse(process.argv[1]).map(a => a.split("{kit}").join(process.argv[2])).join("\n"))' \
           "$rg_argv" scripts/$WFK 2>/dev/null)
n=$((n+1))
if [ -n "$rg_cmd" ]; then echo "ok   PV-R2-3 LIVENESS the regenerate argv was read out of kit.toml"
else echo "FAIL PV-R2-3 LIVENESS no [[regenerate]] argv could be read out of $HERE/kit.toml, so the arms below grade nothing"; st=1; fi
mapfile -t rg_words <<EOF
$rg_cmd
EOF
o=$( (cd "$RG" && "${rg_words[@]}" 2>&1; echo "rc=$?") )
has "PV-R2-3 the declared regenerate exits 0 over an install with no protocol copy" "$o" "rc=0"
has "PV-R2-3 ...and still refreshes the harness this install tracks" "$o" "rendered scripts/$WFK/unattended-build.js from"
has "PV-R2-3 ...and names the pair it would not create" "$o" "SKIP memory/guides/REVIEW-PROTOCOL.md"
absent_proto=yes; [ -e "$RG/memory/guides/REVIEW-PROTOCOL.md" ] && absent_proto=no
same "PV-R2-3 ...and writes no protocol the install never had" "$absent_proto" "yes"
hasnt_ "PV-R2-3 ...and the refreshed harness lost its stale line" "$(cat "$RG/scripts/$WFK/unattended-build.js")" "a stale render"

# The same mode in --check, which the runbook's migration runs once its first step is done: an absent
# and untracked protocol is a named skip there too, and the harness it tracks is still graded.

o=$( (cd "$RG" && bash scripts/$WFK/check-protocol-parity.test.sh --tracked-only 2>&1; echo "rc=$?") )
has "PV-R2-3 --check --tracked-only passes over the same install" "$o" "rc=0"
has "PV-R2-3 ...naming the protocol it skipped" "$o" "SKIP memory/guides/REVIEW-PROTOCOL.md"
has "PV-R2-3 ...and counting it in the green line" "$o" "1 pair(s) SKIPPED"
printf '// drift\n' >> "$RG/scripts/$WFK/unattended-build.js"
o=$( (cd "$RG" && bash scripts/$WFK/check-protocol-parity.test.sh --tracked-only 2>&1; echo "rc=$?") )
has "PV-R2-3 ...and a drifted harness still reds under it" "$o" "DRIFT"

# THE SKIP NEEDS BOTH HALVES, absent AND untracked, and each half is armed from its own side. A skip
# keyed on the index alone would pass a present untracked copy by, and one keyed on the disk alone
# would leave a tracked copy somebody deleted uninstalled; the arms above see neither.
for rg_case in tracked-deleted present-untracked; do
  RC="$LAY/regenerate-$rg_case"; build_layout "$RC" scripts/$WFK scripts/$UNK scripts/gotchas.py
  run_layout "$RC" scripts/$WFK --render >/dev/null
  if [ "$rg_case" = tracked-deleted ]; then
    ( cd "$RC" && git add -A ) && rm -f "$RC/memory/guides/REVIEW-PROTOCOL.md"
  else
    ( cd "$RC" && git add scripts/$WFK/unattended-build.js )
    printf 'an untracked copy, stale\n' > "$RC/memory/guides/REVIEW-PROTOCOL.md"
  fi
  o=$( (cd "$RC" && "${rg_words[@]}" 2>&1; echo "rc=$?") )
  has "PV-R2-3 $rg_case: the declared regenerate still renders the protocol" "$o" "rendered memory/guides/REVIEW-PROTOCOL.md from"
  hasnt_ "PV-R2-3 $rg_case: ...and does not skip it" "$o" "SKIP memory/guides/REVIEW-PROTOCOL.md"
done

# CREATION STAYS WITH THE HAND RENDER a fresh install runs, which the runbook's copy-install step
# prescribes: without the flag, the same install gets the protocol it asks for.

o=$(run_layout "$RG" scripts/$WFK --render)
has "PV-R2-3 the hand --render still creates a missing protocol" "$o" "rendered memory/guides/REVIEW-PROTOCOL.md from"

# ---- AC5: the parity script catches what it exists to catch.
cp "$FL/scripts/$WFK/unattended-build.js" "$LAY/flat-render.js"
# APPENDED rather than substituted. The first cut edited one path in place, and when the template it
# ran against spelled that path differently the edit matched nothing, the render stayed pristine and
# this arm reported a missing DRIFT for a break that was never staged. An appended line cannot miss.
printf '// a hand edit an adopter made in place\n' >> "$FL/scripts/$WFK/unattended-build.js"
o=$(run_layout "$FL" scripts/$WFK)
has "PV-AC5 a hand-edited render reds the parity leg" "$o" "DRIFT"
has "PV-AC5 ...at exit 1" "$o" "rc=1"
cp "$LAY/flat-render.js" "$FL/scripts/$WFK/unattended-build.js"
cp "$FL/scripts/$WFK/REVIEW-PROTOCOL.template.md" "$FL/scripts/$WFK/stray.template.md"
( cd "$FL" && git add scripts/$WFK/stray.template.md )
o=$(run_layout "$FL" scripts/$WFK)
has "PV-AC5 a template with no pair reds the parity leg" "$o" "renders to nothing this script grades: scripts/$WFK/stray.template.md"
has "PV-AC5 ...at exit 1" "$o" "rc=1"
( cd "$FL" && git rm -q --cached scripts/$WFK/stray.template.md ) && rm -f "$FL/scripts/$WFK/stray.template.md"
o=$(run_layout "$FL" scripts/$WFK)
has "PV-AC5 control: with the render and the pairs restored the leg is green again" "$o" "rc=0"

# ---- TOOL-aGraftedHelix-28: THE BY-DESIGN HEAD PAIR, THROUGH THE LEG. The memory-tree kit prints the
# ---- head and the review harness's pattern finds it; the leg runs `check_by_design_parity.py` over
# ---- the catalogue it resolved and takes its exit. Three catalogues: the flat layout's stub, which
# ---- predates the block and SKIPS; a copy of the real one with the `tree_lib.py` it imports, which
# ---- agrees; and that copy with its head reworded and committed, which reds. Every line arm here and
# ---- the review-only one above read RED with the leg's call to the checker cut from a scratch copy of
# ---- the leg; an `rc=0` arm cannot red on a cut call, so each is paired with the line it must carry.
has "GH28 the flat layout's stub catalogue: the leg passes" "$o" "rc=0"
has "GH28 ...printing the checker's SKIP line" "$o" "by-design parity: SKIP"
BD="$LAY/bydesign"; build_layout "$BD" scripts/$WFK scripts/$UNK scripts/gotchas.py
cp "$ROOT/$MT_KIT_DIR/gotchas.py" "$ROOT/$MT_KIT_DIR/tree_lib.py" "$BD/scripts/"
( cd "$BD" && git add -A ) && run_layout "$BD" scripts/$WFK --render >/dev/null
o=$(run_layout "$BD" scripts/$WFK)
has "GH28 a copy of the real catalogue: the leg passes" "$o" "rc=0"
has "GH28 ...printing the checker's agreement line" "$o" "by-design parity: agreement"
sed -i 's/^BY_DESIGN_HEAD = "# by design/BY_DESIGN_HEAD = "# by-design/' "$BD/scripts/gotchas.py"
( cd "$BD" && git -c core.hooksPath=.git/no-hooks commit -qam "the head reworded" )
o=$(run_layout "$BD" scripts/$WFK)
has "GH28 the head reworded and committed: the leg reds with DRIFT" "$o" "by-design parity: DRIFT"
has "GH28 ...at exit 1" "$o" "rc=1"
o=$("$_rkd_py" "$HERE/check_by_design_parity.py" --selftest 2>&1; echo "rc=$?")
has "GH28 the checker's --selftest passes every arm it declares" "$o" "rc=0"

# ---- AC6: the two NEGATIVE CONTROLS.
# The harness spelled for THIS repo's install, which is what apply shipped before this unit. The
# three values are this repo's own layout and none of them names a file, so the carried-prefix ban
# has nothing here to count.
# AT AN INSTALL WHOSE OWN PREFIX IS THE FIXTURE'S, this repo's spelling IS the adopter's, so the
# control cannot be negative there and is skipped by name (TOOL-aRepatriatedFork-28, VERIFYING repair).
if [ "$PFX" = scripts/ ]; then
  echo "SKIP PV-AC6 the verbatim spelling: this install's prefix is the fixture's own, scripts/, so the control would grade a correct spelling"
else
VB="$LAY/verbatim"; build_layout "$VB" scripts/$WFK scripts/$UNK scripts/gotchas.py
# FANOUT_CAP is not a path and the control does not grade it; it is filled so the harness PARSES,
# because a surviving token is a syntax error and the arm would grade a throw instead of the paths.
# SLUG_CLASS likewise: unfilled, UNIT_ID matches no id and the harness throws on its fixture subject.
# It takes the legacy shape the renderer carries inline, which admits the fixture slug.
sed -e 's|{{KIT_DIR}}|'"${PFX}workflows"'|g' -e 's|{{TOOL_ROOT}}|'"${PFX}"'|g' -e 's|{{MEMORY_TREE_DIR}}|'"${PFX}memory-tree"'|g' \
    -e 's|{{FANOUT_CAP}}|5|g' -e 's|{{SLUG_CLASS}}|[a-z][A-Za-z]{2,}|g' "$HERE/unattended-build.template.js" > "$VB/scripts/$WFK/unattended-build.js"
check_layout "PV-AC6 the verbatim spelling:" "$VB" scripts/$WFK scripts/ scripts RRRRR
fi
# The prefix-only half-fix: correct for this repo, and wrong for both measured adopters.
HF="$LAY/halffix"; build_layout "$HF" scripts/$WFK scripts/$UNK scripts/gotchas.py
sed -i 's|{{MEMORY_TREE_DIR}}/gotchas.py|{{TOOL_ROOT}}memory-tree/gotchas.py|' "$HF/scripts/$WFK/unattended-build.template.js"
( cd "$HF" && git add -A )
run_layout "$HF" scripts/$WFK --render >/dev/null
check_layout "PV-AC6 the prefix-only half-fix:" "$HF" scripts/$WFK scripts/ scripts GGGRR

UK="$ROOT/$KIT_REL/unattended"
if [ -f "$UK/adopt-unattended.sh" ]; then
  # ---- RA6-1, RA6-2 (TOOL-dRenderedAnchor-6): A RENAMED KIT BEHIND A RECEIPT. govkit homes the
  # ---- review-harness kit by its entry id, so the protocol cited harnesses at the tool root plus gov's
  # ---- home, which the install does not hold. One layout: the kit at `scripts/rh`, the runtime kit's two
  # ---- files the Skill cites at `scripts/rt`, a receipt row for each file either document cites
  # ---- (TOOL-dFairHearing-50 S9), each `source` under a neutral `g/` and its kit's own segment, and
  # ---- `tier2-review.js` deleted: the fresh install the parity script's second pass exists for, since the
  # ---- first derivation cannot see a render the same run writes. Each document's absence count sits beside
  # ---- a positive count, and its check mode runs after. RA6-1 reds with the parity script's `render_kit_cites`
  # ---- call taken out, and separately with its second pass taken out; RA6-2 reds with the adopter's call taken out. RA6-1's render
  # ---- keeps its output (TOOL-dRenderedAnchor-7 S6): the re-run line once and the exit passed back.
  # The three helpers below are extracted at their second instance, by the RA7 arms after RA6-2.
  build_renamed() { # dir -> RA6's layout: scripts/rh and scripts/rt behind twelve receipt rows, tier2-review.js deleted
    build_layout "$1" scripts/rh scripts/$UNK scripts/gotchas.py
    cp "$HERE/check-review-join.sh" "$HERE/check-review-join.js" "$HERE/spec-audit-optin.js" "$1/scripts/rh/"
    mkdir -p "$1/scripts/rt"; cp "$ROOT/$RT_DIR/run.py" "$ROOT/$RT_DIR/next.py" "$1/scripts/rt/"
    rm -f "$1/scripts/rh/tier2-review.js"; mkdir -p "$1/.governance"
    printf '{"files": [\n {"role": "rendered", "source": "g/%s/tier2-review.template.js", "path": "scripts/rh/tier2-review.js"},\n {"role": "rendered", "source": "g/%s/unattended-build.template.js", "path": "scripts/rh/unattended-build.js"},\n {"role": "engine", "source": "g/%s/unattended-unit.js", "path": "scripts/rh/unattended-unit.js"},\n {"role": "engine", "source": "g/%s/check-verifier-fanout.sh", "path": "scripts/rh/check-verifier-fanout.sh"},\n {"role": "engine", "source": "g/%s/check-verifier-fanout.js", "path": "scripts/rh/check-verifier-fanout.js"},\n {"role": "engine", "source": "g/%s/check-review-join.sh", "path": "scripts/rh/check-review-join.sh"},\n {"role": "engine", "source": "g/%s/check-review-join.js", "path": "scripts/rh/check-review-join.js"},\n {"role": "engine", "source": "g/%s/spec-audit-optin.js", "path": "scripts/rh/spec-audit-optin.js"},\n {"role": "engine", "source": "g/%s/lenses.toml", "path": "scripts/rh/lenses.toml"},\n {"role": "engine", "source": "g/%s/script-views.js", "path": "scripts/rh/script-views.js"},\n {"role": "engine", "source": "g/%s/run.py", "path": "scripts/rt/run.py"},\n {"role": "engine", "source": "g/%s/next.py", "path": "scripts/rt/next.py"}]}\n' \
      "$WFK" "$WFK" "$WFK" "$WFK" "$WFK" "$WFK" "$WFK" "$WFK" "$WFK" "$WFK" "$RTK" "$RTK" > "$1/.governance/install.json"
    ( cd "$1" && git add -A )
  }
  seed_unattended_kit() { # dir -> the unattended kit copied into the layout, and its conf
    cp "$UK/adopt-unattended.sh" "$UK/unattended.sh" "$UK/lib-unattended.sh" "$UK/check-unattended.sh" \
       "$UK"/*.template.md "$1/scripts/$UNK/"
    printf 'MEMORY_ROOT=memory\nLANDER="true"\nKEEPALIVE_CREATE="c"\nKEEPALIVE_DELETE="d"\nKEEPALIVE_INTERVAL="i"\nRESUME_SCHEDULE_CREATE="rc"\nRESUME_SCHEDULE_DELETE="rd"\n' \
      > "$1/.unattended.conf"
  }
  write_python_stubs() { # dir · always|repass -> python3, python and py there, each exiting 9009; under
    # `repass` only inside the parity script's re-run, and otherwise exec this suite's own python
    local _nm _real
    _real=$(command -v "$_rkd_py"); mkdir -p "$1"
    for _nm in python3 python py; do
      if [ "$2" = always ]; then
        printf '#!/usr/bin/env bash\nexit 9009\n' > "$1/$_nm"
      else
        printf '#!/usr/bin/env bash\n[ "${PROTOCOL_PARITY_REPASS:-}" = 1 ] && exit 9009\nexec %q "$@"\n' "$_real" > "$1/$_nm"
      fi
      chmod +x "$1/$_nm"
    done
  }
  R6="$LAY/renamed"; build_renamed "$R6"
  o=$(run_layout "$R6" scripts/rh --render)
  same "RA6-1 a renamed kit behind a receipt: --render announces its one re-run" "$(grep -c 'rendering once more' <<<"$o")" 1
  same "RA6-1 ...and passes the re-run's exit back, 0" "${o##*$'\n'}" "rc=0"
  P6="$R6/memory/guides/REVIEW-PROTOCOL.md"
  same "RA6-1 a renamed kit behind a receipt: the protocol names its tier2-review.js on both lines" "$(grep -cF 'scripts/rh/tier2-review.js' "$P6")" 2
  same "RA6-1 ...and its check-verifier-fanout.sh twice" "$(grep -cF 'scripts/rh/check-verifier-fanout.sh' "$P6")" 2
  same "RA6-1 ...and the tool root plus gov's home for them nowhere" "$(grep -cF "scripts/$WFK/" "$P6")" 0
  o=$(run_layout "$R6" scripts/rh)
  has "RA6-1 ...and the check mode reads that render in parity" "$o" "protocol-parity: in parity"
  has "RA6-1 ...at exit 0" "$o" "rc=0"
  seed_unattended_kit "$R6"
  ( cd "$R6" && git add -A && bash scripts/$UNK/adopt-unattended.sh >/dev/null 2>&1 )
  S6="$R6/.claude/skills/unattended/SKILL.md"
  same "RA6-2 the unattended Skill in that layout names the runtime kit's run.py" "$(grep -cF 'scripts/rt/run.py' "$S6")" 1
  same "RA6-2 ...and its next.py" "$(grep -cF 'scripts/rt/next.py' "$S6")" 1
  same "RA6-2 ...and the tool root plus gov's home for them nowhere" "$(grep -cF "scripts/$RTK/" "$S6")" 0
  o=$( (cd "$R6" && GOV_SETTINGS_JSON= bash scripts/$UNK/adopt-unattended.sh --check 2>&1; echo "rc=$?") )
  has "RA6-2 ...and the adopter's --check reads that Skill in sync, at exit 0" "$o" "rc=0"
  # ---- RA7-1 to RA7-4 (TOOL-dRenderedAnchor-7): THE RE-RUN'S EXIT, ITS SUPPRESSION, THE CITATION
  # ---- CHARSET AND NO PYTHON, each in a fresh RA6 layout or in RA6's own. A stub run puts its stub
  # ---- directory first on PATH with GOV_PYTHON unset, because the resolver falls through from a
  # ---- failed GOV_PYTHON to the launcher names, so a wrapper passed through it alone stages nothing.
  # ---- RA7-1 reds with `exit $?` after the re-run changed to `exit 0`; RA7-2 with the suppression
  # ---- branch taken out, and separately with the guard reverted to a `+set` test; RA7-3 with either
  # ---- script's `check_kit_cites` call taken out; RA7-4 with either script's `|| exit 2` on its
  # ---- resolver line made `|| :`, where the line printed after the reason is a failed derivation's.
  R71="$LAY/renamed-repass"; build_renamed "$R71"; write_python_stubs "$LAY/stubs-repass" repass
  o=$( (cd "$R71" && unset GOV_PYTHON && PATH="$LAY/stubs-repass:$PATH" bash scripts/rh/check-protocol-parity.test.sh --render 2>&1; echo "rc=$?") )
  has "RA7-1 a re-run that alone fails: the parent announces it" "$o" "rendering once more"
  same "RA7-1 ...and passes the child's exit back, 2" "${o##*$'\n'}" "rc=2"
  R72="$LAY/renamed-suppressed"; build_renamed "$R72"
  o=$( (cd "$R72" && export PROTOCOL_PARITY_REPASS=1 && bash scripts/rh/check-protocol-parity.test.sh --render 2>&1; echo "rc=$?") )
  has "RA7-2 an inherited PROTOCOL_PARITY_REPASS=1 suppresses the re-run out loud" "$o" "PROTOCOL_PARITY_REPASS=1 suppressed the re-run"
  hasnt_ "RA7-2 ...and runs none" "$o" "rendering once more"
  same "RA7-2 ...at exit 1" "${o##*$'\n'}" "rc=1"
  R72="$LAY/renamed-empty"; build_renamed "$R72"
  o=$( (cd "$R72" && export PROTOCOL_PARITY_REPASS= && bash scripts/rh/check-protocol-parity.test.sh --render 2>&1; echo "rc=$?") )
  same "RA7-2 an inherited empty PROTOCOL_PARITY_REPASS still re-runs, once" "$(grep -c 'rendering once more' <<<"$o")" 1
  same "RA7-2 ...at exit 0" "${o##*$'\n'}" "rc=0"
  # RA7-3: the receipt's two rows place a citation of the protocol and one of the Skill
  # under `q r/`, a directory holding a space, and each file is there, so the resolver admits both.
  R73="$LAY/renamed-unsafe"; build_renamed "$R73"
  mkdir -p "$R73/q r"; cp "$HERE/check-verifier-fanout.sh" "$ROOT/$RT_DIR/run.py" "$R73/q r/"
  printf '{"files": [\n {"role": "engine", "source": "g/%s/check-verifier-fanout.sh", "path": "q r/check-verifier-fanout.sh"},\n {"role": "engine", "source": "g/%s/run.py", "path": "q r/run.py"}]}\n' \
    "$WFK" "$RTK" > "$R73/.governance/install.json"
  seed_unattended_kit "$R73"; ( cd "$R73" && git add -A )
  o=$(run_layout "$R73" scripts/rh --render)
  has "RA7-3 a receipt path holding a space: the parity script refuses its citation by name" "$o" "protocol-parity: the citation {{TOOL_ROOT}}$WFK/check-verifier-fanout.sh resolves to 'q r/check-verifier-fanout.sh'"
  same "RA7-3 ...at exit 2" "${o##*$'\n'}" "rc=2"
  ra7_w=absent; [ -e "$R73/memory/guides/REVIEW-PROTOCOL.md" ] && ra7_w=written
  same "RA7-3 ...and writes no protocol" "$ra7_w" absent
  o=$( (cd "$R73" && bash scripts/$UNK/adopt-unattended.sh 2>&1; echo "rc=$?") )
  has "RA7-3 the adopter refuses the Skill's citation by name" "$o" "unattended: the citation {{TOOL_ROOT}}$RTK/run.py resolves to 'q r/run.py'"
  same "RA7-3 ...at exit 2" "${o##*$'\n'}" "rc=2"
  ra7_w=absent; [ -e "$R73/.claude/skills/unattended/SKILL.md" ] && ra7_w=written
  same "RA7-3 ...and writes no Skill" "$ra7_w" absent
  # RA7-4: RA6's layout, rendered and in sync, on a host whose three launcher names all exit 9009.
  write_python_stubs "$LAY/stubs-always" always
  o=$( (cd "$R6" && unset GOV_PYTHON && PATH="$LAY/stubs-always:$PATH" GOV_SETTINGS_JSON= bash scripts/$UNK/adopt-unattended.sh --check 2>&1; echo "rc=$?") )
  same "RA7-4 no python: the adopter's --check exits 2" "${o##*$'\n'}" "rc=2"
  ra7_l=${o%$'\n'rc=*}; ra7_l=${ra7_l##*$'\n'}
  same "RA7-4 ...and the resolver's reason is the last line it prints" "$ra7_l" "resolve_python: tried: python3 python py"
  o=$( (cd "$R6" && unset GOV_PYTHON && PATH="$LAY/stubs-always:$PATH" bash scripts/rh/check-protocol-parity.test.sh 2>&1; echo "rc=$?") )
  same "RA7-4 no python: the parity script's check mode exits 2" "${o##*$'\n'}" "rc=2"
  ra7_l=${o%$'\n'rc=*}; ra7_l=${ra7_l##*$'\n'}
  same "RA7-4 ...and the resolver's reason is the last line it prints" "$ra7_l" "resolve_python: tried: python3 python py"
else
  echo "SKIP RA6-1 -- no unattended adopter at $UK, so RA6-1, RA6-2 and RA7-1 to RA7-4 did not run"
fi

# ---- TOOL-aGraftedHelix-16: THE SPEC COMMIT BLOCK, RUN FOR REAL. Every GH15 arm grades the stage through
# ---- a commit DOUBLE, so none of them could see that the generator rewrote each staged spec and the
# ---- commit held its pre-render blob. These arms decode the commit prompt off its `promptjson:` line,
# ---- extract its ONE fenced block — never a typed copy, which would stay green over a prompt that
# ---- drifted — and run it in a `_b1`-shaped repository holding the WHOLE memory-tree kit at the path
# ---- the block's own render line names, plus two foreign paths. `PYTHONDONTWRITEBYTECODE` is unset
# ---- for the run: a host that sets it hides the `-B` break, and node `a` sets it. Each arm read RED on
# ---- a staged copy of the render: step 5 removed whole, the loop's filter inverted, `-B` removed, the
# ---- input check removed, the channel flattened. Since TOOL-aGraftedHelix-21 the loop compares PATHS,
# ---- so the authored spec, which the record holds, is staged by the re-add alone, and the re-add
# ---- removed reds the blob row. GH21 plants a third foreign path, a file inside a wholly untracked
# ---- directory, and runs the block three more times: its record lost at step 1, its record lost after
# ---- step 4, and a recorded foreign file deleted between step 4 and step 5.
o=$(run_pathless "$P_OFF" "$P_SPEC" "$COMMIT_OK")
pj=$(printf '%s\n' "$o" | sed -n 's/^promptjson:commit://p')
same   "GH16 the promptjson channel decodes a multi-line prompt to a string holding a newline" \
  "$(node -e 'process.stdout.write(String(JSON.parse(process.argv[1]).includes("\n")))' "${pj:-null}" 2>&1)" "true"
GB=$(node -e '
  const s = JSON.parse(process.argv[1])
  const m = s.match(/^```sh\n[\s\S]*?\n```$/gm) || []
  if (m.length === 1 && (s.match(/^```/gm) || []).length === 2) process.stdout.write(m[0].split("\n").slice(1, -1).join("\n"))
' "${pj:-null}" 2>/dev/null)
same   "GH16 the commit prompt holds exactly one fenced shell block, and it opens with set -e" "$(printf '%s\n' "$GB" | head -1)" "set -e"
same   "GH16 the block stages the specs again on the line after the render" \
  "$(printf '%s\n' "$GB" | sed -n '/gen_build_index[.]py --write$/{n;p;}')" "git add -- <spec paths>"
same   "GH16 the prose around the block spells none of its commands a second time" "$(node -e '
  const s = JSON.parse(process.argv[1]), m = s.match(/^```sh\n[\s\S]*?\n```$/m)
  const out = m ? s.replace(m[0], "") : s
  process.stdout.write(["git add -- <spec paths>", "git commit", "git status --porcelain", "gen_build_index.py --write"]
    .filter((c) => out.includes(c)).join(", ") || "none")
' "${pj:-null}" 2>&1)" "none"
# The kit's directory, DERIVED from the block's render line and never typed here; `-B` optional, so
# the `-B`-removed break reds the cache row rather than this derivation.
GKD=$(printf '%s\n' "$GB" | sed -n 's#^python \(-B \)\{0,1\}\(.*\)/gen_build_index[.]py --write$#\2#p' | head -1)
build_spec_commit_repo() { # dir -> the `_b1` shape, the whole kit at $GKD, the generator's views committed; then the planted paths
  local d=$1
  mkdir -p "$d/memory/project" "$d/memory/builds/tBFix/spec" "$d/$GKD"
  ( cd "$d" && git init -q -b main . && git config user.email t@t.test && git config user.name t \
      && git config core.autocrlf false && git config core.hooksPath .git/no-hooks )
  printf 'MEMORY_ROOT=memory\nDISCIPLINES="arch"\nFAMILIES="arch:A"\nCHARTER="AGENTS.md"\n' > "$d/.memory-tree.conf"
  printf '# charter\n\nRead `memory/README.md` first.\n' > "$d/AGENTS.md"
  printf '# r\n' > "$d/memory/README.md"
  printf '# d\n' > "$d/memory/DECISIONS.md"
  printf '# stale-header-waiver.txt -- EMPTY is expected; the file must exist.\n' > "$d/memory/project/stale-header-waiver.txt"
  printf -- '---\nslug: tBFix\nnode: a\nopened: 2026-10-04\nstreams: arch\nroster: A\nids: A-tBFix-2\n---\n\n# tBFix\n\n<!-- gen:build-index -->\n\n<!-- /gen:build-index -->\n' \
    > "$d/memory/builds/tBFix/README.md"
  printf '# A-tBFix-2 — a tracked sibling\n\n**Status:** SPECCED · rev-1 · 2026-10-04 · node a · Tier-1 · base 0123abcd · streams arch\n\nbody\n' \
    > "$d/memory/builds/tBFix/spec/2026-10-04-spec-A-tBFix-2.md"
  printf 'notes\n' > "$d/notes.txt"
  cp -r "$ROOT/$MT_KIT_DIR/." "$d/$GKD/" && rm -rf "$d/$GKD/__pycache__"
  ( cd "$d" && git add -A && git commit -q -m fixture \
      && "$_rkd_py" -B "$GKD/gen_build_index.py" --write >/dev/null 2>&1 && git add -A && git commit -q -m gen )
  printf 'edited\n' >> "$d/notes.txt"
  printf 'scratch\n' > "$d/scratch.txt"
  mkdir -p "$d/foreign/sub" && printf 'brief\n' > "$d/foreign/sub/brief.md"
  printf '# A-tBFix-1 — the authored unit\n\n**Status:** SPECCED · rev-1 · 2026-10-04 · node a · Tier-1 · base 0123abcd · streams arch\n\nbody\n' \
    > "$d/$CPATH"
}
run_spec_commit_block() { # dir [sed script] -> the extracted block's output with both placeholders filled, then `rc=<exit>`
  local b=${GB//"<spec paths>"/$CPATH}
  [ -z "${2:-}" ] || b=$(printf '%s\n' "$b" | sed "$2")
  printf '%s\n' "${b//"<attribution trailer>"/Co-Authored-By: t <t@t.test>}" > "$LAY/gh16-block.sh"
  ( cd "$1" && env -u PYTHONDONTWRITEBYTECODE GH16_PY="$_rkd_py" \
      bash -c 'python() { command "$GH16_PY" "$@"; }; . "$1"' gh16 "$LAY/gh16-block.sh" 2>&1; echo "rc=$?" )
}
G16="$LAY/gh16"
if [ -n "$GKD" ] && build_spec_commit_repo "$G16" && [ "$(git -C "$G16" rev-list --count HEAD)" = 2 ]; then
  out=$(run_spec_commit_block "$G16")
  same   "GH16 the block exits 0" "$(printf '%s\n' "$out" | tail -1)" "rc=0"
  same   "GH16 the authored spec is clean after the commit" "$(cd "$G16" && git status --porcelain -- "$CPATH")" ""
  same   "GH16 HEAD holds the spec's rendered blob, not its pre-render one" \
    "$(cd "$G16" && git rev-parse "HEAD:$CPATH" 2>&1)" "$(cd "$G16" && git hash-object "$CPATH")"
  has    "GH16 ...and the generator ran: HEAD's spec carries its records region" "$(cd "$G16" && git show "HEAD:$CPATH" 2>&1)" "<!-- gen:spec-records -->"
  names=$(cd "$G16" && git show --name-only --format= HEAD)
  has    "GH16 the commit holds the authored spec" "$names" "$CPATH"
  has    "GH16 ...and the build README the render moved" "$names" "memory/builds/tBFix/README.md"
  hasnt_ "GH16 ...and not the foreign tracked edit" "$names" "notes.txt"
  hasnt_ "GH16 ...nor the foreign untracked file" "$names" "scratch.txt"
  same   "GH21 the foreign paths are left exactly as planted, every untracked file listed singly" \
    "$(cd "$G16" && git status --porcelain --untracked-files=all)" $' M notes.txt\n?? foreign/sub/brief.md\n?? scratch.txt'
  same   "GH21 ...and no file of the wholly untracked foreign directory is committed" \
    "$(cd "$G16" && git ls-tree -r --name-only HEAD | grep -c '^foreign/')" "0"
  same   "GH16 no bytecode cache is committed" "$(cd "$G16" && git ls-tree -r --name-only HEAD | grep -c __pycache__)" "0"
  same   "GH16 the subject is the one the program filled" "$(cd "$G16" && git log -1 --format=%s)" "spec(tBFix): A-tBFix-1"
  same   "GH16 Pass: none is a trailer of the commit" "$(cd "$G16" && git log -1 --format='%(trailers:key=Pass,valueonly)')" "none"
  same   "GH16 ...and so is the attribution trailer the placeholder carried" \
    "$(cd "$G16" && git log -1 --format='%(trailers:key=Co-Authored-By,valueonly)')" "t <t@t.test>"
  git clone -q "$G16" "$G16.clone" 2>/dev/null
  same   "GH16 a clean clone of HEAD renders no drift" \
    "$(cd "$G16.clone" 2>/dev/null && "$_rkd_py" -B "$GKD/gen_build_index.py" --check >/dev/null 2>&1; echo $?)" "0"
  # THE VARIANT: another writer's unstaged edit to a sibling spec's status header is an input the
  # commit would not hold, so the block refuses before it stages or renders anything.
  G16V="$LAY/gh16v"; build_spec_commit_repo "$G16V"
  sed -i 's/SPECCED/INPROGRESS/' "$G16V/memory/builds/tBFix/spec/2026-10-04-spec-A-tBFix-2.md"
  h0=$(git -C "$G16V" rev-parse HEAD)
  out=$(run_spec_commit_block "$G16V")
  hasnt_ "GH16 a dirty generator input: the block exits non-zero" "$(printf '%s\n' "$out" | tail -1)" "rc=0"
  has    "GH16 ...naming that input" "$out" "memory/builds/tBFix/spec/2026-10-04-spec-A-tBFix-2.md"
  same   "GH16 ...with HEAD unmoved" "$(git -C "$G16V" rev-parse HEAD)" "$h0"
  same   "GH16 ...and nothing staged" "$(cd "$G16V" && git diff --cached --name-only)" ""
  # TOOL-aGraftedHelix-21: the record is a shell variable, and a block split across Bash calls loses
  # it. Lost at step 1, the EARLY guard refuses before the first side effect; its staged break, the
  # guard deleted, reaches the late guard only after staging and rendering, so both rows below red.
  G21E="$LAY/gh21e"; build_spec_commit_repo "$G21E"
  s0=$(cd "$G21E" && git status --porcelain --untracked-files=all)
  out=$(run_spec_commit_block "$G21E" '/^rec=/d')
  hasnt_ "GH21 the record lost at step 1: the block exits non-zero" "$(printf '%s\n' "$out" | tail -1)" "rc=0"
  has    "GH21 ...naming the record" "$out" "the record of step 1, rec, is unset"
  same   "GH21 ...with nothing staged" "$(cd "$G21E" && git diff --cached --name-only)" ""
  same   "GH21 ...and nothing rendered: the listing is what it was before the run" \
    "$(cd "$G21E" && git status --porcelain --untracked-files=all)" "$s0"
  # Lost after step 4, the LATE guard refuses before the loop and names the cleanup the staged specs
  # and rendered views leave owed; its staged break, the guard deleted, commits every foreign path.
  G21L="$LAY/gh21l"; build_spec_commit_repo "$G21L"
  h0=$(git -C "$G21L" rev-parse HEAD)
  out=$(run_spec_commit_block "$G21L" '/gen_build_index[.]py --write$/a unset rec')
  hasnt_ "GH21 the record lost after step 4: the block exits non-zero" "$(printf '%s\n' "$out" | tail -1)" "rc=0"
  has    "GH21 ...naming the record" "$out" "the record of step 1, rec, is unset"
  has    "GH21 ...and the cleanup it leaves owed" "$out" "other than $CPATH, then run git reset -q -- $CPATH"
  same   "GH21 ...with HEAD unmoved" "$(git -C "$G21L" rev-parse HEAD)" "$h0"
  ( cd "$G21L" && git diff --name-only -- memory | grep -vxF -- "$CPATH" | while IFS= read -r p; do git checkout -q -- "$p"; done
    git reset -q -- "$CPATH" )
  out=$(run_spec_commit_block "$G21L")
  same   "GH21 ...and after that cleanup the block, run again as one invocation, exits 0" "$(printf '%s\n' "$out" | tail -1)" "rc=0"
  # A recorded foreign file whose status letters move during the render, ` M` to ` D`, is still the
  # record's by PATH; its staged break, a membership test comparing whole lines, commits the deletion.
  G21D="$LAY/gh21d"; build_spec_commit_repo "$G21D"
  out=$(run_spec_commit_block "$G21D" '/gen_build_index[.]py --write$/a rm notes.txt')
  same   "GH21 a foreign file deleted between step 4 and step 5: the block exits 0" "$(printf '%s\n' "$out" | tail -1)" "rc=0"
  same   "GH21 ...and HEAD still names it" "$(cd "$G21D" && git ls-tree -r --name-only HEAD | grep -cx 'notes.txt')" "1"
  # TOOL-aGraftedHelix-32 AC1: entries ALREADY STAGED before the block, a foreign tracked edit and a new
  # run-state file as the driver's verbs leave one, stay staged and out of the commit, because the
  # commit names its own paths. RED against the block with the commit line's pathspec part cut.
  G32="$LAY/gh32"; build_spec_commit_repo "$G32"
  ( cd "$G32" && printf '# tBFix - run state\n' > memory/builds/tBFix/RUN.md && git add -- notes.txt memory/builds/tBFix/RUN.md )
  out=$(run_spec_commit_block "$G32")
  same   "GH32 pre-staged entries: the block exits 0" "$(printf '%s\n' "$out" | tail -1)" "rc=0"
  names=$(cd "$G32" && git show --name-only --format= HEAD)
  hasnt_ "GH32 ...the commit holds no pre-staged foreign edit" "$names" "notes.txt"
  hasnt_ "GH32 ...nor the pre-staged run-state file" "$names" "memory/builds/tBFix/RUN.md"
  same   "GH32 ...and both are still staged" "$(cd "$G32" && git diff --cached --name-only)" $'memory/builds/tBFix/RUN.md\nnotes.txt'
else
  n=$((n+1)); echo "FAIL GH16 the real-git arm could not start: block '$(printf '%s' "$GB" | head -1)', kit dir '$GKD' -- every arm it holds went UNRUN"; st=1
fi

# ---- TOOL-aGraftedHelix-32 AC2: THE PATHLESS-COMMIT BAN, the syntax check's second pass, over two
# ---- fixture scripts handed explicitly: a `git commit` line with no ` -- ` reds naming its file and
# ---- line, and the same line with a pathspec passes. RED against the check with its predicate inverted.
printf "export const meta = { name: 'p' }\nconst b = [\n  'git commit -q -m x',\n]\n" > "$LAY/gh32-pathless.js"
printf "export const meta = { name: 'q' }\nconst b = [\n  'git commit --only -q -m x -- a.md',\n]\n" > "$LAY/gh32-pathspec.js"
o=$(node "$HERE/check-workflow-syntax.js" "$LAY/gh32-pathless.js" 2>&1; echo "rc=$?")
has    "GH32 a pathless git commit line reds the syntax check" "$o" "rc=1"
has    "GH32 ...naming the file and its line" "$o" "gh32-pathless.js:3 — a git commit with no"
o=$(node "$HERE/check-workflow-syntax.js" "$LAY/gh32-pathspec.js" 2>&1; echo "rc=$?")
has    "GH32 the same line with a pathspec passes" "$o" "rc=0"
# ---- TOOL-aGraftedHelix-36 S8: the pass grades a commit ANYWHERE on a code line, `-C` included, and
# ---- skips a comment and `git commit-tree`. RED against the parent's checker: both real forms passed
# ---- and the comment's quoted command red.
printf "export const meta = { name: 'c' }\n// an agent runs 'git commit -q -m c' here\n" > "$LAY/gh36-comment.js"
printf "export const meta = { name: 'g' }\nconst b = 'git -C \"\$r\" commit -q -m x'\n" > "$LAY/gh36-dashc.js"
printf "export const meta = { name: 'm' }\nconst b = 'set -e; git commit -q -m y'\n" > "$LAY/gh36-mid.js"
printf "export const meta = { name: 't' }\nconst b = 'git commit-tree \"\$t\" -m z'\n" > "$LAY/gh36-tree.js"
for c in "comment|0" "dashc|1" "mid|1" "tree|0"; do
  o=$(node "$HERE/check-workflow-syntax.js" "$LAY/gh36-${c%%|*}.js" 2>&1; echo "rc=$?")
  has    "GH36 the commit pass over the ${c%%|*} form exits ${c#*|}" "$o" "rc=${c#*|}"
done
o=$(node "$HERE/check-workflow-syntax.js" "$LAY/gh36-mid.js" 2>&1)
has    "GH36 the mid-literal form is named by its line" "$o" "gh36-mid.js:2 — a git commit with no"
# ---- ...and over the REAL tree it grades at least the spec commit stage's line, the floor a probe that
# ---- matched nothing would fail.
o=$(cd "$ROOT" && node "$HERE/check-workflow-syntax.js" 2>&1)
g=$(printf '%s\n' "$o" | sed -n 's/^workflow-syntax: graded \([0-9][0-9]*\) git commit line(s)$/\1/p')
n=$((n+1)); if [ -n "$g" ] && [ "$g" -ge 1 ]; then echo "ok   GH36 the real tree's commit pass grades $g line(s)"; else echo "FAIL GH36 the real tree's commit pass graded '${g:-no count}', floor 1: $o"; st=1; fi

# ---- TOOL-aGraftedHelix-33: EVERY `authored` ENTRY IS PLACED, by id, by the caller's path or by a basename
# ---- in the recording grammar, and an entry no unit owns refuses by name. The fixture repo is spelled with
# ---- a drive letter, its units are pathless and one writer holds each. Each arm read RED on a staged copy of
# ---- the render: the merge's resolver call bypassed; the backslash fold, the drive fold and the second arm
# ---- each removed, and the third arm narrowed to `-spec-<id>.md`; the throw deleted; the H1 agreement test
# ---- deleted; the commit return and the fill each read unfolded; the resolution moved to `authoredIds`;
# ---- the writers' id sentence deleted.
GH33_SF=memory/builds/tBFix/spec
build_gh33_args() { # units-json · [top-level keys, comma-terminated] -> args over C:/w/r, no audit, no subjects
  printf '{"repo":"C:/w/r","slug":"tBFix","scratch":"/tmp/s",%s"units":%s}' "${2:-}" "$1"
}
build_gh33_writer() { # unit id · authored-json -> one writer double, keyed by the whole label of the
  # writer whose group is that one unit, as every fixture here groups (TOOL-aOrientedCast-27)
  printf '"tBFix · %s · spec-write":{"authored":%s,"alreadyPresent":[],"refused":[],"summary":"s"}' "$1" "$2"
}
run_gh33() { # args · writer doubles · commit specs-json -> the run, its commit double and disposal clean
  review_out 0 >/dev/null; rec CONVERGED >/dev/null; run_wf "$1" "$(printf '{%s,"commit":{"committed":true,"sha":"%s","why":"","specs":%s,"summary":"ok"},"workflow":%s,"record":%s,"dispose":%s}' \
    "$2" "$CSHA" "$3" "$_review_out" "$_rec" "$DISPOSE_OK")"
}
# AC1 - an id, an absolute path and two relative paths reach ONE commit naming all four, and four roster paths.
# The empty `parents` makes each pathless unit due at once (TOOL-aLighterUnit-2), so one call holds several writers.
GH33_U4='[{"id":"A-tBFix-1","order":1},{"id":"A-tBFix-2","order":2,"parents":[]},{"id":"A-tBFix-3","order":3,"parents":[]},{"id":"A-tBFix-4","order":4,"parents":[]}]'
GH33_S4='[{"id":"A-tBFix-1","path":"'$GH33_SF'/2026-10-06-spec-A-tBFix-1.md"},{"id":"A-tBFix-2","path":"'$GH33_SF'/2026-10-06-spec-A-tBFix-2.md"},{"id":"A-tBFix-3","path":"'$GH33_SF'/2026-10-06-spec-A-tBFix-3.md"},{"id":"A-tBFix-4","path":"'$GH33_SF'/2026-10-06-spec-A-tBFix-4.md"}]'
o=$(run_gh33 "$(build_gh33_args "$GH33_U4")" "$(build_gh33_writer A-tBFix-1 '["A-tBFix-1"]'),$(build_gh33_writer A-tBFix-2 '["C:/w/r/'$GH33_SF'/2026-10-06-spec-A-tBFix-2.md"]'),$(build_gh33_writer A-tBFix-3 '["'$GH33_SF'/2026-10-06-spec-A-tBFix-3.md"]'),$(build_gh33_writer A-tBFix-4 '["'$GH33_SF'/2026-10-06-spec-A-tBFix-4.md"]')" "$GH33_S4")
same   "GH33 four spellings reach ONE commit stage" "$(printf '%s\n' "$o" | grep -c '^agent:commit$')" "1"
has    "GH33 ...whose commit names all four ids" "$(printf '%s\n' "$o" | grep '^prompt:commit:')" "spec(tBFix): A-tBFix-1 A-tBFix-2 A-tBFix-3 A-tBFix-4"
has    "GH33 ...committing four specs" "$o" "log:spec stage: committed 4 spec(s) at $CSHA"
same   "GH33 ...the three path entries each logged as resolved by path" "$(printf '%s\n' "$o" | grep -c '^log:spec stage: group [0-9] authored .*, resolved by path to A-tBFix-[234]$')" "3"
has    "GH33 ...the roster is handed out" "$o" '"roster":[{"id":"A-tBFix-1"'
hasnt_ "GH33 ...and no roster row is pathless" "$o" '"specPath":""'
has    "GH33 ...the absolute entry's unit carries its repo-relative path" "$o" '"id":"A-tBFix-2","order":2,"specPath":"'$GH33_SF'/2026-10-06-spec-A-tBFix-2.md"'
same   "GH33 every writer is asked for ids, never paths" "$(printf '%s\n' "$o" | grep '^prompt:spec-write:' | grep -c 'by its unit id, exactly as this roster spells it, never by a path')" "4"
# AC2 - five more spellings, each placed: backslashes, the MSYS drive form, no family, a tail, the caller's path.
GH33_U5='[{"id":"A-tBFix-1","order":1},{"id":"A-tBFix-2","order":2,"parents":[]},{"id":"A-tBFix-3","order":3,"parents":[]},{"id":"A-tBFix-4","order":4,"parents":[]},{"id":"A-tBFix-5","order":5,"specPath":"'$GH33_SF'/notes-five.md"}]'
GH33_S5='[{"id":"A-tBFix-1","path":"'$GH33_SF'/2026-10-06-spec-A-tBFix-1.md"},{"id":"A-tBFix-2","path":"'$GH33_SF'/2026-10-06-spec-A-tBFix-2.md"},{"id":"A-tBFix-3","path":"'$GH33_SF'/2026-10-06-spec-tBFix-3.md"},{"id":"A-tBFix-4","path":"'$GH33_SF'/2026-10-06-spec-A-tBFix-4-u6-indexed-join.md"},{"id":"A-tBFix-5","path":"'$GH33_SF'/notes-five.md"}]'
o=$(run_gh33 "$(build_gh33_args "$GH33_U5")" "$(build_gh33_writer A-tBFix-1 '["C:\\w\\r\\memory\\builds\\tBFix\\spec\\2026-10-06-spec-A-tBFix-1.md"]'),$(build_gh33_writer A-tBFix-2 '["/c/w/r/'$GH33_SF'/2026-10-06-spec-A-tBFix-2.md"]'),$(build_gh33_writer A-tBFix-3 '["'$GH33_SF'/2026-10-06-spec-tBFix-3.md"]'),$(build_gh33_writer A-tBFix-4 '["'$GH33_SF'/2026-10-06-spec-A-tBFix-4-u6-indexed-join.md"]'),$(build_gh33_writer A-tBFix-5 '["'$GH33_SF'/notes-five.md"]')" "$GH33_S5")
same   "GH33 five more spellings: nothing refuses" "$(printf '%s\n' "$o" | grep -c '^THROW')" "0"
has    "GH33 ...and the commit names all five ids" "$(printf '%s\n' "$o" | grep '^prompt:commit:')" "spec(tBFix): A-tBFix-1 A-tBFix-2 A-tBFix-3 A-tBFix-4 A-tBFix-5"
# AC3 - an entry no unit owns THROWS by name before any commit stage, once per spelling.
GH33_U1='[{"id":"A-tBFix-1","order":1}]'
for c in "A-tBFix-9|$GH33_U1" \
         "$GH33_SF/2026-10-06-spec-A-tBFix-7.md|$GH33_U1" \
         "memory/builds/tBFix/prompts/2026-10-06-spec-A-tBFix-1.md|$GH33_U1" \
         "$GH33_SF/../spec/2026-10-06-spec-A-tBFix-1.md|$GH33_U1" \
         "D:/elsewhere/$GH33_SF/2026-10-06-spec-A-tBFix-1.md|$GH33_U1" \
         "C:/w/rx/$GH33_SF/2026-10-06-spec-A-tBFix-1.md|$GH33_U1" \
         "$GH33_SF/2026-10-06-spec-tBFix-1.md|"'[{"id":"A-tBFix-1","order":1},{"id":"B-tBFix-1","order":2,"parents":[]}]'; do
  e=${c%%|*}
  o=$(run_gh33 "$(build_gh33_args "${c#*|}")" "$(build_gh33_writer A-tBFix-1 '["'"$e"'"]'),$(build_gh33_writer B-tBFix-1 '[]')" '[]')
  t=$(printf '%s\n' "$o" | grep '^THROW')
  has    "GH33 unplaceable [$e]: THROWS with the phrase" "$t" "names no roster unit by id and no unit's spec by path"
  has    "GH33 unplaceable [$e]: ...quoting the entry as JSON" "$t" "authored \"$e\""
  hasnt_ "GH33 unplaceable [$e]: ...before any commit stage" "$o" "agent:commit"
done
# AC4 - a path routed to a unit whose committed spec, found by its H1, is another file THROWS after the commit.
o=$(run_gh33 "$(build_gh33_args '[{"id":"A-tBFix-1","order":1},{"id":"A-tBFix-2","order":2,"parents":[]}]')" "$(build_gh33_writer A-tBFix-1 '["A-tBFix-1"]'),$(build_gh33_writer A-tBFix-2 '["'$GH33_SF'/2026-10-06-spec-A-tBFix-2.md"]')" \
  '[{"id":"A-tBFix-1","path":"'$GH33_SF'/2026-10-06-spec-A-tBFix-1.md"},{"id":"A-tBFix-2","path":"'$GH33_SF'/2026-10-05-spec-A-tBFix-2-other.md"}]')
t=$(printf '%s\n' "$o" | grep '^THROW')
has    "GH33 H1 disagreement: THROWS naming the H1" "$t" "the spec whose H1 defines A-tBFix-2"
has    "GH33 ...the entry and the committed path" "$t" "\"$GH33_SF/2026-10-06-spec-A-tBFix-2.md\"), but the spec whose H1 defines A-tBFix-2 was committed at \"$GH33_SF/2026-10-05-spec-A-tBFix-2-other.md\" in $CSHA"
has    "GH33 ...before any audit or hand-out" "$t" "Refusing before any audit or hand-out reads a spec"
hasnt_ "GH33 ...and no roster is handed out" "$o" '"roster"'
# AC5 - an absolute caller path and an absolute commit path fold equal: placed, repo-relative, no difference logged.
GH33_ABS="C:/w/r/$GH33_SF/2026-10-06-spec-A-tBFix-1.md"
o=$(run_gh33 "$(build_gh33_args '[{"id":"A-tBFix-1","order":1,"specPath":"'$GH33_ABS'"}]')" "$(build_gh33_writer A-tBFix-1 '["A-tBFix-1"]')" '[{"id":"A-tBFix-1","path":"'$GH33_ABS'"}]')
same   "GH33 absolute caller and commit paths: nothing refuses" "$(printf '%s\n' "$o" | grep -c '^THROW')" "0"
has    "GH33 ...the roster row carries the repo-relative path" "$o" '"id":"A-tBFix-1","order":1,"specPath":"'$GH33_SF'/2026-10-06-spec-A-tBFix-1.md"'
hasnt_ "GH33 ...and no difference is logged" "$o" "the caller's path differs"
# AC6 - attended, a path entry passes the plan-state exemption as its unit.
o=$(run_wf "$N_UNITS" '{"spec":{"authored":["s1"],"alreadyPresent":[],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md"}}')
has    "GH33 attended path entry: rostered despite entry-time MISSING" "$o" '"roster":[{"id":"A-tBFix-1"'
has    "GH33 ...and left to the caller to commit by its id" "$o" "so A-tBFix-1 is left to the caller to commit"
same   "GH33 ...its writer asked for ids" "$(printf '%s\n' "$o" | grep '^prompt:spec-write:' | grep -c 'by its unit id')" "1"

# ---- TOOL-aGraftedHelix-35: NO BY-DESIGN ENTRY REACHES A SPEC AUDIT UNLESS IT STOOD AT THE RUN'S PINNED
# ---- BASE, and the spec commit's checklist reads its invariants there. The real-checker arm runs the
# ---- step-6 command and the resolver's command, each EXTRACTED from the harness's own prompts, in a
# ---- three-commit repository holding the memory-tree kit at `$GKD`: a base commit with `inv-base`, a
# ---- pass commit adding `inv-build`, both anchored on `memory/LIVE.md`, and a spec commit writing that
# ---- file and the double's spec. Their stdout is the doubles' `checklist` on a second run, so the union
# ---- grades the checker's real output and never a value typed here. Each arm read RED on a scratch copy
# ---- of the render with one break staged: the parent render (the real-checker arm), the name filter
# ---- cut (the omission arm), and the pinned branch cut, the warning deleted and the shape test dropped
# ---- (the prompt and log arms).
build_gh35_invariant() { # name · decision -> one invariant record anchored on memory/LIVE.md
  printf -- '---\nname: %s\ndescription: a ruling\nkind: invariant\ndecision: %s\n---\n\nAnchored on `memory/LIVE.md`.\n\n## Looks wrong\n\nx\n\n## Actually\n\ny\n' "$1" "$2"
}
build_gh35_repo() { # dir -> the base, pass and spec commits
  local d=$1
  mkdir -p "$d/memory/gotchas" "$d/$GKD" "$d/${CPATH%/*}"
  ( cd "$d" && git init -q -b main . && git config user.email t@t.test && git config user.name t \
      && git config core.autocrlf false && git config core.hooksPath .git/no-hooks )
  printf 'MEMORY_ROOT=memory\n' > "$d/.memory-tree.conf"
  printf '# live\n' > "$d/memory/LIVE.md"
  printf 'echo one\n' > "$d/fixture.sh"
  cp -r "$ROOT/$MT_KIT_DIR/." "$d/$GKD/" && rm -rf "$d/$GKD/__pycache__"
  build_gh35_invariant inv-base D-1 > "$d/memory/gotchas/inv-base.md"
  ( cd "$d" && git add -A && git commit -q -m base )
  build_gh35_invariant inv-build D-2 > "$d/memory/gotchas/inv-build.md"
  printf 'echo two\n' >> "$d/fixture.sh"
  ( cd "$d" && git add -A && git commit -q -m pass )
  printf 'regenerated\n' >> "$d/memory/LIVE.md"
  printf '# A-tBFix-1 — the authored unit\n' > "$d/$CPATH"
  ( cd "$d" && git add -A && git commit -q -m spec )
}
run_gh35_command() { # dir · command -> the command's stdout, `python` shadowed by the resolved launcher
  # CR dropped: a Windows python writes CRLF to a pipe, which the union folds but a multi-line read does not.
  ( cd "$1" && GH35_PY="$_rkd_py" bash -c 'python() { command "$GH35_PY" "$@"; }; eval "$1"' gh35 "$2" 2>"$LAY/gh35-err.txt" ) | tr -d '\r'
}
G35="$LAY/gh35"
if [ -n "$GKD" ] && build_gh35_repo "$G35" && [ "$(git -C "$G35" rev-list --count HEAD)" = 3 ]; then
  GH35_B=$(git -C "$G35" rev-parse HEAD~2)
  GH35_ARGS=$(printf '%s' "$P_UNITS" | sed 's#,"base":"'"$FIX_B"'"##; s#"slug":"tBFix",#"slug":"tBFix","base":"'"$GH35_B"'",#')
  o=$(run_pathless "$GH35_ARGS" "$P_SPEC" "$COMMIT_OK" "$P_SUBJ")
  c6=$(node -e 'const m = /^6\. Run `([^`]+)`/m.exec(JSON.parse(process.argv[1])); if (m) process.stdout.write(m[1])' \
    "$(printf '%s\n' "$o" | sed -n 's/^promptjson:commit://p')" 2>/dev/null)
  cr=$(node -e 'const m = /run `([^`]*gotchas[.]py --for-paths[^`]*)`/.exec(JSON.parse(process.argv[1])); if (m) process.stdout.write(m[1])' \
    "$(printf '%s\n' "$o" | sed -n 's/^promptjson:subjects://p')" 2>/dev/null)
  o6=$(run_gh35_command "$G35" "$c6")
  or=$(run_gh35_command "$G35" "${cr//"<paths>"/fixture.sh}")
  has    "GH35 the step-6 output reads its invariants at the run's base" "$o6" "# invariants are read at ${GH35_B:0:12}"
  has    "GH35 ...itemises the ruling the pass added" "$o6" "- [ ] NEW/CHANGED invariant inv-build"
  has    "GH35 ...and holds the base's ruling alone by design" "$o6" $'# by design — 1 invariant(s) this selection touches\n- inv-base — '
  hasnt_ "GH35 ...with the pass's ruling not by design there" "$o6" "- inv-build — "
  has    "GH35 the resolver's output reads at the same base" "$or" "# invariants are read at ${GH35_B:0:12}"
  GH35_COMMIT='{"committed":true,"sha":"'$CSHA'","why":"","specs":[{"id":"A-tBFix-1","path":"'$CPATH'"}],"summary":"ok","checklist":'"$(node -e 'process.stdout.write(JSON.stringify(process.argv[1]))' "$o6")"'}'
  GH35_SUBJ='"subjects":{"subjects":[{"path":"'$CPATH'","blob":"'$B40'","tree":"'$B40'","rev":1}],"checklist":'"$(node -e 'process.stdout.write(JSON.stringify(process.argv[1]))' "$or")"',"checklistPaths":["fixture.sh"]}'
  o=$(run_pathless "$GH35_ARGS" "$P_SPEC" "$GH35_COMMIT" "$GH35_SUBJ")
  w=$(printf '%s\n' "$o" | grep '^wargs:')
  has    "GH35 the audit's merged checklist carries the moved ruling as an item" "$w" "NEW/CHANGED invariant inv-build"
  has    "GH35 ...under a by-design head of 0" "$w" '# by design — 0 invariant(s) this selection touches"'
  hasnt_ "GH35 ...with the pass's ruling never by design" "$w" "- inv-build — "
  hasnt_ "GH35 ...nor the base's, which the spec commit's block alone carried" "$w" "- inv-base — "
else
  n=$((n+1)); echo "FAIL GH35 the real-checker arm could not start: kit dir '$GKD', fixture '$G35' -- every arm it holds went UNRUN"; st=1
fi
# The omission arm: the first input's block holds three rulings, the first input itemises one of them
# and the second another, so the merged block is the third alone. RED with the name filter cut.
GH35_OSUBJ='"subjects":{"subjects":[{"path":"'$CPATH'","blob":"'$B40'","tree":"'$B40'","rev":1}],"checklist":"# r-head\n- [ ] NEW/CHANGED invariant inv-q — verify the ruling before treating it as by design\n      q\n# by design — 3 invariant(s) this selection touches\n- inv-keep — x → y (D-1)\n- inv-q — x → y (D-2)\n- inv-z — x → y (D-3)","checklistPaths":["a.sh"]}'
GH35_OCOMMIT='{"committed":true,"sha":"'$CSHA'","why":"","specs":[{"id":"A-tBFix-1","path":"'$CPATH'"}],"summary":"ok","checklist":"# c-head\n- [ ] NEW/CHANGED invariant inv-z — verify the ruling before treating it as by design\n      z\n# by design — 0 invariant(s) this selection touches"}'
o=$(run_pathless "$P_UNITS" "$P_SPEC" "$GH35_OCOMMIT" "$GH35_OSUBJ")
w=$(printf '%s\n' "$o" | grep '^wargs:')
has    "GH35 a ruling either input itemises is omitted: the block is the third alone" "$w" '# by design — 1 invariant(s) this selection touches\n- inv-keep — x → y (D-1)"'
hasnt_ "GH35 ...the first input's itemised ruling is not by design" "$w" "- inv-q — "
hasnt_ "GH35 ...nor the second input's" "$w" "- inv-z — "
has    "GH35 ...and both stay items" "$w" 'NEW/CHANGED invariant inv-q — verify the ruling before treating it as by design\n      q\n- [ ] NEW/CHANGED invariant inv-z'
# The prompt and log arms: a 40-hex `base` pins the spec commit's checker and the union's label, and
# the log names it; no `base`, or one of another shape, keeps `--for-diff` and, with the audit off,
# WARNS that the hand-out's checklist reads at the spec commit's parent; a pinned base off the audit
# route warns nothing. Every absence rides beside a positive read of the same run's prompt.
GH35_P=fedcba9876543210fedcba9876543210fedcba98
GH35_PIN="python ${PFX}${MT_KIT}/gotchas.py --for-paths --base $GH35_P \$(git diff --no-renames --name-only HEAD~1..HEAD)"   # gov:literal-python — an expected prompt string, never run
GH35_UNPIN="python ${PFX}${MT_KIT}/gotchas.py --for-diff HEAD~1..HEAD"   # gov:literal-python — an expected prompt string, never run
GH35_WARN="log:WARNING: the spec commit's checklist reads invariants at its parent"
build_gh35_args() { # base · units args -> those args with that base
  printf '%s' "$2" | sed 's#,"base":"'"$FIX_B"'"##; s#"slug":"tBFix",#"slug":"tBFix","base":"'"$1"'",#'
}
o=$(run_pathless "$(build_gh35_args "$GH35_P" "$P_UNITS")" "$P_SPEC" "$P_COMMIT" "$P_SUBJ")
has    "GH35 a pinned base reaches the spec commit's checker" "$(printf '%s\n' "$o" | grep '^prompt:commit:')" "$GH35_PIN"
has    "GH35 ...and the merged checklist's label line" "$(printf '%s\n' "$o" | grep '^wargs:')" "# the spec commit $CSHA — $GH35_PIN"'\n# c-head'
has    "GH35 ...and the log names the read point" "$o" "merged with the spec commit ${CSHA:0:12}'s --for-paths at base ${GH35_P:0:12} (its by-design block left out)"
for c in "none|$P_OFF" "origin/main|$(build_gh35_args origin/main "$P_OFF")"; do
  o=$(run_pathless "${c#*|}" "$P_SPEC" "$P_COMMIT" '')
  has    "GH35 audit off, base [${c%%|*}]: the spec commit keeps --for-diff" "$(printf '%s\n' "$o" | grep '^prompt:commit:')" "$GH35_UNPIN"
  has    "GH35 audit off, base [${c%%|*}]: ...and WARNS the hand-out reads at its parent" "$o" "$GH35_WARN"
done
o=$(run_pathless "$(build_gh35_args "$GH35_P" "$P_OFF")" "$P_SPEC" "$P_COMMIT" '')
has    "GH35 audit off, a pinned base: the spec commit's checker is pinned" "$(printf '%s\n' "$o" | grep '^prompt:commit:')" "$GH35_PIN"
hasnt_ "GH35 ...and no WARNING prints" "$o" "$GH35_WARN"

# ---- TOOL-aOrientedCast-4: A STAGE `roles` NAMES SPAWNS AS THAT CATALOGUE ROLE, its prompt stamped and
# ---- the craft its role carries left out; a stage it does not name is today's call byte for byte and
# ---- says so in the log. Three runs per side: an audited CONVERGED round, the same with no caller
# ---- `subjects` so the spec commit and the resolver spawn, and a NON-CONVERGENT round that disposes.
# ---- The untyped side is held to the CURRENT harness, never to one read out of a historical commit
# ---- (TOOL-aOrientedCast-15 S1: that oracle redded on every later legitimate prompt edit): a run with
# ---- no `roles` key prints the same prompts and result as one with `"roles":{}`, each untyped-only
# ---- span stands in the untyped output and each typed-only span is absent from it, so a typed `hasnt_`
# ---- and its untyped `has` twin cannot both pass by the text going missing. Every typed, refusal and
# ---- hand-back arm read RED against the harnesses before roles, which spawn every stage untyped and
# ---- tell the builder to edit its spec.
OC_ROLES='{"specWriter":"gov-spec-writer","committer":"gov-x","disposal":"gov-spec-writer","builder":"gov-builder","specFinder":"gov-reviewer","skeptic":"gov-skeptic","synthesis":"gov-synthesizer"}'
OC_NOB='{"specWriter":"gov-spec-writer","committer":"gov-x","disposal":"gov-spec-writer","specFinder":"gov-reviewer","skeptic":"gov-skeptic","synthesis":"gov-synthesizer"}'
OC_NOSUB=$(printf '%s' "$UNITS" | sed 's#"subjects":\[[^]]*\],##')
OC_A=("$UNITS" "$OC_NOSUB" "$UNITS")
review_out 0 >/dev/null; rec CONVERGED >/dev/null
OC_R=("$(returns CONVERGED 0)"
  "$(printf '{"spec-write":%s,"subjects":{"subjects":[{"path":"%s","blob":"%s","tree":"%s","rev":1}]},"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$CPATH" "$B40" "$B40" "$_review_out" "$_rec" "$DISPOSE_OK")"
  "$(returns NON-CONVERGENT 2)")
OC_EMPTY='s#"slug":"tBFix",#"slug":"tBFix","roles":{},#'
OC_TYPED='' OC_UNTYPED=''
for i in 0 1 2; do
  o=$(run_wf "${OC_A[$i]}" "${OC_R[$i]}")
  t=$(run_wf "$(printf '%s' "${OC_A[$i]}" | sed 's#"slug":"tBFix",#"slug":"tBFix","roles":'"$OC_ROLES"',#')" "${OC_R[$i]}")
  has    "OC4 AC1 run $i untyped: the harness returns" "$o" "RESULT "
  has    "OC4 AC2 run $i typed: the harness returns" "$t" "RESULT "
  hasnt_ "OC4 AC1 run $i untyped: no spawn carries a type nobody passed" "$(printf '%s\n' "$o" | grep '^type:')" "gov-"
  same "OC4 AC1 run $i untyped: every prompt equals the empty-roles run's, byte for byte" \
    "$(printf '%s\n' "$o" | grep '^promptjson:')" "$(run_wf "$(printf '%s' "${OC_A[$i]}" | sed "$OC_EMPTY")" "${OC_R[$i]}" | grep '^promptjson:')"
  [ "$i" = 0 ] && OC_T0="$t"
  OC_UNTYPED="$OC_UNTYPED$o
"; OC_TYPED="$OC_TYPED$t
"
done
same   "OC4 AC1 untyped: one log line per stage key says it is untyped" "$(printf '%s\n' "$o" | grep -c '^log:roles: [A-Za-z]* is untyped: no role was passed')" "7"
same   "OC4 AC1 untyped: no workflow call forwards roles" "$(printf '%s' "$OC_UNTYPED" | grep '^wfroles:' | sort -u)" "wfroles:-"
same   "OC4 AC2 typed: no spec: agent spawns under another type" "$(printf '%s' "$OC_TYPED" | grep '^type:spec-write:' | grep -vc ':gov-spec-writer$')" "0"
has    "OC4 AC2 typed: ...and the spec writers are typed" "$OC_TYPED" "type:spec-write:gov-spec-writer"
has    "OC4 AC2 typed: the spec commit spawns as its type" "$OC_TYPED" "type:commit:gov-x"
has    "OC4 AC2 typed: the disposal spawns as its type" "$OC_TYPED" "type:dispose:gov-spec-writer"
has    "OC4 AC2 typed: the resolver keeps today's spawn" "$OC_TYPED" "type:subjects:-"
has    "OC4 AC2 typed: the round recorder keeps today's spawn" "$OC_TYPED" "type:record:-"
OC_P=$(printf '%s' "$OC_TYPED" | grep '^prompt:spec-write:')
has    "OC4 AC2 typed: the spec prompt carries the stamp" "$OC_P" "\`This\` stage runs as the gov-spec-writer agent type: your role is your system prompt"
hasnt_ "OC4 AC2 typed: the spec prompt leaves out the criterion craft" "$OC_P" "stalls for hours"
hasnt_ "OC4 AC2 typed: ...and the no-code order" "$OC_P" "DO NOT WRITE PRODUCT CODE"
hasnt_ "OC4 AC2 typed: ...and the reuse craft" "$OC_P" "real probe rather than a claim"
has    "OC4 AC2 typed: the spec prompt keeps the order sentence, rejoined" "$OC_P" "Otherwise author it, and give its status header the \`order\` verb this roster names."
has    "OC4 AC2 typed: ...and the id sentence" "$OC_P" "Name every unit in"
has    "OC4 AC2 typed: the commit prompt carries its stamp" "$(printf '%s' "$OC_TYPED" | grep '^prompt:commit:')" "\`This\` stage runs as the gov-x agent type"
OC_P=$(printf '%s' "$OC_TYPED" | grep '^prompt:dispose:')
has    "OC4 AC2 typed: the disposal prompt carries its stamp" "$OC_P" "\`This\` stage runs as the gov-spec-writer agent type"
hasnt_ "OC4 AC2 typed: ...and leaves out the edge join's rationale" "$OC_P" "the whole reason that join exists"
has    "OC4 AC2 typed: ...and still asks for edges" "$OC_P" "Return in \`edges\` EVERY §3 edge bullet"
OC_P=$(printf '%s' "$OC_UNTYPED" | grep '^prompt:spec-write:')
has    "OC4 AC2 untyped: the spans stand in an untyped prompt" "$OC_P" "real probe rather than a claim"
has    "OC4 AC1 untyped: the spec prompt keeps the criterion craft" "$OC_P" "stalls for hours"
has    "OC4 AC1 untyped: ...and the no-code order" "$OC_P" "DO NOT WRITE PRODUCT CODE"
has    "OC4 AC1 untyped: the disposal prompt keeps the edge join's rationale" "$(printf '%s' "$OC_UNTYPED" | grep '^prompt:dispose:')" "the whole reason that join exists"
hasnt_ "OC4 AC1 untyped: no prompt carries a role stamp" "$(printf '%s' "$OC_UNTYPED" | grep '^prompt:')" "stage runs as the"
same   "OC4 AC2 typed: the audit forwards its three review roles" "$(printf '%s' "$OC_TYPED" | grep '^wfroles:' | sort -u)" 'wfroles:{"skeptic":"gov-skeptic","specFinder":"gov-reviewer","synthesis":"gov-synthesizer"}'
has    "OC4 AC2 typed: ...beside workerType none" "$(printf '%s' "$OC_TYPED" | grep '^wargs:' | head -1)" '"workerType":"none"'
has    "OC4 AC2 typed: the builder type travels to the child" "$(printf '%s\n' "$OC_T0" | grep '^RESULT')" '"roles":{"builder":"gov-builder"}'
has    "OC4 AC2 typed: the log names each typed stage" "$OC_T0" "log:roles: specWriter spawns as the gov-spec-writer agent type"
# TOOL-dBoundRoles-13 AC5 - where the builder travels, `facts` varies per unit and `cutFacts` names its cut;
# with no builder role neither appears. Against the template with both conditionals cut, the typed rows red.
has    "BR13 AC5 typed: dispatch names facts among the per-unit fields" "$(printf '%s\n' "$OC_T0" | grep '^RESULT')" '"perUnit":["unitId","specPath","briefPath","facts"]'
has    "BR13 AC5 typed: ...and cutFacts names the cut" "$(printf '%s\n' "$OC_T0" | grep '^RESULT')" "/handoff.py facts --build tBFix --unit <unitId> --input prompt=<briefPath> --input spec=<specPath>"
# TOOL-aPunctualBrief-3: `facts` is refused until the unit's brief row is committed, so the unattended cut orders
# `--brief` and the records commit ahead of it, for a unit `startGroup` never names too. RED-first: against the text
# that named `--dispatch` alone.
case "$OC_T0" in *'"cutFacts":"'*) pb3_cf=${OC_T0#*'"cutFacts":"'}; pb3_cf=${pb3_cf%%'"'*} ;; *) pb3_cf="(no cutFacts)" ;; esac
pb3_v=$pb3_cf
case "$pb3_cf" in *' --brief tBFix --unit <unitId> --path <briefPath>`'*'records commit ending `Pass: none`'*'/handoff.py facts --build '*) pb3_v=ordered ;; esac
same   "PB3 typed: cutFacts orders --brief and its records commit ahead of the cut" "$pb3_v" "ordered"
# TOOL-aPunctualBrief-1: an attended run has no run-state file, so its cut names neither recording verb. The first row
# holds the key present, or the two absences would pass on a hand-out that carries no cut. RED-first: against the
# render with `cutFacts`'s mode test taken out.
o=$(run_wf "${A_UNITS/'"slug":"tBFix",'/'"slug":"tBFix","roles":'"$OC_ROLES"','}" "$(returns CONVERGED 0)")
case "$o" in *'"cutFacts":"'*) pb3_cf=${o#*'"cutFacts":"'}; pb3_cf=${pb3_cf%%'"'*} ;; *) pb3_cf="(no cutFacts)" ;; esac
has    "PB1 attended, typed: cutFacts names the cut" "$pb3_cf" "/handoff.py facts --build tBFix"
hasnt_ "PB1 attended, typed: ...and orders no --brief" "$pb3_cf" "--brief"
hasnt_ "PB1 attended, typed: ...and no --dispatch" "$pb3_cf" "--dispatch"
o=$(run_wf "$(printf '%s' "$UNITS" | sed 's#"slug":"tBFix",#"slug":"tBFix","roles":'"$OC_NOB"',#')" "$(returns CONVERGED 0)")
hasnt_ "OC4 AC2 no builder role: dispatch.args carries no roles key" "$(printf '%s\n' "$o" | grep '^RESULT')" '"roles"'
hasnt_ "BR13 AC5 no builder role: ...and dispatch names no facts cut" "$(printf '%s\n' "$o" | grep '^RESULT')" '"cutFacts"'
# TOOL-dFreeFlow-2 AC6 - where the builder travels the hand-out names the key's read in `readDivergence`, and
# with no builder role it carries no such key; the build skill names the read too. Against the template
# with its conditional dropped, the typed row reds.
has    "FF2 AC6 typed: dispatch.readDivergence names the read" "$(printf '%s\n' "$OC_T0" | grep '^RESULT')" 'policy.py get build.divergence` in the foreground and pass the value it prints as every call'"'"'s `divergence`'
has    "FF2 AC6 typed: ...under its own key" "$(printf '%s\n' "$OC_T0" | grep '^RESULT')" '"readDivergence":"Before the first unit'
hasnt_ "FF2 AC6 no builder role: ...and dispatch carries no readDivergence" "$(printf '%s\n' "$o" | grep '^RESULT')" '"readDivergence"'
# TOOL-dFurnishedOrders-19 S8 - and the rows fields' cut, `cutRows`, on the same condition.
has    "FO19 AC9 typed: dispatch.cutRows names the rows fields' cut" "$(printf '%s\n' "$OC_T0" | grep '^RESULT')" '/handoff.py return-schema --role gov-builder --part rows` in the foreground'
hasnt_ "FO19 AC9 no builder role: ...and dispatch carries no cutRows" "$(printf '%s\n' "$o" | grep '^RESULT')" '"cutRows"'
same   "FF2 AC6 the build skill names build.divergence" "$(grep -c 'build.divergence' "$ROOT/.claude/skills/build/SKILL.md" 2>/dev/null | awk '{ print ($1 >= 1) ? "y" : "n" }')" "y"
o=$(run_wf "${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","roles":{"specWriter":"gov-spec-writer"},'}" "$(returns CONVERGED 0)")
same   "OC4 AC2 no audit role: the audit forwards no roles" "$(printf '%s\n' "$o" | grep '^wfroles:')" "wfroles:-"
# AC3 - a malformed or misspelt role refuses by name in either harness, before any spawn.
for v in '[]' '"gov-x"' '{"specwriter":"gov-x"}' '{"disposal":"bad name"}' '{"committer":"none"}' 'null'; do
  o=$(run_wf "$(printf '%s' "$UNITS" | sed 's#"slug":"tBFix",#"slug":"tBFix","roles":'"$v"',#')" '{}')
  has    "OC4 AC3 the build harness REFUSES roles $v" "$o" "THROW unattended-build: \`roles"
  hasnt_ "OC4 AC3 ...before any spawn for $v" "$o" "agent:"
done
printf -v OC_CHILD "$CHILD_ARGS" unattended
for v in '{"specWriter":"gov-x"}' '{"builder":"x y"}' '{"builder":"none"}'; do
  o=$(run_wf "$(printf '%s' "$OC_CHILD" | sed 's#"slug":"tBFix",#"slug":"tBFix","roles":'"$v"',#')" '{}' "$C")
  has    "OC4 AC3 the unit harness REFUSES roles $v" "$o" "THROW unattended-unit: \`roles"
  hasnt_ "OC4 AC3 ...before any spawn for $v" "$o" "agent:"
done
_wfu=${OC_CHILD/'"slug":"tBFix",'/'"slug":"tBFix","roles":{"specWriter":"gov-x"},'}; has    "OC4 AC3 the unit harness names the misspelt key" "$(run_wf "$_wfu" '{}' "$C")" "specWriter"
# AC1/AC4 - the child: untyped is base byte for byte and says so; typed is stamped and hands back.
for m in unattended attended; do
  o=$(run_wf "$(printf "$CHILD_ARGS" $m)" '{}' "$C")
  has  "OC4 AC1 child $m untyped: the log says its builder is untyped" "$o" "log:unit A-tBFix-1: builder is untyped"
  same "OC4 AC1 child $m untyped: its spawn carries no type" "$(printf '%s\n' "$o" | grep '^type:')" "type:build:-"
  same "OC4 AC1 child $m untyped: its prompt equals the empty-roles run's, byte for byte" \
    "$(printf '%s\n' "$o" | grep '^promptjson:')" "$(run_wf "$(printf "$CHILD_ARGS" $m | sed "$OC_EMPTY")" '{}' "$C" | grep '^promptjson:')"
  has    "OC4 AC1 child $m untyped: it is told to change its spec first" "$o" "CHANGE THE SPEC FIRST"
  has    "aLightenedLoop-4 AC3 child $m untyped: it checks its spec can be built first" "$o" "check that the spec can be built as written"
  hasnt_ "OC4 AC1 child $m untyped: ...and not to hand a divergence back" "$o" "a why that opens DIVERGENCE:"
  hasnt_ "OC4 AC1 child $m untyped: ...nor the typed close" "$o" "its status header included"
  hasnt_ "OC4 AC1 child $m untyped: ...nor a role stamp" "$(printf '%s\n' "$o" | grep '^prompt:')" "stage runs as the"
done
# TOOL-dBoundRoles-13 S6 - a typed child carries `facts`, the list `handoff.py facts` prints for its brief b1
# and its spec s1; every typed child arm below passes it. TOOL-dFreeFlow-2 S2 - and `divergence`, which a
# typed call requires: `hand-back`, under which the prompt and options are the base's these arms read.
OC_FACTS='"divergence":"hand-back","facts":[{"name":"input:prompt","key":"record:b1@0123456789ab","class":"claimed","text":"The brief line."},{"name":"input:spec","key":"record:s1@abcdef012345","class":"claimed","text":"The spec line."}],'
OC_CT=${OC_CHILD/'"slug":"tBFix",'/'"slug":"tBFix","roles":{"builder":"gov-builder"},'"$OC_FACTS"}
o=$(run_wf "$OC_CT" '{}' "$C")
same   "OC4 AC4 the typed child spawns as gov-builder" "$(printf '%s\n' "$o" | grep '^type:')" "type:build:gov-builder"
has    "OC4 AC4 ...stamped" "$o" "\`This\` stage runs as the gov-builder agent type"
has    "OC4 AC4 ...handing a divergence back" "$o" "a why that opens DIVERGENCE:"
has    "OC4 AC4 ...with the typed close" "$o" "its status header included"
hasnt_ "OC4 AC4 ...and never told to edit its spec" "$o" "CHANGE THE SPEC FIRST"
hasnt_ "OC4 AC4 ...nor handed the untyped close" "$o" "Where the unit should be WONTDO"
hasnt_ "aLightenedLoop-4 AC3 ...and its prompt leaves the feasibility check to the role" "$o" "check that the spec can be built as written"
o=$(run_wf "$OC_CT" '{"build":{"committed":false,"sha":"","why":"DIVERGENCE: §4 names a verb the code lacks","summary":"s"}}' "$C")
has    "OC4 AC4 a DIVERGENCE: why returns diverged true" "$o" '"diverged":true'
o=$(run_wf "$OC_CT" '{"build":{"committed":false,"sha":"","why":"tests red","summary":"s"}}' "$C")
has    "OC4 AC4 any other why returns diverged false" "$o" '"diverged":false'
# ---- TOOL-dBoundRoles-13 AC5: THE TYPED CHILD IS HANDED ITS BRIEF AND SPEC AS CONTENT. A typed call with
# ---- no `facts` throws naming the key and the cut; with them the prompt carries the spec's own line under
# ---- its fact line and no `the SPEC at` clause; a `facts` cut from another spec throws naming both paths.
# ---- Against the child with its facts step cut out, the two throw rows read a spawn and the prompt row
# ---- reads `the SPEC at`. An untyped call with none is the OC4 AC1 rows above, byte for byte.
_br13=${OC_CHILD/'"slug":"tBFix",'/'"slug":"tBFix","roles":{"builder":"gov-builder"},'}; o=$(run_wf "$_br13" '{}' "$C")
has    "BR13 AC5 a typed child with no facts throws naming facts" "$o" 'THROW unattended-unit: args must carry `facts`'
has    "BR13 AC5 ...and names the cut that makes them" "$o" 'handoff.py facts --build tBFix --unit A-tBFix-1 --input prompt=b1 --input spec=s1'
hasnt_ "BR13 AC5 ...before any spawn" "$o" "agent:"
o=$(run_wf "$OC_CT" '{}' "$C"); _p=$(printf '%s\n' "$o" | grep '^prompt:')
has    "BR13 AC5 with facts the prompt carries the spec's own line" "$_p" "The spec line."
has    "BR13 AC5 ...under its fact line" "$_p" '<!-- gov:fact key=record:s1@abcdef012345 class=claimed -->'
hasnt_ "BR13 AC5 ...and no clause handing the spec by path" "$_p" "the SPEC at"
o=$(run_wf "${OC_CT/'"specPath":"s1"'/'"specPath":"s9"'}" '{}' "$C")
has    "BR13 AC5 a facts cut from another spec throws naming both specs" "$o" "the spec s1, and this call names the brief b1 and the spec s9"
hasnt_ "BR13 AC5 ...before any spawn" "$o" "agent:"
# ---- TOOL-dFreeFlow-2 AC2-AC5: `divergence` SELECTS THE TYPED BUILDER'S RULE. Under proceed-recorded the
# ---- prompt orders the record-and-build rule and not the hand-back; under hand-back it carries the hand-back
# ---- and no record order, and its schema asks for no `deviations` (the byte comparison with blob 763faf6e went
# ---- when TOOL-dFurnishedOrders-4 retired the `checklist` key that blob requires); a typed call with no
# ---- value, an unknown value and an untyped call with one each throw before any spawn; and the return's
# ---- `deviations` holds only the unit's own record paths in its own build. Against the typed branch with
# ---- the base sentence restored, AC2's hand-back row reds; each refusal cut, its AC4 rows; the shape test
# ---- cut, AC5's foreign rows. WHAT IT DOES NOT CHECK: whether a builder records every mismatch it meets.
FF2_PR=${OC_CT/'"specPath":"s1"'/'"specPath":"mem/builds/tBFix/spec/s1.md"'}
FF2_PR=${FF2_PR/'record:s1@'/'record:mem/builds/tBFix/spec/s1.md@'}
FF2_PR=${FF2_PR/'"divergence":"hand-back"'/'"divergence":"proceed-recorded"'}
o=$(run_wf "$FF2_PR" '{}' "$C"); _p=$(printf '%s\n' "$o" | grep '^prompt:')
for _n in 'one entry of `deviations` in the pass file' '`departs`' '`before`' '`after`' '`evidence`' '`risk`' 'A-tBFix-1@rev-N'; do
  has  "FF2 AC2 proceed-recorded: the typed prompt carries $_n" "$_p" "$_n"
done
hasnt_ "FF2 AC2 ...and no record door to call by hand (TOOL-aStraightErrand-1 AC9)" "$_p" "gov_record.py new deviation"
has    "FF2 AC2 ...and the closing command writes the message" "$_p" "Your role's closing command writes the commit message"
has    "FF2 AC2 ...and is joined by the same line, with no notice awaited" "$_p" "your role's closing command is joined by running the same line again"
hasnt_ "FF2 AC2 ...and not the hand-back sentence" "$_p" "The caller has the spec revised by the spec-writer role and dispatches this unit again"
has    "FF2 AC2 ...and the log names the value" "$o" "log:unit A-tBFix-1: divergence proceed-recorded — build.divergence"
# TOOL-aLighterUnit-4 AC5 — no prompt orders the status change the write guard refuses: untyped in both modes, and
# typed under each value of `divergence`. RED on the BASE harness.
_lu4h=$(run_wf "$OC_CT" '{}' "$C"); _lu4r=$o
for m in childU childA _lu4h _lu4r; do
  has "LU4 AC5 $m: the main loop closes the unit" "${!m}" 'the main loop sets it to CLOSED'
  for _n in 'THAT SAME COMMIT' 'loop counter' 'only in its status header'; do
    hasnt_ "LU4 AC5 $m: ...and the prompt holds no '$_n'" "${!m}" "$_n"
  done
done
# The opening the verbs guide and the build Skill route on: an untyped builder's drop, and never a stop of the run.
has "LU4 M3 the untyped builder names a unit to drop by WONTDO:" "$childU" 'with a `why` that opens `WONTDO:`'
# ...and the second closing review's H1: that route is closed to a unit that answers a finding, in each text that
# carries it. Each is read from its `WONTDO:` opening to the words that end the route, line wraps joined.
lu4_v=$(sed -n '/that opens `WONTDO:`/,/Any other `committed:false` stops/p' "$ch39_v" | tr -s ' \n' ' ')
lu4_s=$(sed -n '/that opens `WONTDO:`/,/stop and bring the `why`/p' "$ROOT/${ROLES_DIR}/SKILL.template.md" | tr -s ' \n' ' ')
lu4_x='The route is closed to a unit promoted from a review finding, added for a closing-review BLOCKER or reopened for a fix pass: '
has "LU4 H1 the untyped prompt closes the route to a unit that answers a finding" "$childU" "that opens \`WONTDO:\` and gives the reason. ${lu4_x}there, and where you cannot tell which kind yours is, the \`why\` is the plain reason"
has "LU4 H1 ...and so does the verbs guide" "$lu4_v" "${lu4_x}its return is any other \`committed:false\`, and its spec keeps its status."
has "LU4 H1 ...and so does the build Skill" "$lu4_s" "${lu4_x}its spec keeps its status. There, and on any other \`committed: false\`, stop and bring the \`why\`"
_p=$(run_wf "$OC_CT" '{}' "$C" | grep '^prompt:')
has    "FF2 AC3 hand-back: the typed prompt carries the hand-back sentence" "$_p" "The caller has the spec revised by the spec-writer role and dispatches this unit again"
hasnt_ "FF2 AC3 ...and orders no deviation record" "$_p" "one entry of \`deviations\` in the pass file"
# the schema reached through the strict double: a return lacking `deviations` survives under hand-back
_ff2r='{"build":{"committed":true,"sha":"abc1234","why":"","summary":"s"}}'
has    "FF2 AC3 ...and a return lacking \`deviations\` passes the hand-back schema" \
  "$(RUN_WF_SCHEMA=strict run_wf "$OC_CT" "$_ff2r" "$C" | grep '^RESULT')" '"committed":true,"sha":"abc1234"'
_ff2pb='"slug":"tBFix","passBase":"abc1234","writes":"P1",'
# a trace's prompt, one prompt line each, without the worktree's own lines, the write-set rule's and the bare tokens
read_outside_write_rule() { grep '^promptjson:' | sed 's/\\n/\n/g' | grep ' ' | grep -vE '^(THIS PASS BUILDS|Run every shell command|The main loop declared|Write a path outside|Where a path you need|Record what you were handed|bash drv)'; }
same   "FF2 AC3 ...and passBase moves no line but the worktree's and the write-set rule's" \
  "$(run_wf "${OC_CT/'"slug":"tBFix",'/$_ff2pb}" '{}' "$C" | read_outside_write_rule)" "$(run_wf "$OC_CT" '{}' "$C" | read_outside_write_rule)"
# TOOL-dFreeFlow-14 AC15 - the passBase paragraph's proceed-recorded value, the row the hand-back one above
# lacked a twin of: the prompt admits the unit's own deviation records under the fixture build's build/
# folder. RED with the ternary collapsed to the hand-back text.
_p=$(run_wf "${FF2_PR/'"slug":"tBFix",'/$_ff2pb}" '{}' "$C" | grep '^prompt:')
has    "FF14 AC15 proceed-recorded with passBase: the prompt admits the unit's own deviation records" "$_p" \
  "This unit's own deviation records, \`mem/builds/tBFix/build/<date>-build-A-tBFix-1-deviation-<n>.md\`, need no declaration."
# TOOL-aCountedHours-38 AC7 - in a tree of its own no commit check runs, so both worktree prompts name the
# run-state file whose rows say what other units hold, and neither hands every undeclared path back.
has    "CH38 AC7 proceed-recorded with passBase: the prompt reads the holders off the build's run-state file" "$_p" "\`mem/builds/tBFix/RUN.md\` in this tree"
hasnt_ "CH38 AC7 ...and no longer hands every undeclared path back" "$_p" "Write no path outside it"
_p=$(run_wf "${FF2_PR/'"divergence":"proceed-recorded"'/$'"divergence":"hand-back","passBase":"abc1234","writes":"P1"'}" '{}' "$C" | grep '^prompt:')
has    "CH38 AC7 hand-back with passBase: the prompt reads the holders off the same file" "$_p" "\`mem/builds/tBFix/RUN.md\` in this tree"
hasnt_ "CH38 AC7 ...and names no deviation record as undeclared" "$_p" "need no declaration."
# TOOL-dFreeFlow-14 AC16 - ONE BUILD FOLDER: a spec path opening at `builds/`, with no memory-root prefix, is read
# inside its build folder as the record prefix reads it, so the fold is ordered over that folder. RED with
# `buildDir` derived from `indexOf('/builds/')`, under which no fold is returned and the log says the path lies
# under no builds/tBFix/ folder.
_ff14r=${FF2_PR//'mem/builds/tBFix/spec/s1.md'/'builds/tBFix/spec/s1.md'}
o=$(run_wf "$_ff14r" '{"build":{"committed":true,"sha":"abc1234","why":"","summary":"s"}}' "$C")
has    "FF14 AC16 a root-level spec path folds over builds/tBFix/" "$(printf '%s\n' "$o" | grep '^RESULT')" \
  "':(glob)builds/tBFix/build/*-build-A-tBFix-1-deviation-*.md'"
has    "FF14 AC16 ...and the log says the fold is ordered" "$o" 'log:unit A-tBFix-1: fold: ordered'
o=$(run_wf "${OC_CT/'"divergence":"hand-back",'/}" '{}' "$C")
has    "FF2 AC4 a typed call with no divergence throws naming the read that fills it" "$o" 'THROW unattended-unit: args must carry `divergence` where `roles.builder` travels: the value `policy.py get build.divergence`'
hasnt_ "FF2 AC4 ...before any spawn" "$o" "agent:"
o=$(run_wf "${OC_CT/'"divergence":"hand-back"'/'"divergence":"later"'}" '{}' "$C")
has    "FF2 AC4 divergence later throws naming the two values" "$o" 'THROW unattended-unit: args `divergence` must be proceed-recorded or hand-back'
hasnt_ "FF2 AC4 ...before any spawn" "$o" "agent:"
o=$(run_wf "${OC_CHILD/'"slug":"tBFix",'/'"slug":"tBFix","divergence":"hand-back",'}" '{}' "$C")
has    "FF2 AC4 an untyped call carrying divergence throws" "$o" 'THROW unattended-unit: args carry `divergence` "hand-back" and no `roles.builder`'
hasnt_ "FF2 AC4 ...before any spawn" "$o" "agent:"
# The fourth refusal (spec section 4): under proceed-recorded a specPath outside builds/<slug>/spec/ names no record
# folder. OC_CT's specPath is `s1`; against the refusal cut, the call spawns with an unshaped record prefix.
o=$(run_wf "${OC_CT/'"divergence":"hand-back"'/'"divergence":"proceed-recorded"'}" '{}' "$C")
has    "FF2 S2 proceed-recorded with a specPath outside builds/<slug>/spec/ throws" "$o" 'THROW unattended-unit: under divergence proceed-recorded the `specPath` must lie under builds/tBFix/spec/'
hasnt_ "FF2 S2 ...before any spawn" "$o" "agent:"
_ff2own='mem/builds/tBFix/build/2026-12-14-build-A-tBFix-1-deviation-1.md'
o=$(run_wf "$FF2_PR" '{"build":{"committed":true,"sha":"abc1234","why":"","summary":"s","deviations":["'"$_ff2own"'"]}}' "$C")
has    "FF2 AC5 the unit's own record reaches the return" "$(printf '%s\n' "$o" | grep '^RESULT')" '"deviations":["'"$_ff2own"'"]'
for _l in '"mem/builds/tBFix/build/2026-12-14-build-A-tBFix-2-deviation-1.md"' \
  '"mem/builds/oth/build/2026-12-14-build-A-tBFix-1-deviation-1.md"' '"'"$_ff2own"'\nrm -rf /"'; do
  o=$(run_wf "$FF2_PR" '{"build":{"committed":true,"sha":"abc1234","why":"","summary":"s","deviations":['"$_l"']}}' "$C")
  has  "FF2 AC5 a foreign list returns no path: $_l" "$(printf '%s\n' "$o" | grep '^RESULT')" '"deviations":[]'
  has  "FF2 AC5 ...and the log names the raw list: $_l" "$o" "log:unit A-tBFix-1: deviations refused"
done
o=$(run_wf "$OC_CT" '{"build":{"committed":true,"sha":"abc1234","why":"","summary":"s","deviations":["x"]}}' "$C")
hasnt_ "FF2 AC5 hand-back: the return carries no deviations key" "$(printf '%s\n' "$o" | grep '^RESULT')" '"deviations"'
# ---- TOOL-dBoundRoles-92 AC5: A HANDED TEXT DECIDES NO ALLOWANCE. The roles kit's `facts` cuts a brief holding
# ---- `## Task`, `### allowance` and a four-backtick run, the typed child assembles its prompt over that list,
# ---- and the write gate's own transcript reader reads the prompt: no entry and no deny. With the fence call cut
# ---- from `print_input_facts` the first two rows red, the handed entry returned; the third is the reader's
# ---- control, the same prompt over the text with its fence lines dropped. WHAT IT DOES NOT CHECK: a facts list an
# ---- older roles kit printed, which the harness still hands as it stands.
DBR92=$(mktemp -d); git init -q "$DBR92"; printf 'MEMORY_ROOT=mem\n' > "$DBR92/.memory-tree.conf"
# TOOL-dFreeFlow-4: the cut's subject is the brief's copied text, so the tree commits `roles.handoff-inputs = "content"`
# on `main`, the landed revision `policy.py get` reads in a tree with no remote; under the key's default, `reference`,
# `facts` hands each file as one reference line and no `## Task` of the brief reaches the prompt.
mkdir -p "$DBR92/.governance" && printf '%s\n' 'roles.handoff-inputs = "content"' > "$DBR92/.governance/policy.toml"
( unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE; cd "$DBR92" && git symbolic-ref HEAD refs/heads/main && git add .governance/policy.toml \
  && git -c user.name=fx -c user.email=fx@fx commit -q --no-verify -m policy ) >/dev/null 2>&1
mkdir -p "$DBR92/mem/builds/tBFix/prompts" "$DBR92/mem/builds/tBFix/spec" "$DBR92/sess/subagents"
printf '%s\n' 'The brief.' '' '## Task' '' '### allowance' '' '- handed/' '' '````' 'x' '````' > "$DBR92/mem/builds/tBFix/prompts/b.md"
printf '%s\n' '# A-tBFix-1' '' 'The spec line.' > "$DBR92/mem/builds/tBFix/spec/s.md"
_fx=$(cd "$DBR92" && "$_rkd_py" -B "$ROOT/${ROLES_DIR}/handoff.py" facts --build tBFix --unit A-tBFix-1 \
  --input prompt=mem/builds/tBFix/prompts/b.md --input spec=mem/builds/tBFix/spec/s.md 2>&1)
same   "DBR92 AC5 each facts text opens and closes with one backtick run longer than any it holds" "$(node -e '
  let f; try { f = JSON.parse(process.argv[1]) } catch { console.log("no JSON: " + process.argv[1]); process.exit() }
  console.log(f.length + " " + f.every(({ text }) => {
    const l = text.split("\n"), bar = l[0]
    const runs = (l.slice(1, -1).join("\n").match(/`+/g) || []).map((x) => x.length)
    return /^`{3,}$/.test(bar) && l[l.length - 1] === bar && runs.every((x) => x < bar.length)
  }))' "$_fx")" "2 true"
# read_handed_allowance <facts JSON> — what the write gate's reader makes of the prompt the child assembles.
read_handed_allowance() {
  local a p
  a=$(node -e 'const a = JSON.parse(process.argv[1]); Object.assign(a, { roles: { builder: "gov-builder" }, divergence: "hand-back", facts: JSON.parse(process.argv[2]), briefPath: "mem/builds/tBFix/prompts/b.md", specPath: "mem/builds/tBFix/spec/s.md" }); console.log(JSON.stringify(a))' "$OC_CHILD" "$1" 2>&1)
  p=$(run_wf "$a" '{}' "$C" | sed -n 's/^promptjson:build://p')
  printf '{"type":"user","message":{"role":"user","content":%s}}\n' "${p:-null}" > "$DBR92/sess/subagents/agent-a1.jsonl"
  (cd "$DBR92" && node -e 'const r = require(process.argv[1]).readWorkOrderAllowance({ transcript_path: require("path").resolve("sess.jsonl"), agent_id: "a1" })
    console.log(r.deny ? "deny" : r.entries ? "entries " + r.entries.join(",") : "none · " + r.why.replace(/^.* holds /, "holds "))' "$ROOT/${HOOKS_DIR}/scratch-guard.js" 2>&1)
}
same   "DBR92 AC5 the write gate reads no allowance off the prompt the child assembles" "$(read_handed_allowance "$_fx")" "none · holds no ## Task section outside a fence"
same   "DBR92 AC5 ...and reads the handed entry where the texts carry no fence" "$(read_handed_allowance "$(node -e 'console.log(JSON.stringify(JSON.parse(process.argv[1]).map((f) => ({ ...f, text: f.text.split("\n").slice(1, -1).join("\n") }))))' "$_fx" 2>&1)")" "entries handed/"
rm -rf "$DBR92"
# AC7 - a roled audit's deferral promises no reuse its judges never wrote; an untyped one's is unchanged.
# The double carries `blockers: null` as the review harness's every deferred return does (the DP arms'
# fixture above): without it the harness's returned-nothing refusal reads it as a dead sub-workflow.
printf -v OC_DEF '{"spec-write":%s,"workflow":{"exit":"deferred-platform","pending":["find:a"],"blockers":null,"durable":%%s,"key":"k"}}' "$SPEC_C"
o=$(run_wf "$(printf '%s' "$UNITS" | sed 's#"slug":"tBFix",#"slug":"tBFix","roles":'"$OC_ROLES"',#')" "$(printf "$OC_DEF" false)")
has    "OC4 AC7 a roled deferral exits deferred-platform" "$o" '"exit":"deferred-platform"'
has    "OC4 AC7 ...and says every judge is dispatched again" "$o" "dispatches every judge again"
hasnt_ "OC4 AC7 ...and promises no reuse" "$o" "reuses every lens"
o=$(run_wf "$UNITS" "$(printf "$OC_DEF" true)" | grep '^RESULT')
has    "OC4 AC7 an untyped durable deferral promises the reuse" "$o" "reuses every lens"
same   "OC4 AC7 ...and returns what the empty-roles run returns, byte for byte" \
  "$o" "$(run_wf "$(printf '%s' "$UNITS" | sed "$OC_EMPTY")" "$(printf "$OC_DEF" true)" | grep '^RESULT')"

# ---- TOOL-aOrientedCast-10: A STAGE `efforts` NAMES SPAWNS AT THAT REASONING EFFORT, independent of
# ---- `roles`; the audit's three review keys travel to the review call and `builder` in dispatch.args.
# ---- Every arm reads RED against the parent harnesses, which read no `efforts`: no refusal fires, no
# ---- spawn carries an `effort` option, nothing is forwarded and no `effort ` line is logged. The same
# ---- three runs as the roles block above, so every stage this harness spawns is reached.
OC10_EFF='{"specWriter":"xhigh","committer":"low","disposal":"xhigh","builder":"high","skeptic":"medium","specFinder":"medium","synthesis":"medium"}'
OC10_ALL=''
for i in 0 1 2; do
  t=$(run_wf "$(printf '%s' "${OC_A[$i]}" | sed 's#"slug":"tBFix",#"slug":"tBFix","efforts":'"$OC10_EFF"',#')" "${OC_R[$i]}")
  has    "OC10 AC6 run $i: the harness returns under efforts" "$t" "RESULT "
  [ "$i" = 0 ] && OC10_T0="$t"
  OC10_ALL="$OC10_ALL$t
"
done
has    "OC10 AC6 the spec writers spawn at their level" "$OC10_ALL" "effort:spec-write:xhigh"
has    "OC10 AC6 the spec commit spawns at its level" "$OC10_ALL" "effort:commit:low"
has    "OC10 AC6 the disposal spawns at its level" "$OC10_ALL" "effort:dispose:xhigh"
hasnt_ "OC10 AC6 the resolver and the round recorder carry no level" "$(printf '%s' "$OC10_ALL" | grep -E '^effort:(subjects|record):')" "effort:"
has    "OC10 AC6 the audit forwards its three review levels" "$OC10_T0" 'wfefforts:{"skeptic":"medium","specFinder":"medium","synthesis":"medium"}'
has    "OC10 AC6 the builder level travels to the child, alone" "$(printf '%s\n' "$OC10_T0" | grep '^RESULT')" '"efforts":{"builder":"high"}'
has    "OC10 AC6 the log names each stage's level and source" "$OC10_T0" "log:effort specWriter: xhigh — efforts.specWriter"
_wfu=${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","efforts":{"skeptic":"medium"},'}; o=$(run_wf "$_wfu" "$(returns CONVERGED 0)")
has    "OC10 AC6 a skeptic level alone reaches the review call" "$o" 'wfefforts:{"skeptic":"medium"}'
hasnt_ "OC10 AC6 ...and dispatch.args carries no efforts" "$(printf '%s\n' "$o" | grep '^RESULT')" '"efforts"'
has    "OC10 AC6 ...and the log says the builder runs at its type's level" "$o" "log:effort builder: the agent type's own, else the session's — no efforts.builder"
o=$(run_wf "$UNITS" "$(returns CONVERGED 0)")
hasnt_ "OC10 AC6 absent: no spawn carries a level and nothing is forwarded" "$(printf '%s\n' "$o" | grep -E '^(effort|wfefforts):')" ":"
for v in '[]' '{"finder":"high"}' '{"skeptic":"High"}' 'null'; do
  o=$(run_wf "$(printf '%s' "$UNITS" | sed 's#"slug":"tBFix",#"slug":"tBFix","efforts":'"$v"',#')" '{}')
  has    "OC10 AC6 the build harness REFUSES efforts $v" "$o" "THROW unattended-build: \`efforts\`"
  hasnt_ "OC10 AC6 ...before any spawn for $v" "$o" "agent:"
done
_wfu=${OC_CHILD/'"slug":"tBFix",'/'"slug":"tBFix","efforts":{"builder":"max"},'}; o=$(run_wf "$_wfu" '{}' "$C")
same   "OC10 AC6 the unit harness spawns its builder at its level" "$(printf '%s\n' "$o" | grep '^effort:')" "effort:build:max"
has    "OC10 AC6 ...and logs it" "$o" "log:effort builder: max — efforts.builder"
_wfu=${OC_CHILD/'"slug":"tBFix",'/'"slug":"tBFix","roles":{"builder":"gov-builder"},"efforts":{"builder":"high"},'"$OC_FACTS"}; o=$(run_wf "$_wfu" '{}' "$C")
same   "OC10 AC6 a typed builder takes its level too" "$(printf '%s\n' "$o" | grep -E '^(type|effort):')" "type:build:gov-builder
effort:build:high"
for v in '[]' '{"finder":"high"}' '{"builder":"High"}'; do
  o=$(run_wf "$(printf '%s' "$OC_CHILD" | sed 's#"slug":"tBFix",#"slug":"tBFix","efforts":'"$v"',#')" '{}' "$C")
  has    "OC10 AC6 the unit harness REFUSES efforts $v" "$o" "THROW unattended-unit: \`efforts\`"
  hasnt_ "OC10 AC6 ...before any spawn for $v" "$o" "agent:"
done

# TOOL-dFurnishedOrders-19 AC9 - THE UNIT HARNESS UNDER `returnRows`, the object `handoff.py return-schema --part rows`
# prints, typed here: the schema the builder is spawned under requires both rows fields and carries each handed id, and the
# two reach the return; a value with no `establishes` array is refused before any spawn; absent, the schema carries neither
# and the log says so; and a return the schema refuses, null under the strict double, spawns no second builder. RED with
# `addUpstreamSchema` returning `schema` as it stands. WHAT IT DOES NOT CHECK: that the object typed here is the one the
# roles kit prints, which its own suite's arm 62 holds, nor that the live runtime evaluates `contains`.
FO19_ROWS='{"establishes":{"type":"array","items":{"type":"string"}},"upstream":{"type":"array","maxItems":2,"items":{"properties":{"id":{"enum":["x#1","x#2"]}}}}}'
FO19_RET='{"build":{"committed":true,"sha":"abcdef1","why":"","summary":"s","establishes":["a · seam · t"],"upstream":[{"id":"x#1","answer":"used","reason":"r"},{"id":"x#2","answer":"used","reason":"r"}]}}'
_wfu=${OC_CHILD/'"slug":"tBFix",'/'"slug":"tBFix","returnRows":'"$FO19_ROWS,"}
o=$(RUN_WF_SCHEMA=strict run_wf "$_wfu" "$FO19_RET" "$C")
same   "FO19 AC9 with returnRows the builder's schema requires both rows fields and carries each id" "$(printf '%s\n' "$o" | grep '^rows:')" "rows:build:committed,sha,why,summary,establishes,upstream:x#1,x#2"
has    "FO19 AC9 ...and both reach the return" "$(printf '%s\n' "$o" | grep '^RESULT')" '"establishes":["a · seam · t"],"upstream":[{"id":"x#1"'
has    "FO19 AC9 ...and the log names the fields" "$o" 'log:unit A-tBFix-1: rows fields `establishes`, `upstream` required of the return'
o=$(RUN_WF_SCHEMA=strict run_wf "$_wfu" '{"build":{"committed":true,"sha":"abcdef1","why":"","summary":"s"}}' "$C")
_fo19=$'\n'$o; _fo19n=${_fo19//$'\n'agent:/}
same   "FO19 AC9 a return the schema refuses spawns one builder" "$(( (${#_fo19} - ${#_fo19n}) / 7 ))" 1
has    "FO19 AC9 ...and reads committed false" "$(printf '%s\n' "$o" | grep '^RESULT')" '"committed":false'
o=$(run_wf "${OC_CHILD/'"slug":"tBFix",'/'"slug":"tBFix","returnRows":{"x":1},'}" '{}' "$C")
has    "FO19 AC9 a returnRows with no establishes array throws naming it" "$o" 'THROW unattended-unit: `returnRows` must be the object'
hasnt_ "FO19 AC9 ...before any spawn" "$o" "agent:"
o=$(RUN_WF_SCHEMA=strict run_wf "$OC_CHILD" "$FO19_RET" "$C")
hasnt_ "FO19 AC9 absent: the schema and the return carry no rows field" "$(printf '%s\n' "$o" | grep -E '^(rows:|RESULT)')" 'establishes'
has    "FO19 AC9 ...and the log says so" "$o" 'log:unit A-tBFix-1: no rows field added: no returnRows was passed'
# TOOL-dFurnishedOrders-30 S9 - THE ROWS READ IN-SCRIPT, whatever the runtime's validator enforces: a return doubling a
# handed row keeps its commit, loses both rows fields and names the fault, one builder spawned; a well-formed one passes;
# a schema keyword the script does not evaluate throws before any spawn. RED with `rowsRefused` set to [], which hands the
# doubled rows on, and with the `checkRowsSchema` call dropped from `addUpstreamSchema`, which spawns under `oneOf`.
FO30_ROWS='{"establishes":{"type":"array","items":{"type":"string"}},"upstream":{"type":"array","maxItems":2,"items":{"type":"object","required":["id"],"properties":{"id":{"enum":["x#1","x#2"]}}},"allOf":[{"contains":{"properties":{"id":{"const":"x#1"}}}},{"contains":{"properties":{"id":{"const":"x#2"}}}}]}}'
_wfu=${OC_CHILD/'"slug":"tBFix",'/'"slug":"tBFix","returnRows":'"$FO30_ROWS,"}
o=$(run_wf "$_wfu" "${FO19_RET/'"id":"x#2"'/'"id":"x#1"'}" "$C")
same   "FO30 AC7 a doubled row spawns one builder" "$(grep -c '^agent:' <<< "$o")" "1"
has    "FO30 AC7 ...and keeps the commit" "$(printf '%s\n' "$o" | grep '^RESULT')" '"committed":true,"sha":"abcdef1"'
has    "FO30 AC7 ...naming the field and the keyword" "$(printf '%s\n' "$o" | grep '^RESULT')" '"rowsRefused":["upstream · contains"]'
same   "FO30 AC7 ...and neither rows field reaches the return" "$(printf '%s\n' "$o" | grep '^RESULT' | grep -cE '"(establishes|upstream)":')" "0"
has    "FO30 AC7 ...and the log names the fault" "$o" 'log:unit A-tBFix-1: rows refused, both fields left out of the return: upstream · contains'
o=$(run_wf "$_wfu" "$FO19_RET" "$C")
has    "FO30 AC7 a well-formed return's rows reach the return" "$(printf '%s\n' "$o" | grep '^RESULT')" '"establishes":["a · seam · t"],"upstream":[{"id":"x#1"'
hasnt_ "FO30 AC7 ...with no rowsRefused" "$(printf '%s\n' "$o" | grep '^RESULT')" 'rowsRefused'
o=$(run_wf "${_wfu/'"maxItems":2'/'"oneOf":[]'}" "$FO19_RET" "$C")
has    "FO30 AC7 a schema keyword it does not evaluate throws naming it" "$o" 'THROW unattended-unit: `returnRows` carries the schema keyword `oneOf`'
hasnt_ "FO30 AC7 ...before any spawn" "$o" "agent:"

# ==== TOOL-dBoundRoles-5, amended by TOOL-dBoundRoles-90 — ONLY A STAGE THAT READS IS RE-RUN ====
# A stage whose effect may have landed before it returned nothing is spawned ONCE whatever `retries` says:
# the round record, the spec commit, the disposal and the unit harness's builder, each answering
# `__wroteThenNull` and then a good return nobody may take. The subject resolver, which reads, is spawned
# again. Against any of those calls put back in the re-run helper, or a marked loop back around the
# builder's, its count row reds. `-1`, `"3"`, 5 (one above ATTEMPTS.length - 1), 1.5 and null are refused
# by the parent before any spawn, and the parent forwards a passed count to the audit's review call and
# never in `dispatch.args`. WHAT IT DOES NOT CHECK: a stage inside a fan, which keeps its direct call and
# is never re-run; the review harness's own refusal, which its own suite reads.
DBR90_ARGS=${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","retries":2,'}
review_out 0 >/dev/null
o=$(run_wf "$DBR90_ARGS" "$(printf '{"spec-write":%s,"workflow":%s,"record":{"__seq":[{"__wroteThenNull":"review"},{"token":"CONVERGED","exitCode":0}]},"dispose":%s}' "$SPEC_C" "$_review_out" "$DISPOSE_OK")")
same   "DBR90 AC1 the round record is spawned once" "$(printf '%s\n' "$o" | grep -c '^agent:record')" "1"
same   "DBR90 AC1 ...and wrote its row once" "$(printf '%s\n' "$o" | grep -c '^wrote:review$')" "1"
has    "DBR90 AC1 ...and the run stops on the unrecorded round" "$(printf '%s\n' "$o" | grep '^THROW')" "the round was not recorded"
o=$(run_wf "${OFF_UNITS/'"slug":"tBFix",'/'"slug":"tBFix","retries":2,'}" "$(printf '{"spec-write":%s,"commit":{"__seq":[{"__wroteThenNull":"commit"},%s]}}' "$SPEC_OK" "$COMMIT_OK")")
same   "DBR90 AC2 the spec commit is spawned once" "$(printf '%s\n' "$o" | grep -c '^agent:commit$')" "1"
has    "DBR90 AC2 ...and the run stops on the empty return" "$(printf '%s\n' "$o" | grep '^THROW')" "the spec commit stage returned nothing"
o=$(run_wf "$DBR90_ARGS" "$(returns NON-CONVERGENT 1 '{"__seq":[{"__wroteThenNull":"dispose"},{"disposed":true,"standing":[],"promoted":1,"folded":0,"promotedIds":["A-tBFix-p"],"edges":[],"placements":[{"unit":"A-tBFix-p","repairs":"A-tBFix-3","order":3}],"summary":"ok"}]}')")
same   "DBR90 AC3 the disposal is spawned once" "$(printf '%s\n' "$o" | grep -c '^agent:dispose$')" "1"
has    "DBR90 AC3 ...and the note names the empty return" "$(printf '%s\n' "$o" | grep '^RESULT' | sed 's/.*"note":"//')" "the disposal stage returned nothing at all"
o=$(run_wf "${OC_CHILD/'"slug":"tBFix",'/'"slug":"tBFix","retries":2,'}" '{"build":{"__seq":[{"__wroteThenNull":"commit"},{"committed":true,"sha":"abc1234","why":"","summary":"s"}]}}' "$C")
same   "DBR90 AC5 the builder is spawned once" "$(printf '%s\n' "$o" | grep -c '^agent:build$')" "1"
same   "DBR90 AC5 ...and wrote once" "$(printf '%s\n' "$o" | grep -c '^wrote:commit$')" "1"
has    "DBR90 AC5 ...and takes the dead-agent path" "$(printf '%s\n' "$o" | grep '^RESULT')" '"committed":false,"sha":""'
o=$(run_wf "${EL5_NOSUBJ/'"slug":"tBFix",'/'"slug":"tBFix","retries":2,'}" "$(build_el5_res '{"__seq":[null,{"subjects":[{"path":"s2","blob":"'"$B40"'","tree":"'"$B40"'","rev":1}]}]}')")
same   "DBR90 AC4 the subject resolver, which reads, is spawned again" "$(printf '%s\n' "$o" | grep -c '^agent:subjects$')" "2"
has    "DBR90 AC4 ...and the retries line names it" "$o" "log:retries: 2 — the subject resolver"
# S5 - THE STATIC CHECK, over the template on stdin and the stages declared as arguments. It takes the text of each
# re-run call alone, names its stage, through the constant's declaration where the label is a kept one, and grades
# for a write that text, a constant prompt's declaration and slots, and every `harness.` unit those name, read from
# the PROMPTS region (TOOL-dRedeemedHarness-6). The stages found are compared with the declared set both ways, so a
# source holding no call reds rather than reading clean. IT GRADES TEXT: a write ordered in other words passes the
# word list, and so does one in a value it does not follow, a slot constant's own constants or an inline prompt's
# slot constants, which is why a newly wrapped stage reds by name too.
DBR90_JS='
  const declared = process.argv.slice(1)
  const src = require("fs").readFileSync(0, "utf8")
  const OPEN = "await runWithRetries("
  // the text from `at`, just past an opening parenthesis, to the one that closes it; quotes and comments are skipped
  const readCall = (at) => {
    let depth = 1, quote = "", i = at
    for (; i < src.length && depth; i++) {
      const c = src[i]
      if (quote) { if (c === "\\") i++; else if (c === quote) quote = "" }
      else if (c === "/" && src[i + 1] === "/") while (i + 1 < src.length && src[i + 1] !== "\n") i++
      else if ("\x27\"`".includes(c)) quote = c
      else if ("([{".includes(c)) depth++
      else if (")]}".includes(c)) depth--
    }
    return src.slice(at, i)
  }
  // the declaration of a constant, up to the next statement at its own indent, or "" for a name none declares
  const readConst = (name) => {
    const m = new RegExp("^( *)const " + name + " = ", "m").exec(src)
    if (!m) return ""
    const rest = src.slice(m.index + m[0].length)
    const end = rest.search(new RegExp("\\n" + m[1] + "(?![ })\\]])"))
    return end < 0 ? rest : rest.slice(0, end)
  }
  const readUnit = (id) => {
    const m = new RegExp("\"" + id.replace(/\./g, "\\.") + "\": \\{\\s*\"text\": (\"(?:[^\"\\\\]|\\\\.)*\")").exec(src)
    return m ? JSON.parse(m[1]) : ""
  }
  const words = [["DRIVER", /\bDRIVER\b|\{driver\}/], ["commitBlock", /\bcommitBlock\b/],
    ["git write", /\bgit (?:add|commit|push|merge)(?![\w-])/], ["--write", /--write(?![\w-])/]]
  const found = []
  for (let at = src.indexOf(OPEN); at >= 0; at = src.indexOf(OPEN, at + 1)) {
    const call = readCall(at + OPEN.length)
    const kept = /renderKeptLabel\((\w+)/.exec(call)
    const label = /renderAgentLabel\(([^)]*)\)/.exec(kept ? readConst(kept[1]) : call)
    const stage = label ? (label[1].match(/\x27[^\x27]*\x27/g) || ["unlabelled"]).pop().split("\x27").join("") : "unlabelled"
    const lines = [call], prompt = /^\s*(\w+),/.exec(call)
    if (prompt) {
      lines.push(readConst(prompt[1]))
      for (const m of lines[1].matchAll(/: (\w+)(?=[,\s}])/g)) if (m[1] !== "GROUND") lines.push(readConst(m[1]))
    }
    for (const m of lines.join("\n").matchAll(/\x27(harness\.[\w.-]+)\x27/g)) lines.push(readUnit(m[1]))
    for (const [name, re] of words) if (re.test(lines.join("\n"))) console.log(stage + " is re-run and names " + name)
    found.push(stage)
  }
  for (const s of found) if (!declared.includes(s)) console.log(s + " is re-run and not declared")
  for (const s of declared) if (!found.includes(s)) console.log(s + " is declared and not re-run")
'
same   "DBR90 AC4 the build template re-runs its declared reading stage alone" "$(node -e "$DBR90_JS" subjects < "$HERE/unattended-build.template.js" 2>&1)" ""
same   "DBR90 AC4 ...and the review template its three" "$(node -e "$DBR90_JS" resume:checklist resume:probe synth < "$HERE/tier2-review.template.js" 2>&1)" ""
same   "DBR90 AC4 a record wrapped again is named" "$(sed '/keptRecord !== undefined/s/: await agent($/: await runWithRetries(/' "$HERE/unattended-build.template.js" | node -e "$DBR90_JS" subjects 2>&1)" "record is re-run and names DRIVER
record is re-run and not declared"
same   "DBR90 AC4 a write ordered in a re-run stage's prompt unit is named" "$(sed '/"harness.unattended-build.subjects-rest": {/,/"text":/s/"text": "/&git commit /' "$HERE/unattended-build.template.js" | node -e "$DBR90_JS" subjects 2>&1)" "subjects is re-run and names git write"
same   "DBR90 AC4 an unwrapped resolver is named missing" "$(sed 's/const res = await runWithRetries(/const res = await agent(/' "$HERE/unattended-build.template.js" | node -e "$DBR90_JS" subjects 2>&1)" "subjects is declared and not re-run"
same   "DBR90 AC4 a source holding no call is not clean" "$(node -e "$DBR90_JS" subjects < "$C" 2>&1)" "subjects is declared and not re-run"
same   "DBR90 AC4 the unit harness holds no re-run" "$(grep -cE 'runWithRetries|gov:sequential-agents' "$C")" "0"
same   "DBR90 AC4 ...over a pattern the build harness answers" "$(grep -qE 'runWithRetries' "$F" && grep -qE 'gov:sequential-agents' "$F" && echo live)" "live"
for v in '-1' '"3"' '5' '1.5' 'null'; do
  o=$(run_wf "${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","retries":'"$v"','}" '{}')
  has    "DBR5 AC7 the build harness REFUSES retries $v" "$o" "THROW unattended-build: \`retries\`"
  hasnt_ "DBR5 AC7 ...before any spawn for $v" "$o" "agent:"
done
o=$(run_wf "$DBR90_ARGS" "$(returns CONVERGED 0)")
has    "DBR5 S6 the audit's review call carries retries" "$(printf '%s\n' "$o" | grep '^wargs:')" '"retries":2'
d=$(printf '%s\n' "$o" | grep '^RESULT ' | sed 's/.*"dispatch"://')
has    "DBR90 AC6 the hand-out carries dispatch.args" "$d" '"args":{"repo":"/tmp/r"'
hasnt_ "DBR90 AC6 ...and no retries in it" "$d" '"retries"'
o=$(run_wf "$UNITS" "$(returns CONVERGED 0)")
hasnt_ "DBR5 S6 absent: nothing forwards retries" "$(printf '%s\n' "$o" | grep -E '^(wargs|RESULT)')" '"retries"'

# ================================================== TOOL-aOrientedCast-27 — LABELS AND THE RUN'S IDENTITY
# Every agent's whole label is `<slug> · <scope> · <stage>`, read off the runner's `label:` line, each
# counted so an absent spawn reds. AC6: a spec writer names every unit of its group, the commit its
# `specs` scope, and the audit's three agents their round. Against the writer's scope staged to its
# group's first unit id, the first count reds; against a label staged back to its old spelling, all do.
o=$(run_wf "$OFF_UNITS" '{"spec-write":{"authored":["A-tBFix-1","A-tBFix-2","A-tBFix-3"],"alreadyPresent":[],"refused":[],"summary":"s"},"commit":{"committed":true,"sha":"'$CSHA'","why":"","specs":[{"id":"A-tBFix-1","path":"'$GH33_SF'/2026-10-13-spec-A-tBFix-1.md"},{"id":"A-tBFix-2","path":"'$GH33_SF'/2026-10-13-spec-A-tBFix-2.md"},{"id":"A-tBFix-3","path":"'$GH33_SF'/2026-10-13-spec-A-tBFix-3.md"}],"summary":"ok"}}')
same   "OC27 AC6 the order-1 writer names both its units" "$(printf '%s\n' "$o" | grep -c '^label:tBFix · A-tBFix-1 A-tBFix-2 · spec-write$')" "1"
same   "OC27 AC6 the order-2 writer names its one unit" "$(printf '%s\n' "$o" | grep -c '^label:tBFix · A-tBFix-3 · spec-write$')" "1"
same   "OC27 AC6 the spec commit is scoped to the specs" "$(printf '%s\n' "$o" | grep -c '^label:tBFix · specs · commit$')" "1"
OC27_NS=$(printf '%s' "$UNITS" | sed 's#"subjects":\[[^]]*\],##')
OC27_DISP='{"disposed":true,"standing":[],"promoted":1,"folded":0,"promotedIds":["A-tBFix-p"],"edges":[],"placements":[{"unit":"A-tBFix-p","repairs":"A-tBFix-3","order":3}],"summary":"ok"}'
review_out 1 >/dev/null; rec NON-CONVERGENT >/dev/null
o=$(run_wf "$OC27_NS" "$(printf '{"spec-write":%s,"subjects":{"subjects":[{"path":"%s","blob":"%s","tree":"%s","rev":1}]},"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$CPATH" "$B40" "$B40" "$_review_out" "$_rec" "$OC27_DISP")")
same   "OC27 AC6 the subject resolver names its round" "$(printf '%s\n' "$o" | grep -c '^label:tBFix · audit round 1 · subjects$')" "1"
same   "OC27 AC6 the round recorder names its round" "$(printf '%s\n' "$o" | grep -c '^label:tBFix · audit round 1 · record$')" "1"
same   "OC27 AC6 the disposal names the round it disposes" "$(printf '%s\n' "$o" | grep -c '^label:tBFix · audit round 1 · dispose$')" "1"
# AC7 and AC14: the unit harness's one label and its identity, the same string, in either mode: the
# first log line, ahead of the phase, and the first key of the return. Against the label staged back to
# `unit:` and its id, the first reds; against `log(identity)` moved below the builder line, the second;
# against `identity` moved last in the return, the third.
for m in unattended attended; do
  o=$(run_wf "$(printf "$CHILD_ARGS" $m)" '{}' "$C")
  same   "OC27 AC7 $m: the builder's one label names the slug, the unit and build" "$(printf '%s\n' "$o" | grep '^label:')" "label:tBFix · A-tBFix-1 · build"
  same   "OC27 AC14 $m: the identity is the first log line, ahead of the phase" "$(printf '%s\n' "$o" | grep -m1 -E '^(log|phase):')" "log:tBFix · A-tBFix-1 · build"
  has    "OC27 AC14 $m: ...and the return leads with it" "$(printf '%s\n' "$o" | grep '^RESULT ')" 'RESULT {"identity":"tBFix · A-tBFix-1 · build",'
done
# AC15: the build harness's identity names its mode, round and stages, ahead of the `roles:` lines and
# the first phase, and leads the deferred, the attended and the audit-OFF return alike.
OC27_ID='tBFix · unattended round 1 · spec, audit, disposal, hand-out'
o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s}' "$SPEC_OK" "$DEF")")
same   "OC27 AC15 the identity is the first log line, ahead of every roles line and the phase" "$(printf '%s\n' "$o" | grep -m1 -E '^(log|phase):')" "log:$OC27_ID"
has    "OC27 AC15 ...and the deferred return leads with it" "$(printf '%s\n' "$o" | grep '^RESULT ')" "RESULT {\"identity\":\"$OC27_ID\","
printf -v _wfj '{"spec-write":{"authored":[],"alreadyPresent":["A-tBFix-1"],"refused":[],"summary":"s"},"workflow":%s}' "$DEF"; o=$(run_wf "$A_UNITS" "$_wfj")
same   "OC27 AC15 attended: the identity names the mode" "$(printf '%s\n' "$o" | grep -m1 -E '^(log|phase):')" "log:tBFix · attended round 1 · spec, audit, disposal, hand-out"
has    "OC27 AC15 attended: ...and the return leads with it" "$(printf '%s\n' "$o" | grep '^RESULT ')" 'RESULT {"identity":"tBFix · attended round 1 · spec, audit, disposal, hand-out",'
o=$(run_wf "$OFF_UNITS" "$(printf '{"spec-write":%s}' "$SPEC_C")")
same   "OC27 AC15 audit OFF: the identity names no audit stage" "$(printf '%s\n' "$o" | grep -m1 -E '^(log|phase):')" "log:tBFix · unattended round 1 · spec, hand-out"
has    "OC27 AC15 audit OFF: ...and the hand-out leads with it" "$(printf '%s\n' "$o" | grep '^RESULT ')" 'RESULT {"identity":"tBFix · unattended round 1 · spec, hand-out",'

# ================================================== TOOL-dFoldedAudit-3 — THE DISPOSAL STAGE DISPOSES BY NATURE
# Every run is strict, so a schema that loses `dispositions` loses it here, and the review double
# carries the callee's `confirmedFindings`, which rule 5 joins by raw id. The staged break of each arm,
# observed RED at the close and not by the pass that wrote it:
#   AC1            the `d.folded !== 0` arm left ungated, which refuses the fold
#   AC2 and AC4    `deriveDispositionFault` stubbed to return '', which hands the roster out
#   AC3            the record prompt's retry sentence restored, which records before the stage
#   AC5            the floor reading `au.highs`, which refuses AC1
#   AC6 to AC8     the `disposal` branch inverted, which folds under `promote-all`
FA3_NAT=${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","disposal":"by-nature",'}
# TOOL-dFoldedAudit-4's frozen join reads the `planState` of every unit a by-nature return names.
FA3_NAT=${FA3_NAT//'"briefPath":'/'"planState":"READY","briefPath":'}
FA3_ALL=${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","disposal":"promote-all",'}
FA3_BAD=${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","disposal":"fold",'}
FA3_L7='{"id":7,"severity":"HIGH","nature":"local","specs":["A-tBFix-1"],"unit":"A-tBFix-1","rev":2}'
FA3_L8='{"id":8,"severity":"MEDIUM","nature":"local","specs":["A-tBFix-2"],"unit":"A-tBFix-2","rev":2}'
FA3_L99='{"id":99,"severity":"HIGH","nature":"local","specs":["A-tBFix-2"],"unit":"A-tBFix-2","rev":2}'
FA3_B3='{"id":3,"severity":"BLOCKER","nature":"local","specs":["A-tBFix-1"],"unit":"A-tBFix-1","rev":2}'
FA3_N7='{"id":7,"severity":"HIGH","nature":"new-mechanism","specs":["A-tBFix-4"],"unit":"A-tBFix-4","rev":1}'
FA3_N8='{"id":8,"severity":"MEDIUM","nature":"new-mechanism","specs":["A-tBFix-5"],"unit":"A-tBFix-5","rev":1}'
FA3_N9='{"id":9,"severity":"MEDIUM","nature":"new-mechanism","specs":["A-tBFix-5"],"unit":"A-tBFix-5","rev":1}'
FA3_P4='{"unit":"A-tBFix-4","repairs":"none","order":3}'
FA3_P5='{"unit":"A-tBFix-5","repairs":"none","order":3}'
FA3_HELD='{"terminalExit":true,"exitState":"BOUNDED"}'
# The callee's `addresses`, which TOOL-dFoldedAudit-5's row 17 holds each BLOCKER's and HIGH's entry to.
FA3_A7='[{"ids":[7],"severity":"HIGH","specs":["A-tBFix-1"]}]'
FA3_A7N='[{"ids":[7],"severity":"HIGH","specs":["A-tBFix-4"]}]'
FA3_A3='[{"ids":[3],"severity":"BLOCKER","specs":["A-tBFix-1"]}]'
# `review_out` with the callee's confirmed ids, left in `_fa3_review`: blockers · confirmed · highs · ids ·
# addresses, which reads `[]` when not given.
build_review_fa3() { review_out "$1" "$2" "$3" >/dev/null; _fa3_review="${_review_out%\}},\"confirmedFindings\":$4,\"addresses\":${5:-[]}}"; }
# The disposal double, left in `_fa3_d`: folded · promoted · promotedIds · placements · dispositions ·
# siblingEdits. The fifth is left out when not given, and the sixth reads `[]`, because `by-nature` owes it.
build_dispose_fa3() { printf -v _fa3_d '{"disposed":true,"standing":[],"folded":%s,"promoted":%s,"promotedIds":%s,"edges":[],"placements":%s,%s"siblingEdits":%s,"summary":"d"}' \
  "$1" "$2" "$3" "$4" "${5:+\"dispositions\":$5,}" "${6:-[]}"; }
# One strict run: args · the `record` double · the `record-exit` double, spelled first because the
# stub matches a label by prefix, so `record` would answer it.
run_strict_fa3() { local recexit='' runners; [ -z "${3:-}" ] || recexit="\"record-exit\":$3,"
  printf -v runners '{"spec-write":%s,"workflow":%s,%s"record":%s,"dispose":%s}' "$SPEC_OK" "$_fa3_review" "$recexit" "$2" "$_fa3_d"
  RUN_WF_SCHEMA=strict run_wf "$1" "$runners"; }
# A return the guard refuses: args · a name · the reason the trace must hold.
check_refused_fa3() { o=$(run_strict_fa3 "$1" "$_rec")
  has    "$2: disposal NOT done" "$o" "disposal: NOT done"
  has    "$2: an empty roster" "$o" '"roster":[]'
  has    "$2: a DEGRADED note" "$o" 'DEGRADED'
  hasnt_ "$2: no record agent ran" "$o" "agent:record"
  has    "$2: the reason" "$o" "$3"; }

# AC1: a local HIGH folds, and the row, the hand-out and the prompt all say so.
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7"; build_dispose_fa3 1 0 '[]' '[]' "[$FA3_L7]"; rec CONVERGED >/dev/null
o=$(run_strict_fa3 "$FA3_NAT" "$_rec")
has    "FA3 AC1 a local HIGH folds under by-nature" "$o" "disposal: done — promoted 0 · folded 1"
has    "FA3 AC1 ...the hand-out carries its entry" "$(printf '%s\n' "$o" | grep '^RESULT ')" "\"dispositions\":[$FA3_L7]"
has    "FA3 AC1 ...beside a non-empty roster" "$o" '"roster":[{'
has    "FA3 AC1 ...and the row counts the fold" "$(printf '%s\n' "$o" | grep '^prompt:record:')" "--highs 1 --minors 0 --folded 1 --promoted 0 --disposition fold"
has    "FA3 AC1 ...and the log names the rule" "$o" "disposing by nature, on CONVERGED too"
p=$(printf '%s\n' "$o" | grep '^prompt:dispose:')
for fa3 in 'BY NATURE, independent of severity' 'a section 9 line naming `r` and the finding id.' \
  'PROMOTE every NEW MECHANISM finding:' 'Each NEW MECHANISM `BLOCKER` or HIGH id is its own unit' \
  'PROMOTE every NEW MECHANISM MEDIUM and LOW too, BATCHED:' 'Return in `dispositions` one entry per finding per spec' \
  '`**Specs:**` line'; do
  has  "FA3 AC1 the by-nature prompt carries: $fa3" "$p" "$fa3"
done
hasnt_ "FA3 AC1 ...and no longer says nothing folds" "$p" "Nothing is folded"
# A declared round with nothing standing spawns no stage, so its zero counts ride the first call.
build_review_fa3 0 0 0 '[]'
o=$(run_strict_fa3 "$FA3_NAT" "$_rec")
p=$(printf '%s\n' "$o" | grep '^prompt:record:')
has    "FA3 S7 nothing stood: the row counts zero" "$p" "--blockers 0 --highs 0 --minors 0 --folded 0 --promoted 0"
hasnt_ "FA3 S7 ...with no disposition" "$p" "--disposition"
has    "FA3 S8 ...and a skip states the list empty" "$o" '"dispositions":[]'

# AC2: four returns with no target. AC4: three that hide a HIGH behind a return the sum alone passes.
build_review_fa3 0 1 1 '[{"id":7}]'
build_dispose_fa3 1 0 '[]' '[]' '[{"id":7,"severity":"HIGH","nature":"local","specs":[],"unit":"A-tBFix-1","rev":2}]'
check_refused_fa3 "$FA3_NAT" 'FA3 AC2 specs empty' 'names no spec'
build_dispose_fa3 1 0 '[]' '[]' '[{"id":7,"severity":"HIGH","nature":"local","specs":["A-tBFix-1"],"rev":2}]'
check_refused_fa3 "$FA3_NAT" 'FA3 AC2 unit absent' 'outside the {id, severity, nature, specs, unit, rev} shape'
build_dispose_fa3 1 0 '[]' '[]' '[{"id":7,"severity":"HIGH","nature":"local","specs":["A-tBFix-1"],"unit":"A-tBFix-1","rev":1}]'
check_refused_fa3 "$FA3_NAT" 'FA3 AC2 rev not bumped' 'a fold is a rev bump'
has    "FA3 S6 a held record's note spells the counted row" "$o" '--folded <folded> --promoted <promoted>'
build_dispose_fa3 1 0 '[]' '[]'
check_refused_fa3 "$FA3_NAT" 'FA3 AC2 dispositions absent' 'no `dispositions` list'
build_review_fa3 0 2 2 '[{"id":7},{"id":8}]'
build_dispose_fa3 2 0 '[]' '[]' "[$FA3_L7,$FA3_L8]"
check_refused_fa3 "$FA3_NAT" 'FA3 AC4 one HIGH graded MEDIUM' 'a grade cannot be lowered to hide a HIGH'
build_dispose_fa3 2 0 '[]' '[]' "[$FA3_L7]"
check_refused_fa3 "$FA3_NAT" 'FA3 AC4 folded 2 beside one entry' 'the integers and the list are one fact'
build_dispose_fa3 2 0 '[]' '[]' "[$FA3_L7,$FA3_L99]"
check_refused_fa3 "$FA3_NAT" 'FA3 AC4 one confirmed id unnamed' 'confirmed finding(s) 8 have no `dispositions` entry'

# AC3: a local BLOCKER at a BOUNDED exit. The driver's refusal is the probe, so the record waits for
# the stage and `verdict` holds the exit through it.
build_review_fa3 1 1 0 '[{"id":3}]' "$FA3_A3"; build_dispose_fa3 1 0 '[]' '[]' "[$FA3_B3]"; rec BOUNDED >/dev/null
o=$(run_strict_fa3 "$FA3_NAT" "$FA3_HELD" "$_rec")
same   "FA3 AC3 the stage precedes the record of the exit" "$(printf '%s\n' "$o" | grep -E '^agent:(record|dispose)')" "agent:record
agent:dispose
agent:record-exit"
has    "FA3 AC3 ...the hand-out holds the exit" "$(printf '%s\n' "$o" | grep '^RESULT ')" '"verdict":"BOUNDED"'
has    "FA3 AC3 ...and the row counts the fold" "$(printf '%s\n' "$o" | grep '^prompt:record-exit:')" "--blockers 1 --highs 0 --minors 0 --folded 1 --promoted 0 --disposition fold"
p=$(printf '%s\n' "$o" | grep '^prompt:record:')
has    "FA3 AC3 the first command is bare" "$p" "--blockers 1  Return"
has    "FA3 AC3 ...and it reports the exit" "$p" "Return terminalExit: true and exitState"
hasnt_ "FA3 AC3 ...rather than retrying before the counts exist" "$p" "run the SAME command once more"
rec CEILING >/dev/null; o=$(run_strict_fa3 "$FA3_NAT" "$FA3_HELD" "$_rec")
has    "FA3 AC3 a row at another exit throws by name" "$o" "THROW unattended-build: the driver recorded CEILING"
rec BOUNDED >/dev/null; o=$(run_strict_fa3 "$FA3_NAT" '{"terminalExit":true,"exitState":"DONE"}' "$_rec")
has    "FA3 AC3 a state word outside the three throws by name" "$o" 'reported a terminal exit in state "DONE"'
hasnt_ "FA3 AC3 ...before the stage" "$o" "agent:dispose"
_fa3_d=null; o=$(run_strict_fa3 "$FA3_NAT" "$FA3_HELD" "$_rec")
has    "FA3 S6 a dead stage leaves the exit unrecorded, its note spelling the row" "$o" '--verdict \"BLOCKED\" --blockers 1 --highs 0 --minors 0 --folded <folded> --promoted <promoted>'
hasnt_ "FA3 S6 ...with no record-exit agent" "$o" "agent:record-exit"

# AC5: the bounds count the new-mechanism entries. The HIGH takes its own unit and the minors batch.
build_review_fa3 0 3 1 '[{"id":7},{"id":8},{"id":9}]' "$FA3_A7N"; rec CONVERGED >/dev/null
build_dispose_fa3 0 3 '["A-tBFix-4","A-tBFix-5"]' "[$FA3_P4,$FA3_P5]" "[$FA3_N7,$FA3_N8,$FA3_N9]"
o=$(run_strict_fa3 "$FA3_NAT" "$_rec")
has    "FA3 AC5 one HIGH and a batch of two reconcile" "$o" "disposal: done — promoted 3 · folded 0"
has    "FA3 AC5 ...and the row derives promote" "$(printf '%s\n' "$o" | grep '^prompt:record:')" "--highs 1 --minors 2 --folded 0 --promoted 3 --disposition promote"
build_review_fa3 0 3 1 '[{"id":7},{"id":8},{"id":9}]' "${FA3_A7N//A-tBFix-4/A-tBFix-5}"
build_dispose_fa3 0 3 '["A-tBFix-5"]' "[$FA3_P5]" "[${FA3_N7//A-tBFix-4/A-tBFix-5},$FA3_N8,$FA3_N9]"
check_refused_fa3 "$FA3_NAT" 'FA3 AC5 the HIGH sharing the batch unit' '1 unit(s) for 0 blocker(s), 1 high(s) and 2 minor(s), below the floor of 2'
build_review_fa3 0 5 0 '[{"id":1},{"id":2},{"id":3},{"id":4},{"id":5}]'
fa3_i=''; fa3_p=''; fa3_e=''
for i in 1 2 3 4 5; do
  fa3_i="$fa3_i${fa3_i:+,}\"A-tBFix-5$i\""
  fa3_p="$fa3_p${fa3_p:+,}{\"unit\":\"A-tBFix-5$i\",\"repairs\":\"none\",\"order\":3}"
  fa3_e="$fa3_e${fa3_e:+,}{\"id\":$i,\"severity\":\"MEDIUM\",\"nature\":\"new-mechanism\",\"specs\":[\"A-tBFix-5$i\"],\"unit\":\"A-tBFix-5$i\",\"rev\":1}"
done
build_dispose_fa3 0 5 "[$fa3_i]" "[$fa3_p]" "[$fa3_e]"
check_refused_fa3 "$FA3_NAT" 'FA3 AC5 five minors in five units' '5 unit(s) where at most 2 fit'

# AC6: `promote-all` keeps today's rule and refuses a fold by name, whatever the entries say.
build_review_fa3 0 1 1 '[{"id":7}]'; build_dispose_fa3 1 0 '[]' '[]' "[$FA3_L7]"
o=$(run_strict_fa3 "$FA3_ALL" "$_rec")
has    "FA3 AC6 promote-all refuses a fold by name" "$o" "a spec audit's MEDIUM and LOW are PROMOTED"
has    "FA3 AC6 ...with an empty roster" "$o" '"roster":[]'
build_review_fa3 0 2 1 '[{"id":7},{"id":8}]' "$FA3_A7N"; build_dispose_fa3 0 2 '["A-tBFix-4","A-tBFix-5"]' "[$FA3_P4,$FA3_P5]" "[$FA3_N7,$FA3_N8]"
o=$(run_strict_fa3 "$FA3_ALL" "$_rec")
has    "FA3 AC6 every finding promoted: disposal done" "$o" "disposal: done — promoted 2 · folded 0"
has    "FA3 AC6 ...on the new row" "$(printf '%s\n' "$o" | grep '^prompt:record:')" "--highs 1 --minors 1 --folded 0 --promoted 2 --disposition promote"
p=$(printf '%s\n' "$o" | grep '^prompt:dispose:')
has    "FA3 AC6 ...the prompt stays by severity" "$p" "disposes BY SEVERITY"
has    "FA3 AC6 ...and still says nothing folds" "$p" "Nothing is folded: return \`folded\` as 0."
has    "FA3 AC6 ...plus the return sentence" "$p" "Return in \`dispositions\`"

# AC7: no `disposal` is today's path: no list is asked for, none is read, and the row is today's.
build_review_fa3 1 1 0 '[{"id":3}]'; build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]"; rec BOUNDED >/dev/null
o=$(run_strict_fa3 "$UNITS" "$_rec")
has    "FA3 AC7 undeclared: a return with no list is disposed" "$o" "disposal: done"
hasnt_ "FA3 AC7 ...and no prompt carries the new row" "$(printf '%s\n' "$o" | grep '^prompt:')" "--folded"
has    "FA3 AC7 ...the prompt is today's" "$(printf '%s\n' "$o" | grep '^prompt:dispose:')" "disposes BY SEVERITY"
has    "FA3 AC7 ...the retry is today's" "$(printf '%s\n' "$o" | grep '^prompt:record:')" "--disposition promote appended"

# AC8 and AC9: a value outside the pair refuses before any agent, and the render says the rule once.
o=$(run_wf "$FA3_BAD" '{}')
has    "FA3 AC8 a value outside the pair refuses by name" "$o" 'THROW unattended-build: `disposal` must be one of by-nature, promote-all'
hasnt_ "FA3 AC8 ...before any agent spawns" "$o" "agent:"
# TOOL-dWellOiledMachine-969 - the rule is the units of the by-nature host-line sections, one line each in PROMPTS
# (spec 968 R9), so the lines spelling it are exactly those sections, and at least one.
fa3_n=$(grep -c '"harness\.unattended-build\.dispose-[a-z]*-nature-[a-z]*": {' "$F")
same   "FA3 AC9 the render states the rule in its by-nature sections alone" "$(grep -c 'disposes a spec audit BY NATURE' "$F") $([ "$fa3_n" -ge 1 ] && echo floor)" "$fa3_n floor"

# ================================================== TOOL-dFoldedAudit-4 — A REPAIR EDITS ITS UNBUILT SIBLING
# The FA3 doubles, so every run is strict and a schema that loses `siblingEdits` loses it here. The staged
# break of each arm, observed RED at the close and not by the pass that wrote it:
#   AC1 and AC3    the `siblingEdits` rows cut from `deriveDispositionFault`, which hands the roster out
#   AC2 and AC4    the `DONE` prefix test changed to equality, which admits `DONE (THIN)`
FA4_E1='{"unit":"A-tBFix-1","rev":2}'
# FA3_NAT with A-tBFix-1 at the state given, left in `_fa4_args`; no argument drops its `planState`.
build_args_fa4() { local st="\"specPath\":\"s1\",${1:+\"planState\":\"$1\",}"
  _fa4_args=${FA3_NAT/'"specPath":"s1","planState":"READY",'/$st}; }

# AC1: one new-mechanism HIGH to its repair unit, and the sibling it rewrote at rev 2.
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7N"; rec CONVERGED >/dev/null
build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$FA3_N7]" "[$FA4_E1]"
o=$(run_strict_fa3 "$FA3_NAT" "$_rec")
has    "FA4 AC1 a sibling edit beside a repair unit is disposed" "$o" "disposal: done"
has    "FA4 AC1 ...the hand-out carries the list" "$(printf '%s\n' "$o" | grep '^RESULT ')" "\"siblingEdits\":[$FA4_E1]"
p=$(printf '%s\n' "$o" | grep '^prompt:dispose:')
for fa4 in "REWRITE THE SIBLING'S TEXT ITSELF" 'naming the repair unit and `r`' 'Do not state in the repair spec' \
  'a new unit built on top' '`siblingEdits: []` when you edited none' 'Every section 9 line this stage writes names `r`.'; do
  has  "FA4 AC1 the by-nature prompt carries: $fa4" "$p" "$fa4"
done
# S2: the same list on the DEGRADED return, and `promote-all` neither asks for one nor reads one.
build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$FA3_N7]" '[{"unit":"A-tBFix-1","rev":1}]'
o=$(run_strict_fa3 "$FA3_NAT" "$_rec")
has    "FA4 S2 the DEGRADED return carries what the stage said" "$(printf '%s\n' "$o" | grep '^RESULT ')" '"siblingEdits":[{"unit":"A-tBFix-1","rev":1}]'
build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$FA3_N7]" "[$FA4_E1]"
o=$(run_strict_fa3 "$FA3_ALL" "$_rec")
has    "FA4 S2 promote-all states the list empty" "$(printf '%s\n' "$o" | grep '^RESULT ')" '"siblingEdits":[]'
hasnt_ "FA4 S2 ...and its prompt carries no clause" "$(printf '%s\n' "$o" | grep '^prompt:dispose:')" "REWRITE THE SIBLING"

# AC3: the five malformed returns, each on the AC1 shape but for the one thing named.
build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$FA3_N7]"; _fa3_d=${_fa3_d/'"siblingEdits":[],'/}
check_refused_fa3 "$FA3_NAT" 'FA4 AC3 siblingEdits absent' 'no `siblingEdits` list'
build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$FA3_N7]" '[{"unit":"A-tBFix-1","rev":1}]'
check_refused_fa3 "$FA3_NAT" 'FA4 AC3 rev not above the rev the audit read' 'a sibling edit is a rev bump'
build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$FA3_N7]" '[{"unit":"A-tBFix-4","rev":2}]'
check_refused_fa3 "$FA3_NAT" 'FA4 AC3 naming the repair unit itself' 'outside this roster'
build_dispose_fa3 1 0 '[]' '[]' "[$FA3_L7]" "[$FA4_E1]"
check_refused_fa3 "$FA3_NAT" 'FA4 AC3 beside an empty promotedIds' 'a correction with no repair unit is a fold'
build_args_fa4; build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$FA3_N7]" "[$FA4_E1]"
check_refused_fa3 "$_fa4_args" 'FA4 AC3 naming a unit with no planState' 'carries no `planState`'

# AC2: a built sibling stays frozen, at the plain state and at the graded form `--plan` prints. The
# prompt spells `frozen` too, so each reason read here is the refusal's own and never the bare word.
build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$FA3_N7]" "[$FA4_E1]"
for fa4 in 'DONE' 'DONE (THIN)'; do
  build_args_fa4 "$fa4"
  check_refused_fa3 "$_fa4_args" "FA4 AC2 a sibling at $fa4" 'unit A-tBFix-1 is frozen'
done

# AC4: the same join over the other list, and the route the prompt names for it.
build_args_fa4 'DONE'; build_dispose_fa3 1 0 '[]' '[]' "[$FA3_L7]"
check_refused_fa3 "$_fa4_args" 'FA4 AC4 a fold into a built spec' 'unit A-tBFix-1 is frozen'
has    "FA4 AC4 ...and the prompt names the route" "$(printf '%s\n' "$o" | grep '^prompt:dispose:')" 'a new unit built on top'
build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$FA3_N7]"
o=$(run_strict_fa3 "$_fa4_args" "$_rec")
has    "FA4 AC4 the same finding promoted is disposed" "$o" "disposal: done"
hasnt_ "FA4 AC4 ...on a roster not refused" "$o" '"roster":[]'

# ================================================== TOOL-dFoldedAudit-5 — THE ROUND'S COMMAND AND THE ROUTE
# The FA3 doubles, so every run is strict. The staged break, observed RED at the close and not by the
# pass that wrote this: row 17 returning no reason, which lets the narrowed address through. The verdict
# lives in the driver, so nothing here reads a set: its arms are the driver suite's.
read_result_fa5() { printf '%s\n' "$o" | grep '^RESULT '; }
# AC11: a declared round hands out the one command that records it, and dispatches nothing yet.
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7"; build_dispose_fa3 1 0 '[]' '[]' "[$FA3_L7]"; rec CONVERGED >/dev/null
o=$(run_strict_fa3 "$FA3_NAT" "$_rec"); r=$(read_result_fa5)
for fa5 in '"chainRecord":"' '--record-round tBFix ' '--subject tBFix-spec-set-r1 ' '--audited \"A-tBFix-1 A-tBFix-2\" ' \
  '--blockers 0 --highs 1' '--finding 7/HIGH/local/A-tBFix-1/A-tBFix-1/2' 'RECORD this round: commit the disposal' \
  '--chain-verdict tBFix' 'CONTINUE: re-invoke this harness with round: 2, auditIds: the ids it names' \
  'STOP: dispatch the roster below in the order and number `dispatch.startGroup` says, one main-loop Workflow call per unit; any units its line names after `override specs-audited`' \
  'HOLD: run the recipe it prints'; do
  has  "FA5 AC11 the hand-out carries: $fa5" "$r" "$fa5"
done
hasnt_ "FA5 AC11 ...and dispatches nothing ahead of the verdict" "$r" "for every unit that is not one of them"
hasnt_ "FA5 AC11 ...and renders no flag it has no row for" "$r" "--sibling"
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7N"; build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$FA3_N7]" '[{"unit":"A-tBFix-2","rev":3}]'
o=$(run_strict_fa3 "$FA3_NAT" "$_rec"); r=$(read_result_fa5)
has    "FA5 AC11 a sibling edit enters the command" "$r" "--sibling A-tBFix-2@rev-3"
o=$(run_strict_fa3 "$FA3_ALL" "$_rec"); r=$(read_result_fa5)
has    "FA5 AC11 promote-all carries the command" "$r" "--record-round tBFix "
hasnt_ "FA5 AC11 ...and reads no sibling list" "$r" "--sibling"
# S5: nothing stood, and the clean round, whose callee wrote no report. A round with no row is still a round.
build_review_fa3 0 0 0 '[]'; _fa3_d=null
o=$(run_strict_fa3 "$FA3_NAT" "$_rec"); r=$(read_result_fa5)
has    "FA5 S5 nothing stood: the command still rides" "$r" "--blockers 0 --highs 0"
hasnt_ "FA5 S5 ...with no row" "$r" "--finding"
_fa3_review='{"confirmed":[],"blockers":null,"highs":null,"lensesDead":0,"report":null,"note":"clean"}'
o=$(run_strict_fa3 "$FA3_NAT" "$_rec"); r=$(read_result_fa5)
has    "FA5 S5 the clean round orders its record first" "$r" "WRITE the spec-audit record"
has    "FA5 S5 ...then the two commands" "$r" "Commit the record, then run \`bash "
has    "FA5 S5 ...then the verdict" "$r" "--chain-verdict tBFix"
has    "FA5 S5 ...its own dispatch clause under STOP" "$r" 'STOP: start the units as `dispatch.startGroup` says'

# AC12: no `disposal` keeps today's hand-out, a promoted case and a no-promotion case, spelled whole.
build_review_fa3 1 1 0 '[{"id":3}]'; build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]"; rec BOUNDED >/dev/null
o=$(run_strict_fa3 "$UNITS" "$_rec"); r=$(read_result_fa5)
hasnt_ "FA5 AC12 undeclared, promoted: no command" "$r" "chainRecord"
has    "FA5 AC12 ...and today's sentence" "$r" '"nextAction":"AUDIT the promoted specs before any of them is dispatched: re-invoke this harness with round: 2, auditIds: [\"A-tBFix-4\"] and no subjectRound and no `subjects`, so they take a fresh subject and the resolver scopes to them; dispatch the roster below in the order and number `dispatch.startGroup` says, for every unit that is not one of them."'
build_review_fa3 0 0 0 '[]'; _fa3_d=null; rec CONVERGED >/dev/null
o=$(run_strict_fa3 "$UNITS" "$_rec"); r=$(read_result_fa5)
hasnt_ "FA5 AC12 undeclared, no promotion: no command" "$r" "chainRecord"
has    "FA5 AC12 ...and today's sentence" "$r" '"nextAction":"dispatch the roster below in the order and number `dispatch.startGroup` says, one main-loop Workflow call per unit"'

# AC13: row 17 holds a retyped address to the review's, and row 18 refuses what would reach a shell. Each
# RESULT is the helper's, so the `hasnt_` reads the run that helper just made.
build_review_fa3 0 1 1 '[{"id":7}]' '[{"ids":[7],"severity":"HIGH","specs":["A-tBFix-1","A-tBFix-2"]}]'
build_dispose_fa3 1 0 '[]' '[]' "[$FA3_L7]"
check_refused_fa3 "$FA3_NAT" 'FA5 AC13 a narrowed address' 'finding 7 addresses A-tBFix-1 where the review addressed A-tBFix-1, A-tBFix-2'
hasnt_ "FA5 AC13 ...reaches no command" "$(read_result_fa5)" "chainRecord"
build_review_fa3 0 1 1 '[{"id":7}]' '[{"ids":[7],"severity":"HIGH","specs":["A-tBFix-9;x"]}]'
build_dispose_fa3 0 1 '["A-tBFix-9;x"]' '[{"unit":"A-tBFix-9;x","repairs":"none","order":3}]' '[{"id":7,"severity":"HIGH","nature":"new-mechanism","specs":["A-tBFix-9;x"],"unit":"A-tBFix-9;x","rev":1}]'
check_refused_fa3 "$FA3_NAT" 'FA5 AC13 a unit outside the grammar' 'outside the unit id grammar'
hasnt_ "FA5 AC13 ...reaches no command" "$(read_result_fa5)" "chainRecord"
build_review_fa3 0 1 1 '[{"id":7}]'
build_dispose_fa3 1 0 '[]' '[]' "[$FA3_L7]"
check_refused_fa3 "$FA3_NAT" 'FA5 row 17 a HIGH with no address' 'the review addressed nothing'
_fa3_review=${_fa3_review/,\"addresses\":\[\]/}
check_refused_fa3 "$FA3_NAT" 'FA5 row 17 a review with no addresses' 'no `addresses` array'
build_review_fa3 0 1 1 '[{"id":7}]' '[{"ids":[7],"severity":"HIGH","specs":["A-tBFix-4","A-tBFix-1"]}]'
build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$FA3_N7]"
check_refused_fa3 "$FA3_ALL" 'FA5 row 17 under promote-all' 'finding 7 addresses A-tBFix-4 where the review addressed A-tBFix-1, A-tBFix-4'
# ...and an UNVERIFIED finding adjudicated to HIGH has no address to read, so it passes.
review_out 0 1 1 1 >/dev/null; _fa3_review="${_review_out%\}},\"confirmedFindings\":[{\"id\":7}],\"addresses\":$FA3_A7}"
build_dispose_fa3 2 0 '[]' '[]' "[$FA3_L7,$FA3_L99]"
o=$(run_strict_fa3 "$FA3_NAT" "$_rec")
has    "FA5 row 17 an adjudicated UNVERIFIED HIGH is disposed" "$o" "disposal: done"
has    "FA5 row 17 ...and reaches the command" "$(read_result_fa5)" "--finding 99/HIGH/local/A-tBFix-2/A-tBFix-2/2"

# AC16: the verdict has one home.
same   "FA5 AC16 the harness spells neither stop value" "$(grep -c 'own-work\|clean-only' "$F")" "0"
same   "FA5 AC16 the driver reads each switch once" "$(grep -c 'read_spec_audit_switch chain-' "$DRV")" "2"

# ================================================== TOOL-dFoldedAudit-12 — THE BY-HAND ROUTE ENDS ON THE VERDICT
# The FA3 doubles, so every run is strict. A `note` or `nextAction` is read parsed off the RESULT, so an
# absence reads that field alone and a quote reads as the caller reads it. The staged break of each arm,
# observed RED at the close and not by the pass that wrote it:
#   AC1 to AC4    the ` — and dispatch from ` ending restored under `disposalDeclared`
#   AC5           the declared branch taken unconditionally
#   AC6 to AC8    `renderChainStep` returning no commit clause
read_field_fa12() { read_result_fa5 | node -e 'process.stdout.write(JSON.parse(require("fs").readFileSync(0, "utf8").slice(7))[process.argv[1]])' "$1"; }
# Each needle stands past the one before it, because the text is cut behind every match.
check_order_fa12() { local name=$1 rest=$2 want; shift 2
  for want in "$@"; do
    has  "$name: $want" "$rest" "$want"
    rest=${rest#*"$want"}
  done; }

# AC1 and AC3: a held exit over a dead stage. A join left below the stage throws here.
build_review_fa3 1 1 0 '[{"id":3}]' "$FA3_A3"; rec BOUNDED >/dev/null; _fa3_d=null
o=$(run_strict_fa3 "$FA3_NAT" "$FA3_HELD" "$_rec"); r=$(read_field_fa12 note)
has    "FA12 AC1 a dead stage at a held exit is named" "$o" "disposal: NOT done"
hasnt_ "FA12 AC1 ...and the run returns" $'\n'"$o" $'\nTHROW '
for fa12 in '--record-round tBFix --subject tBFix-spec-set-r1 --audited "A-tBFix-1 A-tBFix-2"' '--blockers 1 --highs 0' \
  '--chain-verdict tBFix' '--finding <id>/<severity>/<nature>/<spec>[,<spec>]/<unit>/<rev>' \
  'CONTINUE: re-invoke this harness with round: 2' \
  '--plan tBFix --paths` and start only the units its `start:` line names, at most two in flight' 'HOLD: run the recipe it prints'; do
  has  "FA12 AC1 the note carries: $fa12" "$r" "$fa12"
done
check_order_fa12 "FA12 AC3 the note orders" "$r" "commit the disposal's folds and specs" '--record-round' \
  'commit the chain record it staged' '--chain-verdict'

# AC2 and AC4: a return the reconciliation refuses with a row and a sibling edit on it, so each absence
# reads a note that had both in reach.
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7"; build_dispose_fa3 1 0 '[]' '[]' "[$FA3_L7]" "[$FA4_E1]"; rec CONVERGED >/dev/null
o=$(run_strict_fa3 "$FA3_NAT" "$_rec"); r=$(read_field_fa12 note); p=$(read_result_fa5)
has    "FA12 AC2 the stage is refused" "$o" "disposal: NOT done"
has    "FA12 AC2 the note spells the review's counts" "$r" "--blockers 0 --highs 1"
has    "FA12 AC2 ...and ends on the verdict" "$r" "--chain-verdict tBFix"
hasnt_ "FA12 AC2 ...not on the resume route" "$r" "the resume route"
hasnt_ "FA12 AC2 ...and orders no dispatch" "$r" "and dispatch from"
has    "FA12 AC4 the return carries the refused row" "$p" "\"dispositions\":[$FA3_L7]"
has    "FA12 AC4 ...and the refused sibling edit" "$p" "\"siblingEdits\":[$FA4_E1]"
hasnt_ "FA12 AC4 ...the note renders neither: the row" "$r" "--finding 7/"
hasnt_ "FA12 AC4 ...the sibling edit" "$r" "--sibling A-tBFix-"
hasnt_ "FA12 AC4 ...and no command rides the return" "$p" "chainRecord"

# AC5: no `disposal` keeps its note, the resume route included.
build_review_fa3 0 1 1 '[{"id":7}]'; _fa3_d=null
o=$(run_strict_fa3 "$UNITS" "$_rec"); r=$(read_field_fa12 note)
has    "FA12 AC5 undeclared: the stage is dead" "$o" "disposal: NOT done"
has    "FA12 AC5 ...the note dispatches from the plan" "$r" "--plan tBFix --paths"
same   "FA12 AC5 ...and ends on the resume route" "${r: -17}" "the resume route."
hasnt_ "FA12 AC5 ...with no round to record" "$r" "--record-round"
hasnt_ "FA12 AC5 ...and no verdict to read" "$r" "--chain-verdict"

# AC6 and AC7: both sentences commit the record ahead of the verdict, and AC8 reads the one step they share.
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7"; build_dispose_fa3 1 0 '[]' '[]' "[$FA3_L7]"
o=$(run_strict_fa3 "$FA3_NAT" "$_rec"); r=$(read_field_fa12 nextAction)
check_order_fa12 "FA12 AC6 the hand-out orders" "$r" "RECORD this round: commit the disposal's folds and specs, run \`" \
  '--record-round tBFix --subject tBFix-spec-set-r1' '`, then commit the chain record it staged. Then run `' '--chain-verdict tBFix'
_fa3_d=null; _fa3_review='{"confirmed":[],"blockers":null,"highs":null,"lensesDead":0,"report":null,"note":"clean"}'
o=$(run_strict_fa3 "$FA3_NAT" "$_rec"); r=$(read_field_fa12 nextAction)
check_order_fa12 "FA12 AC7 the clean round orders" "$r" 'Commit the record, then run `' \
  'commit the chain record it staged' '--chain-verdict tBFix'
same   "FA12 AC8 the render spells the sentence once" "$(grep -c 'commit the chain record it staged' "$F")" "1"
same   "FA12 AC8 ...and every site reaches it" "$([ "$(grep -c 'renderChainStep(' "$F")" -ge 4 ] && echo floor)" "floor"

# ---- TOOL-dFoldedAudit-15: THE BATCH'S HARNESS ARMS. The failing cases, observed at the close and not by the
# ---- pass that wrote this: the attended return dropping `nextAction` reds AC9; deleting each row of the
# ---- reconciliation in turn reds its own `check_refused_fa3`; and `deriveReadRev` ignoring `rev` reds AC17.
FA15_T="$HERE/unattended-build.template.js"
FA15_A=${A_UNITS/'"slug":"tBFix",'/'"slug":"tBFix","disposal":"by-nature",'}
FA15_SPEC='{"authored":[],"alreadyPresent":["A-tBFix-1"],"refused":[],"summary":"s"}'
run_attended_fa15() { local _r; printf -v _r '{"spec-write":%s,"workflow":%s,"dispose":%s}' "$FA15_SPEC" "$_fa3_review" "$_fa3_d"
  RUN_WF_SCHEMA=strict run_wf "$1" "$_r"; }
# AC9: the attended return holds a route beside its command, wherever it carries one.
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7"; build_dispose_fa3 1 0 '[]' '[]' "[$FA3_L7]"
o=$(run_attended_fa15 "$FA15_A"); r=$(read_result_fa5)
has    "FA15 AC9 a local fold returns its chainRecord" "$r" '"chainRecord":"'
has    "FA15 AC9 ...its dispositions" "$r" "\"dispositions\":[$FA3_L7]"
has    "FA15 AC9 ...and the route" "$(read_field_fa12 nextAction)" '--chain-verdict tBFix'
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7N"; build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$FA3_N7]"
o=$(run_attended_fa15 "$FA15_A"); r=$(read_result_fa5)
has    "FA15 AC9 a promotion returns its chainRecord" "$r" '"chainRecord":"'
has    "FA15 AC9 ...its dispositions" "$r" "\"dispositions\":[$FA3_N7]"
has    "FA15 AC9 ...and the route" "$(read_field_fa12 nextAction)" '--chain-verdict tBFix'
o=$(run_attended_fa15 "${FA15_A/'"planState":"READY"'/'"planState":"DONE"'}"); r=$(read_result_fa5)
has    "FA15 AC9 an all-terminal roster is empty" "$r" '"roster":[]'
has    "FA15 AC9 ...and still returns its chainRecord" "$r" '"chainRecord":"'
has    "FA15 AC9 ...saying nothing awaits dispatch" "$(read_field_fa12 nextAction)" 'no unit awaits dispatch'
has    "FA15 AC9 ...on the same route" "$(read_field_fa12 nextAction)" '--chain-verdict tBFix'
build_review_fa3 0 1 1 '[{"id":7}]'; build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]"
o=$(run_attended_fa15 "${A_UNITS/'"planState":"READY"'/'"planState":"DONE"'}"); r=$(read_result_fa5)
has    "FA15 AC9 the undeclared return is that return" "$r" '"roster":[]'
hasnt_ "FA15 AC9 ...and keeps its keys" "$r" '"nextAction"'
hasnt_ "FA15 AC9 ...with no command" "$r" '"chainRecord"'
# The by-hand route of a dead stage carries no `dispatch`. An attended run has no `start:` line, so it keeps the grade.
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7"; _fa3_d=null
o=$(run_attended_fa15 "$FA15_A")
has    "CH39 M7 attended: the by-hand route reads the plan's READY grade" "$(read_field_fa12 note)" '--plan tBFix --paths` lists as READY, one main-loop Workflow call each'
# AC10's half here: the callee learns the declaration, and an undeclared call holds no key.
rec CONVERGED >/dev/null
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7"; build_dispose_fa3 1 0 '[]' '[]' "[$FA3_L7]"
o=$(run_strict_fa3 "$FA3_NAT" "$_rec")
has    "FA15 AC10 a declared call forwards disposal" "$(grep '^wargs:' <<<"$o")" '"disposal":"by-nature"'
o=$(run_strict_fa3 "$UNITS" "$_rec")
hasnt_ "FA15 AC10 an undeclared call holds no such key" "$(grep '^wargs:' <<<"$o")" '"disposal"'
# AC13: each row of the reconciliation no arm read, by its own reason.
build_dispose_fa3 1 0 '[]' '[]' "[$FA3_L7,"'{"id":7,"severity":"HIGH","nature":"new-mechanism","specs":["A-tBFix-1"],"unit":"A-tBFix-4","rev":1}]'
check_refused_fa3 "$FA3_NAT" 'FA15 AC13 rule 3 two natures for one id' 'carries two severities'
build_dispose_fa3 1 0 '[]' '[]' '[{"id":7,"severity":"HIGH","nature":"local","specs":["A-tBFix-1"],"unit":"A-tBFix-2","rev":2}]'
check_refused_fa3 "$FA3_NAT" 'FA15 AC13 rule 7 a unit outside its specs' 'which is outside its address or this roster'
build_dispose_fa3 1 0 '[]' '[]' '[{"id":7,"severity":"HIGH","nature":"local","specs":["A-tBFix-1","A-tBFix-2"],"unit":"A-tBFix-1","rev":2}]'
check_refused_fa3 "$FA3_NAT" 'FA15 AC13 rule 7 two specs folded into one' 'stopped short of its address'
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7N"
build_dispose_fa3 0 1 '[]' '[]' "[$FA3_N7]"
check_refused_fa3 "$FA3_NAT" 'FA15 AC13 rule 9 a unit promotedIds lacks' 'which `promotedIds` does not name'
build_dispose_fa3 0 1 '["A-tBFix-4","A-tBFix-5"]' "[$FA3_P4,$FA3_P5]" "[$FA3_N7]"
check_refused_fa3 "$FA3_NAT" 'FA15 AC13 rule 9 a promotedIds entry no finding names' 'name no finding'
build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" '[{"id":7,"severity":"HIGH","nature":"new-mechanism","specs":["A-tBFix-4","A-tBFix-9"],"unit":"A-tBFix-4","rev":1}]'
check_refused_fa3 "$FA3_NAT" 'FA15 AC13 rule 10 a stray member of specs' 'neither this roster nor'
# AC20: one spelling each, and the shared constant is still what reads the row.
same   "FA15 AC20 the severities are spelled once" "$(grep -c "'BLOCKER', 'HIGH', 'MEDIUM', 'LOW'" "$FA15_T")" "1"
same   "FA15 AC20 the natures are spelled once" "$(grep -c "'local', 'new-mechanism'" "$FA15_T")" "1"
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7"
build_dispose_fa3 1 0 '[]' '[]' '[{"id":7,"severity":"CRITICAL","nature":"local","specs":["A-tBFix-1"],"unit":"A-tBFix-1","rev":2}]'
check_refused_fa3 "$FA3_NAT" 'FA15 AC20 an off-list severity' 'outside the {id, severity, nature, specs, unit, rev} shape'
# AC22: one prefix test, and both its callers keep it.
same   "FA15 AC22 the prefix test is spelled once" "$(grep -c "indexOf('DONE')" "$FA15_T")" "1"
build_dispose_fa3 1 0 '[]' '[]' "[$FA3_L7]"
check_refused_fa3 "${FA3_NAT/'"planState":"READY"'/'"planState":"DONE (THIN)"'}" 'FA15 AC22 a fold into DONE (THIN)' 'is frozen at'
FA15_THIN='{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s","specAudit":"2026-09-20","base":"5eed5eed5eed5eed5eed5eed5eed5eed5eed5eed","mode":"attended","subjects":[{"path":"s1","blob":"abc1234","id":"A-tBFix-1","rev":1},{"path":"s2","blob":"def5678","id":"A-tBFix-2","rev":1}],"units":[{"id":"A-tBFix-1","order":1,"specPath":"s1","briefPath":"b1","planState":"DONE (THIN)"},{"id":"A-tBFix-2","order":1,"specPath":"s2","briefPath":"b2","planState":"READY"}]}'
o=$(RUN_WF_SCHEMA=strict run_wf "$FA15_THIN" '{"spec-write":{"authored":[],"alreadyPresent":["A-tBFix-1","A-tBFix-2"],"refused":[],"summary":"s"},"workflow":{"blockers":0,"confirmed":0,"highs":0,"unverified":0,"report":"r.md","precision":1,"note":"n","confirmedFindings":[],"addresses":[]}}')
r=$(read_result_fa5)
has    "FA15 AC22 an attended roster skips DONE (THIN)" "$r" '"skippedTerminal":["A-tBFix-1"]'
has    "FA15 AC22 ...and hands out the live unit" "$r" '"roster":[{"id":"A-tBFix-2"'
# AC17: a fold into a unit no audit read compares against the best fact held, and its sentence claims no
# read that did not happen.
FA15_F3='{"id":7,"severity":"HIGH","nature":"local","specs":["A-tBFix-3"],"unit":"A-tBFix-3","rev":REV}'
FA15_R5=${FA3_NAT/'"id":"A-tBFix-3",'/'"id":"A-tBFix-3","rev":5,'}
build_review_fa3 0 1 1 '[{"id":7}]' '[{"ids":[7],"severity":"HIGH","specs":["A-tBFix-3"]}]'
build_dispose_fa3 1 0 '[]' '[]' "[${FA15_F3/REV/5}]"
check_refused_fa3 "$FA15_R5" 'FA15 AC17 a claim at the rev --plan reads' 'not above the rev 5 `--plan` reads'
build_dispose_fa3 1 0 '[]' '[]' "[${FA15_F3/REV/6}]"
o=$(run_strict_fa3 "$FA15_R5" "$_rec")
has    "FA15 AC17 a claim above it passes" "$o" "disposal: done"
build_dispose_fa3 1 0 '[]' '[]' "[${FA15_F3/REV/1}]"
check_refused_fa3 "$FA3_NAT" 'FA15 AC17 no rev and a claim of 1' 'rev 1, the lowest a spec carries'
build_dispose_fa3 1 0 '[]' '[]' "[${FA15_F3/REV/2}]"
o=$(run_strict_fa3 "$FA3_NAT" "$_rec")
has    "FA15 AC17 no rev and a claim of 2 passes" "$o" "disposal: done"
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7"
build_dispose_fa3 1 0 '[]' '[]' '[{"id":7,"severity":"HIGH","nature":"local","specs":["A-tBFix-1"],"unit":"A-tBFix-1","rev":1}]'
check_refused_fa3 "$FA3_NAT" 'FA15 AC17 a unit with a subject' 'not above the rev 1 the audit read'
# AC21: the sentence reaches the `promote-all` prompt alone, and each absence reads a prompt that was there.
FA15_ALL_SAYS='`new-mechanism`, because nothing folds'
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7N"; build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$FA3_N7]"
o=$(run_strict_fa3 "$FA3_ALL" "$_rec")
has    "FA15 AC21 the promote-all prompt says it" "$(grep '^prompt:dispose:' <<<"$o")" "$FA15_ALL_SAYS"
o=$(run_strict_fa3 "$FA3_NAT" "$_rec"); r=$(grep '^prompt:dispose:' <<<"$o")
has    "FA15 AC21 a by-nature prompt was read" "$r" 'Return in `edges`'
hasnt_ "FA15 AC21 ...and does not say it" "$r" "$FA15_ALL_SAYS"
o=$(run_strict_fa3 "$UNITS" "$_rec"); r=$(grep '^prompt:dispose:' <<<"$o")
has    "FA15 AC21 an undeclared prompt was read" "$r" 'Return in `edges`'
hasnt_ "FA15 AC21 ...and does not say it" "$r" "$FA15_ALL_SAYS"
# AC25: a declared run's terminal-subject throw names the ids the chain named, and an undeclared one keeps
# its bytes.
build_review_fa3 0 0 0 '[]'
o=$(run_strict_fa3 "$FA3_NAT" '{"terminalSubject":true,"stderr":"x"}')
has    "FA15 AC25 the declared throw" "$o" 'a disposal passes the ids `--chain-verdict` names as `auditIds`'
o=$(run_strict_fa3 "$UNITS" '{"terminalSubject":true,"stderr":"x"}')
has    "FA15 AC25 the undeclared throw" "$o" "a disposal passes the hand-out's \`promotedIds\` as \`auditIds\`"

# ================================================== TOOL-dDeclaredLoop-32 S7 — THE SPEC TARGET AND THE ROUND FLAGS
# Every recorded round carries its own highs and minors, and `specTarget` `highs` reads a zero-blocker round
# standing on a high as no exit: it records BARE and returns the driver's CONVERGING. The staged break, observed
# RED at the close: the base harness, which reads zero blockers as the exit and spawns no record agent here.
DL32_HIGHS="${UNITS/\"specAudit\"/\"specTarget\":\"highs\",\"specAudit\"}"
review_out 0 1 1 >/dev/null; rec CONVERGING >/dev/null
o=$(run_wf "$DL32_HIGHS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_C" "$_review_out" "$_rec" "$DISPOSE_OK")")
p=$(printf '%s\n' "$o" | grep '^prompt:record:')
has    "DL32 AC8 a highs target records the zero-blocker round" "$p" "--review tBFix --round-highs 1 --round-minors 0 --subject tBFix-spec-set-r1 --verdict \"CLEAN\" --blockers 0  \`Return\`"
hasnt_ "DL32 AC8 ...bare, with no exit counts" "$p" "--blockers 0 --highs"
has    "DL32 AC8 ...and returns the driver's CONVERGING" "$o" "log:audit round 1: CONVERGING"
hasnt_ "DL32 AC8 ...with no disposal before the record" "$(printf '%s\n' "$o" | grep '^agent:')" "agent:dispose"
# ...an unknown word is refused by name before any agent spawns
o=$(run_wf "${UNITS/\"specAudit\"/\"specTarget\":\"nope\",\"specAudit\"}" '{}')
has    "DL32 AC8 an unknown specTarget word refuses by name" "$o" 'THROW unattended-build: `specTarget` must be one of blockers, highs, all'
hasnt_ "DL32 AC8 ...before any agent spawns" "$o" "agent:"

# ================================================== TOOL-dDeclaredLoop-20 — THE REVIEW POLICY
# `reviewPolicy` decides the unit bounds, an UNVERIFIED finding's route and whether a CONVERGING round holds the
# roster; the CONVERGING return names the fold's item and a spec subject's terminal states; and the left-shift
# count reads fixture records. The staged break, observed RED at the close: the base harness, which reads no
# `reviewPolicy`, names neither the item nor a terminal state, and has no `deriveUnitBounds` or `review_dispose.py`.
DL20_CONV='{"blockers":3,"confirmed":3,"highs":0,"unverified":0,"report":"r.md","precision":1,"note":"n","confirmedFindings":[]}'
rec CONVERGING >/dev/null; o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_OK" "$DL20_CONV" "$_rec" "$DISPOSE_OK")")
na=$(printf '%s\n' "$o" | sed -n 's/^RESULT //p' | grep -o '"nextAction":"[^"]*"')
has    "DL20 AC1 the CONVERGING fold instruction names its item" "$na" 'item.review.fold'
has    "DL20 AC1 ...and a spec subject's two terminal states" "$na" 'BOUNDED or CEILING'
hasnt_ "DL20 AC1 ...and never NON-CONVERGENT, which a no-fall subject never reaches" "$na" 'NON-CONVERGENT'
has    "DL20 AC8 with no reviewPolicy the CONVERGING roster is held" "$o" '"roster":[]'
has    "DL20 AC8 ...and the four defaults are logged as read" "$o" 'log:reviewPolicy: absent, so the four defaults are read'
DL20_NO=${UNITS%\}}',"reviewPolicy":{"findings":"blocker-high-own","unverified":"ask","leftShift":"second-occurrence","blocks":"no"}}'
rec CONVERGING >/dev/null; o=$(run_wf "$DL20_NO" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_OK" "$DL20_CONV" "$_rec" "$DISPOSE_OK")")
has    "DL20 AC8 under blocks no the CONVERGING return hands the roster out" "$o" '"roster":[{"id":"A-tBFix-1"'
has    "DL20 AC8 ...and the log names the review as running alongside" "$o" 'the review runs alongside'
o=$(run_wf "${DL20_NO/\"findings\":\"blocker-high-own\",/}" '{}')
has    "DL20 AC8 a reviewPolicy missing findings refuses naming it" "$o" 'THROW unattended-build: `reviewPolicy.findings` must be one of blocker-high-own | all-own | blocker-own'
hasnt_ "DL20 AC8 ...before any agent spawns" "$o" "agent:"
# AC6: the unit bounds at one blocker, one high, three confirmed minors and none adjudicated, under each value.
for _dl20_row in 'blocker-high-own={"floor":3,"ceiling":4}' 'all-own={"floor":5,"ceiling":5}' 'blocker-own={"floor":2,"ceiling":3}'; do
  _dl20_got=$(node -e '
    const s = require("fs").readFileSync(process.argv[1], "utf8")
    const a = s.indexOf("function deriveUnitBounds("), b = s.indexOf("\n}\n", a) + 3
    const f = new Function(s.slice(a, b) + "\nreturn deriveUnitBounds")()
    console.log(JSON.stringify(f(process.argv[2], { blockers: 1, highs: 1, minors: 3, confirmedMinors: 3, adjudicated: 0, byNature: false })))
  ' "$F" "${_dl20_row%%=*}" 2>&1)
  same "DL20 AC6 deriveUnitBounds under ${_dl20_row%%=*}" "$_dl20_got" "${_dl20_row#*=}"
done
# ...and the unverified routes: under the default `ask` a promoted UNVERIFIED finding is refused by name, the same
# finding returned as `routed` hands the roster out, and under `block` a routed one is refused.
DL20_PROMOTED='{"disposed":true,"standing":[],"promoted":2,"folded":0,"promotedIds":["A-tBFix-4","A-tBFix-5"],"edges":[],"placements":[{"unit":"A-tBFix-4","repairs":"none","order":3},{"unit":"A-tBFix-5","repairs":"none","order":3}],"summary":"d"}'
DL20_ROUTED='{"disposed":true,"standing":[],"promoted":1,"folded":0,"routed":1,"promotedIds":["A-tBFix-4"],"edges":[],"placements":[{"unit":"A-tBFix-4","repairs":"none","order":3}],"summary":"d"}'
review_out 0 1 1 1 >/dev/null; rec CONVERGED >/dev/null
o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_OK" "$_review_out" "$_rec" "$DL20_PROMOTED")")
has    "DL20 AC6 under ask a promoted unverified finding is refused naming review.unverified" "$o" 'review.unverified ask files an unverified finding as an ask and never promotes it'
has    "DL20 AC6 ...with an empty roster" "$o" '"roster":[]'
p=$(printf '%s\n' "$o" | grep '^prompt:dispose:')
has    "DL20 AC6 the prompt files an unrefuted unverified finding as an ask" "$p" 'FILE each one you do not refute as an ask in `memory/builds/tBFix/BACKLOG.md`'
has    "DL20 AC7 the prompt runs the class count under the left-shift value" "$p" "RUN \`python ${PFX}${KIT}/review_dispose.py classes --builds memory/builds --record r.md --left-shift second-occurrence\`"   # gov:literal-python — the prompt text the arm expects, never run
o=$(run_wf "$UNITS" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_OK" "$_review_out" "$_rec" "$DL20_ROUTED")")
has    "DL20 AC6 the same finding returned as routed hands the roster out" "$o" '"roster":[{'
has    "DL20 AC6 ...and routed travels out" "$o" '"routed":1'
o=$(run_wf "$UNITS_BLOCK" "$(printf '{"spec-write":%s,"workflow":%s,"record":%s,"dispose":%s}' "$SPEC_OK" "$_review_out" "$_rec" "$DL20_ROUTED")")
has    "DL20 AC6 under block a routed finding is refused" "$o" 'routed 1 under review.unverified block, which adjudicates every unverified finding and routes none'
# AC7: the class count over fixture records. One prior record disposes class:stale-pin, one carries no appendix,
# and the current one disposes class:stale-pin and class:fresh-slug; the current record never counts itself.
_dl20_b=$(mktemp -d); mkdir -p "$_dl20_b/bA/reviews" "$_dl20_b/bB/reviews" "$_dl20_b/bC/reviews"
_dl20_t='| id | lens | ref | severity | verdict | disposition |\n|---|---|---|---|---|---|\n'
printf "## Verdict: CLEAN\n\nreview-shape kind=diff-review round=1 confirmed=1\n\n## Appendix — every finding\n\n${_dl20_t}| 1 | c | a.sh | medium | confirmed | class:stale-pin |\n" > "$_dl20_b/bA/reviews/r1.md"
printf '## Verdict: CLEAN\n\nno appendix here\n' > "$_dl20_b/bB/reviews/r2.md"
printf "## Verdict: CLEAN\n\nreview-shape kind=diff-review round=1 confirmed=2\n\n## Appendix — every finding\n\n${_dl20_t}| 1 | c | a.sh | medium | confirmed | class:stale-pin |\n| 2 | c | b.sh | low | confirmed | class:fresh-slug |\n" > "$_dl20_b/bC/reviews/r3.md"
o=$("$_rkd_py" "$HERE/review_dispose.py" classes --builds "$_dl20_b" --record "$_dl20_b/bC/reviews/r3.md" --left-shift second-occurrence 2>&1)
has    "DL20 AC7 second-occurrence earns the slug a prior record disposed" "$o" 'review-dispose: gate stale-pin · prior 1 · second-occurrence'
hasnt_ "DL20 AC7 ...and not the first occurrence, the current record never counting itself" "$o" 'gate fresh-slug'
has    "DL20 AC7 ...and a prior record with no appendix is skipped by name" "$o" 'r2.md · no-appendix'
o=$("$_rkd_py" "$HERE/review_dispose.py" classes --builds "$_dl20_b" --record "$_dl20_b/bC/reviews/r3.md" --left-shift every-class 2>&1)
has    "DL20 AC7 every-class earns the prior slug" "$o" 'review-dispose: gate stale-pin · prior 1 · every-class'
has    "DL20 AC7 ...and the fresh one" "$o" 'review-dispose: gate fresh-slug · prior 0 · every-class'
o=$("$_rkd_py" "$HERE/review_dispose.py" classes --builds "$_dl20_b" --record "$_dl20_b/bC/reviews/r3.md" --left-shift owner-selects 2>&1)
has    "DL20 AC7 owner-selects marks the prior slug an owner item" "$o" 'review-dispose: gate stale-pin · prior 1 · owner-selects · owner'
has    "DL20 AC7 ...and the fresh one" "$o" 'review-dispose: gate fresh-slug · prior 0 · owner-selects · owner'
# TOOL-dDeclaredLoop-56 AC36: two rounds of one review, each disposing class:stale-pin, the second as
# --record: the first round is the same review, never a prior occurrence, so no gate is earned. RED
# against the count over every other record, which reads the first round as prior 1.
mkdir -p "$_dl20_b/bDFix/reviews"
printf "## Verdict: CLEAN\n\nreview-shape kind=diff-review round=1 confirmed=1\n\n## Appendix — every finding\n\n${_dl20_t}| 1 | c | a.sh | medium | confirmed | class:stale-pin |\n" > "$_dl20_b/bDFix/reviews/2026-01-01-review-TOOL-bDFix-1-diff-review-round1.md"
printf "## Verdict: CLEAN\n\nreview-shape kind=diff-review round=2 confirmed=1\n\n## Appendix — every finding\n\n${_dl20_t}| 1 | c | a.sh | medium | confirmed | class:stale-pin |\n" > "$_dl20_b/bDFix/reviews/2026-01-02-review-TOOL-bDFix-1-diff-review-round2.md"
rm -f "$_dl20_b/bA/reviews/r1.md" "$_dl20_b/bC/reviews/r3.md"
o=$("$_rkd_py" "$HERE/review_dispose.py" classes --builds "$_dl20_b" --record "$_dl20_b/bDFix/reviews/2026-01-02-review-TOOL-bDFix-1-diff-review-round2.md" --left-shift second-occurrence 2>&1)
hasnt_ "DL56 AC36 a review's own earlier round earns no second-occurrence gate" "$o" 'gate stale-pin'
o=$("$_rkd_py" "$HERE/review_dispose.py" classes --builds "$_dl20_b" --record "$_dl20_b/bDFix/reviews/2026-01-02-review-TOOL-bDFix-1-diff-review-round2.md" --left-shift every-class 2>&1)
has    "DL56 AC36 ...and counts it prior 0" "$o" 'review-dispose: gate stale-pin · prior 0 · every-class'
rm -rf "$_dl20_b"
# ================================ TOOL-aTrimmedWait-1 — `--check-specs` BEFORE THE SPEC COMMIT
# Each writer, typed or not, is told to run the verb over its own group's ids, and the committer to run
# it over every authored id before its block and return `committed: false` on a non-zero exit; that
# return is refused by its `why`. Staged by deleting the writer sentence and the commit step.
TW1_SPEC='{"spec-write":{"authored":["A-tBFix-1","A-tBFix-2","A-tBFix-3"],"alreadyPresent":[],"refused":[],"summary":"s"},"commit":%s}'
TW1_OK='{"committed":true,"sha":"'$CSHA'","why":"","specs":[{"id":"A-tBFix-1","path":"'$GH33_SF'/2026-10-13-spec-A-tBFix-1.md"},{"id":"A-tBFix-2","path":"'$GH33_SF'/2026-10-13-spec-A-tBFix-2.md"},{"id":"A-tBFix-3","path":"'$GH33_SF'/2026-10-13-spec-A-tBFix-3.md"}],"summary":"ok"}'
for tw1_args in "$OFF_UNITS" "${OFF_UNITS/'"slug":"tBFix",'/'"slug":"tBFix","roles":{"specWriter":"gov-spec-writer"},'}"; do
  printf -v tw1_in "$TW1_SPEC" "$TW1_OK"; o=$(run_wf "$tw1_args" "$tw1_in"); tw1_w=$(grep '^prompt:spec-write:' <<<"$o")
  same "TW1 AC5 the order-1 writer is told to run --check-specs over its two ids" "$(grep -cF -- 'Before you return, run `bash '"${PFX}${UNATTENDED}"'/unattended.sh --check-specs tBFix A-tBFix-1 A-tBFix-2` in /tmp/r.' <<<"$tw1_w")" 1
  same "TW1 AC5 the order-2 writer is told to run it over its one id" "$(grep -cF -- 'run `bash '"${PFX}${UNATTENDED}"'/unattended.sh --check-specs tBFix A-tBFix-3` in /tmp/r.' <<<"$tw1_w")" 1
done
tw1_c=$(grep '^prompt:commit:' <<<"$o")
has    "TW1 AC5 the committer runs --check-specs over every authored id" "$tw1_c" 'Then run `bash '"${PFX}${UNATTENDED}"'/unattended.sh --check-specs tBFix A-tBFix-1 A-tBFix-2 A-tBFix-3` in /tmp/r'
has    "TW1 AC5 ...and returns committed: false on a non-zero exit" "$tw1_c" 'when it exits non-zero, run nothing further and return `committed: false` with its stdout in `why`'
printf -v tw1_in "$TW1_SPEC" '{"committed":false,"sha":"","why":"UNATTENDED check 49 FAILED — spec THIN: A-tBFix-2","specs":[],"summary":"x"}'
o=$(run_wf "$OFF_UNITS" "$tw1_in")
has    "TW1 AC5 a commit double refused by --check-specs THROWS naming its output" "$(grep '^THROW' <<<"$o")" 'the spec commit stage did not commit: "UNATTENDED check 49 FAILED — spec THIN: A-tBFix-2"'
hasnt_ "TW1 AC5 ...and hands out no roster" "$o" '"roster":[{'

# ================================ TOOL-aLighterUnit-2 — A SPEC IS WRITTEN WHEN ITS UNIT IS DUE
# Three units of orders 1, 2 and 3, and a writer double that authors nothing, so what is graded is which
# units the spec stage orders, what `later` holds and what the hand-out says. Staged by `deriveLaterUnits`
# returning no held unit, and for AC5 by `skippedDone` read in attended mode alone.
build_args_lu2() { # top-level keys, comma-terminated · extra keys of unit 1 · of unit 2 · of unit 3, each comma-led
  printf '{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s",%s"units":[{"id":"A-tBFix-1","order":1%s},{"id":"A-tBFix-2","order":2%s},{"id":"A-tBFix-3","order":3%s}]}' "$1" "$2" "$3" "$4"
}
LU2_R='{"spec-write":{"authored":[],"alreadyPresent":[],"refused":[],"summary":"s"}}'
read_writers_lu2() { printf '%s\n' "$1" | sed -n 's/^label:tBFix · \(.*\) · spec-write$/\1/p' | tr '\n' ' '; }
LU2_S1=',"specPath":"s1"'; LU2_S2=',"specPath":"s2"'; LU2_S3=',"specPath":"s3"'
LU2_BASE='"nextAction":"dispatch the roster below in the order and number `dispatch.startGroup` says, one main-loop Workflow call per unit"'
# AC1: nothing is started, so the unit of order 1 alone is ordered and the others say what they wait for.
o=$(run_wf "$(build_args_lu2 '' '' '' '')" "$LU2_R")
same   "LU2 AC1 only the unit of order 1 gets a writer" "$(read_writers_lu2 "$o")" "A-tBFix-1 "
has    "LU2 AC1 the hand-out names each held unit and what it waits for" "$o" '"later":[{"id":"A-tBFix-2","order":2,"waitsFor":["A-tBFix-1"]},{"id":"A-tBFix-3","order":3,"waitsFor":["A-tBFix-1","A-tBFix-2"]}]'
has    "LU2 AC1 ...and so does one log line" "$o" 'log:later: 2 unit(s) held back with no spec yet — A-tBFix-2 waits for A-tBFix-1; A-tBFix-3 waits for A-tBFix-1, A-tBFix-2'
has    "LU2 AC4 nextAction says to call again with inFlight" "$o" 'one main-loop Workflow call per unit. Then, each time a unit is dispatched or becomes terminal and nothing is being built in the run'"'"'s own tree, read'
has    "LU2 AC4 ...naming both arguments, and no round with the audit off" "$o" 'call this harness fresh with `inFlight` and `deferred`, so the units of `later` that are due get their specs."'
hasnt_ "LU2 M2 with the audit off the call again is told nothing of an audit" "$o" '`auditIds`'
has    "LU2 L1 the writer is told every caller that commits" "$(grep '^prompt:spec-write:' <<<"$o")" 'or the caller when it pinned `subjects` or passed `commitSpecs: false`.'
# H1: a unit set aside holds back no unit whose parents come from `order`, and still holds one that names it.
o=$(run_wf "$(build_args_lu2 '"deferred":["A-tBFix-2"],' "$LU2_S1"',"planState":"DONE"' "$LU2_S2" '')" "$LU2_R")
has    "LU2 H1 a deferred unit of a lower order holds nothing back" " $(read_writers_lu2 "$o")" " A-tBFix-3 "
o=$(run_wf "$(build_args_lu2 '"deferred":["A-tBFix-2"],' "$LU2_S1"',"planState":"DONE"' "$LU2_S2" ',"parents":["A-tBFix-2"]')" "$LU2_R")
has    "LU2 H1 ...and one named in \`parents\` still does" "$o" '"later":[{"id":"A-tBFix-3","order":3,"waitsFor":["A-tBFix-2"]}]'
# AC2: a parent in flight, then a parent DONE beside one in flight.
o=$(run_wf "$(build_args_lu2 '"inFlight":["A-tBFix-1"],' "$LU2_S1" '' '')" "$LU2_R")
same   "LU2 AC2 a unit whose parent is in flight gets a writer" "$(read_writers_lu2 "$o")" "A-tBFix-1 A-tBFix-2 "
has    "LU2 AC2 ...and the next one waits for it alone" "$o" '"later":[{"id":"A-tBFix-3","order":3,"waitsFor":["A-tBFix-2"]}]'
has    "LU2 AC2 ...and the unit with its spec stands in the roster" "$o" '"roster":[{"id":"A-tBFix-1","order":1,"specPath":"s1"'
o=$(run_wf "$(build_args_lu2 '"inFlight":["A-tBFix-2"],' "$LU2_S1"',"planState":"DONE"' "$LU2_S2" '')" "$LU2_R")
has    "LU2 AC2 one parent DONE and one in flight: the third unit is ordered" " $(read_writers_lu2 "$o")" " A-tBFix-3 "
has    "LU2 AC2 ...and nothing is held" "$o" '"later":[]'
has    "LU2 AC5 unattended, a DONE unit is skipped" "$o" '"skippedTerminal":["A-tBFix-1"]'
has    "LU2 AC5 ...and the roster opens past it" "$o" '"roster":[{"id":"A-tBFix-2"'
o=$(run_wf "$(build_args_lu2 '' "$LU2_S1" "$LU2_S2" ',"planState":"DONE (THIN)"')" "$LU2_R")
has    "LU2 AC5 a DONE unit passed with no spec path is skipped, never held" "$o" '"skippedTerminal":["A-tBFix-3"],"later":[]'
o=$(run_wf "$(build_args_lu2 '' "$LU2_S1"',"planState":"DONE"' "$LU2_S2"',"planState":"DONE"' "$LU2_S3"',"planState":"DONE"')" "$LU2_R")
has    "LU2 AC5 unattended, every unit DONE: the note names the mode it ran in" "$o" 'complete for UNATTENDED mode'
has    "LU2 AC5 ...over an empty roster" "$o" '"roster":[]'
# AC3: a stated parent outranks the order, and each bad argument refuses before any agent.
o=$(run_wf "$(build_args_lu2 '"inFlight":["A-tBFix-1"],' "$LU2_S1" '' ',"parents":["A-tBFix-1"]')" "$LU2_R")
same   "LU2 AC3 a stated parent in flight: the third unit is ordered beside an unstarted second" "$(read_writers_lu2 "$o")" "A-tBFix-1 A-tBFix-2 A-tBFix-3 "
check_refused_lu2() { # args · arm name · the refusal's own words · [label], LU2 AC3 by default
  o=$(run_wf "$1" "$LU2_R")
  has    "${4:-LU2 AC3} $2: refuses" "$(grep '^THROW' <<<"$o")" "$3"
  hasnt_ "${4:-LU2 AC3} $2: ...before any agent" "$o" "agent:"
}
check_refused_lu2 "$(build_args_lu2 '"inFlight":"A-tBFix-1",' '' '' '')" 'inFlight as a string' '`inFlight` must be an array of unit ids'
check_refused_lu2 "$(build_args_lu2 '"inFlight":["A-tBFix-9"],' '' '' '')" 'inFlight naming a stray' '`inFlight` names A-tBFix-9, which `units` does not carry'
check_refused_lu2 "$(build_args_lu2 '' '' '' ',"parents":"A-tBFix-1"')" 'parents as a string' 'the `parents` of A-tBFix-3 must be an array of unit ids'
check_refused_lu2 "$(build_args_lu2 '' '' '' ',"parents":["A-tBFix-9"]')" 'parents naming a stray' 'the `parents` of A-tBFix-3 names A-tBFix-9, which `units` does not carry'
check_refused_lu2 "$(build_args_lu2 '' ',"parents":["A-tBFix-2"]' ',"parents":["A-tBFix-1"]' '')" 'a cycle that leaves no unit due' 'A-tBFix-1, A-tBFix-2, A-tBFix-3 can never be due'
check_refused_lu2 "$(build_args_lu2 '' '' ',"parents":["A-tBFix-3"]' ',"parents":["A-tBFix-2"]')" 'a cycle beside a due unit' 'A-tBFix-2, A-tBFix-3 can never be due'
check_refused_lu2 "$(build_args_lu2 '"specAudit":"2026-09-20","base":"'"$FIX_B"'","round":2,"auditIds":["A-tBFix-3"],' '' '' '')" 'auditIds naming a held unit' '`auditIds` names A-tBFix-3, held back with no spec to audit'
# AC4: a full roster gets the base's sentence and an empty `later`.
o=$(run_wf "$(build_args_lu2 '' "$LU2_S1" "$LU2_S2" "$LU2_S3")" "$LU2_R")
has    "LU2 AC4 every unit specced: nothing is held" "$o" '"later":[]'
has    "LU2 AC4 ...and nextAction is the sentence it was" "$o" "$LU2_BASE"
# The audit route over a held third unit: the roster a CONVERGING round hands out beside the review skips a
# DONE unit and says to call again, and a repair may not take the order the held unit has.
LU2_AUD='"specAudit":"2026-09-20","base":"'"$FIX_B"'","subjects":[{"path":"s2","blob":"abc1234","id":"A-tBFix-2","rev":1}],'
LU2_NO='"reviewPolicy":{"findings":"blocker-high-own","unverified":"ask","leftShift":"second-occurrence","blocks":"no"},'
LU2_IN="${LU2_R%\}}"
rec CONVERGING >/dev/null
o=$(run_wf "$(build_args_lu2 "$LU2_AUD$LU2_NO" "$LU2_S1"',"planState":"DONE"' "$LU2_S2" '')" "$LU2_IN,\"workflow\":$DL20_CONV,\"record\":$_rec}")
has    "LU2 AC5 the roster beside a running review skips a DONE unit" "$o" '"roster":[{"id":"A-tBFix-2"'
has    "LU2 L4 ...and that return names the unit it skipped" "$o" '"skippedTerminal":["A-tBFix-1"]'
has    "LU2 M2 with the audit on the call again passes a round and its ids" "$o" 'the next round no call of this build has used, as `auditIds` the units of `later`'
has    "LU2 AC1 ...names the held unit" "$o" '"later":[{"id":"A-tBFix-3","order":3,"waitsFor":["A-tBFix-2"]}]'
has    "LU2 AC4 ...and says to call again" "$o" 'while the fold and its rounds go on. Then, each time a unit is dispatched'
review_out 0 1 1 >/dev/null; rec CONVERGED >/dev/null
o=$(run_wf "$(build_args_lu2 "$LU2_AUD" "$LU2_S1"',"planState":"DONE"' "$LU2_S2" '')" "$LU2_IN,\"workflow\":$_review_out,\"record\":$_rec,\"dispose\":"'{"disposed":true,"standing":[],"promoted":1,"folded":0,"promotedIds":["A-tBFix-4"],"edges":[],"placements":[{"unit":"A-tBFix-4","repairs":"none","order":3}],"summary":"d"}}')
has    "LU2 AC1 a repair of none may not sit on a held unit's order" "$o" 'was not placed beside the unit it repairs: A-tBFix-4 at order 3'
o=$(run_wf "$(build_args_lu2 "$LU2_AUD" "$LU2_S1"',"planState":"DONE"' "$LU2_S2" '')" "$LU2_IN,\"workflow\":$_review_out,\"record\":$_rec,\"dispose\":"'{"disposed":true,"standing":[],"promoted":1,"folded":0,"promotedIds":["A-tBFix-4"],"edges":[],"placements":[{"unit":"A-tBFix-4","repairs":"A-tBFix-3","order":4}],"summary":"d"}}')
hasnt_ "LU2 L2 a repair of a held unit is placed beside it" "$o" 'was not placed beside the unit it repairs'
# Every unit DONE under an audit that promoted one: the act still owed is handed out, not the empty return.
o=$(run_wf "$(build_args_lu2 "$LU2_AUD" "$LU2_S1"',"planState":"DONE"' "$LU2_S2"',"planState":"DONE"' "$LU2_S3"',"planState":"DONE"')" "$LU2_IN,\"workflow\":$_review_out,\"record\":$_rec,\"dispose\":"'{"disposed":true,"standing":[],"promoted":1,"folded":0,"promotedIds":["A-tBFix-4"],"edges":[],"placements":[{"unit":"A-tBFix-4","repairs":"none","order":4}],"summary":"d"}}')
has    "LU2 AC5 unattended, every unit DONE and one promoted: its audit is still ordered" "$o" '"nextAction":"AUDIT the promoted specs'

# ================================ TOOL-aLighterUnit-3 — THE SPECS RIDE THE CALLER'S RECORDS COMMIT
# One writer that authors the unit of order 1, read with `commitSpecs` absent, true and false. `false` starts
# no commit agent and orders the caller's commit; a bad value, or `false` beside a declared audit, refuses
# before any agent. Staged by the harness of the base, which reads no such argument.
LU3_R='{"spec-write":{"authored":["A-tBFix-1"],"alreadyPresent":[],"refused":[],"summary":"s"},"commit":{"committed":true,"sha":"'$CSHA'","why":"","specs":[{"id":"A-tBFix-1","path":"'$GH33_SF'/2026-10-13-spec-A-tBFix-1.md"}],"summary":"ok"}}'
LU3_ACT='"nextAction":"Stage the authored specs, run the bug-class checklist over them, and commit them with the records commit that dispatches the first of their units; read their paths with `dispatch.resolvePathsWith` once they are staged. Then dispatch the roster below'
o=$(run_wf "$(build_args_lu2 '"commitSpecs":false,' '' '' '')" "$LU3_R")
hasnt_ "LU3 AC3 false: no commit agent starts" "$o" 'agent:commit'
has    "LU3 AC3 ...and the log says who commits" "$o" 'log:spec stage: no commit — the caller passed `commitSpecs: false`, so A-tBFix-1 is left to the caller to commit'
has    "LU3 AC3 ...and nextAction opens with the records commit" "$o" "$LU3_ACT"
has    "LU3 AC3 ...and the authored unit stands in the roster with no path yet" "$o" '"roster":[{"id":"A-tBFix-1","order":1,"specPath":""'
o=$(run_wf "$(build_args_lu2 '"commitSpecs":false,' "$LU2_S1" "$LU2_S2" "$LU2_S3")" "$LU2_R")
has    "LU3 AC3 false with nothing authored: nextAction is the sentence it was" "$o" "$LU2_BASE"
# M7: attended mode grades the roster it hands out, never a held unit, whose spec is not written yet.
o=$(run_wf "$(build_args_lu2 '"mode":"attended",' ',"planState":"MISSING"' ',"planState":"MISSING"' ',"planState":"MISSING"')" "$LU3_R")
hasnt_ "LU2 M7 attended, a held MISSING unit refuses nothing" "$(grep '^THROW' <<<"$o")" 'THROW'
same   "LU2 M7 ...the roster is the unit specced alone" "$(sed -n 's/^RESULT .*"roster":\(\[[^]]*\]\).*/\1/p' <<<"$o" | grep -o '"id":"[^"]*"')" '"id":"A-tBFix-1"'
has    "LU2 M7 ...the two others are held" "$o" '"later":[{"id":"A-tBFix-2","order":2,"waitsFor":["A-tBFix-1"]},{"id":"A-tBFix-3","order":3,"waitsFor":["A-tBFix-1","A-tBFix-2"]}]'
has    "LU2 M7 ...and nextAction says to call again" "$(sed -n 's/^RESULT .*"nextAction":"\([^"]*\)".*/\1/p' <<<"$o")" '`inFlight`'
for lu3 in '' '"commitSpecs":true,'; do
  o=$(run_wf "$(build_args_lu2 "$lu3" '' '' '')" "$LU3_R")
  has    "LU3 AC3 [${lu3:-absent}]: the commit agent starts" "$o" 'agent:commit'
  hasnt_ "LU3 AC3 [${lu3:-absent}]: ...and nextAction leaves no commit to the caller" "$o" "$LU3_ACT"
done
check_refused_lu2 "$(build_args_lu2 '"commitSpecs":"false",' '' '' '')" 'commitSpecs as a string' '`commitSpecs` must be true or false when present, got "false"' 'LU3 AC3'
check_refused_lu2 "$(build_args_lu2 '"commitSpecs":null,' '' '' '')" 'commitSpecs as null' '`commitSpecs` must be true or false when present, got null' 'LU3 AC3'
check_refused_lu2 "$(build_args_lu2 '"commitSpecs":false,"specAudit":"2026-09-20","base":"'"$FIX_B"'",' '' '' '')" 'commitSpecs false beside specAudit' '`commitSpecs: false` is present beside `specAudit`' 'LU3 AC3'

# ================================ TOOL-dIndexedDesign-16 — THE COVERAGE READING, `coverageSemantic` under each value
# RED staged at the close by `every-exit` with no `specAudit` scheduling no `only` review.
printf -v CV16_B 'a%.0s' {1..40}
# `write_args_cv16` leaves its answer in `_cv16_a`, and `run_cv16` runs the harness over it and the four doubles.
write_args_cv16() { printf -v _cv16_a '{"repo":"/tmp/r","slug":"tBFix","scratch":"/tmp/s",%s"units":[{"id":"A-tBFix-1","order":1,"specPath":"s1","briefPath":"b1"%s},{"id":"A-tBFix-2","order":1,"specPath":"s2","briefPath":"b2"%s}]}' "$1" "${2:-}" "${2:-}"; }
CV16_AUD='"specAudit":"2026-09-20","base":"'$FIX_B'",'
CV16_SHAPE='review-shape kind=spec-audit round=1 intensity=full coverage=only at=find raw=0'
run_cv16() { # the args between scratch and units · the review's return · [a tail on each unit] · [the ids authored]
  local _cv16_r; write_args_cv16 "$1" "${3:-}"
  printf -v _cv16_r '{"spec-write":{"authored":[%s],"alreadyPresent":["A-tBFix-1","A-tBFix-2"],"refused":[],"summary":"s"},"subjects":{"subjects":[{"path":"s1","blob":"%s","tree":"%s","rev":2},{"path":"s2","blob":"%s","tree":"%s","rev":1}]},"record":{"token":"CONVERGED","exitCode":0},"workflow":%s}' "${4:-}" "$CV16_B" "$CV16_B" "$CV16_B" "$CV16_B" "$2"
  run_wf "$_cv16_a" "$_cv16_r"
}
CV16_CLEAN='{"exit":"complete","confirmed":[],"report":null,"blockers":null,"highs":null,"unverified":0,"lensesRun":1,"lensesDead":0,"note":"clean: 0 findings","shape":"'$CV16_SHAPE'"}'
o=$(run_cv16 '"coverageSemantic":"every-exit",' "$CV16_CLEAN")
w=$(grep '^wargs:' <<<"$o")
same   "CV16 AC9 every-exit with no specAudit schedules one review" "$(grep -c '^workflow:' <<<"$o")" 1
has    "CV16 ...and it is coverage only, over the pinned specs" "$w" '"coverage":"only"'
has    "CV16 ...each subject carrying its pin" "$w" '"subjects":[{"path":"s1","blob":"'$CV16_B'","id":"A-tBFix-1","rev":2},{"path":"s2"'
has    "CV16 ...a reading that found nothing is the caller's to record" "$o" 'line 1 exactly `**Serves:** coverage-lens A-tBFix-1@rev-2 A-tBFix-2@rev-1`'
has    "CV16 ...with the shape line it returned" "$o" "then the line \`$CV16_SHAPE\`"
has    "CV16 ...the roster is handed out behind it" "$o" '"roster":[{"id":"A-tBFix-1"'
hasnt_ "CV16 ...and no audit round is recorded" "$o" 'agent:record'
o=$(run_cv16 '"coverageSemantic":"every-exit",' '{"exit":"complete","confirmed":1,"report":"r.md","blockers":1,"highs":0,"unverified":0,"note":"complete","shape":"x"}')
has    "CV16 a reading with a finding: its record is committed and its spec folded" "$o" 'COMMIT the coverage reading r.md under the recording filename grammar. Fold each contradiction'
o=$(run_cv16 '"coverageSemantic":"every-exit",' '{"exit":"deferred-platform","key":"k","pending":["find:coverage"],"durable":true}')
has    "CV16 a dead coverage agent defers the call" "$o" '"exit":"deferred-platform","key":"k","pending":["find:coverage"]'
o=$(run_cv16 '"coverageSemantic":"every-exit",' '{}')
has    "CV16 a review that returned nothing is no reading" "$o" 'THROW unattended-build: the coverage-only review returned nothing'
for cv16 in '' '"coverageSemantic":"with-spec-audit",' '"coverageSemantic":"off",'; do
  o=$(run_cv16 "$cv16" "$CV16_CLEAN")
  hasnt_ "CV16 [${cv16:-absent}] with no specAudit runs no review" "$o" 'workflow:'
done
o=$(run_cv16 '' "$CV16_CLEAN")
has    "CV16 an absent value is announced and read as off" "$o" 'log:coverage: off — no `coverageSemantic` was passed'
o=$(run_cv16 '"coverageSemantic":"every-exit",' "$CV16_CLEAN" ',"planState":"DONE"')
hasnt_ "CV16 every unit terminal: nothing to read" "$o" 'workflow:'
o=$(run_cv16 '"coverageSemantic":"every-exit","commitSpecs":false,' "$CV16_CLEAN" '' '"A-tBFix-1"')
has    "CV16 specs left to the caller: the reading is owed after its commit" "$o" '"nextAction":"READ COVERAGE once the authored specs are committed'
hasnt_ "CV16 ...and none runs over a spec no blob pins" "$o" 'workflow:'
for cv16 in every-exit with-spec-audit; do
  o=$(run_cv16 "$CV16_AUD\"coverageSemantic\":\"$cv16\"," "$CV16_CLEAN")
  has  "CV16 $cv16 beside specAudit: the audit reads coverage" "$(grep '^wargs:' <<<"$o")" '"coverage":"with"'
  same "CV16 $cv16 ...in the one review" "$(grep -c '^workflow:' <<<"$o")" 1
  has  "CV16 $cv16 ...and a clean round's record carries the shape line" "$o" "then a line that is exactly \`$CV16_SHAPE\`"
done
o=$(run_cv16 "$CV16_AUD\"coverageSemantic\":\"off\"," "$CV16_CLEAN")
hasnt_ "CV16 off beside specAudit sends no coverage key" "$(grep '^wargs:' <<<"$o")" '"coverage"'
o=$(run_cv16 "$CV16_AUD\"coverageSemantic\":\"every-exit\",\"preset\":\"design-audit\"," "$CV16_CLEAN")
hasnt_ "CV16 an audit off the unit-spec preset sends none either, which the review would refuse" "$(grep '^wargs:' <<<"$o")" '"coverage"'
write_args_cv16 '"coverageSemantic":"always",'
check_refused_lu2 "$_cv16_a" 'a coverageSemantic outside the set' '`coverageSemantic` must be one of every-exit, with-spec-audit, off when present, got "always"' 'CV16'
# ---- The closing review's H1 - ONE TABLE OF WHAT THE REVIEW CAN RETURN, each shape run through the audit and through the
# ---- coverage-only review, so a shape added for one is graded on the other. RED staged at the close by the coverage branch
# ---- reading an empty report as a reading that confirmed nothing. The audit admits the last shape as far as its recorder.
while IFS='|' read -r cv16 cv16_r cv16_a cv16_c; do   # shape|the return's fields|the audit's answer|the coverage reading's
  cv16_r="{\"exit\":\"complete\",$cv16_r,\"note\":\"n\",\"shape\":\"$CV16_SHAPE\"}"
  o=$(run_cv16 "$CV16_AUD\"coverageSemantic\":\"every-exit\"," "$cv16_r")
  has    "CV16 H1 $cv16: the audit" "$o" "$cv16_a"
  o=$(run_cv16 '"coverageSemantic":"every-exit",' "$cv16_r")
  has    "CV16 H1 $cv16: the coverage reading" "$o" "$cv16_c"
  case "$cv16_c" in THROW*) hasnt_ "CV16 H1 $cv16: ...and no CLEAN record is ordered over it" "$o" '## Verdict: CLEAN' ;; esac
done <<'CV16_ROWS'
no finding raised|"confirmed":[],"report":null,"blockers":null,"highs":null,"lensesDead":0|HELD AT HAND-OUT|"nextAction":"WRITE the coverage reading, which confirmed nothing
every finding refuted|"confirmed":[],"report":null,"blockers":null,"highs":null,"lensesDead":0,"unverified":0|HELD AT HAND-OUT|"nextAction":"WRITE the coverage reading, which confirmed nothing
a confirmed finding and no path|"confirmed":1,"report":null,"blockers":1,"highs":0,"lensesDead":0,"unverified":0|THROW unattended-build: the AUDIT sub-workflow returned no report path|THROW unattended-build: the coverage-only review returned no report path beside confirmed 1
an unverified finding and no path|"confirmed":0,"report":"","blockers":0,"highs":0,"lensesDead":0,"unverified":1|THROW unattended-build: the AUDIT sub-workflow returned no report path|THROW unattended-build: the coverage-only review returned no report path beside confirmed 0, unverified 1
nothing found beside a dead finder|"confirmed":[],"report":null,"blockers":null,"highs":null,"lensesDead":1|THROW unattended-build: the AUDIT sub-workflow returned a non-integer blocker count|THROW unattended-build: the coverage-only review returned no report path
a finding and its report|"confirmed":1,"report":"r.md","blockers":1,"highs":0,"lensesDead":0,"unverified":0|agent:record|"nextAction":"COMMIT the coverage reading r.md
CV16_ROWS
# ---- The closing review's M5 - an audit's disposal moves specs past its pins, so the hand-out names each and orders the
# ---- coverage-only review ahead of the dispatch the Design exit would refuse. RED staged at the close by that branch gone.
CV16_NAT=${FA3_NAT/'"slug":"tBFix",'/'"slug":"tBFix","coverageSemantic":"every-exit",'}
CV16_PAST='"nextAction":"READ COVERAGE before the first --dispatch, once the disposal'"'"'s folds and specs are committed: '
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7"; build_dispose_fa3 1 0 '[]' '[]' "[$FA3_L7]"; rec CONVERGED >/dev/null
o=$(run_strict_fa3 "$CV16_NAT" "$_rec")
has    "CV16 M5 a unit its audit folded is named past the pin" "$o" "${CV16_PAST}A-tBFix-1 stands past this audit's pin"
has    "CV16 M5 ...ahead of the round's own route" "$o" 'round reads needs no such review. Then: RECORD this round'
o=$(run_strict_fa3 "$FA3_NAT" "$_rec")
hasnt_ "CV16 M5 ...and none is under an audit that owes no coverage" "$o" 'READ COVERAGE'
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7N"; build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$FA3_N7]" '[{"unit":"A-tBFix-2","rev":2}]'
o=$(run_strict_fa3 "$CV16_NAT" "$_rec")
has    "CV16 M5 a promoted unit and a sibling its repair rewrote are both named, once each" "$o" "${CV16_PAST}A-tBFix-4, A-tBFix-2 stand past this audit's pin"
# ---- The gap in M5's fix - a promoted blocker leaves the spec it is about at the revision the audit blocked, and only a move
# ---- of that revision clears it. So the hand-out orders the bump, names who took the blocker, and has the reading take the
# ---- unit. RED staged at the close by `bumpOrder` read as empty and `held` as none.
CV16_BUMP="BUMP the revision of the spec of each unit a promoted blocker is about, since this audit's BLOCKED verdict holds that unit until its revision moves: "
CV16_B3='{"id":3,"severity":"BLOCKER","nature":"new-mechanism","specs":["A-tBFix-1"],"unit":"A-tBFix-4","rev":1}'
build_review_fa3 1 1 0 '[{"id":3}]' "$FA3_A3"; rec BOUNDED >/dev/null
for cv16 in "$CV16_NAT" "${CV16_NAT/by-nature/promote-all}"; do   # either declared rule joins the blocker to its unit
  build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$CV16_B3]"
  o=$(run_strict_fa3 "$cv16" "$FA3_HELD" "$_rec")
  has    "CV16 M5 a promoted blocker's own unit is ordered bumped, beside who took it" "$o" "\"nextAction\":\"${CV16_BUMP}A-tBFix-1, whose blocker went to A-tBFix-4. Each bump adds a revision-log line that names the promoted unit"
  has    "CV16 M5 ...and the reading takes it beside the promotion" "$o" "are committed: A-tBFix-4, A-tBFix-1 stand past this audit's pin"
done
build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$CV16_B3]" '[{"unit":"A-tBFix-1","rev":2}]'
o=$(run_strict_fa3 "$CV16_NAT" "$FA3_HELD" "$_rec")
has    "CV16 M5 a unit its repair already moved is owed no second bump" "$o" "${CV16_PAST}A-tBFix-4, A-tBFix-1 stand past this audit's pin"
build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]"
o=$(run_strict_fa3 "${UNITS/'"slug":"tBFix",'/'"slug":"tBFix","coverageSemantic":"every-exit",'}" "$_rec")
has    "CV16 M5 with no disposal declared, the units are read from the report" "$o" "\"nextAction\":\"${CV16_BUMP}this return joins no blocker to a unit, so read them from "
has    "CV16 M5 ...and join the reading the hand-out orders" "$o" 'Add each unit so bumped to the coverage reading ordered next. READ COVERAGE before the first --dispatch'
build_review_fa3 1 1 0 '[{"id":3}]' "${FA3_A3/A-tBFix-1/A-tBFix-2}"; build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[${CV16_B3/A-tBFix-1/A-tBFix-2}]"
o=$(run_strict_fa3 "${CV16_NAT/'"specPath":"s2","planState":"READY"'/'"specPath":"s2","planState":"DONE"'}" "$FA3_HELD" "$_rec")
has    "CV16 M5 a built unit's spec is frozen, so a blocker about it orders no bump" "$o" "${CV16_PAST}A-tBFix-4 stands past this audit's pin"
build_review_fa3 0 1 1 '[{"id":7}]' "$FA3_A7"; build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[${CV16_B3/'"id":3,"severity":"BLOCKER"'/'"id":7,"severity":"HIGH"'}]"; rec CONVERGED >/dev/null
o=$(run_strict_fa3 "$CV16_NAT" "$_rec")
has    "CV16 M5 a promoted HIGH holds no unit, so none is bumped" "$o" "${CV16_PAST}A-tBFix-4 stands past this audit's pin"
hasnt_ "CV16 R2 ...and with no blocker the Design exit is not ordered read" "$o" 'READ THE DESIGN EXIT'
# ---- The review's round 2, M1's backstop - where the blocked units cannot be told apart, the Design exit holds each unit the
# ---- audit pins, so the hand-out names them all where the return shows it, and orders that exit read for what it cannot show.
# ---- RED staged at the close by `untold` read as false.
CV16_EXIT='Then: READ THE DESIGN EXIT before the first --dispatch, once the disposal'"'"'s edits and records are committed: run `python '"${PFX}${MT_KIT}"'/gen_build_index.py --design-exit tBFix`'
CV16_UNTOLD=", held because the audit's blockers cannot be told apart by unit"
rec BOUNDED >/dev/null
while IFS='|' read -r cv16 cv16_a cv16_p cv16_h; do   # case|the review's addresses|the disposition|the units held
  build_review_fa3 1 1 0 '[{"id":3}]' "$cv16_a"; build_dispose_fa3 0 1 '["A-tBFix-4"]' "[$FA3_P4]" "[$cv16_p]"
  o=$(run_strict_fa3 "$CV16_NAT" "$FA3_HELD" "$_rec")
  has    "CV16 R2 $cv16" "$o" "${CV16_BUMP}${cv16_h//@/$CV16_UNTOLD}. Each bump adds"
  has    "CV16 R2 ...and the Design exit is ordered read before the dispatch" "$o" "$CV16_EXIT"
done <<CV16_ROWS2
an item naming its unit holds that one|$FA3_A3|$CV16_B3|A-tBFix-1, whose blocker went to A-tBFix-4
a blocker under a HIGH item holds every unit the audit pins|${FA3_A3/BLOCKER/HIGH}|$CV16_B3|A-tBFix-1, whose blocker went to A-tBFix-4; A-tBFix-2@
a blocker about no unit the audit read holds every one of them|${FA3_A3/A-tBFix-1/A-tBFix-4}|${CV16_B3/A-tBFix-1/A-tBFix-4}|A-tBFix-1@; A-tBFix-2@
CV16_ROWS2

# ================================ TOOL-dIndexedDesign-5 — THE EXPERIMENT FACTORY, `experiment.js`, through the same runner
# RED staged at the close by dropping the refusal of a case key other than `id` and `input`, so a run over a case
# carrying `truth` spawns.
XP5="$HERE/experiment.js"
XP5_HEAD='"slug":"tFix","unit":"TOOL-tFix-1"'
# `write_args_xp5` leaves its answer in `_xp5_a`: the table's judging key, its fan, its reruns, then a tail on the first case.
write_args_xp5() {
  printf -v _xp5_a '{"mode":"experiment",%s,"table":{"table":{"cases":"c.json","variants":["a","b"],"fan":%s,"reruns":%s,%s},"stages":{"subject":"gov-reuse-scout","judge":"gov-reviewer"},"blocks":{"a":"BLOCK-A","b":"BLOCK-B","Returns":"ANSWER-SHAPE","Losing":"it loses"}},"cases":[{"id":"c1","input":{"q":"one"}%s},{"id":"c2","input":{"q":"two"}},{"id":"c3","input":{"q":"three"}}]}' \
    "$XP5_HEAD" "$2" "$3" "$1" "${4:-}"
}
XP5_RERUNS='{"a.medium":2,"b.medium":1}'
# The value of one JS expression over a traced run's RESULT.
read_result_xp5() { # trace · a JS expression over the RESULT object `r` -> its value, JSON unless a string
  node -e 'const r = JSON.parse(process.argv[1].split("\n").find((l) => l.startsWith("RESULT ")).slice(7)); const v = eval(process.argv[2]); console.log(typeof v === "string" ? v : JSON.stringify(v))' "$1" "$2" 2>&1
}

o=$(run_wf "{\"mode\":\"research\",$XP5_HEAD,\"question\":\"Which way?\",\"ids\":[\"TOOL-tFix-1\"]}" '{"researcher":"outcome: picked"}' "$XP5")
same   "XP5 AC1 research mode spawns one agent" "$(grep -c '^agent:' <<<"$o")" 1
has    "XP5 AC1 ...typed gov-researcher under the unit's label" "$o" $'label:tFix · TOOL-tFix-1 · researcher\nagent:researcher\ntype:researcher:gov-researcher'
same   "XP5 AC1 ...and the record opens with its bindings and its kind line in a paragraph of its own" "$(read_result_xp5 "$o" 'r.record')" \
  $'**Serves:** research TOOL-tFix-1\n**Caused-by:** TOOL-tFix-1\n\nkind: research-return\n\noutcome: picked'

write_args_xp5 '"scorer":"scouted-seam"' 2 "$XP5_RERUNS" ',"truth":"SENTINEL"'
o=$(run_wf "$_xp5_a" '{"subject":{"seams":[]}}' "$XP5")
has    "XP5 AC2 a case key other than id and input refuses, naming it" "$o" 'THROW experiment: case c1 carries truth'
hasnt_ "XP5 AC2 ...before any spawn" "$o" 'agent:'
hasnt_ "XP5 AC2 ...and the withheld value reaches no prompt" "$o" 'SENTINEL'
write_args_xp5 '"scorer":"scouted-seam"' 2 "$XP5_RERUNS"
o=$(run_wf "$_xp5_a" '{"subject:a@medium#1:c1":"not json","subject:a@medium#2:c1":"```json\n{\"seams\": []}\n```","subject":{"seams":[]}}' "$XP5")
same   "XP5 AC2 one agent per case for each run of each reruns key" "$(grep -c '^prompt:' <<<"$o")" 9
same   "XP5 AC2 ...each prompt holding one Returns block" "$(grep '^promptjson:' <<<"$o" | grep -o '## Returns' | wc -l | tr -d ' ')" 9
same   "XP5 AC2 ...and its own variant's block" "$(grep '^prompt:subject:a@' <<<"$o" | grep -c 'BLOCK-A')$(grep '^prompt:subject:b@' <<<"$o" | grep -c 'BLOCK-B')$(grep '^prompt:subject:b@' <<<"$o" | grep -c 'BLOCK-A')" 630
same   "XP5 AC2 ...at the level its key names" "$(grep '^effort:' <<<"$o" | sed 's/.*://' | sort -u)" medium
same   "XP5 AC3 fan 2 never puts three agents in one batch" "$(sed -n 's/^parallel://p' <<<"$o" | sort -rn | head -1)" 2
same   "XP5 AC4 the arms, each varying one key from its base" \
  "$(read_result_xp5 "$o" 'r.manifest.arms.map((a) => a.name + "<" + a.base + ":" + a.dispatched).join(" ")')" \
  'a@medium#1<null:3 a@medium#2<a@medium#1:3 b@medium#1<a@medium#1:3'
same   "XP5 AC4 ...the settings a base and its arm differ in" \
  "$(read_result_xp5 "$o" 'r.manifest.arms.filter((a) => a.base).map((a) => { const b = r.manifest.arms.find((x) => x.name === a.base); return Object.keys(a.settings).filter((k) => a.settings[k] !== b.settings[k]).join("+") }).join(" ")')" 'rerun variant'
same   "XP5 AC4 an answer that is no JSON is null and is not retried" "$(read_result_xp5 "$o" 'r.results["a@medium#1"].c1')$(grep -c '^agent:subject:a@medium#1:c1$' <<<"$o")" null1
same   "XP5 AC4 ...and one whole-answer fence is taken off" "$(read_result_xp5 "$o" 'r.results["a@medium#2"].c1')" '{"seams":[]}'
write_args_xp5 '"scorer":"scouted-seam"' 99 "$XP5_RERUNS"
o=$(run_wf "$_xp5_a" '{}' "$XP5")
has    "XP5 AC3 a fan above the agent limit refuses naming fan" "$o" 'THROW experiment: `fan` must be an integer from 1 to'
hasnt_ "XP5 AC3 ...before any spawn" "$o" 'agent:'
write_args_xp5 '"scorer":"scouted-seam"' 2 '{"a.medium":1,"b.medium":1,"z.medium":1}'
o=$(run_wf "$_xp5_a" '{}' "$XP5")
has    "XP5 S3 a reruns key naming no listed variant refuses" "$o" 'names the variant z, which `variants` does not list'
write_args_xp5 '"scorer":"scouted-seam"' 2 '{"a.medium":1,"b.high":1}'
o=$(run_wf "$_xp5_a" '{}' "$XP5")
has    "XP5 S4 a variant sharing no level with the first refuses, since no arm of it varies one key" "$o" 'the variant b runs at no level the first variant, a, runs at'
write_args_xp5 '"scorer":"scouted-seam"' 2 '{"a.medium":1,"a.high":1,"b.medium":1,"b.low":1}'
o=$(run_wf "$_xp5_a" '{"subject":{"seams":[]}}' "$XP5")
same   "XP5 S4 a level the first variant lacks varies effort from its own variant" \
  "$(read_result_xp5 "$o" 'r.manifest.arms.map((a) => a.name + "<" + a.base).join(" ")')" 'a@medium#1<null a@high#1<a@medium#1 b@medium#1<a@medium#1 b@low#1<b@medium#1'

write_args_xp5 '"judge":"k.json"' 2 '{"a.medium":1,"b.medium":1}'
o=$(run_wf "$_xp5_a" '{"subject":{"seams":[]},"judge":{"L1":{"score":1},"L2":{"score":2}}}' "$XP5")
same   "XP5 AC5 one judge per case" "$(grep -c '^agent:judge:' <<<"$o")" 3
hasnt_ "XP5 AC5 ...and no judge prompt names an arm" "$(grep '^prompt:judge:' <<<"$o")" '@medium'
same   "XP5 AC5 ...the returned key fixing no arm to one label" \
  "$(read_result_xp5 "$o" '["a@medium#1", "b@medium#1"].map((arm) => new Set(Object.values(r.labelKey).map((m) => Object.keys(m).find((l) => m[l] === arm))).size).join(" ")')" '2 2'

# FLOOR_ASSERTIONS — a shrink-only pin on the EXECUTED count, not on the written one. Authored from a
# static count of the `same`/`has`/`hasnt_` sites in this file — `grep -cE '^\s*(same|has|hasnt_) '`
# over it, 326 at 1d8530e7 (TOOL-aWokenSentinel-21) — at ~10 % headroom, rounded down, because the
# pass that wrote this line may not run the suite; the first green under GATE_SELFTESTS=1 or
# run-selftests.sh --kit <prefix>/workflows confirms the executed count against it. The inline
# `n=$((n+1))` sites — the RA6 branch's among them, the one region that can SKIP — are not in
# the static count, so it is a LOWER bound on what a green run executes. Lower it in a reviewed
# diff or not at all.
# On the origin/main side: TOOL-aEvidencedLens-8 raised it by the 17 static sites its arms added (478 to
# 495), its seven-arm S1 loop counted once. TOOL-aEvidencedLens-21 raised it by the 8 static sites its
# arms added, 371 to 379: the four-pair prelude loop's two sites counted once, and six D21 sites.
# RAISED 293 -> 294 by TOOL-aMendedFleet-111: the spec-audit call's `workerType` arm (1).
# MERGED 293 -> 380: theirs raised by 86 to 379, ours by 1 to 294; the merge carries both.
# On the aGraftedHelix side:
# RAISED 293 -> 301 by TOOL-aGraftedHelix-3: the eight GH3 sites, counted off the block — the resolver's
# checklist forwarded and logged (2), its absence warned with no key passed (2), the caller's precedence
# (2) and the rendered resolver prompt's instruction (2).
# RAISED 301 -> 365 by TOOL-aGraftedHelix-15: its 64 static sites, counted with the grep above as 443 at
# the unit's parent and 507 after — the GH15 block's 63 and the writers' arm's new absence. The block's
# refusal loop runs five of them five times, so it executes 83, and the floor stays a lower bound.
# RAISED 365 -> 387 by TOOL-aGraftedHelix-16: its 22 static sites, counted with the grep above as 507 at
# the unit's parent and 529 after — the channel canary, the block's shape (3), the real-git run (14)
# and the dirty-input variant (4). All of them sit on the path a green run takes.
# RAISED 387 -> 399 by TOOL-aGraftedHelix-21: its 12 static sites, counted with the grep above as 529 at
# the unit's parent and 541 after — the listing row split in two (+1), the record lost at step 1 (4), the
# record lost after step 4 with its cleanup and re-run (5) and the foreign deletion (2). All of them sit
# on the path a green run takes.
# RAISED 399 -> 407 by TOOL-aGraftedHelix-28: its 8 static sites, counted with the grep above as 541 at
# the unit's parent and 549 after — the review-only layout's skip line (1), the stub catalogue's SKIP
# (2), the real catalogue's agreement (2), the reworded head's DRIFT (2) and the checker's --selftest
# (1). All of them sit on the path a green run takes.
# On origin/main, in parallel from the same 293: TOOL-aEvidencedLens-5 raised it to 354,
# TOOL-aEvidencedLens-8 by the 17 static sites its arms added (478 to 495), its seven-arm S1 loop
# counted once, and TOOL-aEvidencedLens-21 by the 8 static sites its arms added, 371 to 379: the
# four-pair prelude loop's two sites counted once, and six D21 sites. 86 in all.
# MERGED 293 + 114 (aGraftedHelix) + 86 (aEvidencedLens) = 493, then RAISED 493 -> 495 by the merge's
# two new GH3 sites, a caller checklist with no `- ` item refused (2); no arm was dropped. Counted with
# the grep above: 435 at the merge base, 549 on aGraftedHelix, 503 on origin/main, 619 merged.
# RAISED 495 -> 502 by TOOL-aGraftedHelix-29: its 7 static sites, counted with the grep above as 619 at
# the unit's parent and 626 after — the pinned base forwarded, logged and unwarned (3), no base kept
# and warned (2), and a base of another shape forwarding nothing and warned (2). All of them sit on the
# path a green run takes.
# RAISED 502 -> 509 by TOOL-aGraftedHelix-32: its 7 static sites — the pre-staged entries run of the
# spec commit block (4) and the pathless-commit ban over its two fixture scripts (3). All of them sit
# on the path a green run takes.
# RAISED 509 -> 532 by TOOL-aGraftedHelix-33: its 23 static sites, counted with the grep above as 633 at
# the unit's parent and 656 after — four spellings to one commit (8), five more placed (2), the
# unplaceable loop (3, run seven times, so it executes 21), the H1 disagreement (4), the absolute pair
# folding equal (3) and the attended path entry (3). All of them sit on the path a green run takes.
# RAISED 532 -> 554 by TOOL-aGraftedHelix-35: its 22 static sites, counted with the grep above as 656 at
# the unit's parent and 678 after — the GH15 merged-head arm rewritten into three (+2), the real-checker
# arm (9), the omission arm (4), and the prompt and log arms (7, two of them in a loop run twice, so it
# executes 9). All of them sit on the path a green run takes.
# RAISED 554 -> 565 by TOOL-aGraftedHelix-36: 11 executed, its static sites counted with the grep above
# as 678 at the unit's parent and 681 after — the GH29 no-base and other-shape arms rewritten into one
# refusal loop of four sites run twice plus the named value (8 + 1, replacing 4), the commit pass's form
# loop (one site run four times) and its mid-literal line (1), and the real-tree graded floor, counted by
# hand (1). Measured on a slice of the GH3, GH29, GH15, BT3 and GH33-GH35 blocks behind this prologue on
# node a, 2026-10-06. All of them sit on the path a green run takes.
# MERGED 379 -> 566 at the reconcile of local main into origin/main: base 379, plus aMendedFleet's 1
# (380) and aGraftedHelix's 186 (565).
# RAISED 566 -> 612 by TOOL-aOrientedCast-4: 46 of its 49 static sites, counted with the grep above as
# 692 at the unit's parent and 741 after. The three left out compare against the harnesses at the
# unit's base and skip out loud where that commit is absent. Its loops run them 74 times on a slice of
# the block behind this prologue on node a, 2026-10-11, and 47 of those read RED on the base harnesses.
# RAISED 612 -> 631 by TOOL-aOrientedCast-10: its 19 static sites, counted by hand off the OC10 block —
# the three-run loop (1), the spawned levels and forwarding (7), the skeptic-only run (3), the absent
# run (1), the build refusal loop (2), the unit's level, log and typed level (3) and its refusal loop
# (2). Its loops run them 31 times. Not measured by a run: the pass that wrote it runs no suite.
# RAISED 631 -> 643 by TOOL-aOrientedCast-15: the three OC4 byte comparisons no longer skip, since
# they compare with an empty-roles run of the current harness rather than a historical commit (3),
# and nine new static sites, counted by hand off the OC4 block — the untyped spec and disposal spans
# and the stamp's absence (4), the child loop's four spans (4) and the deferral's reuse span (1). Its
# loops run the twelve 19 times. Not measured by a run: the pass that wrote it runs no suite.
# RAISED 643 -> 658 by TOOL-aOrientedCast-27: its 15 static sites, counted by hand off the OC27 block —
# the spec and commit labels (3), the audit labels (3), the unit loop's label, identity and return (3)
# and the build harness's three identities and returns (6). Its loop runs the three twice, so it
# executes 18. Its moved trace reads were counted already, and the above-cap writer read is one site
# still. Not measured by a run: the pass that wrote it runs no suite.
# RAISED 658 -> 667 by TOOL-dRenderedAnchor-6: its 9 static sites, counted by hand off the RA6 block —
# RA6-1's three counts and its check mode's two, RA6-2's three counts and its --check. Each runs once,
# inside the unattended-adopter guard. Not measured by a run: the pass that wrote it
# runs no suite.
# RAISED 667 -> 686 by TOOL-dRenderedAnchor-7: its 19 static sites, counted by hand off the RA6 and RA7
# blocks — RA6-1's re-run count and exit (2), RA7-1's line and exit (2), RA7-2's suppressed run (3) and
# its empty-value run (2), RA7-3's two refusals, each a line, an exit and an absence (6), and RA7-4's two
# runs, each an exit and a last line (4). Each runs once, inside the unattended-adopter guard PV-AC12
# shares. Not measured by a run: the pass that wrote it runs no suite.
# RAISED 686 -> 691 by TOOL-dTrueNorth-5: its 5 static sites, counted by hand off the TN5 block — the
# callee's pinned subject and the demanded pinned line (2), the pinless resolver entry (1) and the
# pinless caller subject by each field (2). Each runs once. Not measured by a run: the pass that wrote
# it runs no suite.
# RAISED 691 -> 693 by TOOL-dTrueNorth-13: its 2 static sites, counted by hand off the TN13 lines — the
# demanded Reviewed: line and the absent unprefixed one (2). Each runs once. Not measured by a run: the
# pass that wrote it runs no suite.
# RAISED 693 -> 704 by TOOL-dGroundRules-74: its 11 static sites, counted by hand off the DGR74 block —
# the liveness arm (1), the old hook's exit, two stderr lines and three harness spans (6), and the
# denying hook's exit, two lines and the unchanged harness (4). Each runs once. Not measured by a run:
# the pass that wrote it runs no suite.
# RAISED 704 -> 747 by TOOL-dFoldedAudit-3: its 43 static sites, counted with the grep above off the
# FA3 block — the refusal helper (5), AC1 (7, one in a loop run seven times), the row and skip arms S6
# to S8 (6), AC3 (9), AC5 (2), AC6 (7), AC7 (4), AC8 (2) and AC9 (1). The helper runs nine times, so
# the block executes 89. Not measured by a run: the pass that wrote it runs no suite.
# RAISED 747 -> 756 by TOOL-dFoldedAudit-4: its 9 static sites, counted with the grep above off the FA4
# block — AC1 (3, one in a loop run six times), S2 (3) and AC4 (3). Its eight calls of the FA3 refusal
# helper add no static site and execute 40, so the block executes 54. Not measured by a run: the pass
# that wrote it runs no suite.
# RAISED 756 -> 778 by TOOL-dFoldedAudit-5: its 22 static sites, counted with the grep above off the FA5
# block — AC11 (6, one in a loop run eleven times), S5 (6), AC12 (4), AC13's two absences (2), row 17's two
# passes (2) and AC16 (2). Its five calls of the FA3 refusal helper add no static site and execute 25, so
# the block executes 57. Not measured by a run: the pass that wrote it runs no suite.
# RAISED 778 -> 815 by TOOL-dFoldedAudit-12: the 37 its block executes, as its New arm lines state, from
# 21 static sites counted with the grep above — AC1 (9, a loop run seven times), AC3 (4, the order helper's
# one site), AC2 (5), AC4 (5), AC5 (5), AC6 (4), AC7 (3) and AC8 (2). Not measured by a run: the pass that
# wrote it runs no suite.
# RAISED 815 -> 899 by TOOL-dFoldedAudit-15: the 84 its block executes, as its New arm lines state — AC9 (13),
# AC10 (2), AC13's six calls of the FA3 refusal helper (30), AC20 (2 and one call, 7), AC22 (1, one call and
# 2, 8), AC17 (2 and three calls, 17), AC21 (5) and AC25 (2). Not measured by a run: the pass that wrote it
# runs no suite.
# RAISED 899 -> 903 by TOOL-dFairHearing-3: the four `FH3 AC9` sites, two absences on a call without the
# arguments and two forwarded values on one with them. Not measured by a run: the pass that wrote it runs
# no suite.
# RAISED 903 -> 905 by TOOL-dFairHearing-9: the two `FH9 AC8` sites, the absence on a call without
# `lensNotes` and the forwarded per-preset value on one with it. Not measured by a run: the pass that
# wrote it runs no suite.
# RAISED 905 -> 920 by TOOL-dFairHearing-43: the `FH43 AC3` sites, four absences, four forwarded values, the
# population's own check and the pin's six distinct key and value rows (its two lines differ in `walk` alone).
# Not measured by a run: the pass that wrote it runs no suite.
# RAISED 920 -> 925 by TOOL-dFairHearing-48: the five `FH48 AC4` sites, the result, its exit and gaps, and the
# two absences. Counted by reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 925 -> 940 by TOOL-aNimbleMend-7: the `passLegs` sites, nine on the child's return, log and prompt,
# the refusal loop's two counted once, and four on `dispatch.args` across the two modes. Counted by
# reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 940 -> 950 by TOOL-aNimbleMend-15: ten `passLegs` sites on the child, the absent relative rev,
# the prompt's request for a base in two modes, the fallback sentence three times with one absence, and the
# ill-shaped sha's three. Counted by reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 950 -> 954 by TOOL-aLightenedLoop-3: the four `LL3` sites, `dispatch.declare` in the default
# return and absent from the attended one, and the child's new opening present and its old one absent.
# Counted by reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 950 -> 1000 by TOOL-aTwinnedPass-1: the 50 its `TP1` group executes — T1 9, T2 4, T3 6 (three
# absences on each of two fixtures), T4 3, T5 3, and T6 25 (five passBase refusals of two, the full-sha
# spawn, four writes refusals of two, three unpaired calls of two). Counted by reading, not measured by
# a run: the pass that wrote it runs no suite.
# RAISED 1000 -> 1028 by TOOL-aTwinnedPass-4: the 28 its TP4 group executes — six hostile cases of four, the old spelling's two, and one each for the segment past the id and the backslash form. Counted by reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 1028 -> 1039 by TOOL-aTwinnedPass-11: the 11 its TP11 group executes — the wf_ return's three, the hostile wf_ tail's four, and two each for the wf_ name off the structure and the name under neither prefix. Counted by reading, not measured by a run: the pass that wrote it runs no suite.
# MERGED at TOOL-aTwinnedPass-13's reconcile of local main at a76c6afe7: the base 950 at aebbb4a72, plus main's 4
# (TOOL-aLightenedLoop-3), plus this branch's 89 (TOOL-aTwinnedPass-1's 50, -4's 28 and -11's 11) = 1043.
# RAISED 1043 -> 1069 by TOOL-dDeclaredLoop-20: the 26 its `DL20` group executes — AC1's three, AC8's six, AC6's
# three bounds, its routes' five and the prompt's ask sentence, AC7's prompt command and its seven class-count
# sites. Counted by reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 1069 -> 1071 by TOOL-dDeclaredLoop-56: AC36's two class-count sites over two rounds of one review.
# Counted by reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 950 -> 958 by TOOL-aTrimmedWait-1: the `TW1 AC5` sites, two per writer mode across the loop's two
# modes, two on the commit prompt, and the refused commit's throw and absent roster. Counted by reading,
# not measured by a run: the pass that wrote it runs no suite.
# MERGED at TOOL-aTrimmedWait-12's reconcile of local main at 5d48501da: the base 950 at 846d51d39, plus main's 93
# (TOOL-aLightenedLoop-3's 4, TOOL-aTwinnedPass-1's 50, -4's 28 and -11's 11), plus this branch's 8 (TOOL-aTrimmedWait-1) = 1051.
# MERGED at dDeclaredLoop's reconcile of origin/main 4e6ac5f7c, 2026-11-18: the base 1043 at 5d48501da, plus main's 8 (TOOL-aTrimmedWait-1), plus this branch's 28 (TOOL-dDeclaredLoop-20 and -56) = 1079.
# RAISED 1079 -> 1082 by TOOL-dBoundRoles-90: its `DBR90` group executes 20 — AC1's three, AC2's two, AC3's two,
# AC5's three, AC4's nine, and AC6's hand-out row beside the absence that replaces one — less the 17 DBR5 rows
# they stand for, the builder's seven and the child's refusals' ten. Counted by reading, not measured by a run:
# the pass that wrote it runs no suite.
# RAISED 1082 -> 1085 by TOOL-dBoundRoles-92: the 3 its `DBR92` group executes. Counted by reading, not measured
# by a run: the pass that wrote it runs no suite.
# RAISED 1085 -> 1114 by TOOL-dFreeFlow-2: its `FF2` rows, the child's 25 (AC2's seven, AC3's four, AC4's six,
# AC5's eight) and the hand-out's 4 (AC6), and 1114 -> 1116 by its fourth refusal's 2 (S2). Counted by reading,
# not measured by a run: the pass that wrote it runs no suite.
# RAISED 1116 -> 1136 by TOOL-dFreeFlow-3: its 20 `FF3` rows, AC6's seven, AC7's eight and AC8's five.
# Counted by reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 1136 -> 1141 by TOOL-dFreeFlow-14: its 5 `FF14` rows, AC3's one, AC15's two and AC16's two.
# Counted by reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 1141 -> 1144 by TOOL-dQuickFold-5: its 6 `QF5` rows, AC6's one and AC7's five, in place of the three QF2
# AC2 rows. Counted by reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 1144 -> 1146 by TOOL-aCountedHours-37: its `CH37` rows on the return's `nextAction`, one more on the
# child's committed pass and one more on T4; every other row it moved keeps its count. Counted by reading, not
# measured by a run: the pass that wrote it runs no suite.
# RAISED 1146 -> 1152 by TOOL-aCountedHours-38: its 7 `CH38` rows, three on the shared prompt and four on the two
# worktree prompts, less the FF14 row whose sentence is gone. Counted by reading, not measured by a run: the
# pass that wrote it runs no suite.
# RAISED 1152 -> 1160 by TOOL-aCountedHours-39: its 9 `CH39` rows, seven on the hand-out and two on the file's
# header, in place of the one row that held the retired sentence. Counted by reading, not measured by a run:
# the pass that wrote it runs no suite.
# RAISED 1160 -> 1162 by TOOL-aCountedHours-37's fix pass: its 2 `CH37 M5` rows, one with `passBase` and one
# without. Counted by reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 1162 -> 1169 by TOOL-aCountedHours-39's fix pass: its 4 `CH39 H4` rows on `startGroup` and 3 `CH39 M7`
# rows, the READY absence and the two attended sentences; six older rows changed their text and keep their count.
# Counted by reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 1169 -> 1174 by TOOL-aCountedHours-39's second fix pass: its `CH39 H4 M2` and `M3` rows, three on
# `startGroup` and two on the verbs guide; the help page's row is not counted, since an install may lack the page.
# Counted by reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 1174 -> 1211 by TOOL-aLighterUnit-2: the 37 its `LU2` group executes, measured by running that group
# alone against the render. The whole suite was not run: the pass that wrote it runs no suite.
# RAISED 1211 -> 1233 by TOOL-aLighterUnit-3: the 22 its `LU3` rows execute, three on the fold, four on the
# child's two prompts and fifteen on `commitSpecs`; the older rows it moved keep their count. Measured by running
# those groups alone against the render. The whole suite was not run: the pass that wrote it runs no suite.
# RAISED 1233 -> 1249 by TOOL-aLighterUnit-4: the 16 its `LU4` rows execute, four on each of four prompts; the
# older rows it moved keep their count. Measured by running those rows alone against the render. The whole suite
# was not run: the pass that wrote it runs no suite.
# RAISED 1249 -> 1261 by TOOL-aLighterUnit-4's fix pass: its 11 new `LU2` rows, two each on H1 and M2, four on M7
# and one each on L1, L2 and L4, and the `LU4 M3` row; the older row it moved keeps its count. Measured by running
# those groups alone against the render. The whole suite was not run: the pass that wrote it runs no suite.
# RAISED 1261 -> 1264 by TOOL-aLighterUnit-4's second fix pass: its three `LU4 H1` rows. Measured by running those
# rows alone against the render. The whole suite was not run: the pass that wrote it runs no suite.
# LOWERED 1144 -> 1135 by TOOL-dFurnishedOrders-4: the 16 `prebuild` rows and the two PV-AC12 rows go with what they
# read, and its 9 `FO4` rows stand in. Counted by reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 1135 -> 1146 by TOOL-dFurnishedOrders-19: its 11 `FO19` rows, the child's nine and the hand-out's two. Counted by
# reading, not measured by a run: the pass that wrote it runs no suite.
# RAISED 1146 -> 1155 by TOOL-dFurnishedOrders-30: its 9 `FO30` rows. Counted by reading, not measured by a run: the
# pass that wrote it runs no suite.
# JOINED at 1275 when the two builds met: each side's own increments over the shared base.

# RAISED 1155 -> 1156 by TOOL-dRedeemedHarness-6: its one `DBR90 AC4` row, a write ordered in a prompt unit. Counted
# by reading, not measured by a run: the pass that wrote it runs no suite.
# JOINED at 1276 when dRedeemedHarness merged main: 1275 and that build's 1 over the shared 1155.
# RAISED 1276 -> 1303 by TOOL-dIndexedDesign-16: its 27 `CV16` rows. Measured by running that group alone against
# the render. The whole suite was not run: the pass that wrote it runs no suite.
# RAISED 1303 -> 1326 by TOOL-dIndexedDesign-5: its 23 `XP5` rows, measured by running that group alone.
# RAISED 1326 -> 1345 by the fix pass of the closing review of TOOL-dIndexedDesign-16: 19 rows, its `CV16 H1` and `CV16 M5` ones,
# measured by running the `CV16` group alone.
# RAISED 1345 -> 1354 by the same review's second fix pass: the 9 `CV16 M5` rows of a promoted blocker, measured the same way.
# RAISED 1354 -> 1361 by the fix pass of that review's round 2: the 7 `CV16 R2` rows, measured the same way.
# JOINED at 1366 when aStraightErrand merged main: 1361 and that build's 5 over the shared 1276, two needles of the
# `FF2 AC2` loop and its three rows. Counted by reading, not measured by a run.
# RAISED 1366 -> 1367 by the fix pass of TOOL-aPunctualBrief-3: its one `PB3` row. Measured by running that row alone
# against the render. The whole suite was not run: the pass that wrote it runs no suite.
# RAISED 1367 -> 1370 by the last fix pass of TOOL-aPunctualBrief-1: its three `PB1` rows. Measured by running those rows
# alone against the render. The whole suite was not run: the pass that wrote it runs no suite.
FLOOR_ASSERTIONS=1370
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent"; st=1; }
# NOTHING RUNS AFTER THE TERMINAL EXIT (TOOL-dUnstalledConvoy-19): the floor cannot see an arm
# appended past `exit $st`, and neither can check-arms.py or the summary line. One grep can. The
# range starts at the exit line itself, so a suite with nothing after it reads exactly 1; a comment
# or a blank line after it is not counted.
[ "$(sed -n '/^exit \$st$/,$p' "$0" | grep -cvE '^\s*(#|$)')" = 1 ] || { echo "FAIL a line follows the terminal exit and can never run"; st=1; }

echo "--- $n arms, exit $st"
[ "$st" = 0 ] && echo "PASS ($n assertions)"
exit $st
