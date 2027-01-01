#!/usr/bin/env bash
# Runnable check for gate-guard.js — the PreToolUse guard that refuses the flagged merge bar and
# every self-test suite while the unattended run on the current branch is before VERIFYING.
# Run: bash <prefix>/runtime/gate-guard.test.sh   (exit 0 = all pass)
#
# WITHHELD FROM THE BAR AND FROM ADOPTERS, like every suite in this kit: its subject is the hook's
# predicate and key, which move only when this file's sibling moves. `run-unattended-gates.sh`
# enumerates it through the budget row; the main loop runs it at VERIFYING, where the hook itself
# admits the invocation. A build pass never runs it — the hook this suite tests would deny the
# invocation at BUILDING, which is the whole point, and the pass observes each arm by feeding the
# hook the arm's payload directly instead (spec TOOL-aDeferredBar-3 §6).
#
# WHAT THIS FILE DOES NOT CHECK, stated up front because a structural check reads as a semantic one
# to everybody who did not write it: it does not prove the hook is WIRED (the adopter's --check arm
# and check-hook-destinations.sh own that), and it does not prove the predicate is complete over
# real usage — that is the corpus probe in the build record, which ran it over every shell call in
# the operator's transcript store and walked the near-misses by hand.
#
# EVERY ARM DRIVES ITS OWN TREE. The hook keys on a `.git` HEAD, a conf and a run-state record, so
# every fixture is a scratch tree under mktemp -d carrying exactly those three and never the real
# tree: an arm that inherited the real repository would measure a different thing on every branch
# and pass green on the ones where no run was live.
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "gate-guard.test: not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
case "$KIT_REL" in */*) PFX="${KIT_REL%/*}/" ;; *) PFX="" ;; esac
HOOK="$HERE/gate-guard.js"
# The driver stays the unattended kit's (TOOL-dWellOiledMachine-28 S3), found as this install's hooks find it, through
# `driver.sh --dir` beside this file.
DRV_HERE=$(bash "$HERE/driver.sh" --dir </dev/null) && DRV_HERE=$(cd "$DRV_HERE" && pwd) \
  || { echo "gate-guard.test: driver.sh --dir found no unattended kit beside $HERE"; exit 2; }
DRIVER="$DRV_HERE/unattended.sh"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
pass=0; fail=0

# TOOL-aRepatriatedFork-46: a kit is named by the name its directory has in THIS install, never
# as a literal segment: this suite's own from where it sits, a sibling's through the resolver,
# which reads the install receipt first. The commands below are the ones a session would type in
# this install, so they spell each kit by that NAME. The resolver is carried INLINE; it was sourced
# from a probe of the library directory beside this kit, which ships nowhere.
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
TESTPY=$(resolve_python) || { echo "gate-guard.test: no usable python"; exit 2; }
KIT_NAME="${KIT_REL##*/}"
RUN_GATES_DIR=$(resolve_kit_dir "$TESTPY" run-gates run-gates.sh "$HERE") || exit 2
RUN_GATES="${RUN_GATES_DIR##*/}"
GOVKIT_DIR=$(resolve_kit_dir "$TESTPY" govkit govkit.py "$HERE") || exit 2
GOVKIT="${GOVKIT_DIR##*/}"
MT_KIT_DIR=$(resolve_kit_dir "$TESTPY" memory-tree gotchas.py "$HERE") || exit 2
MT_KIT="${MT_KIT_DIR##*/}"
# TOOL-dWellOiledMachine-21 S5: the hooks kit's render-message.js, which run-lease.js loads for the lease deny.
RM_KIT_DIR=$(resolve_kit_dir "$TESTPY" hooks render-message.js "$HERE") || exit 2
RENDER_MESSAGE="${HERE%/"$KIT_REL"}/$RM_KIT_DIR/render-message.js"

# The payload's `cwd` must be a path node resolves on this host: MSYS spells a scratch dir /tmp/x
# where node wants C:/..., and a cwd node cannot walk keys nothing, which passes every deny arm for
# the wrong reason.
resolve_native() { cygpath -m "$1" 2>/dev/null || printf '%s' "$1"; }

# build_fixture <phase> [fact-line ...] -> a scratch tree: .git/HEAD on refs/heads/fxFix, a conf, one record.
# The default record is run-branch-anchored and carries branch-ref: refs/heads/fxFix, which is the
# fallback key; arms that need another shape pass their own fact lines. Every record carries the
# lease fact `session: tSess-1`, which the question arm keys on and the bar arm never reads.
build_fixture() {
  local d; d=$(mktemp -d "$TMP/fxFix.XXXXXX")
  mkdir -p "$d/.git" "$d/memory/builds/fxFix"
  printf 'ref: refs/heads/fxFix\n' > "$d/.git/HEAD"
  printf 'MEMORY_ROOT=memory\n' > "$d/.unattended.conf"
  { printf '# fxFix\n\n## Run facts\nwitness: abc\nphase: %s\nsession: tSess-1\n' "$1"; shift
    if [ "$#" = 0 ]; then printf 'anchor-kind: run-branch\nbranch-ref: refs/heads/fxFix\n'
    else for l in "$@"; do printf '%s\n' "$l"; done; fi
  } > "$d/memory/builds/fxFix/RUN.md"
  printf '%s' "$d"
}

# run <name> <expected_exit> <fixture> <command-text> [tool] — the payload is BUILT, never
# hand-spliced; a Windows path carries backslashes and those are the top JSON breaker.
run() {
  local name=$1 want=$2 fix=$3 cmd=$4 tool=${5:-Bash}
  local payload got
  payload=$("$TESTPY" -c 'import json,sys; print(json.dumps({"tool_name":sys.argv[1],"cwd":sys.argv[2],"tool_input":{"command":sys.argv[3]}}))' "$tool" "$(resolve_native "$fix")" "$cmd")
  # THE LIVENESS GUARD. The hook exits 0 on unparseable stdin by design, so a builder that produced
  # nothing makes every ALLOW arm pass for the wrong reason. Its own failing case is the meta-arm.
  case "$payload" in *'"command"'*) ;; *) echo "FAIL $name (the payload builder produced nothing)"; fail=$((fail+1)); return;; esac
  printf '%s' "$payload" | node "$HOOK" >/dev/null 2>"$TMP/err"
  got=$?
  if [ "$got" = "$want" ]; then echo "ok   $name (exit $got)"; pass=$((pass+1))
  else echo "FAIL $name (exit $got, want $want)"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
}
# check_names <name> <token> — the LAST run's stderr carries an indented line naming the token.
check_names() {
  if grep -qE "^  (flag|suite|runner): $2\$" "$TMP/err"; then echo "ok   $1 names $2"; pass=$((pass+1))
  else echo "FAIL $1 does not name $2"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
}
run_raw() { # name expected_exit payload
  printf '%s' "$3" | node "$HOOK" >/dev/null 2>&1
  local got=$?
  if [ "$got" = "$2" ]; then echo "ok   $1 (exit $got)"; pass=$((pass+1))
  else echo "FAIL $1 (exit $got, want $2)"; fail=$((fail+1)); fi
}

B=$(build_fixture BUILDING)
BAR='GATE_SELFTESTS=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"''
D4='bash '"${PFX}${KIT_NAME}/check-unattended.test.sh"''

# ---- fail-open: the hook must never be the reason a good command dies -----------------------------
run_raw "empty stdin -> allow"        0 ''
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fail:-0}" = 0 ] && echo "PASS (${pass:-1} assertions)" || echo "FAIL (${pass:-1} assertions)"; [ "${fail:-0}" = 0 ] && exit 0; exit 1; fi
run_raw "non-JSON stdin -> allow"     0 'not json at all'
run_raw "JSON null -> allow"          0 'null'
run_raw "unrelated tool -> allow"     0 "{\"tool_name\":\"Read\",\"cwd\":\"$(resolve_native "$B")\",\"tool_input\":{\"command\":\"$D4\"}}"
run_raw "no command key -> allow"     0 "{\"tool_name\":\"Bash\",\"cwd\":\"$(resolve_native "$B")\",\"tool_input\":{}}"

# ---- AC1: the flagged bar at BUILDING on the fixture's own branch ---------------------------------
run "AC1 GATE_SELFTESTS=1 on the plain bar at BUILDING -> deny"   2 "$B" "$BAR"
check_names "AC1" 'GATE_SELFTESTS=1'
case "$(cat "$TMP/err")" in *"BLOCKED by gate-guard"*) echo "ok   the deny carries the BLOCKED prefix"; pass=$((pass+1)) ;; *) echo "FAIL the deny is missing its BLOCKED prefix"; fail=$((fail+1)) ;; esac
case "$(cat "$TMP/err")" in *"memory/builds/fxFix/RUN.md"*) echo "ok   the deny names the record path, derived from the walk"; pass=$((pass+1)) ;; *) echo "FAIL the deny does not name the record"; fail=$((fail+1)) ;; esac
# Re-pointed by TOOL-dWellOiledMachine-966: the phase the bar waits for is a slot line of its own now.
case "$(cat "$TMP/err")" in *$'\nVERIFYING\n'*) echo "ok   the deny names the phase the bar waits for"; pass=$((pass+1)) ;; *) echo "FAIL the deny does not name VERIFYING"; fail=$((fail+1)) ;; esac

# ---- AC2: eleven deny payloads, each naming its matched token ------------------------------------
run "AC2 GATE_FULL=1 prefix -> deny"               2 "$B" 'GATE_FULL=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"''; check_names "AC2 prefix" 'GATE_FULL=1'
run "AC2 after export -> deny"                     2 "$B" 'export GATE_FULL=1; bash '"${PFX}${RUN_GATES}/run-gates.sh"''; check_names "AC2 export" 'GATE_FULL=1'
run "AC2 behind env -> deny"                       2 "$B" 'env GATE_FULL=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"''; check_names "AC2 env" 'GATE_FULL=1'
run "AC2 behind a NAME=value word -> deny"         2 "$B" 'GATE_JOBS=1 GATE_FULL=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"''; check_names "AC2 NAME=value" 'GATE_FULL=1'
run "AC2 behind timeout 30 -> deny"                2 "$B" 'timeout 30 env GATE_FULL=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"''; check_names "AC2 timeout" 'GATE_FULL=1'
run "AC2 after && -> deny"                         2 "$B" 'cd /x && GATE_FULL=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"''; check_names "AC2 &&" 'GATE_FULL=1'
run "AC2 after then -> deny"                       2 "$B" 'if true; then GATE_FULL=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"'; fi'; check_names "AC2 then" 'GATE_FULL=1'
run "AC2 D2 the self-test runner -> deny"          2 "$B" 'bash '"${PFX}${RUN_GATES}/run-selftests.sh"''; check_names "AC2 D2" ''"${PFX}${RUN_GATES}/run-selftests.sh"''
run "AC2 D3 this kit's runner -> deny"             2 "$B" 'bash '"${PFX}${KIT_NAME}/run-unattended-gates.sh"''; check_names "AC2 D3" ''"${PFX}${KIT_NAME}/run-unattended-gates.sh"''
run "AC2 D4 a suite -> deny"                       2 "$B" "$D4"; check_names "AC2 D4" ''"${PFX}${KIT_NAME}/check-unattended.test.sh"''
run "AC2 D5 a suite inside bash -c quotes -> deny" 2 "$B" "bash -c 'timeout 5400 bash ${PFX}${KIT_NAME}/unattended.test.sh'"; check_names "AC2 D5" ''"${PFX}${KIT_NAME}/unattended.test.sh"''

# ---- rev-4 shapes: the three prefixes the corpus measurement found hiding 38 runs -----------------
run "time bash <suite> -> deny"                    2 "$B" 'time bash '"${PFX}x.test.sh"' 2>&1 | tail -3'; check_names "time" ''"${PFX}x.test.sh"''
run "(time bash <suite>) -> deny"                  2 "$B" '(time bash '"${PFX}x.test.sh"') > out 2>&1'
run "nohup bash <suite> & -> deny"                 2 "$B" 'nohup bash '"${PFX}x.test.sh"' > out 2>&1 &'
run "{ bash <suite>; } -> deny"                    2 "$B" 'cd x && { bash '"${PFX}x.test.sh"' > out; echo rc=$?; }'
run "  near-miss: time bash <suite> --check -> allow" 0 "$B" 'time bash '"${PFX}x.test.sh"' --check'

# ---- closing review F2: a whole-suite `selftest.py` FILE is a suite; a `--selftest` FLAG is not -----
# Both readers of this build spelled "suite" as the `.test.sh` filename convention, and the manifest's
# python whole-suite legs — govkit's at 3445 s — walked past both. RED-first on the shipped hook:
# the first payload printed rc=0.
run "F2 python <kit>/selftest.py -> deny"           2 "$B" 'python '"${PFX}${GOVKIT}/selftest.py"''; check_names "F2 selftest.py" ''"${PFX}${GOVKIT}/selftest.py"''
run "F2 a --selftest FLAG on another file -> allow"  0 "$B" 'python3 '"${PFX}${MT_KIT}/gotchas.py"' --selftest'
# THE PARITY ARM, and the reason the rows above are not the last word: the suite population is the
# manifest's `chunk = selftests` legs, EVERY one of them, DERIVED here rather than restated. Closing
# round 2, R3: the F2 arm dropped the `--selftest` flag form by rule and silently, and the population
# it certified was eight legs short — `corpus_ids.py --selftest` at ceiling 2690 s among them, which
# the hook admits at BUILDING because the flag form is textual. Every graded member must be a hit at
# BUILDING. THREE assertions, none of which moves with the manifest: the population is non-empty (a
# manifest naming no suite would otherwise certify parity by grading nothing), every graded argv is
# a hit, and graded plus PRINTED exemptions equals the manifest's own count — so no unannounced skip
# is left to grow.
# THE ONE EXEMPTION RULE is a ceiling, not a flag (TOOL-aClearedLedger-3), and not a word either
# (TOOL-dWellOiledMachine-1016). A leg whose manifest `ceiling` is at or under DIRECT_CHECK_BOUND is
# the direct check the child prompt admits, whatever its argv, exempt by that fact and printed with
# its ceiling. A leg ABOVE the bound is a suite by cost and is GRADED: the hook's row D6 reads the
# same manifest and must deny it, so no such suite is declared here by name. A row D4 shape at or
# under the bound is exempt too, so this arm does not grade it. The bound is the manifest's own
# default ceiling, because a bound under it exempts nothing and names every direct check. The
# bound and the word list are this suite's own restatement, pinned to the hook's exports below.
# The declared list is asserted live: a stale name reds. It holds one member:
#   test_recall_floor.py — the pytest `test_*.py` convention, gov-only, 12 s to 34 s in the ledger.
#     A `test_*.py` word shape would deny an adopter's single-file pytest run, which is exactly the
#     direct check a spec may name, so the class is not gated and this one member is named instead.
LEGS="$HERE/../gate-legs.json"
DIRECT_CHECK_BOUND=300
DIRECT_CHECK_WORDS='--selftest --fixture fixture'
PARITY_EXEMPT='test_recall_floor.py'
# check_parity <manifest> <hook> — grades every `chunk = selftests` leg of <manifest> against <hook>
# at BUILDING and leaves legn, popn, skipn, exempt_seen and unmatched for the caller. A function
# because the arm class "a manifest suite in flag form" below runs it once more over a planted
# population, which is how the rule is seen to red.
check_parity() {
  local legs=$1 hook=$2 pop ceil script cmd payload
  # One TAB-separated row per leg: ceiling, the script's basename, the argv. `tr -d '\r'`: a
  # Windows python writes CRLF to a pipe, and a CR on the basename made the exemption never match —
  # observed while writing this arm, and the stale-exemption clause is what said so.
  pop=$("$TESTPY" -c 'import json,sys
for l in json.load(open(sys.argv[1], encoding="utf-8")):
    a = l.get("argv") or []
    if l.get("chunk") != "selftests": continue
    script = next((x.rsplit("/", 1)[-1] for x in a if "/" in x), "")
    print("%s\t%s\t%s" % (l.get("ceiling", 0), script, " ".join(a)))' "$legs" | tr -d '\r')
  legn=$(printf '%s\n' "$pop" | grep -c .)
  unmatched=""; exempt_seen=""; popn=0; skipn=0
  while IFS=$'\t' read -r ceil script cmd; do
    [ -n "$cmd" ] || continue
    case " $PARITY_EXEMPT " in *" $script "*)
      exempt_seen="$exempt_seen $script"; skipn=$((skipn+1))
      echo "     skip: $script — declared exempt (ceiling ${ceil}s), see the comment above: $cmd"; continue ;;
    esac
    if [ "$ceil" -le "$DIRECT_CHECK_BOUND" ]; then
      skipn=$((skipn+1)); echo "     skip: a leg at or under the ${DIRECT_CHECK_BOUND}s bound (ceiling ${ceil}s): $cmd"
      continue
    fi
    popn=$((popn+1))
    payload=$("$TESTPY" -c 'import json,sys; print(json.dumps({"tool_name":"Bash","cwd":sys.argv[1],"tool_input":{"command":sys.argv[2]}}))' "$(resolve_native "$B")" "$cmd")
    printf '%s' "$payload" | node "$hook" >/dev/null 2>&1; [ $? = 2 ] || unmatched="$unmatched
     $cmd (ceiling ${ceil}s)"
  done <<PARITY
$pop
PARITY
}
if [ -f "$LEGS" ]; then
  check_parity "$LEGS" "$HOOK"
  if [ "$popn" -gt 0 ]; then echo "ok   parity: the manifest holds $popn whole-suite selftests leg(s) to grade, $skipn exempt and printed above"; pass=$((pass+1))
  else echo "FAIL parity: the manifest holds no whole-suite selftests leg, so parity would be certified over nothing"; fail=$((fail+1)); fi
  for x in $PARITY_EXEMPT; do
    case " $exempt_seen " in *" $x "*) ;; *) unmatched="$unmatched
     (stale exemption: $x names no selftests leg in the manifest)" ;; esac
  done
  if [ -z "$unmatched" ]; then echo "ok   parity: every whole-suite selftests leg of the manifest is a hit at BUILDING ($popn legs)"; pass=$((pass+1))
  else echo "FAIL parity: a manifest suite invocation the hook does NOT deny at BUILDING:$unmatched"; fail=$((fail+1)); fi
  if [ "$((popn + skipn))" = "$legn" ]; then echo "ok   parity: graded $popn + exempt $skipn = the manifest's $legn selftests legs, no unannounced skip"; pass=$((pass+1))
  else echo "FAIL parity: graded $popn + exempt $skipn != the manifest's $legn selftests legs — a leg was skipped without being printed"; fail=$((fail+1)); fi
else
  echo "FAIL parity: no gate manifest beside the kit at $LEGS, so the suite population cannot be derived"; fail=$((fail+1))
fi
# The pin (TOOL-aClearedLedger-3 S6): the bound and the word list above are restated, not read from
# the hook, so the arm and the hook share no state; this is what says the restatement has not drifted.
want="$DIRECT_CHECK_BOUND $DIRECT_CHECK_WORDS"
got=$(node -p "const g = require(require('path').resolve(process.argv[1])); g.DIRECT_CHECK_BOUND + ' ' + g.DIRECT_CHECK_WORDS.join(' ')" "$HOOK" 2>/dev/null | tr -d '\r')
if [ "$want" = "$got" ]; then echo "ok   DIRECT_CHECK_BOUND and DIRECT_CHECK_WORDS equal the hook's exports: $got"; pass=$((pass+1))
else echo "FAIL the suite's direct-check bound and words [$want] != the hook's exports [$got] — a restatement that drifted"; fail=$((fail+1)); fi

# ---- AC3: the allow set is the tail of PHASES_CORE from VERIFYING -------------------------------
for ph in VERIFYING LANDING LANDED ABORTED; do
  F=$(build_fixture "$ph")
  run "AC3 $ph: D1 -> allow" 0 "$F" "$BAR"
  run "AC3 $ph: D2 -> allow" 0 "$F" 'bash '"${PFX}${RUN_GATES}/run-selftests.sh"''
  run "AC3 $ph: D3 -> allow" 0 "$F" 'bash '"${PFX}${KIT_NAME}/run-unattended-gates.sh"''
  run "AC3 $ph: D4 -> allow" 0 "$F" "$D4"
done
# ...and at BUILDING the forms the owner allows: the plain bar and the read-only verbs.
run "AC3 BUILDING: the plain bar with GATE_JOBS=1 -> allow"  0 "$B" 'GATE_JOBS=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"''
run "AC3 BUILDING: D1's OFF spelling, the empty assignment -> allow" 0 "$B" 'GATE_FULL= bash '"${PFX}${RUN_GATES}/run-gates.sh"''
run "AC3 BUILDING: GATE_FULL=\"\" quoted empty -> allow"     0 "$B" 'GATE_FULL="" bash '"${PFX}${RUN_GATES}/run-gates.sh"''
run "AC3 BUILDING: run-selftests.sh --list -> allow"          0 "$B" 'bash '"${PFX}${RUN_GATES}/run-selftests.sh"' --list'
run "AC3 BUILDING: run-selftests.sh --check -> allow"         0 "$B" 'bash '"${PFX}${RUN_GATES}/run-selftests.sh"' --check'
run "AC3 BUILDING: run-selftests.sh --rank -> allow"          0 "$B" 'bash '"${PFX}${RUN_GATES}/run-selftests.sh"' --rank'
run "AC3 BUILDING: run-unattended-gates.sh --help -> allow"   0 "$B" 'bash '"${PFX}${KIT_NAME}/run-unattended-gates.sh"' --help'
run "AC3 BUILDING: a suite --render -> allow"                 0 "$B" 'bash '"${PFX}${MT_KIT}/kit-dogfood-parity.test.sh"' --render'
run "AC3 BUILDING: a suite --check -> allow"                  0 "$B" 'bash '"${PFX}${MT_KIT}/kit-dogfood-parity.test.sh"' --check'
# rev-5: the no-exec syntax check. The wired hook denied this suite's own `bash -n` in the pass
# that built it; 412 raw mentions of the shape in the corpus, every one a parse.
run "AC3 BUILDING: bash -n <suite>, the syntax check -> allow" 0 "$B" 'bash -n '"${PFX}${KIT_NAME}/gate-guard.test.sh"''
run "  control: bash -x <suite> is still a run -> deny"       2 "$B" 'bash -x '"${PFX}${KIT_NAME}/gate-guard.test.sh"''
run "  control: BUILDING still denies the bare suite"         2 "$B" "$D4"
# TOOL-aNimbleMend-6: the pass-leg runner matches none of rows D1 to D5, so the main loop runs it in
# every phase; a non-empty flag in front of it is still row D1, which also proves the fixture is
# keyed. Against a resolveFileRow shape for the runner's basename the first row exits 2.
PASS_LEGS='bash '"${PFX}${RUN_GATES}/pass-legs.sh"' --base HEAD~1'
run "N-AC3 BUILDING: the pass-leg runner -> allow"            0 "$B" "$PASS_LEGS"
if [ -s "$TMP/err" ]; then echo "FAIL N-AC3 the allow printed to stderr"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1))
else echo "ok   N-AC3 the allow prints nothing"; pass=$((pass+1)); fi
run "N-AC4 BUILDING: GATE_FULL=1 before the pass-leg runner -> deny" 2 "$B" "GATE_FULL=1 $PASS_LEGS"; check_names "N-AC4" 'GATE_FULL=1'

# ---- AC4: the key --------------------------------------------------------------------------------
F=$(build_fixture BUILDING 'anchor-kind: run-branch' 'branch-ref: refs/heads/other')
run "AC4 branch fact names another branch -> allow"           0 "$F" "$D4"
F=$(build_fixture BUILDING 'anchor-kind: run-branch')
run "AC4 neither run-branch nor branch-ref -> allow"          0 "$F" "$D4"
F=$(build_fixture BUILDING); printf '0123456789abcdef0123456789abcdef01234567\n' > "$F/.git/HEAD"
run "AC4 HEAD holds a bare sha -> allow"                      0 "$F" "$D4"
F=$(build_fixture BUILDING); rm "$F/memory/builds/fxFix/RUN.md"
run "AC4 no record -> allow"                                  0 "$F" "$D4"
F=$(build_fixture BUILDING); rm "$F/.unattended.conf"
run "AC4 .unattended.conf absent -> allow"                    0 "$F" "$D4"
# The conf is SOURCED by the driver and re-parsed here, the two-readers class: a legal shell
# spelling the second reader misreads turns into a memory root that resolves nowhere, and the hook
# switches itself off silently. One arm per spelling the corpus of conf files actually uses.
F=$(build_fixture BUILDING); printf 'MEMORY_ROOT=memory   # the tree, matching .memory-tree.conf\n' > "$F/.unattended.conf"
run "conf: MEMORY_ROOT with a trailing comment still keys -> deny" 2 "$F" "$D4"
F=$(build_fixture BUILDING); printf 'MEMORY_ROOT="memory"\n' > "$F/.unattended.conf"
run "conf: a double-quoted MEMORY_ROOT still keys -> deny"    2 "$F" "$D4"
F=$(build_fixture BUILDING); printf 'LANDER="x"\n' > "$F/.unattended.conf"
run "conf: no MEMORY_ROOT key defaults to memory -> deny"     2 "$F" "$D4"
F=$(build_fixture BUILDING); printf 'MEMORY_ROOT=../elsewhere\n' > "$F/.unattended.conf"
run "conf: a MEMORY_ROOT escaping the root keys nothing -> allow" 0 "$F" "$D4"
F=$(build_fixture BUILDING); printf 'phase: BUILDING\nrun-branch: refs/heads/fxFix\n' > "$F/memory/builds/fxFix/RUN.md"
run "AC4 a record with no Run facts heading still keys -> deny" 2 "$F" "$D4"
# ---- closing review round 2 M1 (TOOL-aRepatriatedFork-6): a record carrying the `## Run facts`
# ---- heading is read the way the driver's `fact` reads it - that section, heading to next `## `.
# ---- Read whole, a `phase: LANDED` ABOVE the heading (the driver suite's L2 fixture, `sed '1a
# ---- phase: LANDED'`) is in PHASES_ALLOW, so the live record was filtered out and the bar ADMITTED
# ---- while the driver still read BUILDING. The heading-less record above keys on the whole file.
F=$(build_fixture BUILDING); sed -i '1a phase: LANDED' "$F/memory/builds/fxFix/RUN.md"
run "M1 a phase: LANDED above the Run facts heading does not admit the bar -> deny" 2 "$F" "$BAR"
# ...and a key-shaped line under `## Parked` does not rebind the record. JS reads a CR as a line end
# under the `m` flag, so a park reason carrying `\rrun-branch: ...` was a run-branch fact, and it beat
# the genuine branch-ref - all most older records carry - through the `||`. The driver's park() now
# refuses the byte; this arm is the reader's half, with the row written by hand.
F=$(build_fixture BUILDING); printf '\n## Parked\n\n2026-09-24T00:00:00Z decision · item x · reason x\rrun-branch: refs/heads/other\n' >> "$F/memory/builds/fxFix/RUN.md"
run "M1 a CR-forged run-branch under ## Parked does not move the binding -> deny" 2 "$F" "$BAR"
# LIVENESS: the same run-branch INSIDE the section does move it, so the deny above is the scope and not
# a key the reader never looks at.
F=$(build_fixture BUILDING 'run-branch: refs/heads/other' 'branch-ref: refs/heads/fxFix')
run "M1 control: run-branch inside the section binds the record elsewhere -> allow" 0 "$F" "$BAR"
# THE WORKTREE ARM AND ITS NEGATIVE CONTROL. `.git` is a FILE whose gitdir names a directory under
# the common dir; the worktree's HEAD is there and the common dir's HEAD is the primary's branch.
# Swapping the two HEADs must flip the verdict, or the hook is reading the wrong one.
build_worktree() { # <worktree-HEAD-ref> <common-HEAD-ref>
  local d; d=$(build_fixture BUILDING)
  mkdir -p "$d/common/.git/worktrees/wt"
  printf 'ref: %s\n' "$2" > "$d/common/.git/HEAD"
  printf 'ref: %s\n' "$1" > "$d/common/.git/worktrees/wt/HEAD"
  printf '../../..\n' > "$d/common/.git/worktrees/wt/commondir"
  rm -rf "$d/.git"
  printf 'gitdir: %s/common/.git/worktrees/wt\n' "$(resolve_native "$d")" > "$d/.git"
  printf '%s' "$d"
}
F=$(build_worktree refs/heads/fxFix refs/heads/main)
run "AC4 worktree FILE whose gitdir HEAD keys the deny -> deny" 2 "$F" "$D4"
F=$(build_worktree refs/heads/main refs/heads/fxFix)
run "  control: the COMMON dir's HEAD keys the deny, the worktree's does not -> allow" 0 "$F" "$D4"
# THE DEFAULT-BRANCH RECORD, the 17-of-44 hole rev-1 keyed: no branch-ref, run-branch equal to HEAD.
# RED-first against a copy of the hook with the run-branch read removed, which is rev-1's keying.
F=$(build_fixture BUILDING 'anchor-kind: default-branch' 'run-branch: refs/heads/fxFix')
sed "s/readFact('run-branch') || readFact('branch-ref')/readFact('branch-ref')/" "$HOOK" > "$TMP/rev1.js"
if grep -q "readFact('run-branch')" "$TMP/rev1.js"; then echo "FAIL the rev-1 copy still reads run-branch, so the RED-first arm has no subject"; fail=$((fail+1)); else echo "ok   the rev-1 copy reads branch-ref only"; pass=$((pass+1)); fi
payload=$("$TESTPY" -c 'import json,sys; print(json.dumps({"tool_name":"Bash","cwd":sys.argv[1],"tool_input":{"command":sys.argv[2]}}))' "$(resolve_native "$F")" "$D4")
printf '%s' "$payload" | node "$TMP/rev1.js" >/dev/null 2>&1; got=$?
if [ "$got" = 0 ]; then echo "ok   RED-first: rev-1 keying allows the default-branch record (exit 0)"; pass=$((pass+1)); else echo "FAIL rev-1 keying should allow the default-branch record, got $got"; fail=$((fail+1)); fi
run "AC4 default-branch record keyed by run-branch: on the shipped hook -> deny" 2 "$F" "$D4"
F=$(build_fixture BUILDING 'anchor-kind: run-branch' 'branch-ref: refs/heads/fxFix')
run "AC4 branch-ref: equal and no run-branch: -> deny"        2 "$F" "$D4"
F=$(build_fixture BUILDING 'anchor-kind: run-branch' 'run-branch: refs/heads/fxFix' 'branch-ref: refs/heads/other')
run "AC4 run-branch: wins over a differing branch-ref: -> deny" 2 "$F" "$D4"
# Two records on the branch: one already at VERIFYING, one still at BUILDING. The deny names the one
# that is before VERIFYING.
F=$(build_fixture VERIFYING); mkdir -p "$F/memory/builds/gxFix"; printf '# gxFix\n\n## Run facts\nphase: BUILDING\nbranch-ref: refs/heads/fxFix\n' > "$F/memory/builds/gxFix/RUN.md"
run "two records on the branch, one before VERIFYING -> deny" 2 "$F" "$D4"
case "$(cat "$TMP/err")" in *"BUILDING (memory/builds/gxFix/RUN.md)"*) echo "ok   the deny names the BUILDING record and not the VERIFYING one"; pass=$((pass+1)) ;; *) echo "FAIL the deny does not name the BUILDING record"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)) ;; esac

# ---- AC5: mentions are not hits ------------------------------------------------------------------
run "AC5 git commit -m quoting a suite name -> allow"          0 "$B" 'git commit -m "the unattended.test.sh arm for run-branch"'
run "AC5 heredoc body spelling GATE_FULL=1 -> allow"           0 "$B" 'python - <<EOF
import subprocess
subprocess.run("GATE_FULL=1 bash '"${PFX}${RUN_GATES}/run-gates.sh"'", shell=True)
EOF'
# A heredoc body is content ONLY under a quoted delimiter (closing round 3, T1). Bash expands an
# unquoted `<<EOF` body — `$( … )` and backticks included — before the consumer reads a line, so the
# R13 arm below, which round 2 pinned as `allow` under `<<EOF` on the walker's premise that a
# heredoc body is prose, certified a run: observed under real bash in a scratch tree with a stub
# suite, the `<<EOF` form printed SUITE-RAN and the `<<'EOF'` form did not. The hook at 67a11487
# printed rc=0 on both deny payloads here; the quoted control is the allow that was right.
run "R13 a backtick in a quoted string inside a QUOTED heredoc body -> allow" 0 "$B" "python - <<'EOF'
x = \"a \`${PFX}x.test.sh\` mention\"
EOF"
run "T1 the same body under an UNQUOTED delimiter is a run -> deny" 2 "$B" 'python - <<EOF
x = "a `'"${PFX}x.test.sh"'` mention"
EOF'; check_names "T1 heredoc backtick" ''"${PFX}x.test.sh"''
run "T1 cat <<EOF with a \$( ) suite in the body -> deny" 2 "$B" 'cat <<EOF
$(bash '"${PFX}x.test.sh"')
EOF'
run "AC5 grep with a bare suite name argument -> allow"        0 "$B" 'grep -c gate-guard.test.sh '"${PFX}${RUN_GATES}/selftest-budgets.txt"''
run "AC5 grep with a quoted suite name -> allow"               0 "$B" "grep -n 'check-unattended.test.sh' ${PFX}${KIT_NAME}/kit.toml"
run "AC5 echo quoting a brace-group run -> allow"              0 "$B" 'echo "{ bash '"${PFX}x.test.sh"'; }"'
run "AC5 node reading the hook itself -> allow"                0 "$B" 'node '"${PFX}${KIT_NAME}/gate-guard.js"''
run "AC5 cat over this suite -> allow"                         0 "$B" 'cat '"${PFX}${KIT_NAME}/gate-guard.test.sh"''
run "AC5 --writes naming a suite behind the driver -> allow"   0 "$B" 'bash '"${PFX}${KIT_NAME}/unattended.sh"' --dispatch sFix --pass TOOL-sFix-1 --writes '"${PFX}${KIT_NAME}/check-unattended.test.sh"''

# ---- two shapes in one command are two indented lines --------------------------------------------
run "flag and suite in one command -> deny"                    2 "$B" "$BAR && bash ${PFX}${KIT_NAME}/unattended.test.sh"
check_names "two shapes, first" 'GATE_SELFTESTS=1'
check_names "two shapes, second" ''"${PFX}${KIT_NAME}/unattended.test.sh"''
# Re-pointed by TOOL-dWellOiledMachine-966: the shapes are the deny's first slot line, after its two unit lines.
case "$(sed -n 3p "$TMP/err" | tr -d '\r')" in "the flagged merge bar and a self-test suite") echo "ok   the shapes line names both shapes in words"; pass=$((pass+1)) ;; *) echo "FAIL the shapes line does not name both shapes"; fail=$((fail+1)) ;; esac

# ---- a quoted path still resolves; a pipe or a subshell is still a run --------------------------
run "quoted suite path -> deny"                                2 "$B" 'bash "'"${PFX}${KIT_NAME}/unattended.test.sh"'"'
run "suite piped into tail -> deny"                            2 "$B" 'bash '"${PFX}x.test.sh"' 2>&1 | tail -3'
run "suite inside a subshell -> deny"                          2 "$B" '(cd /x; bash '"${PFX}x.test.sh"')'
run "suite inside a command substitution -> deny"              2 "$B" 'x=$(bash '"${PFX}x.test.sh"')'
run "bash -x <suite> -> deny"                                  2 "$B" 'bash -x '"${PFX}x.test.sh"''

# ---- closing review F7: three corpus RUN shapes the rev-5 view let through, each observed rc=0 first
# A double-quoted `$( … )` was blanked as string content; `timeout -k 5 120` made `-k` the head;
# `stdbuf` was not a prefix word. Each is a sidechain-corpus shape, and each is a run.
run "F7 a suite inside a double-quoted \$( ) -> deny"          2 "$B" 'printf "rc=%s\n" "$(bash '"${PFX}${MT_KIT}/kit-dogfood-parity.test.sh"'; echo $?)"'; check_names "F7 subst" ''"${PFX}${MT_KIT}/kit-dogfood-parity.test.sh"''
run "F7 timeout -k 5 120 bash <suite> -> deny"                 2 "$B" 'timeout -k 5 120 bash '"${PFX}${KIT_NAME}/unattended.test.sh"' > out 2>&1'
run "F7 (stdbuf -oL -eL bash <suite>) & -> deny"               2 "$B" '(stdbuf -oL -eL bash '"${PFX}${RUN_GATES}/run-gates.test.sh"' > out 2>&1) &'
# ...and the fourth the re-run corpus walk surfaced: `time` by path, with its format option.
run "F7 /usr/bin/time -f FMT bash <suite> -> deny"             2 "$B" "/usr/bin/time -f 'real %e' bash ${PFX}x.test.sh > out 2>&1"
run "  control: a single-quoted \$( ) stays content -> allow"  0 "$B" "echo '\$(bash ${PFX}x.test.sh)'"

# ---- closing round 2, R5 R6 R13: the F7 span is a COMMAND OF ITS OWN, not a kept run of the view.
# Keeping the `$( … )` unblanked in the view read a quoted argument inside it as a command and the
# string's tail after it as a segment: every allow arm below printed rc=2 on the hook at 4d177329,
# and the two backtick denies printed rc=0 there. Now the body is scanned the way row D5 scans a
# `bash -c` body, so the mentions stay content and both substitution spellings are runs.
run "R5 a grep TARGET with a paren inside a quoted \$( ) -> allow"   0 "$B" "echo \"\$(grep -c 'foo(' ${PFX}x.test.sh)\""
run "R5 a printf ARGUMENT with a separator inside \$( ) -> allow"    0 "$B" "git commit -m \"\$(printf '%s' 'fix; bash ${PFX}x.test.sh')\""
run "R6 the string tail after a closed \$( ) -> allow"              0 "$B" 'echo "$(date) '"${PFX}x.test.sh"'"'
run "R6 a launcher in the string tail after \$( ) -> allow"         0 "$B" 'printf "%s\n" "$(git log -1 --format=%h) bash '"${PFX}x.test.sh"'"'
run "R6 a word after the closing quote of a \$( ) string -> allow"  0 "$B" 'echo "$(date)" bash '"${PFX}x.test.sh"''
run "R13 a backtick substitution inside double quotes -> deny"      2 "$B" 'printf "%s" "`bash '"${PFX}x.test.sh"'`"'; check_names "R13 backtick" ''"${PFX}x.test.sh"''
run "R5 a quoted ) inside \$( ) does not close the span -> deny"    2 "$B" "echo \"\$(: ')'; bash ${PFX}x.test.sh)\""

# ---- closing round 3, T4 T7 T8: the view, the token reader and the recursion, each one rule short.
# T4: the view and readTokenAt paired the outer `"` with the first `"` INSIDE a `$( … )` span, so a
# double-quoted argument inside a quoted substitution glued to an assignment was read as an
# assignment word followed by a launcher at head — rc=2 at 67a11487 on both payloads, the R5 class
# back one token later; the backtick sibling is the same pairing. T7: the view honoured `\` only
# inside double quotes, so `\"` outside any string opened a bogus one that swallowed the rest of the
# line, suite included — rc=0 at 67a11487 on both. T8: the substitution recursion passed `depth + 1`
# and spent row D5's one-deep cap, so a `bash -c` inside a quoted span was never opened — rc=0 there.
run "T4 a double-quoted ARGUMENT inside a quoted \$( ) glued to an assignment -> allow" 0 "$B" 'msg="$(printf "%s" "run bash '"${PFX}x.test.sh"' next")"'
run "T4 the same argument inside a backtick span glued to an assignment -> allow"     0 "$B" 'msg="`printf "%s" "run bash '"${PFX}x.test.sh"' next"`"'
run "  control: a quoted \$( ) glued to an assignment that IS a run -> deny"           2 "$B" 'msg="$(bash '"${PFX}x.test.sh"')"'
run "T7 an escaped quote outside any string around a \$( ) suite -> deny"            2 "$B" 'echo \"$(bash '"${PFX}x.test.sh"')\"'
run "T7 escaped quotes around a commit message, then && bash <suite> -> deny"        2 "$B" 'git commit -m \"msg\" && bash '"${PFX}x.test.sh"''; check_names "T7 escaped quotes" ''"${PFX}x.test.sh"''
run "T8 a bash -c inside a quoted \$( ) is opened -> deny"                            2 "$B" "echo \"\$(bash -c 'bash ${PFX}x.test.sh > out')\""; check_names "T8 nested -c" ''"${PFX}x.test.sh"''

# ---- PowerShell is the same act through the other shell ------------------------------------------
run "PowerShell running a suite -> deny"                       2 "$B" "$D4" PowerShell
# closing review F8: the PowerShell-NATIVE flag spelling. `NAME=value cmd` is not PowerShell syntax,
# so the one spelling that runs the flagged bar under the second wired tool is `$env:NAME=value;`.
# The shipped FLAG_RE anchored on the bare name and both `$env:` forms printed rc=0.
run "F8 PowerShell \$env:GATE_SELFTESTS=1; bash <bar> -> deny" 2 "$B" '$env:GATE_SELFTESTS=1; bash '"${PFX}${RUN_GATES}/run-gates.sh"'' PowerShell; check_names "F8 env" '[$]env:GATE_SELFTESTS=1'
run "F8 PowerShell \$env:GATE_FULL=\"\"; bash <bar> -> allow"  0 "$B" '$env:GATE_FULL=""; bash '"${PFX}${RUN_GATES}/run-gates.sh"'' PowerShell
# closing round 2, R4: F8 tested the ONE spelling its regex was written against. PowerShell drive
# names are case-insensitive, `${env:NAME}` is the brace form and `$Env:NAME = value` is the
# documented spelling; every deny below printed rc=0 on the hook at 4d177329, the spaced empty
# control rc=0 there too, which is the one that must stay.
run "R4 PowerShell \$Env:GATE_SELFTESTS=1; bash <bar> -> deny"     2 "$B" '$Env:GATE_SELFTESTS=1; bash '"${PFX}${RUN_GATES}/run-gates.sh"'' PowerShell
run "R4 PowerShell \$ENV:GATE_FULL=1; bash <bar> -> deny"          2 "$B" '$ENV:GATE_FULL=1; bash '"${PFX}${RUN_GATES}/run-gates.sh"'' PowerShell
run "R4 PowerShell \${env:GATE_FULL}=1; bash <bar> -> deny"        2 "$B" '${env:GATE_FULL}=1; bash '"${PFX}${RUN_GATES}/run-gates.sh"'' PowerShell
run "R4 PowerShell \$env:GATE_SELFTESTS = 1; bash <bar> -> deny"   2 "$B" '$env:GATE_SELFTESTS = 1; bash '"${PFX}${RUN_GATES}/run-gates.sh"'' PowerShell; check_names "R4 spaced" '[$]env:GATE_SELFTESTS=1'
run "R4 PowerShell \$Env:GATE_FULL = \"\"; bash <bar> -> allow"    0 "$B" '$Env:GATE_FULL = ""; bash '"${PFX}${RUN_GATES}/run-gates.sh"'' PowerShell
# closing round 3, T2: the FOURTH spacing. R4 read `NAME=1`, `NAME = 1` and `NAME =1`; `NAME= 1`
# matched FLAG_RE with an empty value and was called the OFF spelling, which is bash's rule applied
# to a token bash never assigns. pwsh assigns on it (`$Env:X= 1; $Env:X` prints 1) and has no
# glued-empty OFF form at all (`$Env:X=;` is a parse error). rc=0 at 67a11487 on both denies; the
# quoted-empty control was rc=0 there and stays so.
run "T2 PowerShell \$Env:GATE_FULL= 1; bash <bar> -> deny"         2 "$B" '$Env:GATE_FULL= 1; bash '"${PFX}${RUN_GATES}/run-gates.sh"'' PowerShell; check_names "T2 NAME= value" '[$]Env:GATE_FULL=1'
run "T2 PowerShell \${env:GATE_FULL}= 1; bash <bar> -> deny"       2 "$B" '${env:GATE_FULL}= 1; bash '"${PFX}${RUN_GATES}/run-gates.sh"'' PowerShell
run "  control: \$Env:GATE_FULL= \"\"; bash <bar> stays OFF -> allow" 0 "$B" '$Env:GATE_FULL= ""; bash '"${PFX}${RUN_GATES}/run-gates.sh"'' PowerShell
# closing round 3, T3: under PowerShell the backtick inside double quotes is the ESCAPE character.
# The walker read every backtick as a substitution whatever the tool, so `$env:` written literally
# and an embedded quote were false denies — the wired hook blocked a review probe's commit message
# on this node. rc=2 at 67a11487 on both; the `$( … )` subexpression control stays a run.
run "T3 PowerShell commit message with a backtick-escaped \$env: -> allow" 0 "$B" 'git commit -m "docs: the `$env:GATE_FULL=1 spelling"' PowerShell
run "T3 PowerShell Write-Host with backtick-escaped quotes around a suite name -> allow" 0 "$B" 'Write-Host "see `"'"${PFX}x.test.sh"'`" for the arm"' PowerShell
run "  control: the PowerShell \$( ) subexpression is still a run -> deny" 2 "$B" 'Write-Host "$(bash '"${PFX}x.test.sh"')"' PowerShell
run "out-of-scope tool name -> allow"                          0 "$B" "$BAR" Zsh

# ---- closing round 2, R14 and R12: the two grammars that named the instance -----------------------
# `timeout` skipped a value after `-k`/`-s` only, so `--kill-after 5 120 bash <suite>` made `120`
# the head (rc=0 at 4d177329); `py`, the resolver's own third candidate, and a versioned `python3.x`
# were not launchers (rc=0 there for both).
run "R14 timeout --kill-after 5 120 bash <suite> -> deny"       2 "$B" 'timeout --kill-after 5 120 bash '"${PFX}x.test.sh"''
run "R14 timeout --signal TERM 120 bash <suite> -> deny"        2 "$B" 'timeout --signal TERM 120 bash '"${PFX}x.test.sh"''
run "R12 py <kit>/selftest.py -> deny"                          2 "$B" 'py '"${PFX}${GOVKIT}/selftest.py"''; check_names "R12 py" ''"${PFX}${GOVKIT}/selftest.py"''
run "R12 python3.12 <kit>/selftest.py -> deny"                  2 "$B" 'python3.12 '"${PFX}${GOVKIT}/selftest.py"''
# closing round 3, T5 and T6: the same two grammars, one token later. `timeout` took a LITERAL
# duration only, so the driver's own `run_bounded` spelling — `timeout -k 5s "$GATE_BOUND" …` — and
# a decimal left `timeout` as the head (rc=0 at 67a11487 on both); `py -3`, the launcher's defining
# option, and `-X utf8` made the option or its value the head (rc=0 there on both).
run "T5 timeout \"\$GATE_BOUND\" bash <suite> -> deny"           2 "$B" 'timeout "$GATE_BOUND" bash '"${PFX}x.test.sh"''; check_names "T5 expansion" ''"${PFX}x.test.sh"''
run "T5 timeout 1.5 bash <suite> -> deny"                       2 "$B" 'timeout 1.5 bash '"${PFX}x.test.sh"''
run "T6 py -3 <kit>/selftest.py -> deny"                        2 "$B" 'py -3 '"${PFX}${GOVKIT}/selftest.py"''; check_names "T6 py -3" ''"${PFX}${GOVKIT}/selftest.py"''
run "T6 python -X utf8 <kit>/selftest.py -> deny"               2 "$B" 'python -X utf8 '"${PFX}${GOVKIT}/selftest.py"''

# ---- the PHASES_CORE parity arm: the restatement in the hook equals the driver's tail ------------
# The kit's own checker reads PHASES_CORE only through the driver and opens no sibling .js, so its
# silence over this file would be a zero that proves nothing (spec §8 F5). This arm is the liveness.
want=$(sed -n 's/^PHASES_CORE="\(.*\)"/\1/p' "$DRIVER" | grep -o 'VERIFYING.*')
got=$(node -p "require(require('path').resolve(process.argv[1])).PHASES_ALLOW.join(' ')" "$HOOK" 2>/dev/null)
if [ -n "$want" ] && [ "$want" = "$got" ]; then echo "ok   PHASES_ALLOW equals the driver's PHASES_CORE tail from VERIFYING: $got"; pass=$((pass+1))
else echo "FAIL PHASES_ALLOW [$got] != the driver's tail [$want] — a restatement that drifted"; fail=$((fail+1)); fi

# ---- TOOL-aOrientedCast-22: the question arm, keyed on the session's lease and not the branch -----
# THE KIT COPY (TOOL-aOrientedCast-24): the question arms run a copy of the hook, stop-guard.js and
# run-lease.js beside a STUB driver, stop-guard.test.sh's pattern: on --liveness the stub prints the
# file GG_LIVENESS names and exits GG_LIVENESS_RC. The default prints `verdict: LIVE`, so Q1 to Q5
# keep their exits; both parity arms keep reading the hook in place.
# TOOL-dWellOiledMachine-21 S5: the kit's messages.json beside them, and the hooks kit's render-message.js at
# the inner probe of run-lease.js's resolveKitDir, `<kit>/hooks/`, where the deny's text is rendered from.
KIT="$TMP/kit"; RM_HOME="$KIT/hooks"; mkdir -p "$RM_HOME"
cp "$HERE/gate-guard.js" "$HERE/stop-guard.js" "$HERE/run-lease.js" "$HERE/messages.json" "$KIT/"
# The hooks reach the driver through `driver.sh` beside them (TOOL-dWellOiledMachine-28 S3): the copy's runs the stub
# driver below, beside it, for every verb.
printf '%s\n' '#!/usr/bin/env bash' 'd=$(cd "$(dirname "$0")" && pwd)' '[ "${1:-}" = --dir ] && { printf "%s\n" "$d"; exit 0; }' 'exec bash "$d/unattended.sh" "$@"' > "$KIT/driver.sh"
cp "$RENDER_MESSAGE" "$RM_HOME"
ASK_HOOK="$KIT/gate-guard.js"
run_planted() { local HOOK=$ASK_HOOK; run "$@"; }
printf '%s\n' '#!/usr/bin/env bash' ': > "${GG_DRIVER_RAN:-/dev/null}"' '[ "${1:-}" = --liveness ] && [ -n "${GG_LIVENESS:-}" ] && cat "$GG_LIVENESS"' 'exit "${GG_LIVENESS_RC:-0}"' > "$KIT/unattended.sh"
export GG_LIVENESS="$TMP/liveness.txt"
unset GG_LIVENESS_RC
printf 'phase: BUILDING\nverdict: LIVE\n' > "$GG_LIVENESS"
# run_ask <name> <expected_exit> <fixture> <session_id> [tool] [command] [tool_input] — an
# AskUserQuestion payload by default, BUILT like run's; an ALLOW also requires an empty stderr, so a
# hook that prints a deny and exits 0 is no pass. The Bash form carries the leaseholder's session to
# prove the widened dispatch leaves the bar arm's verdicts alone. A JSON tool_input, when given, is
# used verbatim (TOOL-aMutedBox-1).
run_ask() {
  local name=$1 want=$2 fix=$3 sess=$4 tool=${5:-AskUserQuestion} cmd=${6:-} input=${7:-}
  local payload got
  payload=$("$TESTPY" -c 'import json,sys
t, cwd, s, c, i = sys.argv[1:6]
q = {"questions": [{"question": "Raise the ceiling?", "header": "Ceiling", "multiSelect": False,
     "options": [{"label": "17408", "description": "d"}, {"label": "20480", "description": "d"}]}]}
ti = json.loads(i) if i else {"command": c} if c else q
print(json.dumps({"tool_name": t, "session_id": s, "cwd": cwd, "tool_input": ti}))' "$tool" "$(resolve_native "$fix")" "$sess" "$cmd" "$input")
  case "$payload" in *'"session_id"'*) ;; *) echo "FAIL $name (the payload builder produced nothing)"; fail=$((fail+1)); return;; esac
  printf '%s' "$payload" | node "$ASK_HOOK" >/dev/null 2>"$TMP/err"
  got=$?
  if [ "$got" = "$want" ] && { [ "$want" != 0 ] || [ ! -s "$TMP/err" ]; }; then echo "ok   $name (exit $got)"; pass=$((pass+1))
  else echo "FAIL $name (exit $got, want $want; an allow wants an empty stderr)"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
}
run_ask "Q1 the leaseholder asks at BUILDING -> deny" 2 "$B" tSess-1
# Re-pointed by TOOL-dWellOiledMachine-21 S7: the slug, phase and verdict are slot lines of their own now.
case "$(cat "$TMP/err")" in *$'\nfxFix\nBUILDING\nLIVE\n'*) echo "ok   Q1 the deny names the slug, phase and verdict, a line each"; pass=$((pass+1)) ;; *) echo "FAIL Q1 the deny does not name fxFix, BUILDING and LIVE a line each"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)) ;; esac
for tok in 'BLOCKED by gate-guard:' 'unattended.sh --park fxFix' '--item' 'Raise the ceiling?' '17408' '20480' 'rule — run-lease' '--pick' '--withheld' 'What still waits for the owner'; do
  case "$(cat "$TMP/err")" in *"$tok"*) echo "ok   Q1 the deny names $tok"; pass=$((pass+1)) ;; *) echo "FAIL Q1 the deny does not name $tok"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)) ;; esac
done
run_ask "Q2 another session asks at BUILDING -> allow" 0 "$B" tSess-2
for ph in LANDED ABORTED; do F=$(build_fixture "$ph"); run_ask "Q3 the leaseholder asks at $ph -> allow" 0 "$F" tSess-1; done
F=$(build_fixture HELD); run_ask "Q3 the leaseholder asks at HELD -> deny" 2 "$F" tSess-1
F=$(build_fixture BUILDING); sed -i 's/^session: tSess-1$/session: absent/' "$F/memory/builds/fxFix/RUN.md"
run_ask "Q4 a record whose session reads absent -> allow" 0 "$F" tSess-1
F=$(build_fixture BUILDING); rm "$F/.unattended.conf"
run_ask "Q4 no .unattended.conf -> allow" 0 "$F" tSess-1
run_ask "Q5 the leaseholder's plain bar under Bash at BUILDING -> allow" 0 "$B" tSess-1 Bash 'bash '"${PFX}${RUN_GATES}/run-gates.sh"''
# The PHASES_TERMINAL parity arm, read from the driver the way the PHASES_ALLOW arm reads its tail.
want=$(sed -n 's/^PHASES_TERMINAL="\(.*\)"/\1/p' "$DRIVER")
got=$(node -p "require(require('path').resolve(process.argv[1])).PHASES_TERMINAL.join(' ')" "$HOOK" 2>/dev/null)
if [ -n "$want" ] && [ "$want" = "$got" ]; then echo "ok   Q6 PHASES_TERMINAL equals the driver's: $got"; pass=$((pass+1))
else echo "FAIL Q6 PHASES_TERMINAL [$got] != the driver's [$want] — a restatement that drifted"; fail=$((fail+1)); fi

# ---- TOOL-aOrientedCast-24: the question arm asks the driver whether the leased run is finished ---
# Q7 to Q10 set what the stub prints (M3); Q11 and Q12 are the fail-open arms the suite lacked (L3).
F=$(build_fixture LANDING); printf 'phase: LANDING\nverdict: TERMINAL\n' > "$GG_LIVENESS"
run_ask "Q7 the leaseholder asks at LANDING, liveness TERMINAL -> allow" 0 "$F" tSess-1
printf 'phase: LANDING\nverdict: FINISHED-UNSTAMPED\n' > "$GG_LIVENESS"
run_ask "Q8 the leaseholder asks at LANDING, liveness FINISHED-UNSTAMPED -> deny" 2 "$F" tSess-1
case "$(cat "$TMP/err")" in *'unattended.sh --landed fxFix'*) echo "ok   Q8 the deny names the landing stamp"; pass=$((pass+1)) ;; *) echo "FAIL Q8 the deny does not name unattended.sh --landed fxFix"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)) ;; esac
case "$(cat "$TMP/err")" in *'--park'*) echo "FAIL Q8 the deny tells a finished run to park"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)) ;; *) echo "ok   Q8 the deny does not name --park"; pass=$((pass+1)) ;; esac
F=$(build_fixture HELD); printf 'phase: HELD\nverdict: TERMINAL\n' > "$GG_LIVENESS"
run_ask "Q9 a HELD record at TERMINAL -> allow" 0 "$F" tSess-1
printf 'phase: HELD\nverdict: HELD\n' > "$GG_LIVENESS"
run_ask "Q9 a HELD record at HELD -> deny" 2 "$F" tSess-1
F=$(build_fixture BUILDING); printf 'phase: BUILDING\nverdict: LIVE\n' > "$GG_LIVENESS"
export GG_LIVENESS_RC=1
run_ask "Q10 the stub exits 1 -> deny" 2 "$F" tSess-1
unset GG_LIVENESS_RC
case "$(cat "$TMP/err")" in *'liveness could not be read'*) echo "ok   Q10 a non-zero exit: the deny says the liveness could not be read"; pass=$((pass+1)) ;; *) echo "FAIL Q10 a non-zero exit: the deny does not say the liveness could not be read"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)) ;; esac
printf 'phase: BUILDING\n' > "$GG_LIVENESS"
run_ask "Q10 the stub prints no verdict line -> deny" 2 "$F" tSess-1
case "$(cat "$TMP/err")" in *'liveness could not be read'*) echo "ok   Q10 no verdict: the deny says the liveness could not be read"; pass=$((pass+1)) ;; *) echo "FAIL Q10 no verdict: the deny does not say the liveness could not be read"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)) ;; esac
mv "$KIT/unattended.sh" "$KIT/unattended.sh.off"
run_ask "Q10 the stub absent -> deny" 2 "$F" tSess-1
case "$(cat "$TMP/err")" in *'liveness could not be read'*) echo "ok   Q10 no driver: the deny says the liveness could not be read"; pass=$((pass+1)) ;; *) echo "FAIL Q10 no driver: the deny does not say the liveness could not be read"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)) ;; esac
F=$(build_fixture LANDED)
run_ask "Q10 a LANDED record with the stub absent -> allow" 0 "$F" tSess-1
mv "$KIT/unattended.sh.off" "$KIT/unattended.sh"; printf 'phase: BUILDING\nverdict: LIVE\n' > "$GG_LIVENESS"
F=$(build_fixture BUILDING); sed -i '/^phase: /d' "$F/memory/builds/fxFix/RUN.md"
run_ask "Q11 a BUILDING record with its phase line deleted -> allow" 0 "$F" tSess-1
printf '%s' '{"tool_name":"AskUserQuestion","session_id":"tSess-1","cwd":42,"tool_input":{}}' | node "$ASK_HOOK" >/dev/null 2>"$TMP/err"; got=$?
if [ "$got" = 0 ] && [ ! -s "$TMP/err" ]; then echo "ok   Q12 a cwd of 42 makes resolveRepo throw -> allow (exit 0)"; pass=$((pass+1))
else echo "FAIL Q12 a cwd of 42 (exit $got, want 0 with an empty stderr)"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi

# ---- TOOL-aProppedDoor-3 AC8: a landed run and an attended one ask with no driver start --------------
# The stub driver leaves GG_DRIVER_RAN behind when it runs. The kit copy gains the launcher checkAttended
# starts and a stand-in lifecycle.py, which answers yes to that one read, asked as the lease's session, while
# GG_ATTENDED exists. RED against a landed test reading the phase alone, on Q21, and against a guard asking the
# driver first, on Q18 and Q19. WHAT THIS DOES NOT CHECK: the real lifecycle.py, which its own fixture grades.
cp "$HERE/dispatch.js" "$HERE/pyrun.sh" "$KIT/"
export GG_DRIVER_RAN="$TMP/driver-ran" GG_ATTENDED="$TMP/attended"
printf '%s\n' 'import os, sys' 'asked = sys.argv[1:] == "attendance --build fxFix --cached --adds ask-live".split()' \
  'sys.exit(0 if asked and os.environ.get("CLAUDE_CODE_SESSION_ID") == "tSess-1" and os.path.exists(os.environ["GG_ATTENDED"]) else 1)' > "$KIT/lifecycle.py"
check_driver_ran() { # <name> <yes|no> - whether the last question started the driver
  local got=no; [ ! -e "$GG_DRIVER_RAN" ] || got=yes
  if [ "$got" = "$2" ]; then echo "ok   $1 the driver ran: $got"; pass=$((pass+1)); else echo "FAIL $1 the driver ran: $got, want $2"; fail=$((fail+1)); fi
  rm -f "$GG_DRIVER_RAN"
}
write_landing_fixture() { # <landed utc> <lease utc> -> $F, a LANDING record leased then and the node's landed log
  F=$(build_fixture LANDING "lease-utc: $2"); mkdir -p "$F/.git/unattended"
  printf '2026-10-01T00:00:00Z landed abc on refs/heads/main at abc\n%s landed def on refs/heads/main at def\n' "$1" > "$F/.git/unattended/landed.fxFix.log"
}
rm -f "$GG_DRIVER_RAN"; : > "$GG_ATTENDED"; F=$(build_fixture BUILDING)
run_ask "Q18 the leaseholder asks at BUILDING while the owner attends -> allow" 0 "$F" tSess-1; check_driver_ran Q18 no
rm -f "$GG_ATTENDED"; write_landing_fixture 2026-12-26T12:00:00Z 2026-12-26T11:00:00Z
run_ask "Q19 the leaseholder asks at LANDING, landed after its lease -> allow" 0 "$F" tSess-1; check_driver_ran Q19 no
F=$(build_fixture BUILDING)
run_ask "Q20 the leaseholder asks at BUILDING, unattended -> deny" 2 "$F" tSess-1; check_driver_ran Q20 yes
write_landing_fixture 2026-12-26T12:00:00Z 2026-12-26T13:00:00Z
run_ask "Q21 the leaseholder asks at LANDING, its lease newer than the landing -> deny" 2 "$F" tSess-1; check_driver_ran Q21 yes
unset GG_DRIVER_RAN GG_ATTENDED

# ---- TOOL-dWellOiledMachine-21 AC5: the lease deny rendered from the kit's messages.json ------------------
# The FINISHED-UNSTAMPED deny is the `hooks.gate-guard.run-lease.landed` message, each value a line of its own
# and the rule line last; with the table removed, and then with render-message.js removed, the question is
# still refused, naming the key or the module, and still ending with the rule line the dispatcher swaps. RED
# against a hook composing its text in code: it names neither fallback. WHAT THIS DOES NOT CHECK: the units'
# wording, which the render of record and the instruction legs grade.
check_lease_deny() { # <name> <substring>... — the last deny opens BLOCKED by gate-guard:, holds each, ends the rule line
  local name=$1 tok miss=""; shift
  for tok in "$@"; do case "$(cat "$TMP/err")" in *"$tok"*) ;; *) miss="$miss [$tok]" ;; esac; done
  if [ -z "$miss" ] && head -n 1 "$TMP/err" | grep -q '^BLOCKED by gate-guard: ' && [ "$(tail -n 1 "$TMP/err" | tr -d '\r')" = 'rule — run-lease' ]
  then echo "ok   $name"; pass=$((pass+1))
  else echo "FAIL $name (missing:${miss:- none}; or no BLOCKED head or rule tail)"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
}
F=$(build_fixture LANDING); printf 'phase: LANDING\nverdict: FINISHED-UNSTAMPED\n' > "$GG_LIVENESS"
run_ask "DW21 AC5 a FINISHED-UNSTAMPED lease with its table -> deny" 2 "$F" tSess-1
check_lease_deny "DW21 AC5 ...rendered from hooks.gate-guard.run-lease.landed with every value a line" \
  $'\nfxFix\nLANDING\nFINISHED-UNSTAMPED\n' 'fxFix/RUN.md' $'\nunattended.sh --landed fxFix\n'
mv "$KIT/messages.json" "$KIT/messages.json.off"
run_ask "DW21 AC5 the same lease with no messages.json -> still deny" 2 "$F" tSess-1
check_lease_deny "DW21 AC5 ...naming the key unavailable" 'message hooks.gate-guard.run-lease.landed unavailable (no messages.json)'
mv "$KIT/messages.json.off" "$KIT/messages.json"; mv "$RM_HOME/render-message.js" "$RM_HOME/render-message.js.off"
run_ask "DW21 AC5 the same lease with no render-message.js -> still deny" 2 "$F" tSess-1
check_lease_deny "DW21 AC5 ...naming the module not loaded" 'message hooks.gate-guard.run-lease.landed unavailable (render-message.js not loaded)'
mv "$RM_HOME/render-message.js.off" "$RM_HOME/render-message.js"; printf 'phase: BUILDING\nverdict: LIVE\n' > "$GG_LIVENESS"

# ---- TOOL-dWellOiledMachine-966 AC4: the bar deny rendered from the kit's messages.json --------------------
# The flagged bar at BUILDING, run by the kit copy, is the `hooks.gate-guard.gate-shapes` message: its first line
# is the table's, each value a line of its own, the rule line last; with the table removed it is still refused,
# naming the key unavailable, and still ends with the rule line. RED against a deny composed in code, whose first
# line is no line of the table. WHAT THIS DOES NOT CHECK: the units' wording, which the instruction legs grade.
check_shapes_deny() { # <name> <substring>... — the last deny opens BLOCKED by gate-guard:, holds each, ends the rule line
  local name=$1 tok miss=""; shift
  for tok in "$@"; do case "$(cat "$TMP/err")" in *"$tok"*) ;; *) miss="$miss [$tok]" ;; esac; done
  if [ -z "$miss" ] && head -n 1 "$TMP/err" | grep -q '^BLOCKED by gate-guard: ' && [ "$(tail -n 1 "$TMP/err" | tr -d '\r')" = 'rule — gate-shapes' ]
  then echo "ok   $name"; pass=$((pass+1))
  else echo "FAIL $name (missing:${miss:- none}; or no BLOCKED head or rule tail)"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
}
GS_HEAD=$(node -e 'const m = JSON.parse(require("fs").readFileSync(process.argv[1], "utf8")).messages["hooks.gate-guard.gate-shapes"]; process.stdout.write(m ? m.text.split("\n")[0] : "")' "$(resolve_native "$KIT/messages.json")")
run_planted "DW966 AC4 the flagged bar at BUILDING with its table -> deny" 2 "$B" "$BAR"
check_shapes_deny "DW966 AC4 ...rendered from hooks.gate-guard.gate-shapes with every value a line" \
  "${GS_HEAD:-no gate-shapes row in the table}"$'\n' $'\nVERIFYING\n' $'\n  flag: GATE_SELFTESTS=1\n' 'fxFix/RUN.md'
mv "$KIT/messages.json" "$KIT/messages.json.off"
run_planted "DW966 AC4 the same bar with no messages.json -> still deny" 2 "$B" "$BAR"
check_shapes_deny "DW966 AC4 ...naming the key unavailable" 'message hooks.gate-guard.gate-shapes unavailable (no messages.json)'
mv "$KIT/messages.json.off" "$KIT/messages.json"
# ---- TOOL-aMutedBox-1: the desktop app's wrap_up asks through its `ask` and `blocked` fields ------
# On $B at BUILDING, leased to tSess-1, the stub printing `verdict: LIVE`. Q13 and Q14 red on the
# base guard (its matcher and dispatch never saw the tool); Q15's failing case is a predicate reading
# `recap`, Q16's a guard denying without the lease.
WU=mcp__ccd_turn__wrap_up
run_ask "Q13 the leaseholder's wrap_up asks -> deny" 2 "$B" tSess-1 "$WU" '' '{"ask": "Ship it?", "blocked": true, "recap": "r"}'
for tok in 'Ship it?' 'unattended.sh --park fxFix'; do
  case "$(cat "$TMP/err")" in *"$tok"*) echo "ok   Q13 the deny names $tok"; pass=$((pass+1)) ;; *) echo "FAIL Q13 the deny does not name $tok"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)) ;; esac
done
run_ask "Q14 the leaseholder's wrap_up is blocked with no ask -> deny" 2 "$B" tSess-1 "$WU" '' '{"blocked": true, "recap": "r"}'
run_ask "Q15 the leaseholder's wrap_up carries only its recap -> allow" 0 "$B" tSess-1 "$WU" '' '{"recap": "r"}'
run_ask "Q16 another session's wrap_up asks -> allow" 0 "$B" tSess-2 "$WU" '' '{"ask": "Ship it?", "blocked": true}'
# Q17 the matcher parity: the fragment's matcher, read with the adopter's `sed`, equals the hook's
# TOOLS plus its ASK_TOOLS keys, read from the hook in place as Q6 reads PHASES_TERMINAL. The wiring
# leg holds the settings group equal to the fragment, so this closes the guard-to-settings chain.
want=$(sed -n 's/^[[:space:]]*"matcher":[[:space:]]*"\([^"]*\)".*/\1/p' "$HERE/gate-guard.fragment.json" | head -1)
got=$(node -p "const h = require(require('path').resolve(process.argv[1])); h.TOOLS.concat(Object.keys(h.ASK_TOOLS)).join('|')" "$HOOK" 2>/dev/null)
if [ -n "$want" ] && [ "$want" = "$got" ]; then echo "ok   Q17 the fragment's matcher equals the hook's tool lists: $got"; pass=$((pass+1))
else echo "FAIL Q17 the fragment's matcher [$want] != the hook's TOOLS plus ASK_TOOLS [$got] — a tool the hook never sees, or one it never refuses"; fail=$((fail+1)); fi

# ---- TOOL-aClearedLedger-3: a manifest suite in flag form (row D6) ---------------------------------
# The hook reads the manifest in the directory above its own, so these arms run the kit copy above
# beside a PLANTED manifest at $TMP: two legs in a direct-check form, at the ceiling each arm names.
# The real manifest's legs cross the bound whenever a ceiling is re-derived; a planted one does not.
# build_manifest <ceiling> [extra-row] — <extra-row> is one or more JSON objects appended to the list.
build_manifest() {
  printf '[{"name":"planted flag suite","chunk":"selftests","ceiling":%s,"argv":["python3","{prefix}/zz-kit/planted_suite.py","--selftest"]},\n {"name":"planted fixture suite","chunk":"selftests","ceiling":%s,"argv":["python","{prefix}/zz-kit/planted_cases.py","--fixture","--strict-from","zz/cases/"]}%s]\n' \
    "$1" "$1" "${2:+,$2}" > "$TMP/gate-legs.json"
}
M_FLAG='python3 '"${PFX}"'zz-kit/planted_suite.py --selftest'   # gov:literal-python — a command string the guard judges, never run
M_FIX='python '"${PFX}"'zz-kit/planted_cases.py --fixture'   # gov:literal-python — a command string the guard judges, never run
build_manifest 900
run_planted "D6 a --selftest leg above the bound -> deny"                 2 "$B" "$M_FLAG"
if grep -q 'planted flag suite' "$TMP/err"; then echo "ok   D6 the deny names the manifest leg"; pass=$((pass+1))
else echo "FAIL D6 the deny does not name the leg planted flag suite"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
run_planted "D6 a --fixture leg above the bound, spelled short -> deny"   2 "$B" "$M_FIX"
run_planted "D6 the same leg with a case word -> allow"                   0 "$B" "$M_FIX one-case"
run_planted "D6 the over-bound leg behind a redirection -> deny"          2 "$B" "$M_FLAG > x.log 2>&1"
run_planted "D6 the over-bound leg in a bash -c body -> deny"             2 "$B" "bash -c '$M_FLAG'"
run_planted "D6 the over-bound leg in a double-quoted \$( ) -> deny"       2 "$B" 'printf '"'%s'"' "$('"$M_FLAG"')"'
# TOOL-aClearedLedger-11: the spellings the closing review walked past row D6, each over the 900
# manifest. The script is matched at ANY word, so a launcher the grammar does not skip hides
# nothing (M1); an option's value may differ and a case word after it may not (M2); the bare file
# name, a `./` path and a glued redirection all read (M3); a backslashed upper-case path folds (L1).
M_REST="${M_FLAG#python3 }"
run_planted "D6 the leg behind an unexpanded \"\$PY\" -> deny"              2 "$B" '"$PY" '"$M_REST"
run_planted "D6 the leg behind python.exe -> deny"                        2 "$B" "python.exe $M_REST"
run_planted "D6 the leg behind python3 -u -B -> deny"                     2 "$B" "python3 -u -B $M_REST"
run_planted "D6 the leg as an if condition -> deny"                       2 "$B" "if $M_FLAG; then :; fi"
run_planted "D6 the leg behind /usr/bin/python3 -> deny"                  2 "$B" "/usr/bin/python3 $M_REST"
run_planted "D6 the --fixture leg with another option value -> deny"      2 "$B" "$M_FIX --strict-from other/"
run_planted "D6 the same with a case word after the full argv -> allow"   0 "$B" "$M_FIX --strict-from other/ one-case"
run_planted "D6 the leg by its file name after a cd -> deny"              2 "$B" "cd ${PFX}zz-kit && python3 planted_suite.py --selftest"   # gov:literal-python — a command string the guard judges, never run
run_planted "D6 the leg by a ./ path -> deny"                             2 "$B" "python3 ./planted_suite.py --selftest"
run_planted "D6 the --fixture leg with a glued redirection -> deny"       2 "$B" "$M_FIX>x.log"
run "D4 a suite word with a glued redirection -> deny"                    2 "$B" "$D4>x.log"
run_planted "D6 the leg by a backslashed upper-case path -> deny"         2 "$B" 'python3 C:\repo\ZZ-KIT\PLANTED_SUITE.py --selftest'
# TOOL-aClearedLedger-12: an appended output hides nothing. A two-character redirection operator is
# one word, so its target is dropped with it and the leg's spelling stays the leg's (review H1).
run_planted "D6 the leg appended to a log -> deny"                        2 "$B" "$M_FLAG >> x.log"
run_planted "D6 the leg appended with 2>&1 behind it -> deny"             2 "$B" "$M_FLAG >> x.log 2>&1"
run_planted "D6 the leg appended by 2>> -> deny"                          2 "$B" "$M_FLAG 2>> err.log"
run_planted "D6 the leg appended to an unexpanded \"\$LOG\" -> deny"        2 "$B" "$M_FLAG"' >> "$LOG"'
# TOOL-aClearedLedger-13: the head-less segment (`-m` leaves the grammar no head) still yields a
# candidate, and two ALLOW arms that pin a miss on purpose. Each is the hook's half of a difference
# the header comment and the README state against the spec lint, which reads both spellings: it
# fails on the day the hook reads the spelling, which is the day those texts must move.
run_planted "D6 the leg behind python3 -m pdb -> deny"                    2 "$B" "python3 -m pdb $M_REST"
run_planted "D6 a kept gap: a 2>&1 ahead of the flag -> allow"            0 "$B" "${M_FLAG% --selftest} 2>&1 --selftest"
run_planted "D6 a kept gap: a glued variable prefix -> allow"             0 "$B" 'python3 ${DIR}zz-kit/planted_suite.py --selftest'
# TOOL-aClearedLedger-14, review item L2: a quoted character glued before a `>` is an argument, as
# bash passes it, so the leg runs with one more word: a scoped spelling, not the leg.
run_planted "D6 a quoted & glued before a redirection is an argument -> allow"  0 "$B" "$M_FLAG '&'>x.log"
run_planted "D6 a quoted > glued before a redirection is an argument -> allow"  0 "$B" "$M_FLAG '>'>x.log"
# TOOL-aClearedLedger-15, review round 4's item H1: a quoted `>` opening a glued target after an
# operator is the target's, so bash runs the leg with its output redirected: the leg, denied.
run_planted "D6 a quoted > opening a glued target after > -> deny"  2 "$B" "$M_FLAG >'>x.log'"
run_planted "D6 a quoted > opening a glued target after 2> -> deny"  2 "$B" "$M_FLAG 2>'>x.log'"
# TOOL-aClearedLedger-16, review round 4's item M1: a quote opening after a complete operator leaves
# a glued redirection, so the target is dropped and the words are the leg's: the leg, denied.
run_planted "D6 the leg with a quoted target glued to > -> deny"  2 "$B" "$M_FLAG >\"x.log\""
run_planted "D6 the leg with a quoted target glued to 2> -> deny"  2 "$B" "$M_FLAG 2>\"x.log\""
F=$(build_fixture VERIFYING)
run_planted "D6 the over-bound leg at VERIFYING -> allow"                 0 "$F" "$M_FLAG"
build_manifest 300
run_planted "D6 the same --selftest leg at the bound -> allow"            0 "$B" "$M_FLAG"
# The two fail-open arms beside each manifest state send a row D2 hit WITH the row D6 candidate
# (TOOL-aClearedLedger-11, M5): a manifest read that throws reaches the catch in `main`, which
# exits 0 exactly as the unarmed row does, so the allow arm alone cannot tell the two apart. The
# deny can: it is printed only when the read answered the empty list and row D2 stood.
M_BOTH="bash ${PFX}${RUN_GATES}/run-selftests.sh; $M_FLAG"
rm -f "$TMP/gate-legs.json"
run_planted "D6 the over-bound leg, manifest absent -> allow"             0 "$B" "$M_FLAG"
run_planted "D6 a runner beside the leg, manifest absent -> deny"         2 "$B" "$M_BOTH"
printf '{' > "$TMP/gate-legs.json"
run_planted "D6 the over-bound leg, manifest unparsable -> allow"         0 "$B" "$M_FLAG"
run_planted "D6 a runner beside the leg, manifest unparsable -> deny"     2 "$B" "$M_BOTH"
# TOOL-dWellOiledMachine-1016: a leg above the bound in NO direct-check form, read at the command word
# alone: its whole argv is the leg, a case word scopes it, and a command that only names it passes.
M_BARE='python3 '"${PFX}"'zz-kit/planted_bare.py'   # gov:literal-python — a command string the guard judges, never run
build_manifest 900 '{"name":"planted bare suite","chunk":"selftests","ceiling":900,"argv":["python3","{prefix}/zz-kit/planted_bare.py"]},{"name":"planted node suite","chunk":"selftests","ceiling":900,"argv":["node",".githooks/planted_bare.js"]}'
run_planted "D6 a bare script above the bound -> deny"                    2 "$B" "$M_BARE"
run_planted "D6 the bare script with a case word -> allow"                0 "$B" "$M_BARE one-case"
run_planted "D6 a cat of the bare script -> allow"                        0 "$B" "cat ${M_BARE#python3 }"
# The parity rule's own failing case: a leg above the bound behind `node`, a launcher the grammar does
# not skip, which neither the word shapes nor row D6 reads. The rule must name it — and must not name
# the flag-form legs or the bare script beside it, which row D6 denies.
check_parity "$TMP/gate-legs.json" "$ASK_HOOK"
case "$unmatched" in
  *planted_suite.py*|*planted_cases.py*|*planted_bare.py*) echo "FAIL D6 parity over the planted population names a leg row D6 denies:$unmatched"; fail=$((fail+1)) ;;
  *planted_bare.js*) echo "ok   D6 parity over the planted population reds on the over-bound script behind node and on it alone ($popn graded)"; pass=$((pass+1)) ;;
  *) echo "FAIL D6 parity over the planted population does not name planted_bare.js, graded $popn:$unmatched"; fail=$((fail+1)) ;;
esac
rm -f "$TMP/gate-legs.json"

# ---- TOOL-dEarlyRed-4: the grant arm, a touched kit's suite at VERIFYING ---------------------------
# A REAL repository this time, since the arm reads `git diff <base> HEAD`: branch b, two kits each a
# kit.toml and a suite carrying the block (copied out of the unattended kit's unattended.test.sh, which
# carries it inline), and a second commit touching kit ka and adding the run-gates kit's runner,
# which GR4 needs to exist to be able to fail; kb stays untouched. The record's base is the first
# commit. G is the grant file the block reads. What these arms do not check: a linked worktree's
# common dir, row D6's script word, and LANDING, each the same code path with another input.
run_grant_git() { env -u GIT_DIR -u GIT_WORK_TREE -u GIT_INDEX_FILE -u GIT_COMMON_DIR git -C "$GR" "$@"; }
GR=$(mktemp -d "$TMP/grant.XXXXXX")
run_grant_git init -q -b b . && run_grant_git config user.email g@x && run_grant_git config user.name g && run_grant_git config core.autocrlf false
printf 'MEMORY_ROOT=memory\n' > "$GR/.unattended.conf"
GR_BLOCK=$(sed -n '/^# >>> check_suite_grant /,/^# <<< check_suite_grant$/p' "$DRV_HERE/unattended.test.sh")
for k in ka kb; do
  mkdir -p "$GR/tools/$k"
  printf 'id = "%s"\n' "$k" > "$GR/tools/$k/kit.toml"
  printf '#!/usr/bin/env bash\n%s\ncheck_suite_grant "${0##*/}" "kit %s"\necho ran\n' "$GR_BLOCK" "$k" > "$GR/tools/$k/$k.test.sh"
done
mkdir -p "$GR/memory/builds/x"; printf '# x\n' > "$GR/memory/builds/x/RUN.md"
run_grant_git add -A && run_grant_git commit -q -m one
GR_BASE=$(run_grant_git rev-parse HEAD)
printf 'id = "ka"\n# touched\n' > "$GR/tools/ka/kit.toml"
# TOOL-dEarlyRed-10: the run-gates kit's runner, a real file carrying the block under a kit.toml and
# added after GR_BASE, so every grant condition holds for it but the hook's `suite` filter and GR4's
# absence is that filter's, not a missing file's.
mkdir -p "$GR/tools/$RUN_GATES"
printf 'id = "%s"\n' "$RUN_GATES" > "$GR/tools/$RUN_GATES/kit.toml"
printf '#!/usr/bin/env bash\n%s\ncheck_suite_grant "${0##*/}" "kit %s"\necho ran\n' "$GR_BLOCK" "$RUN_GATES" > "$GR/tools/$RUN_GATES/run-selftests.sh"
run_grant_git add -A
run_grant_git commit -q -am two
GR_G="$GR/.git/suite-grants/s1.tsv"
# TOOL-dEarlyRed-12: the driver's grant authority sits beside every record the fixture writes, holding
# the record's three facts, so a grant needs both; `set_grant_authority <phase> <branch> <base>` writes
# it alone. Since it lives under suite-grants/, an absence check reads "no `.tsv` file there".
set_grant_authority() { mkdir -p "$GR/.git/suite-grants/runs"; printf 'run-branch: %s\nphase: %s\nbase: %s\n' "$2" "$1" "$3" > "$GR/.git/suite-grants/runs/x"; }
set_grant_phase() { printf '# x\n\n## Run facts\nphase: %s\nrun-branch: refs/heads/b\nbase: %s\n' "$1" "$GR_BASE" > "$GR/memory/builds/x/RUN.md"; rm -rf "$GR/.git/suite-grants"; set_grant_authority "$1" refs/heads/b "$GR_BASE"; }
check_grant_absent() { local f; for f in "$GR/.git/suite-grants/"*.tsv; do [ -e "$f" ] && return 1; done; return 0; }
# run_grant <name> <expected_exit> <session_id> <command> — run's payload with a session_id, BUILT.
run_grant() {
  local payload got
  payload=$("$TESTPY" -c 'import json,sys; print(json.dumps({"tool_name":"Bash","cwd":sys.argv[1],"session_id":sys.argv[2],"tool_input":{"command":sys.argv[3]}}))' "$(resolve_native "$GR")" "$3" "$4")
  case "$payload" in *'"command"'*) ;; *) echo "FAIL $1 (the payload builder produced nothing)"; fail=$((fail+1)); return;; esac
  printf '%s' "$payload" | node "$HOOK" >/dev/null 2>"$TMP/err"
  got=$?
  if [ "$got" = "$2" ]; then echo "ok   $1 (exit $got)"; pass=$((pass+1))
  else echo "FAIL $1 (exit $got, want $2)"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
}
run_grant_suite() { CLAUDECODE=1 CLAUDE_CODE_SESSION_ID=s1 bash "$GR/tools/$1/$1.test.sh" 2>&1; }
# Arm 1 (AC1 AC2 AC3): at VERIFYING the touched kit's suite is granted and runs, the untouched
# kit's is not and still refuses, and at BUILDING the deny fires and nothing is written.
set_grant_phase VERIFYING
run_grant "GR1 ka's suite at VERIFYING -> allow" 0 s1 'bash tools/ka/ka.test.sh'
if grep -q '^gate-guard: granted ka.test.sh to session s1 ' "$TMP/err"; then echo "ok   GR1 stderr names the grant"; pass=$((pass+1))
else echo "FAIL GR1 stderr does not name the grant"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
if [ -f "$GR_G" ] && awk -F '\t' '$2 == "s1" && $3 == "ka.test.sh" { f = 1 } END { exit !f }' "$GR_G"; then echo "ok   GR1 G holds ka.test.sh for s1"; pass=$((pass+1))
else echo "FAIL GR1 G holds no line for ka.test.sh"; fail=$((fail+1)); fi
case "$(run_grant_suite ka)" in *ran*) echo "ok   GR1 ka's suite runs under an agent"; pass=$((pass+1)) ;; *) echo "FAIL GR1 ka's suite did not run under an agent"; fail=$((fail+1)) ;; esac
set_grant_phase VERIFYING
run_grant "GR2 kb's suite at VERIFYING -> allow" 0 s1 'bash tools/kb/kb.test.sh'
if [ ! -f "$GR_G" ] || ! grep -q 'kb\.test\.sh' "$GR_G"; then echo "ok   GR2 G holds no line for kb.test.sh"; pass=$((pass+1))
else echo "FAIL GR2 an untouched kit's suite was granted"; fail=$((fail+1)); fi
run_grant_suite kb >/dev/null; if [ "$?" = 77 ]; then echo "ok   GR2 kb's suite still refuses with 77"; pass=$((pass+1))
else echo "FAIL GR2 kb's suite did not refuse with 77"; fail=$((fail+1)); fi
set_grant_phase BUILDING
run_grant "GR3 ka's suite at BUILDING -> deny" 2 s1 'bash tools/ka/ka.test.sh'
if grep -qF 'memory/builds/x/RUN.md' "$TMP/err"; then echo "ok   GR3 the deny names the record"; pass=$((pass+1))
else echo "FAIL GR3 the deny does not name the record"; fail=$((fail+1)); fi
if check_grant_absent; then echo "ok   GR3 nothing is granted at BUILDING"; pass=$((pass+1))
else echo "FAIL GR3 a grant was written at BUILDING"; fail=$((fail+1)); fi
# Arm 2 (AC4 AC5): the self-test runner and an unshaped session write nothing, every line written
# parses in the block's three-field grammar, and SUITE_GRANT_DIR is scratch-guard's spelling. The
# liveness check ahead of GR4 scores either way: a fixture that lost the runner's plant reds here
# instead of passing GR4 by finding nothing to grant (TOOL-dEarlyRed-10).
if [ -f "$GR/tools/$RUN_GATES/run-selftests.sh" ] && grep -q 'check_suite_grant' "$GR/tools/$RUN_GATES/run-selftests.sh" \
   && run_grant_git diff --name-only "$GR_BASE" HEAD -- "tools/$RUN_GATES" | grep -q .; then
  echo "ok   GR4 the planted runner is a file carrying the block under a touched kit"; pass=$((pass+1))
else echo "FAIL GR4 the planted runner is absent, lacks the block or its kit is untouched, so GR4 cannot fail"; fail=$((fail+1)); fi
set_grant_phase VERIFYING
run_grant "GR4 the self-test runner at VERIFYING writes nothing" 0 s1 "bash tools/${RUN_GATES}/run-selftests.sh"
check_grant_absent || { echo "FAIL GR4 the runner wrote a grant"; fail=$((fail+1)); }
run_grant "GR4 an unshaped session id writes nothing" 0 '../x' 'bash tools/ka/ka.test.sh'
check_grant_absent || { echo "FAIL GR4 an unshaped session id wrote a grant"; fail=$((fail+1)); }
# GR5 sends the same payload twice (closing review round 1, L3: the label said twice and it sent once),
# and G must then hold exactly two lines, each in the block's grammar.
run_grant "GR5 ka's suite at VERIFYING, first send" 0 s1 'bash tools/ka/ka.test.sh' >/dev/null
run_grant "GR5 ka's suite at VERIFYING, second send" 0 s1 'bash tools/ka/ka.test.sh' >/dev/null
gr_parse=$("$TESTPY" -c 'import re,sys
lines = open(sys.argv[1], encoding="utf-8").read().splitlines()
bad = [l for l in lines if not re.fullmatch(r"\d+\ts1\t[^\t/\\\s]+", l)]
print("ok" if len(lines) == 2 and not bad else "bad %r" % (bad or lines))' "$GR_G" 2>&1)
if [ "$gr_parse" = ok ]; then echo "ok   GR5 two grant lines, each parsing in the block's grammar"; pass=$((pass+1))
else echo "FAIL GR5 not two grant lines the block would read: $gr_parse"; fail=$((fail+1)); fi
# ---- TOOL-dEarlyRed-12: the ownership check and the driver's authority -------------------------------
# GR6 and GR7 (AC2 AC3, round 1's M2): a decoy under the touched kit ka, named like kb's suite and
# carrying the block, untracked and then committed, grants nothing, since the block keys a grant by
# file name alone and kb.test.sh would then run kb's suite. GR8 (AC4 AC5, round 1's M3): with the
# record at VERIFYING, no authority file, and one disagreeing on its phase, its base or its branch, each
# grants nothing. GR1 is their positive control: the same record with its authority grants ka's suite.
# What these do not check: a tree listing over the bound, and a decoy beside a deleted kb suite.
printf '#!/usr/bin/env bash\n%s\ncheck_suite_grant "${0##*/}" "decoy"\necho ran\n' "$GR_BLOCK" > "$GR/tools/ka/kb.test.sh"
set_grant_phase VERIFYING
run_grant "GR6 an untracked decoy under ka named like kb's suite -> allow" 0 s1 'bash tools/ka/kb.test.sh'
if [ ! -f "$GR_G" ] || ! grep -q 'kb\.test\.sh' "$GR_G"; then echo "ok   GR6 G holds no line for the untracked decoy"; pass=$((pass+1))
else echo "FAIL GR6 an untracked decoy was granted another kit's suite name"; fail=$((fail+1)); fi
run_grant_git add tools/ka/kb.test.sh && run_grant_git commit -q -m decoy
set_grant_phase VERIFYING
run_grant "GR7 the decoy committed -> allow" 0 s1 'bash tools/ka/kb.test.sh'
if [ ! -f "$GR_G" ] || ! grep -q 'kb\.test\.sh' "$GR_G"; then echo "ok   GR7 G holds no line for a tracked name kb's suite shares"; pass=$((pass+1))
else echo "FAIL GR7 a tracked decoy was granted a name another kit's tracked suite shares"; fail=$((fail+1)); fi
set_grant_phase VERIFYING; rm -f "$GR/.git/suite-grants/runs/x"
run_grant "GR8 the record at VERIFYING with no authority file -> allow" 0 s1 'bash tools/ka/ka.test.sh'
if check_grant_absent; then echo "ok   GR8 no authority file grants nothing"; pass=$((pass+1))
else echo "FAIL GR8 a record with no driver authority granted"; fail=$((fail+1)); fi
gr_other=$(run_grant_git rev-parse HEAD)
for gr_case in "BUILDING refs/heads/b $GR_BASE phase" "VERIFYING refs/heads/b $gr_other base" "VERIFYING refs/heads/c $GR_BASE branch"; do
  read -r gr_ph gr_br gr_bs gr_what <<<"$gr_case"
  set_grant_phase VERIFYING; set_grant_authority "$gr_ph" "$gr_br" "$gr_bs"
  run_grant "GR8 the authority's $gr_what disagrees with the record -> allow" 0 s1 'bash tools/ka/ka.test.sh'
  if check_grant_absent; then echo "ok   GR8 an authority whose $gr_what disagrees grants nothing"; pass=$((pass+1))
  else echo "FAIL GR8 an authority whose $gr_what disagrees with the record granted"; fail=$((fail+1)); fi
done
GG_ROOT="${HERE%/"$KIT_REL"}"
HK_DIR=$(resolve_kit_dir "$TESTPY" hooks scratch-guard.js "$HERE") || HK_DIR=""
gr_want=$(sed -n "s/^const SUITE_GRANT_DIR = '\\([^']*\\)'.*/\\1/p" "$GG_ROOT/$HK_DIR/scratch-guard.js" 2>/dev/null)
gr_got=$(node -p "require(require('path').resolve(process.argv[1])).SUITE_GRANT_DIR" "$HOOK" 2>/dev/null | tr -d '\r')
if [ -n "$gr_want" ] && [ "$gr_want" = "$gr_got" ]; then echo "ok   SUITE_GRANT_DIR equals scratch-guard's: $gr_got"; pass=$((pass+1))
else echo "FAIL SUITE_GRANT_DIR [$gr_got] != scratch-guard's [$gr_want]"; fail=$((fail+1)); fi
# ---- TOOL-dSettledFork-5: the driver's `--pay-leg` verb, and the owner's refusal --------------------
# GR9 (AC6): a stub driver at the unattended kit's driver path and a manifest beside the kits, whose
# `held-leg` runs ka's suite through the tool-root token and whose `shared-leg` runs the decoy GR7
# committed under ka. The verb's command at VERIFYING grants ka.test.sh; at BUILDING it writes nothing
# and is not denied; the decoy, a name kb's tracked suite shares, is granted nothing. GR10 (AC7 AC8):
# a refusal row for the session, then one for the branch under another session, each grant nothing and
# print the no-grant line; a later lift row grants again; a directory in the log's place grants nothing.
# RED on the hook at 21816741: GR9's verb is no candidate there, and no refusal is read. What these do
# not check: a manifest the conf places away from the kits, and a driver outside the repository.
mkdir -p "$GR/$KIT_REL"
printf '#!/usr/bin/env bash\necho stub\n' > "$GR/$KIT_REL/unattended.sh"
printf '%s\n' '[{"name": "held-leg", "chunk": "selftests", "ceiling": 60, "argv": ["bash", "{prefix}/ka/ka.test.sh"]},' \
  ' {"name": "shared-leg", "chunk": "selftests", "ceiling": 60, "argv": ["bash", "{prefix}/ka/kb.test.sh"]}]' > "$GR/${PFX}gate-legs.json"
GR_PAY="bash $KIT_REL/unattended.sh --pay-leg x --leg \"held-leg\""
GR_L="$GR/.git/suite-grants/refusals.log"
set_grant_phase VERIFYING
run_grant "GR9 the verb's command at VERIFYING -> allow" 0 s1 "$GR_PAY"
if [ -f "$GR_G" ] && awk -F '\t' '$2 == "s1" && $3 == "ka.test.sh" { f = 1 } END { exit !f }' "$GR_G"; then echo "ok   GR9 the verb's leg grants ka.test.sh"; pass=$((pass+1))
else echo "FAIL GR9 the verb's leg granted nothing"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
set_grant_phase BUILDING
run_grant "GR9 the verb's command at BUILDING -> allow" 0 s1 "$GR_PAY"
if check_grant_absent; then echo "ok   GR9 nothing is granted at BUILDING"; pass=$((pass+1))
else echo "FAIL GR9 the verb's leg was granted at BUILDING"; fail=$((fail+1)); fi
set_grant_phase VERIFYING
run_grant "GR9 the verb naming the shared decoy -> allow" 0 s1 "bash $KIT_REL/unattended.sh --pay-leg x --leg shared-leg"
if check_grant_absent; then echo "ok   GR9 a leg whose suite name kb's tracked suite shares grants nothing"; pass=$((pass+1))
else echo "FAIL GR9 a shared suite name was granted through the verb"; fail=$((fail+1)); fi
for gr_case in "s1|-|this session" "s9|refs/heads/b|this branch"; do
  IFS='|' read -r gr_sid gr_ref gr_for <<<"$gr_case"
  set_grant_phase VERIFYING; printf '1\trefuse\t%s\t%s\n' "$gr_sid" "$gr_ref" > "$GR_L"
  run_grant "GR10 a refusal for $gr_for -> allow" 0 s1 "$GR_PAY"
  if check_grant_absent && grep -qF "gate-guard: no grant — the owner refused slow suites for $gr_for" "$TMP/err"; then
    echo "ok   GR10 a refusal for $gr_for grants nothing and says so"; pass=$((pass+1))
  else echo "FAIL GR10 a refusal for $gr_for still granted, or said nothing"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
done
printf '2\tlift\ts9\trefs/heads/b\n' >> "$GR_L"
run_grant "GR10 the refusal lifted -> allow" 0 s1 "$GR_PAY"
if [ -f "$GR_G" ] && grep -q 'ka\.test\.sh' "$GR_G"; then echo "ok   GR10 a lift row grants again"; pass=$((pass+1))
else echo "FAIL GR10 a lifted refusal still withholds the grant"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
set_grant_phase VERIFYING; mkdir -p "$GR_L"
run_grant "GR10 a log that does not read -> allow" 0 s1 "$GR_PAY"
if check_grant_absent && grep -qF 'gate-guard: no grant' "$TMP/err"; then echo "ok   GR10 a log that does not read grants nothing"; pass=$((pass+1))
else echo "FAIL GR10 a log that does not read was taken for no refusal"; fail=$((fail+1)); fi
rm -rf "$GR_L"
gr_want=$(sed -n "s/^const SUITE_REFUSAL_LOG = '\\([^']*\\)'.*/\\1/p" "$GG_ROOT/$HK_DIR/scratch-guard.js" 2>/dev/null)
gr_got=$(node -p "require(require('path').resolve(process.argv[1])).SUITE_REFUSAL_LOG" "$HOOK" 2>/dev/null | tr -d '\r')
if [ -n "$gr_want" ] && [ "$gr_want" = "$gr_got" ]; then echo "ok   SUITE_REFUSAL_LOG equals scratch-guard's: $gr_got"; pass=$((pass+1))
else echo "FAIL SUITE_REFUSAL_LOG [$gr_got] != scratch-guard's [$gr_want]"; fail=$((fail+1)); fi

# ---- the meta-arm: prove the liveness guard itself fires ------------------------------------------
if [ "${GG_META:-}" != "1" ]; then
  # The copy runs from $TMP, outside every repository, so its HERE is pinned to this suite's own:
  # derived from the copy's location it named no install and the copy exited before the guard ran.
  sed -e 's#^  payload=$("$TESTPY" -c .import json,sys; print(json.dumps({"tool_name":sys.argv\[1\].*#  payload=""#' \
      -e "s#^HERE=.*#HERE='$HERE'#" "$0" > "$TMP/meta.sh"
  if GG_META=1 bash "$TMP/meta.sh" 2>&1 | grep -q 'the payload builder produced nothing'; then
    echo "ok   the payload-builder liveness guard fires when the builder is stubbed"; pass=$((pass+1))
  else
    echo "FAIL the liveness guard did NOT fire — every ALLOW arm here may be passing vacuously"; fail=$((fail+1))
  fi
fi

n=$((pass+fail))
# FLOOR_ASSERTIONS — a shrink-only pin on the EXECUTED count, not on the written one. Authored from a
# static count of the arms above at ~10% headroom, because the pass that wrote this file may not
# run it (the hook it tests denies the invocation at BUILDING); the main loop's first green at
# VERIFYING confirms the executed count against this floor. Lower it in a reviewed diff or not at all.
# RAISED 277 -> 285 by TOOL-aProppedDoor-3: Q18 to Q21, an exit and a driver reading each. COUNTED by a run of
# that block alone; no suite ran.
FLOOR_ASSERTIONS=285
# RAISED 259 -> 274 at TOOL-dSettledFork-5, by the static count of the assertions it added, fifteen:
# GR9's three sends and three grant checks; GR10's two refusal sends and checks, the lift's send and
# check, the unreadable log's send and check; and the SUITE_REFUSAL_LOG pin. Counted by reading; no
# suite ran, and the arms' RED-first observation against the hook at 21816741 is the close's.
# RAISED 259 -> 262 at TOOL-dWellOiledMachine-1016, by the static count of the assertions it added to the
# arm class "a manifest suite in flag form", three: the bare script, its case word, and a `cat` of it.
# MERGED 262 / 274 -> 277 at dWellOiledMachine's reconcile with origin/main 7ed4584d: dSettledFork-5's 15 and
# TOOL-dWellOiledMachine-1016's 3 over 259; the Q1 token loop gains dSettledFork's three park tokens inside its one site.
# RAISED 252 -> 259 at the dEarlyRed reconcile with origin/main: TOOL-aMutedBox-1 added seven
# assertions to the question arm on main while this build added thirteen; the floor is the sum.
# RAISED 239 -> 252 at TOOL-dEarlyRed-12, by the static count of the assertions it added, thirteen:
# GR5's second send; GR6's exit and absent line; GR7's exit and absent line; and GR8's four sends,
# each an exit and an absent grant file. Counted by reading; no suite ran, and the arms' RED-first
# observation against the hook at 79b244c0 is the close's.
# RAISED 238 -> 239 at TOOL-dEarlyRed-10, by the static count of the assertion it added, one: the
# liveness check ahead of GR4 that the planted runner is a file carrying the block under a touched
# kit, which scores on pass and on failure.
# RAISED 223 -> 238 at TOOL-dEarlyRed-4, by the static count of the assertions the grant arm's two
# arms added, fifteen: GR1's exit, stderr line, grant line and suite run; GR2's exit, absent line
# and refusal; GR3's exit, record name and absent directory; GR4's two exits; GR5's exit and line
# grammar; and the SUITE_GRANT_DIR pin. GR4's two absence checks score only when they fail.
# RAISED 223 -> 230 at TOOL-aMutedBox-1, by the static count of the assertions it added to the
# question arm, seven: Q13's deny and its two token checks, Q14, Q15, Q16 and the Q17 parity arm.
# RAISED 221 -> 223 at TOOL-aClearedLedger-16, by the static count of the assertions it added to the
# arm class "a manifest suite in flag form", two: the leg with a double-quoted target glued to `>`
# and to `2>`, each the leg with its output redirected.
# RAISED 219 -> 221 at TOOL-aClearedLedger-15, by the static count of the assertions it added to the
# arm class "a manifest suite in flag form", two: a quoted `>` opening a glued target after `>` and
# after `2>`, each the leg with its output redirected.
# RAISED 217 -> 219 at TOOL-aClearedLedger-14, by the static count of the assertions it added to the
# arm class "a manifest suite in flag form", two: a quoted `&` and a quoted `>`, each glued before a
# redirection and kept as an argument.
# RAISED 214 -> 217 at TOOL-aClearedLedger-13, by the static count of the assertions it added to the
# arm class "a manifest suite in flag form", three: the leg behind `python3 -m pdb`, and the two
# kept gaps pinned as allows, a `2>&1` ahead of the flag and a glued variable prefix.
# RAISED 210 -> 214 at TOOL-aClearedLedger-12, by the static count of the assertions it added to the
# arm class "a manifest suite in flag form", four: the leg's output appended by `>>`, by `>>` with
# `2>&1` behind it, by `2>>`, and by `>>` to a quoted unexpanded variable.
# RAISED 196 -> 210 at TOOL-aClearedLedger-11, by the static count of the assertions it added to the
# arm class "a manifest suite in flag form", fourteen: five launcher spellings, the option value
# and its case-word control, the file name after a `cd`, the `./` path, the two glued redirections
# (one of them row D4's, through the hook in place), the backslashed upper-case path, and the two
# runner-beside-the-leg denies with the manifest absent and unparsable.
# RAISED 183 -> 196 at TOOL-aClearedLedger-3, by the static count of the assertions it added: the
# pin of the direct-check bound and words against the hook's exports, one; and the arm class "a
# manifest suite in flag form", twelve — ten `run_planted` arms, the token check naming the planted
# leg, and the parity rule's failing case over the planted population.
# RAISED 179 -> 183 at TOOL-aNimbleMend-6, by the static count of the assertions it added: the
# pass-leg runner's allow with its empty-stderr check, and its flagged deny with one token check.
# RAISED 163 -> 179 at TOOL-aOrientedCast-24, by the static count of the assertions it added: Q1's
# `liveness LIVE` token, Q7's allow, Q8's deny with its two token checks, Q9's two, Q10's three denies
# with a token check each and its LANDED allow, Q11's allow and Q12's — sixteen.
# RAISED 148 -> 163 at TOOL-aOrientedCast-22, by the static count of the question arm's assertions:
# the Q1 deny and its six named tokens, Q2's allow, Q3's three phases, Q4's two allows, Q5's Bash
# allow and the Q6 parity arm — fifteen.
# RAISED 90 -> 94 at the closing review's F2, by the static count of the arms it added: the
# selftest.py deny with its token check, the --selftest flag allow, and the two parity assertions —
# five assertions, credited as four when this comment was first written (round 2, R16), so the
# floor sat one under the static count. RAISED 94 -> 103 at its F7 and F8 by the same rule: four
# run-shape denies with one token check and one control, and the two PowerShell `$env:` arms with
# one token check. RAISED 103 -> 124 at closing round 2, by the count of `run`, `check_names` and
# parity `pass=` lines its diff added: the seven substitution arms with one token check and the
# heredoc-body backtick control (R5 R6 R13), the five PowerShell spellings with one token check
# (R4), the two `timeout` long forms (R14), the `py` and `python3.12` launchers with one token
# check (R12), and the parity accounting assertion (R3) — twenty-one, derived from the diff and
# not typed beside it. RAISED 124 -> 148 at closing round 3 by a count of the `run`, `run_raw` and
# `check_names` calls in this file after the fold: 117 before it, 141 after, twenty-four added —
# the R13 arm split into a quoted allow control, an unquoted deny with its token check and the
# `cat <<EOF` deny (T1); three T4 arms, two T7 with one token check, one T8 with one (T4 T7 T8);
# two T2 denies with one token check and one control, two T3 allows and one control (T2 T3); two
# T5 and two T6 denies with one token check each (T5 T6). Executed, the AC3 loop's four lines run
# four times and twelve inline case/if sites score one each, which DERIVES 165 for a green run; the
# PASS line the main loop reads at VERIFYING is the observation, and this fold did not take it.
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent"; fail=$((fail+1)); }
echo "---- $pass passed, $fail failed ----"
# THE TRAILER IS UNCONDITIONAL: `run-selftests.sh --pooled` reads a completed run by its trailer
# (SWEEP_TRAILER_RX), and a green-gated `PASS (` alone leaves a red-but-complete run UNTRAILED there
# (aBatchedArm closing D4, applied at the merge that brought this suite in).
echo "  ($n assertions executed)"
[ "$fail" = 0 ] && echo "PASS ($n assertions)"
[ "$fail" = 0 ]
