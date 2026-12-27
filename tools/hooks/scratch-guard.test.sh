#!/usr/bin/env bash
# Runnable check for scratch-guard.js — the PreToolUse guard that keeps agent scratch out of the
# home directory. Run: bash <prefix>/hooks/scratch-guard.test.sh   (exit 0 = all pass)
#
# WHAT THIS FILE DOES NOT CHECK, stated up front because a structural check reads as a semantic one
# to everybody who did not write it: it does not prove the hook is WIRED. That is check-wiring.sh's
# `scratch-guard` arm. It also does not prove the predicate is complete over real usage — that is the
# corpus probe recorded in this build's record, which ran it over 93,208 historical Bash tool calls.
#
# EVERY ARM DRIVES ITS OWN HOME AND TEMP. The hook resolves both from the environment, so an arm that
# inherited the operator's would measure a different thing on every node and pass green on the ones
# where it stopped matching. `memory/gotchas/fixture-inherits-ambient-machine-state.md` names exactly
# this. The fixture home is deliberately a name no machine has, in two spellings, so the 8.3
# cross-substitution is exercised rather than assumed.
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
check_suite_grant "${0##*/}" "the scratch-guard self-test leg"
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "scratch-guard.test: not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
case "$KIT_REL" in */*) PFX="${KIT_REL%/*}/" ;; *) PFX="" ;; esac
HOOK="$HERE/scratch-guard.js"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
pass=0; fail=0

# TOOL-aRepatriatedFork-46: the resolver is carried INLINE. It was sourced from a probe of the
# library directory beside this kit, which ships nowhere, with a bare launcher as the fallback.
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
TESTPY=$(resolve_python) || { echo "scratch-guard.test: no usable python"; exit 2; }
RUN_GATES_DIR=$(resolve_kit_dir "$TESTPY" run-gates run-gates.sh "$HERE") || exit 2
RUN_GATES="${RUN_GATES_DIR##*/}"

FIX_HOME='/c/Users/fixtureuser'
FIX_PROFILE='C:\Users\fixtureuser'
FIX_TEMP='C:\Users\FIXTUR~1\AppData\Local\Temp'

# run <name> <expected_exit> <command-text> [tool] [pre] — the payload is BUILT, never hand-spliced;
# an unescaped backslash in a Windows path is the top JSON breaker and every arm here carries one.
#
# THE FIFTH ARGUMENT IS JAVASCRIPT ON process.env, NEVER `env` WORDS. An arm that needs TEMP=/tmp,
# or TEMP unset, cannot hand that through the shell on a Git-Bash host: the MSYS runtime rewrites a
# POSIX-shaped value for native node.exe (`TEMP=/tmp node -e ...` prints the TEMP path, measured
# 2026-09-14 on node `a`, and MSYS2_ENV_CONV_EXCL does not stop it), and GNU `env` refuses `-u` after
# an assignment. So the prelude runs INSIDE node, where MSYS cannot reach, and the hook runs as that
# node's child with stdin, stdout and stderr inherited — main(), the stdin parse and renderDeny all
# run, and every sentence assertion below still reads the hook's own stderr. `?? 1` because
# process.exit(null) exits 0 on node 22, and a signal-killed hook must not read as an allow.
run() {
  local name=$1 want=$2 cmd=$3 tool=${4:-Bash} pre=${5:-}
  local payload got
  payload=$("$TESTPY" -c 'import json,sys; print(json.dumps({"tool_name":sys.argv[1],"tool_input":{"command":sys.argv[2]}}))' "$tool" "$cmd")
  # THE LIVENESS GUARD. The hook exits 0 on unparseable stdin by design, so a builder that produced
  # nothing makes every ALLOW arm pass for the wrong reason. A fixture that produced nothing is a
  # failure, not a silent green. Its own failing case is exercised by the meta-arm at the bottom.
  case "$payload" in *'"command"'*) ;; *) echo "FAIL $name (the payload builder produced nothing)"; fail=$((fail+1)); return;; esac
  printf '%s' "$payload" \
    | HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" TMPDIR= \
      node -e "$pre;const r=require('child_process').spawnSync(process.execPath,[process.argv[1]],{stdio:'inherit'});process.exit(r.status??1)" "$HOOK" >/dev/null 2>"$TMP/err"
  got=$?
  if [ "$got" = "$want" ]; then echo "ok   $name (exit $got)"; pass=$((pass+1))
  else echo "FAIL $name (exit $got, want $want)"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
}

# ---- fail-open: the hook must never be the reason a good command dies -----------------------------
raw() { # name expected_exit payload
  printf '%s' "$3" | HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" \
    node "$HOOK" >/dev/null 2>&1
  local got=$?
  if [ "$got" = "$2" ]; then echo "ok   $1 (exit $got)"; pass=$((pass+1))
  else echo "FAIL $1 (exit $got, want $2)"; fail=$((fail+1)); fi
}
raw "empty stdin -> allow"            0 ''
raw "non-JSON stdin -> allow"         0 'not json at all'
raw "JSON null -> allow"              0 'null'
raw "no tool_name -> allow"           0 '{"tool_input":{"command":"echo x > ~/.litter"}}'
raw "unrelated tool -> allow"         0 '{"tool_name":"WebFetch","tool_input":{"command":"echo x > ~/.litter"}}'
raw "no command key -> allow"         0 '{"tool_name":"Bash","tool_input":{}}'

# ---- every home-root spelling DENIES, each with an ALLOW near-miss --------------------------------
# One arm per spelling is the point: the predicate claims seven and a hook recognising only `~/`
# would pass a suite that tested only `~/`. The near-miss beside each one stops the arm being
# satisfied by a hook that denies everything.
run "tilde home write -> deny"                    2 'echo x > ~/.litter'
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fail:-0}" = 0 ] && echo "PASS (${pass:-1} assertions)" || echo "FAIL (${pass:-1} assertions)"; [ "${fail:-0}" = 0 ] && exit 0; exit 1; fi
run "  near-miss: repo-relative write -> allow"   0 'echo x > memory/notes.md'
run "\$HOME home write -> deny"                   2 'echo x > $HOME/.litter'
run "  near-miss: \$PWD write -> allow"           0 'echo x > $PWD/notes.md'
run "\${HOME} home write -> deny"                 2 'echo x > ${HOME}/.litter'
run "  near-miss: \${PWD} write -> allow"         0 'echo x > ${PWD}/notes.md'
run "msys absolute home write -> deny"            2 'echo x > /c/Users/fixtureuser/.litter'
run "  near-miss: msys other user -> allow"       0 'echo x > /c/Users/someoneelse/.litter'
run "windows fwd-slash home write -> deny"        2 'echo x > C:/Users/fixtureuser/.litter'
run "  near-miss: another drive -> allow"         0 'echo x > D:/Users/fixtureuser/.litter'
run "windows backslash home write -> deny"        2 'echo x > C:\Users\fixtureuser\.litter'
run "  near-miss: backslash other root -> allow"  0 'echo x > C:\ProgramData\thing.log'
run "8.3 contracted home write -> deny"           2 'echo x > C:/Users/FIXTUR~1/.litter'
run "  near-miss: 8.3 under TEMP -> allow"        0 'echo x > C:/Users/FIXTUR~1/AppData/Local/Temp/a.log'

# ---- every write-context family DENIES, each with an ALLOW near-miss ------------------------------
run "redirect > -> deny"                          2 'echo x > ~/.a'
run "append >> -> deny"                           2 'echo x >> ~/.a'
run "stderr 2> -> deny"                           2 'cmd 2> ~/.a'
run "both &> -> deny"                             2 'cmd &> ~/.a'
run "the observed litter shape -> deny"           2 'bash '"${PFX}${RUN_GATES}/run-gates.sh"' > ~/.merge-bar.log 2>&1'
run "  near-miss: redirect to /dev/null -> allow" 0 'cmd > /dev/null 2>&1'
run "tee -> deny"                                 2 'echo x | tee ~/.a'
run "touch -> deny"                               2 'touch ~/.a'
run "mkdir -> deny"                               2 'mkdir -p ~/.gov-push'
run "  near-miss: mkdir in repo -> allow"         0 'mkdir -p memory/builds/xFix'
run "cp destination -> deny"                      2 'cp memory/x.md ~/.backup.md'
run "cp home-rooted SOURCE -> allow"              0 'cp ~/.merge-bar.log memory/inv/'
run "mv destination -> deny"                      2 'mv memory/x.md ~/.backup.md'
run "mv home-rooted SOURCE -> allow"              0 'mv ~/.merge-bar.log memory/inv/'
run "rsync destination -> deny"                   2 'rsync -a memory/ ~/.mirror/'

# ---- the DRIVE-ROOT rule. The home rule above was scoped to home, so everything outside it was
# ---- unguarded: an agent fixture wrote 7.2 MB to C:/gvi, outside repo, scratchpad and guard.
# ---- Measured over 128,568 real tool calls: this predicate hits 16, all of them agent litter,
# ---- while the obvious wider one hits 2,449 and is almost all legitimate /tmp use.
run "drive-root mkdir -> deny"                    2 'mkdir -p /c/gvi'
run "drive-root redirect -> deny"                 2 'echo x > /c/temp-hyg.txt'
run "drive-root windows spelling -> deny"         2 'mkdir C:/gvi'
run "drive-root cp DESTINATION -> deny"           2 'cp memory/x.md /c/scratch/inv/'
run "/tmp write -> deny (the 2026-09-14 ruling)"  2 'echo x > /tmp/hyg.txt'
run "  near-miss: under the fixture TEMP -> allow" 0 'echo x > C:/Users/FIXTUR~1/AppData/Local/Temp/hyg.txt'
run "  near-miss: under a project -> allow"       0 'echo x > /c/projects/app/f.txt'
run "  near-miss: windows dir -> allow"           0 'echo x > /c/Windows/Temp/f.txt'
run "  near-miss: /dev/null -> allow"             0 'echo hi > /dev/null'
run "TMPDIR= to home -> deny"                     2 'export TMPDIR=~/.gov-push'
run "TMP= to home -> deny"                        2 'TMP=~/.scratch bash x.sh'
run "  near-miss: TMPDIR= to TEMP -> allow"       0 'export TMPDIR=C:/Users/FIXTUR~1/AppData/Local/Temp/gatetmp'

# ---- the allowlist, including the boundary that a naive prefix test gets wrong --------------------
run "~/.claude write -> allow"                    0 'echo x > ~/.claude/settings.json'
run "~/.claudex write -> deny"                    2 'echo x > ~/.claudex/y'
run "~/.claude-scratch write -> deny"             2 'echo x > ~/.claude-scratch/y'
run "TEMP write, 8.3 spelling -> allow"           0 'echo x > C:/Users/FIXTUR~1/AppData/Local/Temp/a.log'
# THE CROSS-SPELLING ARM. The machine hands %TEMP% 8.3-contracted while commands write it long. The
# corpus probe produced 259 false positives before the hook re-spelled its roots under every known
# home form; this arm is that finding, pinned.
run "TEMP write, LONG spelling -> allow"          0 'echo x > C:/Users/fixtureuser/AppData/Local/Temp/a.log'
run "TEMP write, msys spelling -> allow"          0 'echo x > /c/Users/fixtureuser/AppData/Local/Temp/a.log'
run "scratchpad under TEMP -> allow"              0 'cat > /c/Users/fixtureuser/AppData/Local/Temp/claude/x/s.md'
run "sibling of TEMP -> deny"                     2 'echo x > /c/Users/fixtureuser/AppData/Local/Tempest/a.log'

# ---- the three rules TOOL-aProbedUnit-5 added: an EMPTY temp variable, /tmp, and POSIX-root litter.
# ---- Every denial below exited 0 against the hook at base 1b000d1a, measured 2026-09-14 on node
# ---- `a`; the controls exit 0 at base and at the tip. Adjacent rules are told apart by the KIND
# ---- SENTENCE in stderr, never by exit status — every denial exits 2 — so a boundary arm asserts
# ---- the sentence it expects AND the absence of its neighbour's.
PRE_TMP='process.env.TEMP="/tmp";process.env.TMP="/tmp";delete process.env.TMPDIR'
PRE_NONE='delete process.env.TMPDIR;delete process.env.TMP;delete process.env.TEMP'
SENT_TMP='/tmp is not a sanctioned destination'
SENT_POSIX='POSIX_ROOT_CONVENTIONAL'

# rule 1, `empty-var`: `cp x $TMPDIR/y` with TMPDIR empty lands at `/y`. The fixture prefix already
# pins TMPDIR empty and TEMP set; the allow half needs TMPDIR NON-empty, which only the prelude can do.
run "\$TMPDIR EMPTY -> deny (the write lands at /)" 2 'cp x $TMPDIR/y'
case "$(cat "$TMP/err")" in
  *'(`empty-var`)'*'lands at the filesystem root'*$'\n''$TMPDIR'$'\n'*) echo "ok   the empty-var deny names \$TMPDIR and says where the bytes land"; pass=$((pass+1)) ;;
  *) echo "FAIL the empty-var deny does not name the variable, or does not say the write lands at the root"; fail=$((fail+1)) ;;
esac
case "$(cat "$TMP/err")" in
  *"BLOCKED by scratch-guard"*'$TMPDIR/y'*"appdata/local/temp"*) echo "ok   the empty-var deny keeps the BLOCKED prefix, the target and a resolved root"; pass=$((pass+1)) ;;
  *) echo "FAIL the empty-var deny dropped the shared prefix, the target or the roots list"; fail=$((fail+1)) ;;
esac
run "  \$TMPDIR set through the prelude -> allow"  0 'cp x $TMPDIR/y' Bash 'process.env.TMPDIR="C:/Users/FIXTUR~1/AppData/Local/Temp"'
run "\${TEMP} UNSET -> deny"                      2 'echo x > ${TEMP}/y' Bash 'delete process.env.TEMP'
case "$(cat "$TMP/err")" in
  *'(`empty-var`)'*$'\n''$TEMP'$'\n'*) echo "ok   the braced spelling is matched and the deny names \$TEMP"; pass=$((pass+1)) ;;
  *) echo "FAIL the \${TEMP} deny does not name TEMP"; fail=$((fail+1)) ;;
esac
run "  \$TEMP set -> allow (expands under the TEMP root)" 0 'echo x > $TEMP/a.log'
run "  same-command TMP= assignment -> allow"    0 'TMP=$(mktemp -d); echo x > $TMP/f' Bash 'delete process.env.TMP'
run "\${TMPDIR:-/tmp} default expands -> deny (tmp)" 2 'echo x > ${TMPDIR:-/tmp}/y'
case "$(cat "$TMP/err")" in
  *"$SENT_TMP"*) echo "ok   the expanded default reached the tmp rule"; pass=$((pass+1)) ;;
  *) echo "FAIL the default form was denied by some rule other than tmp, or not expanded"; fail=$((fail+1)) ;;
esac

# rule 2, `tmp`: denied by the 2026-09-14 ruling even on a Git-Bash host where /tmp maps onto TEMP.
run "/tmp/hyg -> deny (tmp)"                      2 'echo x > /tmp/hyg'
case "$(cat "$TMP/err")" in
  *"BLOCKED by scratch-guard"*"$SENT_TMP"*'/tmp/hyg'*"appdata/local/temp"*) echo "ok   the tmp deny names the scratchpad and keeps the prefix, the target and a root"; pass=$((pass+1)) ;;
  *) echo "FAIL the tmp deny is missing its sentence, the prefix, the target or the roots list"; fail=$((fail+1)) ;;
esac
# THE /tmp BOUNDARY. `/tmpx` is four characters, absent from POSIX_ROOT_CONVENTIONAL and not `/tmp`:
# rule 3 claims it whatever rule 2 does, so an exit-0 control here would be red at a correct tip.
run "/tmpx/hyg -> deny (posix-root, NOT tmp)"     2 'echo x > /tmpx/hyg'
case "$(cat "$TMP/err")" in
  *"$SENT_TMP"*) echo "FAIL a bare startsWith('/tmp') gave /tmpx the tmp sentence"; fail=$((fail+1)) ;;
  *"$SENT_POSIX"*) echo "ok   /tmpx carries the posix-root sentence and not the tmp one"; pass=$((pass+1)) ;;
  *) echo "FAIL /tmpx was denied with neither the tmp nor the posix-root sentence"; fail=$((fail+1)) ;;
esac
# The exception is keyed on os.tmpdir(), not on the literal: under the fixture TEMP the derived
# tmpdir is NOT /tmp, so /tmp/claude is just another /tmp write.
run "/tmp/claude/x under the fixture env -> deny" 2 'echo x > /tmp/claude/x'
case "$(cat "$TMP/err")" in
  *"$SENT_TMP"*) echo "ok   /tmp/claude is denied when os.tmpdir() is not /tmp"; pass=$((pass+1)) ;;
  *) echo "FAIL /tmp/claude was denied for a reason other than tmp"; fail=$((fail+1)) ;;
esac

# rule 2's exception, `<os.tmpdir()>/claude`, DERIVED under the emptied environment rather than pinned.
# On a POSIX host that derives /tmp and proves the new root; on a Windows node it derives
# C:\Windows\temp, under a conventional drive root, and this arm is a CONTROL that says so.
sg_derived=$(node -e "$PRE_NONE;console.log(require('os').tmpdir())")
run "<os.tmpdir()>/claude under the emptied env -> allow (a proof only where that derives /tmp; a control under a conventional drive root, as on every Windows node)" 0 "echo x > $sg_derived/claude/x" Bash "$PRE_NONE"
# THE DISCRIMINATING PAIR, and the one half of this rule that can fail on every registered node.
# With TEMP=/tmp and TMP=/tmp handed INSIDE node, os.tmpdir() derives /tmp on Windows and POSIX
# alike, the new root is /tmp/claude, and no other root covers /tmp because a /tmp-valued variable
# contributes none. The LIVENESS assertion first: a runtime that rewrites the value reports itself
# by name instead of a deny for the wrong reason. Its red is the shell-prefix form, which prints TEMP.
sg_probe=$(node -e "$PRE_TMP;console.log(require('os').tmpdir())")
case "$sg_probe" in
  /tmp)
    echo "ok   the prelude reaches the hook: os.tmpdir() derives /tmp inside node"; pass=$((pass+1))
    run "os.tmpdir()=/tmp: /tmp/claude/x -> allow (the scratch base inside the denied prefix)" 0 'echo x > /tmp/claude/x' Bash "$PRE_TMP"
    run "os.tmpdir()=/tmp: /tmp/other -> deny (a /tmp-valued TEMP joins no root)" 2 'echo x > /tmp/other' Bash "$PRE_TMP"
    case "$(cat "$TMP/err")" in
      *"$SENT_TMP"*) echo "ok   /tmp/other under TEMP=/tmp carries the tmp sentence"; pass=$((pass+1)) ;;
      *) echo "FAIL /tmp/other under TEMP=/tmp was denied for a reason other than tmp"; fail=$((fail+1)) ;;
    esac
    # THE EXPANSION ARM. Every other set temp variable in this suite is itself an allowed root, so
    # `$TEMP/a.log` is allowed whether or not the variable expands, and the expansion branch of
    # `buildResolvedTarget` had no arm that could red it: dropping `env[t[1]] ||` from it left the
    # suite green (closing diff review round 1, cluster K). Here TEMP is the one value that is NOT
    # a root, so `$TEMP/other` is denied by the tmp rule only if the variable expanded to /tmp —
    # unexpanded it is an unresolved token that no rule claims, and the arm reads exit 0.
    run "TEMP=/tmp: \$TEMP/other expands and is denied (tmp)" 2 'echo x > $TEMP/other' Bash "$PRE_TMP"
    case "$(cat "$TMP/err")" in
      *"$SENT_TMP"*) echo "ok   \$TEMP/other under TEMP=/tmp expanded and carries the tmp sentence"; pass=$((pass+1)) ;;
      *) echo "FAIL \$TEMP/other under TEMP=/tmp was denied for a reason other than tmp, or not expanded"; fail=$((fail+1)) ;;
    esac ;;
  *) echo "FAIL the prelude did not reach the hook: os.tmpdir() derived '$sg_probe', not /tmp, so the discriminating pair grades nothing"; fail=$((fail+1)) ;;
esac

# rule 3, `posix-root`: a new top-level entry at the POSIX root, the drive rule's shape without a
# drive letter. Four targets in 55,231 real Bash calls, every one agent throwaway.
run "posix-root mkdir -> deny"                    2 'mkdir -p /mir/x'
case "$(cat "$TMP/err")" in
  *"BLOCKED by scratch-guard"*"$SENT_POSIX"*'/mir/x'*"appdata/local/temp"*) echo "ok   the posix-root deny names its set and keeps the prefix, the target and a root"; pass=$((pass+1)) ;;
  *) echo "FAIL the posix-root deny is missing its sentence, the prefix, the target or the roots list"; fail=$((fail+1)) ;;
esac
run "  near-miss: /dev/null -> allow"             0 'echo x > /dev/null'
run "  near-miss: /c/projects/x is the drive rule's -> allow" 0 'echo x > /c/projects/x'
run "  near-miss: /usr/local/x is conventional -> allow" 0 'mkdir -p /usr/local/x'
# The macOS near-miss: `/Users` is where every macOS home lives, and the set held `private` and
# `volumes` without it, so this write was denied as new top-level litter on every macOS host
# (closing diff review round 1, cluster J). Red against the hook before `users` joined the set.
run "  near-miss: /Users/Shared/f is a macOS root -> allow" 0 'echo x > /Users/Shared/f'

# ---- the two views: a quoted operator is invisible, a quoted target still resolves ----------------
# Without the blanking, the guard denies the commit message describing it — including this build's.
run "shape quoted in a commit message -> allow"   0 'git commit -m "fixes the > ~/.merge-bar.log litter"'
run "shape in a single-quoted arg -> allow"       0 "grep -n '> ~/.merge-bar.log' memory/notes.md"
run "quoted redirect TARGET -> deny"              2 'echo x > "$HOME/.merge-bar.log"'
run "quoted arg AND a real redirect -> deny"      2 'git commit -m "about > ~/.x" > ~/.out.log'
run "heredoc body quoting the shape -> allow"     0 'cat > memory/x.md <<EOF
see > ~/.merge-bar.log
EOF'
run "empty heredoc body -> allow"                 0 'cat > memory/x.md <<EOF
EOF'

# ---- PowerShell is the same act through the other shell ------------------------------------------
run "PowerShell redirect to home -> deny"         2 'Set-Content ~/.litter "x"' PowerShell
run "PowerShell TEMP write -> allow"              0 'Set-Content C:/Users/FIXTUR~1/AppData/Local/Temp/a.log "x"' PowerShell
run "PowerShell out-of-scope tool name -> allow"  0 'echo x > ~/.litter' Zsh

# ---- the degraded branch the header promises -----------------------------------------------------
# With no home resolvable the hook keeps the symbolic roots and says so in its header. Nothing else
# tests the branch, so it would rot into a comment.
degraded() { # name expected_exit command
  local payload got
  payload=$("$TESTPY" -c 'import json,sys; print(json.dumps({"tool_name":"Bash","tool_input":{"command":sys.argv[1]}}))' "$3")
  printf '%s' "$payload" | env -u HOME -u USERPROFILE -u TEMP -u TMP -u TMPDIR node "$HOOK" >/dev/null 2>&1
  got=$?
  if [ "$got" = "$2" ]; then echo "ok   $1 (exit $got)"; pass=$((pass+1))
  else echo "FAIL $1 (exit $got, want $2)"; fail=$((fail+1)); fi
}
degraded "no home resolvable: ~/ still denies"    2 'echo x > ~/.litter'
degraded "no home resolvable: repo path allows"   0 'echo x > memory/notes.md'

# ---- the deny message must be satisfiable ---------------------------------------------------------
msg=$("$TESTPY" -c 'import json; print(json.dumps({"tool_name":"Bash","tool_input":{"command":"echo x > ~/.litter"}}))' \
  | HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" node "$HOOK" 2>&1 >/dev/null)
case "$msg" in
  *"BLOCKED by scratch-guard"*) echo "ok   the deny carries the BLOCKED prefix"; pass=$((pass+1)) ;;
  *) echo "FAIL the deny is missing its BLOCKED prefix"; fail=$((fail+1)) ;;
esac
case "$msg" in
  *"appdata/local/temp"*) echo "ok   the deny NAMES a resolved writable root"; pass=$((pass+1)) ;;
  *) echo "FAIL the deny does not name a writable root, so it is not satisfiable"; fail=$((fail+1)) ;;
esac
case "$msg" in
  *'~/.litter'*) echo "ok   the deny quotes the offending target"; pass=$((pass+1)) ;;
  *) echo "FAIL the deny does not quote the offending target"; fail=$((fail+1)) ;;
esac

# ---- kit-versus-wired parity ---------------------------------------------------------------------
# `.claude/**` is outside the govkit surface, outside the codebase-map inventories and outside both
# <prefix>/-scoped JS gates, so nothing else in the bar notices the EXECUTED copy drifting from the
# graded one. Absence must not satisfy it.
ROOT=$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel 2>/dev/null || echo "")
# SELF-ARMING ON THE RESOLVED COPY COUNT — TOOL-dRetiredFork-14.
# This arm asserted TWO copies and hard-FAILED when the second was absent. That became the CORRECT
# state the moment the kit stopped shipping a second destination, so the arm failed on the shipped
# layout: not a parity check any more, just a stale assumption with a test around it.
#
# It now grades the population it actually finds:
#   0 copies  -> REFUSE. A parity arm with no subject proves nothing, and saying "skip" there is the
#                green-by-absence shape this repo has a catalogue entry for.
#   1 copy    -> the single-copy layout. There is nothing to drift FROM, and that is a pass.
#   2 or more -> the historical dual-ship. Every extra copy must match the kit copy byte for byte.
if [ -n "$ROOT" ] && [ -f "$ROOT/$KIT_REL/scratch-guard.js" ]; then
  sg_extra=""
  for sg_c in "$ROOT/.claude/hooks/scratch-guard.js"; do
    [ -f "$sg_c" ] && sg_extra="$sg_extra $sg_c"
  done
  sg_n=$(printf '%s' "$sg_extra" | wc -w | tr -d ' ')
  if [ "$sg_n" = 0 ]; then
    echo "ok   single-copy layout: $KIT_REL/scratch-guard.js is the only tracked copy, so there is nothing to drift from"
    pass=$((pass+1))
  else
    sg_drift=0
    for sg_c in $sg_extra; do
      if ! diff -q <(sed 's/\r$//' "$sg_c") <(sed 's/\r$//' "$ROOT/$KIT_REL/scratch-guard.js") >/dev/null; then
        echo "FAIL ${sg_c#"$ROOT/"} has drifted from $KIT_REL/scratch-guard.js"
        echo "     fix: cp $KIT_REL/scratch-guard.js ${sg_c#"$ROOT/"}"
        sg_drift=1
      fi
    done
    if [ "$sg_drift" = 0 ]; then
      echo "ok   all $((sg_n+1)) tracked copies of scratch-guard.js agree"; pass=$((pass+1))
    else
      fail=$((fail+1))
    fi
  fi
else
  echo "FAIL the parity arm found NO kit copy of scratch-guard.js in this tree — an arm with no subject cannot pass"
  fail=$((fail+1))
fi

# ---- the meta-arm: prove the liveness guard itself fires ------------------------------------------
# A guard nobody has seen fail is an assertion about nothing. This runs a COPY of this file with the
# payload builder stubbed to emit nothing, and requires that copy to fail naming the builder.
if [ "${SG_META:-}" != "1" ]; then
  # The copy runs from $TMP, outside every repository, so its HERE is pinned to this suite's own:
  # derived from the copy's location it named no install and the copy exited before the guard ran.
  sed -e 's#^  payload=$("$TESTPY".*#  payload=""#' -e "s#^HERE=.*#HERE='$HERE'#" "$0" > "$TMP/meta.sh"
  if SG_META=1 bash "$TMP/meta.sh" 2>&1 | grep -q 'the payload builder produced nothing'; then
    echo "ok   the payload-builder liveness guard fires when the builder is stubbed"; pass=$((pass+1))
  else
    echo "FAIL the liveness guard did NOT fire — every ALLOW arm here may be passing vacuously"
    fail=$((fail+1))
  fi
fi

# ==================================================================================================
# ---- the ORIENTATION check (TOOL-aReplayedCard-1): a `git commit` on an un-oriented card ----------
# The fixture is a scratch REPOSITORY under this suite's mktemp, with one commit and a LINKED
# WORKTREE, so the arms exercise the `.git` FILE branch every real session in this repo takes. Every
# payload `cwd` is the fixture as node spells it (`C:\…`), never the MSYS path, because that is what
# the harness hands the hook. The arm rule: an ALLOW with a present `--write` card asserts stderr
# byte-EMPTY; an ALLOW on absence, replay origin, an unwalkable target or the exemption asserts its
# one witness line by text; a DENY asserts the card path and the remedy by text. Session ids carry
# the `sgtest-` prefix, and the last arm lists this repository's real common dir for strays.

# run_card <name> <want_exit> <stderr-expect> <command-text> [<field>=<value> ...]
#   <stderr-expect> is `empty` (byte-EMPTY), `one;;<needle>[;;<needle>…]` (exactly one line, carrying
#   every needle) or `any;;<needle>[;;<needle>…]` (every needle present). Fields are payload keys
#   beside tool_name/tool_input: session_id, cwd, agent_id, tool_use_id.
run_card() {
  local name=$1 want=$2 expect=$3 cmd=$4; shift 4
  local payload got err bad="" mode rest needle
  payload=$("$TESTPY" -c 'import json,sys; d={"tool_name":"Bash","tool_input":{"command":sys.argv[1]}}; d.update(kv.split("=",1) for kv in sys.argv[2:]); print(json.dumps(d))' "$cmd" "$@")
  # THE LIVENESS GUARD, `run`'s and for its reason: a builder that produced nothing makes every ALLOW
  # arm pass for the wrong reason — and every `empty` stderr assertion with it. The meta-arm stubs
  # this line too, so the guard is observed to fire here as well.
  case "$payload" in *'"command"'*) ;; *) echo "FAIL $name (the payload builder produced nothing)"; fail=$((fail+1)); return;; esac
  printf '%s' "$payload" \
    | HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" TMPDIR= \
      node "$HOOK" >/dev/null 2>"$TMP/err"
  got=$?
  check_stderr "$name" "$want" "$got" "$expect"
}

# check_stderr <name> <want_exit> <got_exit> <stderr-expect> — reads $TMP/err; shared by run_card and
# run_write so the two runners cannot grade a stderr expectation two ways.
check_stderr() {
  local name=$1 want=$2 got=$3 expect=$4 err bad="" mode rest needle
  err=$(cat "$TMP/err")
  if [ "$got" != "$want" ]; then
    echo "FAIL $name (exit $got, want $want)"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); return
  fi
  mode=${expect%%;;*}; rest=${expect#*;;}
  case "$mode" in
    empty) [ -z "$err" ] || bad="stderr is not byte-empty" ;;
    one)   [ "$(printf '%s' "$err" | grep -c .)" = 1 ] || bad="stderr is not exactly one line" ;;
    end)   # one line, and the last needle ends it
           if [ "$(printf '%s' "$err" | grep -c .)" != 1 ]; then bad="stderr is not exactly one line"
           else case "$err" in *"${rest##*;;}") ;; *) bad="stderr does not end in '${rest##*;;}'" ;; esac; fi ;;
    any)   ;;
    *)     bad="unknown stderr expectation '$mode'" ;;
  esac
  if [ "$mode" != empty ] && [ -z "$bad" ]; then
    while :; do
      needle=${rest%%;;*}
      case "$err" in *"$needle"*) ;; *) bad="stderr lacks '$needle'"; break ;; esac
      [ "$needle" = "$rest" ] && break
      rest=${rest#*;;}
    done
  fi
  if [ -z "$bad" ]; then echo "ok   $name (exit $got)"; pass=$((pass+1))
  else echo "FAIL $name (exit $got, $bad)"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
}

# The fixture: SGFIX is the primary (`.git` a directory), SGWT its linked worktree (`.git` a file).
SGFIX="$TMP/sgfix"; SGWT="$TMP/sgwt"; SGGIT="git -c user.email=sg@test -c user.name=sgtest"
if git init -q -b main "$SGFIX" && $SGGIT -C "$SGFIX" commit -q --allow-empty -m init \
   && git -C "$SGFIX" worktree add -q "$SGWT" -b sg-wt 2>/dev/null; then
  echo "ok   the orientation fixture built: a scratch repository with one commit and a linked worktree"; pass=$((pass+1))
else
  echo "FAIL the orientation fixture could not be built (git init / commit / worktree add)"; fail=$((fail+1))
fi
SG_CWD_FIX=$(cd "$SGFIX" && node -p 'process.cwd()')
SG_CWD_WT=$(cd "$SGWT" && node -p 'process.cwd()')
SG_TOP_FIX=$(unset GIT_DIR GIT_WORK_TREE; git -C "$SGFIX" rev-parse --show-toplevel)     # git's spelling — what the writer's `tree —` cell carries
SG_TOP_WT=$(unset GIT_DIR GIT_WORK_TREE; git -C "$SGWT" rev-parse --show-toplevel)
# The card's home is the session binding, its card view after the `<!-- card -->` line (TOOL-dWellOiledMachine-38);
# SG_LEGACY is the retired per-session home, read only where no binding holds a card view.
SG_CARDS="$SGFIX/.git/gov/session-bindings"
SG_LEGACY="$SGFIX/.git/orientation"
SG_READY='READY — sgtest · node a · sg-wt · base 0000000 · Tier-1 · gates none'
# The hook's one comparable form, read from the hook rather than re-spelled here — a second fold in
# the test would be the second normaliser the spec forbids in the hook, one file over.
build_comparable() { node -e 'console.log(require(process.argv[1]).buildComparablePath(process.argv[2]))' "$HOOK" "$1"; }
# render_card <sid> <tree-cell-toplevel> <writer-verb> <ready-line> — the writer's card, by hand.
render_card() {
  printf 'orientation — %s · written 2026-09-14T00:00:00+0000 · by manifest-check.sh --card --%s\nnode — a · sgtest\ntree — %s · worktree · branch sg-wt · BASE 0000000 · clean\nworktrees — 2\nlive — skipped: no .memory-tree.conf in this tree\nrecent —\n%s\n' \
    "$1" "$3" "$2" "$4"
}
# write_card <sid> <tree> <verb> <ready-line> — that card as the card view of an `owner: yes` binding.
write_card() {
  mkdir -p "$SG_CARDS"
  { printf 'session: %s\nowner: yes\nbuild: none\n\n## delivery\ndelivered — startup · 1 · 2026-09-14T00:00:00Z\n<!-- card -->\n' "$1"
    render_card "$@"; } > "$SG_CARDS/$1.md"
}
SG_CARD_FIX=$(build_comparable "$SG_CWD_FIX")/.git/gov/session-bindings   # the card path as the hook prints it
SG_LEGACY_FIX=$(build_comparable "$SG_CWD_FIX")/.git/orientation
# The kickoff writer stores the card through the runtime kit's session_binding.py (S2), which it finds at
# <tree>/<home> of the tree it runs in: write_card_store gives a fixture tree that writer and the modules it
# imports, excluded from git so no status moves. The kit's path is derived from the index, never spelled.
sg_rt=$(git -C "$ROOT" ls-files -- '*/session_binding.py' 2>/dev/null | head -1); sg_rt=${sg_rt%/*}
write_card_store() { # <tree> -> 0 when the writer is in place
  local m d="$1/${sg_rt##*/}" c
  [ -n "$sg_rt" ] && c=$(git -C "$1" rev-parse --path-format=absolute --git-common-dir) || return 1
  mkdir -p "$d" "$c/info" && for m in session_binding journal launch locks; do cp "$ROOT/$sg_rt/$m.py" "$d/" || return 1; done
  printf '/%s/\n' "${sg_rt##*/}" >> "$c/info/exclude"
}
if write_card_store "$SGWT"; then
  echo "ok   the linked worktree holds the runtime kit's binding writer, the live writer's card store"; pass=$((pass+1))
else
  echo "FAIL the runtime kit's session_binding.py is not tracked here or could not be copied into $SGWT"; fail=$((fail+1))
fi

# ---- AC1: an absent card, with and without the directory, and a replay-written sentinel card -----
rm -rf "$SG_CARDS"
run_card "AC1 absent card, no session-bindings dir -> allow, one witness line" 0 "one;;absent;;$SG_CARD_FIX/sgtest-a1.md" 'git commit -m x' session_id=sgtest-a1 "cwd=$SG_CWD_WT"
mkdir -p "$SG_CARDS"
run_card "AC1 absent card, session-bindings dir present -> allow, one witness line" 0 "one;;absent;;sgtest-a1.md" 'git commit -m x' session_id=sgtest-a1 "cwd=$SG_CWD_WT"

# ---- TOOL-dWellOiledMachine-38 AC3, AC5, AC6: a binding is a card's presence; the legacy card is an upgrade step ---
# AC3: an `owner: yes` binding with no card view and no legacy card is no absent card: the commit is denied,
# naming the binding. AC5: an act binding is exempt by name. AC6: the retired per-session card is read only
# where no binding holds a card view, `(legacy card)` on its path, and never once one does.
mkdir -p "$SG_CARDS"
printf 'session: sgtest-wb1\nowner: yes\nbuild: none\n\n## delivery\ndelivered — startup · 1 · 2026-09-14T00:00:00Z\n' > "$SG_CARDS/sgtest-wb1.md"
run_card "WOM38 AC3 an owner binding with no card view and no legacy card -> deny naming the binding" 2 "any;;$SG_CARD_FIX/sgtest-wb1.md;;/session-kickoff" 'git commit -m x' session_id=sgtest-wb1 "cwd=$SG_CWD_WT"
printf 'session: sgtest-wb2\nowner: act-0123456789ab\nbuild: none\nact: act-0123456789ab\n' > "$SG_CARDS/sgtest-wb2.md"
run_card "WOM38 AC5 an act binding -> allow, the act-session exemption line" 0 "one;;orientation exempt — act session act-0123456789ab" 'git commit -m x' session_id=sgtest-wb2 "cwd=$SG_CWD_WT"
mkdir -p "$SG_LEGACY"
render_card sgtest-wb3 "$SG_TOP_WT" write 'READY — none yet' > "$SG_LEGACY/sgtest-wb3.md"
run_card "WOM38 AC6 the legacy card alone is read -> deny naming it as the legacy card" 2 "any;;$SG_LEGACY_FIX/sgtest-wb3.md (legacy card);;sentinel" 'git commit -m x' session_id=sgtest-wb3 "cwd=$SG_CWD_WT"
write_card sgtest-wb3 "$SG_TOP_WT" write "$SG_READY"
run_card "WOM38 AC6 a binding's card view outranks the legacy sentinel card -> allow, stderr EMPTY" 0 empty 'git commit -m x' session_id=sgtest-wb3 "cwd=$SG_CWD_WT"
rm -f "$SG_LEGACY/sgtest-wb3.md"
write_card sgtest-a2 "$SG_TOP_WT" replay 'READY — none yet'
run_card "AC1 replay-written sentinel card -> allow, one witness line" 0 "one;;replay-written;;$SG_CARD_FIX/sgtest-a2.md" 'git commit -m x' session_id=sgtest-a2 "cwd=$SG_CWD_WT"

# ---- AC2: a --write card with the sentinel only denies; a real READY line and matching cell allows -
write_card sgtest-b1 "$SG_TOP_WT" write 'READY — none yet'
run_card "AC2 --write card holding the sentinel only -> deny naming the card path, sentinel, /session-kickoff" 2 "any;;$SG_CARD_FIX/sgtest-b1.md;;sentinel;;/session-kickoff" 'git commit -m x' session_id=sgtest-b1 "cwd=$SG_CWD_WT"
write_card sgtest-b1 "$SG_TOP_WT" write "$SG_READY"
run_card "AC2 real READY line, matching tree cell -> allow, stderr EMPTY" 0 empty 'git commit -m x' session_id=sgtest-b1 "cwd=$SG_CWD_WT"
# TOOL-cMendedVintage-16 — the same line in the charter's [r1] form, a markdown list item. This
# hook is the SECOND reader of the card, and a bare-only anchor here denies the commit of a session
# that did kick off, whatever the writer accepts. Observed RED before the widening: a deny naming
# the sentinel. The bare arm directly above is the other half — both forms, not one.
write_card sgtest-b2 "$SG_TOP_WT" write "- $SG_READY"
run_card "AC2 the READY line as an [r1] list item -> allow, stderr EMPTY" 0 empty 'git commit -m x' session_id=sgtest-b2 "cwd=$SG_CWD_WT"
write_card sgtest-b3 "$SG_TOP_WT" write "- READY — none yet"
run_card "AC2 the sentinel as a list item is still the sentinel -> deny naming it" 2 "any;;$SG_CARD_FIX/sgtest-b3.md;;sentinel" 'git commit -m x' session_id=sgtest-b3 "cwd=$SG_CWD_WT"

# ---- AC3: the card names tree A, the payload comes from linked worktree B through its .git FILE ---
write_card sgtest-c1 "$SG_TOP_FIX" write "$SG_READY"
run_card "AC3 card names A, payload from B -> deny naming both trees and cd B && /session-kickoff" 2 "any;;$SG_TOP_FIX;;cd $(build_comparable "$SG_CWD_WT") && /session-kickoff" 'git commit -m x' session_id=sgtest-c1 "cwd=$SG_CWD_WT"
write_card sgtest-c1 "$SG_TOP_WT" write "$SG_READY"   # the cell rewritten to B, as --card --append does
run_card "AC3 the cell rewritten to B -> allow, stderr EMPTY" 0 empty 'git commit -m x' session_id=sgtest-c1 "cwd=$SG_CWD_WT"

# ---- AC4: the exemption — a NEW build README carrying an accepted authorized-by: value -----------
write_card sgtest-d1 "$SG_TOP_WT" write 'READY — none yet'
mkdir -p "$SGWT/builds/xFix" && printf -- '---\nslug: x\nauthorized-by: prompt\n---\n' > "$SGWT/builds/xFix/README.md" && git -C "$SGWT" add builds/xFix/README.md
run_card "AC4 staged NEW builds/xFix/README.md authorized-by: prompt -> allow, exemption line" 0 "one;;exempt;;builds/xFix/README.md;;prompt" 'git commit -m x' session_id=sgtest-d1 "cwd=$SG_CWD_WT"
# `-f` on every cleanup: `git rm --cached` REFUSES a file whose index blob differs from both HEAD and
# the worktree — exactly the state the staged-versus-worktree pair below builds — and the refusal
# left the README staged, so AC8 measured a fixture with an index that was not empty. Found RED.
git -C "$SGWT" rm -q -f --cached builds/xFix/README.md && rm -rf "$SGWT/builds"
mkdir -p "$SGWT/memory/builds/yFix" && printf -- '---\nslug: y\nauthorized-by: prompt\n---\n' > "$SGWT/memory/builds/yFix/README.md" && git -C "$SGWT" add memory/builds/yFix/README.md
run_card "AC4 staged NEW memory/builds/yFix/README.md authorized-by: prompt -> allow, exemption line" 0 "one;;exempt;;memory/builds/yFix/README.md;;prompt" 'git commit -m x' session_id=sgtest-d1 "cwd=$SG_CWD_WT"
printf -- '---\nslug: y\nauthorized-by: recipe\n---\n' > "$SGWT/memory/builds/yFix/README.md" && git -C "$SGWT" add memory/builds/yFix/README.md
run_card "AC4 the same with authorized-by: recipe -> allow, exemption line" 0 "one;;exempt;;recipe" 'git commit -m x' session_id=sgtest-d1 "cwd=$SG_CWD_WT"
printf -- '---\nslug: y\n---\n' > "$SGWT/memory/builds/yFix/README.md"   # the index still holds the recipe blob
run_card "AC4 staged blob carries the key, worktree copy does not -> allow (the BLOB is read)" 0 "one;;exempt" 'git commit -m x' session_id=sgtest-d1 "cwd=$SG_CWD_WT"
git -C "$SGWT" add memory/builds/yFix/README.md && printf -- '---\nslug: y\nauthorized-by: prompt\n---\n' > "$SGWT/memory/builds/yFix/README.md"
run_card "AC4 staged blob lacks the key, worktree copy carries it -> deny" 2 "any;;sentinel" 'git commit -m x' session_id=sgtest-d1 "cwd=$SG_CWD_WT"
# F10 (the aReplayedCard closing review): the key OUTSIDE the front matter — a column-0 line in the
# body, the shape a fenced example or copied prose leaves — exempts nothing, because the unattended
# driver reads the key between line 1's `---` and the next `---` and nowhere else.
printf -- '---\nslug: y\n---\n\n```\nauthorized-by: prompt\n```\n' > "$SGWT/memory/builds/yFix/README.md" && git -C "$SGWT" add memory/builds/yFix/README.md
run_card "AC4 staged NEW README with authorized-by: prompt in the BODY only, front matter without it -> deny (F10)" 2 "any;;sentinel" 'git commit -m x' session_id=sgtest-d1 "cwd=$SG_CWD_WT"
git -C "$SGWT" rm -q -f --cached memory/builds/yFix/README.md && rm -rf "$SGWT/memory"
mkdir -p "$SGWT/docs" && printf -- '---\nauthorized-by: prompt\n---\n' > "$SGWT/docs/README.md" && git -C "$SGWT" add docs/README.md
run_card "AC4 NEW docs/README.md carrying the key -> deny (outside the rule)" 2 "any;;sentinel" 'git commit -m x' session_id=sgtest-d1 "cwd=$SG_CWD_WT"
git -C "$SGWT" rm -q -f --cached docs/README.md && rm -rf "$SGWT/docs"
mkdir -p "$SGWT/rebuilds/zFix" && printf -- '---\nauthorized-by: prompt\n---\n' > "$SGWT/rebuilds/zFix/README.md" && git -C "$SGWT" add rebuilds/zFix/README.md
run_card "AC4 NEW rebuilds/zFix/README.md carrying the key -> deny (the pathspec lists it, the rule rejects it)" 2 "any;;sentinel" 'git commit -m x' session_id=sgtest-d1 "cwd=$SG_CWD_WT"
git -C "$SGWT" rm -q -f --cached rebuilds/zFix/README.md && rm -rf "$SGWT/rebuilds"

# ---- AC8: an UNTRACKED authorized README and the single-call add-and-commit from a subdirectory --
mkdir -p "$SGWT/memory/builds/yFix" && printf -- '---\nslug: y\nauthorized-by: prompt\n---\n' > "$SGWT/memory/builds/yFix/README.md"
SG_CWD_SUB=$(cd "$SGWT/memory" && node -p 'process.cwd()')
run_card "AC8 untracked memory/builds/yFix/README.md, nothing staged, add-and-commit from a subdirectory -> allow, exemption line" 0 "one;;exempt;;memory/builds/yFix/README.md" 'git add memory && git commit -m z' session_id=sgtest-d1 "cwd=$SG_CWD_SUB"

# ---- AC5: the folder COMMITTED in HEAD exempts nothing — the exemption is the commit that CREATES it
git -C "$SGWT" add memory && $SGGIT -C "$SGWT" commit -q -m "an authorized build folder, landed"
printf 'x\n' > "$SGWT/unrelated.txt" && git -C "$SGWT" add unrelated.txt
run_card "AC5 authorized folder already in HEAD, an unrelated file staged -> deny" 2 "any;;sentinel;;/session-kickoff" 'git commit -m y' session_id=sgtest-d1 "cwd=$SG_CWD_WT"
git -C "$SGWT" rm -q -f --cached unrelated.txt && rm -f "$SGWT/unrelated.txt"

# ---- AC6 / AC7: the subagent allow, and the fail-open set is exactly session_id and cwd ----------
run_card "AC6 agent_id present, sentinel card -> allow, stderr EMPTY" 0 empty 'git commit -m x' session_id=sgtest-d1 "cwd=$SG_CWD_WT" agent_id=sub-1
run_card "AC7 no session_id -> allow, prints nothing" 0 empty 'git commit -m x' "cwd=$SG_CWD_WT"
run_card "AC7 no cwd -> allow, prints nothing" 0 empty 'git commit -m x' session_id=sgtest-d1
run_card "AC7 tool_use_id absent, session_id and cwd present, sentinel card -> deny (tool_use_id is not read)" 2 "any;;sentinel" 'git commit -m x' session_id=sgtest-d1 "cwd=$SG_CWD_WT"

# ---- AC9: the CLASS arm — every inline `git ` span of the engine's Steps 0–4 is allowed ----------
# The population is EXTRACTED from the engine file at run time, so a command the engine adds to its
# orientation batch is fed here without anyone remembering to add an arm. The floor is PINNED at the
# base measurement; an empty extraction is REFUSED rather than passed, the green-by-absence class.
# A `<word>` in a span is a placeholder the engine's reader fills, and as written the shell reads `<remote>/HEAD`
# as a redirect to `/HEAD`, which the hook refuses; so each is filled with a plain word before the span is fed.
# The row set and its count are the extracted spans', and each row is labelled with its span as written
# (TOOL-dBoundRoles-92). WHAT THIS DOES NOT CHECK: a span run unfilled, which is the shell's redirect.
SG_SPAN_FLOOR=7   # 7 at main b7dee206 (was 8 at c95fe32a, 2026-09-14) — re-pin note below
# RE-PINNED 8 -> 7 on 2026-09-20 (closing review of aBlindedTrial units 2–5, F7): `KICK-aReplayedCard-3`
# restructured the engine's Steps and the count has read 7 at main b7dee206 and every commit since, so
# this arm was red before that build opened and on `main` itself — a pre-existing red, not a lost
# command. Re-measured on the tree it lands in, never predicted.
extract_git_spans() { # <engine-file> → the spans, one per line; exit 1 naming the empty population
  local spans
  spans=$(awk '/^## Step 0/{f=1} /^## Step 5/{f=0} f' "$1" | grep -o '`git [^`]*`' | tr -d '`')
  if [ -z "$spans" ]; then echo "extract_git_spans: empty population — no inline git span between Step 0 and Step 5 in $1" >&2; return 1; fi
  printf '%s\n' "$spans"
}
SG_ENGINE="$ROOT/skills/session-kickoff/SKILL.md"
if [ -f "$SG_ENGINE" ] && extract_git_spans "$SG_ENGINE" > "$TMP/spans" 2>"$TMP/spans.err"; then
  sg_nspans=$(grep -c . "$TMP/spans")
  echo "     AC9 extracted $sg_nspans inline git spans from the engine's Steps 0-4 (floor $SG_SPAN_FLOOR)"
  if [ "$sg_nspans" -ge "$SG_SPAN_FLOOR" ]; then echo "ok   AC9 the extracted count is at or above the pinned floor"; pass=$((pass+1))
  else echo "FAIL AC9 extracted $sg_nspans spans, under the floor of $SG_SPAN_FLOOR — the engine lost commands or the extractor lost its grip"; fail=$((fail+1)); fi
  while IFS= read -r sg_span; do
    run_card "AC9 engine span '$sg_span' on a sentinel card -> allow, stderr EMPTY" 0 empty "$(printf '%s' "$sg_span" | sed 's/<[^<> ]*>/word/g')" session_id=sgtest-d1 "cwd=$SG_CWD_WT"
  done < "$TMP/spans"
else
  echo "FAIL AC9 the engine file yielded no git spans — an empty population is refused, not passed"; cat "$TMP/spans.err" 2>/dev/null; fail=$((fail+1))
fi
printf '# a fixture engine\n## Step 0 — x\nno spans here\n## Step 5 — y\n' > "$TMP/empty-engine.md"
if extract_git_spans "$TMP/empty-engine.md" >/dev/null 2>"$TMP/e"; then
  echo "FAIL AC9 the extractor passed a fixture engine with no git span"; fail=$((fail+1))
elif grep -q 'empty population' "$TMP/e"; then echo "ok   AC9 the extractor exits 1 naming the empty population on a spanless engine"; pass=$((pass+1))
else echo "FAIL AC9 the extractor failed on the spanless engine without naming the empty population"; fail=$((fail+1)); fi
for sg_lit in 'git fetch' 'git merge --ff-only origin/main' 'git rev-parse HEAD' 'git status --short' 'git worktree list' \
              'git merge-base origin/main HEAD' 'git log --grep commit' 'git commit-tree' 'git push origin main'; do
  run_card "AC9 literal '$sg_lit' on a sentinel card -> allow, stderr EMPTY" 0 empty "$sg_lit" session_id=sgtest-d1 "cwd=$SG_CWD_WT"
done
# The value flags: `-C` walks the FOLDED target from a cwd OUTSIDE the fixture, quoted or not.
SG_TOP_WT_MSYS=$(printf '%s' "$SG_TOP_WT" | sed 's#^\([A-Za-z]\):/#/\l\1/#')   # C:/… -> /c/…
SG_CWD_OUT=$(cd "$TMP" && node -p 'process.cwd()')
run_card "AC9 git -C </c/ spelling of the fixture> commit from OUTSIDE the fixture, sentinel -> deny" 2 "any;;sentinel" "git -C $SG_TOP_WT_MSYS commit -m y" session_id=sgtest-d1 "cwd=$SG_CWD_OUT"
run_card "AC9 git -C \"<fixture toplevel>\" commit (quoted value is one token), sentinel -> deny" 2 "any;;sentinel" "git -C \"$SG_TOP_WT\" commit -m y" session_id=sgtest-d1 "cwd=$SG_CWD_OUT"
run_card "AC9 git -c a=b commit, sentinel -> deny" 2 "any;;sentinel" 'git -c a=b commit' session_id=sgtest-d1 "cwd=$SG_CWD_WT"
run_card "AC9 git -c \"a=b\" commit, sentinel -> deny" 2 "any;;sentinel" 'git -c "a=b" commit' session_id=sgtest-d1 "cwd=$SG_CWD_WT"
write_card sgtest-e1 "$SG_TOP_WT" write "$SG_READY"
run_card "AC9 git -C </c/ spelling> commit from OUTSIDE with a real card naming the fixture -> allow, stderr EMPTY (the fold walked)" 0 empty "git -C $SG_TOP_WT_MSYS commit -m y" session_id=sgtest-e1 "cwd=$SG_CWD_OUT"
run_card "AC9 git -C /nowhere/x commit -> allow, the does-not-exist line (F4: a missing start is never walked)" 0 "one;;does not exist" 'git -C /nowhere/x commit' session_id=sgtest-e1 "cwd=$SG_CWD_WT"
mkdir -p "$TMP/nogit"; SG_NOGIT=$(cd "$TMP/nogit" && node -p 'process.cwd()')
run_card "AC9 git -C <an existing dir under no repository> commit -> allow, the unwalkable line" 0 "one;;no .git above" "git -C $SG_NOGIT commit" session_id=sgtest-e1 "cwd=$SG_CWD_WT"

# ---- F3 and F4 (the aReplayedCard closing review): `cd <dir> && git commit`, and targets that ----
# ---- do not exist or are not literal paths ----------------------------------------------------
# F3 — the compound form is judged against the tree the `cd` names, in BOTH directions: the card
# names the worktree and the payload cwd is the primary; the card names the primary and the same
# command runs. Absolute and relative `cd` targets, the relative one from the fixtures' parent.
run_card "F3 cd <wt> && git commit from the primary, cell = wt -> allow, stderr EMPTY" 0 empty "cd $SG_TOP_WT && git commit -m y" session_id=sgtest-e1 "cwd=$SG_CWD_FIX"
run_card "F3 cd sgwt && git commit from the fixtures' parent (relative), cell = wt -> allow, stderr EMPTY" 0 empty 'cd sgwt && git commit -m y' session_id=sgtest-e1 "cwd=$SG_CWD_OUT"
write_card sgtest-f3 "$SG_TOP_FIX" write "$SG_READY"
run_card "F3 cd <wt> && git commit, cell = primary -> deny naming <wt> as the target and cd <wt> && /session-kickoff" 2 "any;;$SG_TOP_FIX;;the tree this commit targets;;$(build_comparable "$SG_CWD_WT");;cd $(build_comparable "$SG_CWD_WT") && /session-kickoff" "cd $SG_TOP_WT && git commit -m y" session_id=sgtest-f3 "cwd=$SG_CWD_FIX"
run_card "F3 the last cd wins: cd <primary>; cd <wt> && git commit, cell = wt -> allow, stderr EMPTY" 0 empty "cd $SG_TOP_FIX; cd $SG_TOP_WT && git commit -m y" session_id=sgtest-e1 "cwd=$SG_CWD_OUT"
# F4 — a `-C` target that does not exist used to walk UP into the primary's `.git` and deny with a
# remedy that re-homed the card to the wrong tree; an unexpandable one (`$X`, `~/x`) resolved
# literally to a directory that does not exist and did the same. Both are witnesses now.
run_card "F4 git -C ../sgfix/nope commit from the worktree (the walk from a missing start would land on the PRIMARY's .git), real card naming the worktree -> allow, the does-not-exist line" 0 "one;;does not exist;;sgfix/nope" 'git -C ../sgfix/nope commit -m y' session_id=sgtest-e1 "cwd=$SG_CWD_WT"
run_card "F4 git -C \"\$X\" commit on a sentinel card -> allow, the not-a-literal-path line" 0 "one;;not a literal path;;\$X" 'git -C "$X" commit -m y' session_id=sgtest-d1 "cwd=$SG_CWD_WT"
run_card "F4 cd \$S && git commit on a sentinel card (a scratch fixture) -> allow, the not-a-literal-path line" 0 "one;;not a literal path;;\$S" 'cd $S && git commit -m y' session_id=sgtest-d1 "cwd=$SG_CWD_WT"
run_card "F4 cd ~/x && git commit on a sentinel card -> allow, the not-a-literal-path line" 0 "one;;not a literal path;;~/x" 'cd ~/x && git commit -m y' session_id=sgtest-d1 "cwd=$SG_CWD_WT"

# ---- AC10: the CROSS-KIT arm — the writer's own card, from the LIVE writer, in the worktree ------
# The WORKING TREE's `skills/session-kickoff/manifest-check.sh` by default, so a spelling fold
# between the two kits reds HERE, on the writer's real bytes: it ran from a blob pinned at the
# step's base (`c95fe32a`, 208 lines behind the writer that shipped) and could not see the
# `tree —` re-render or the appended READY line the live writer produces (the aReplayedCard closing
# review, F6). `SG_WRITER_BASE=<sha>` takes a blob EXPLICITLY; neither present is an announced skip.
SG_WRITER="$ROOT/skills/session-kickoff/manifest-check.sh"
if [ -n "${SG_WRITER_BASE:-}" ]; then
  SG_WRITER="$TMP/manifest-check.sh"
  git -C "$HERE" show "$SG_WRITER_BASE:skills/session-kickoff/manifest-check.sh" > "$SG_WRITER" 2>/dev/null || rm -f "$SG_WRITER"
fi
if [ ! -f "$SG_WRITER" ]; then
  echo "SKIP AC10 the kickoff kit's writer is not at $SG_WRITER — the cross-kit arm has no writer to run; install skills/session-kickoff/ or pass SG_WRITER_BASE=<sha>"
elif (cd "$SGWT" && bash "$SG_WRITER" --card --write --session sgtest-w1 </dev/null >"$TMP/writer.out" 2>&1) \
   && [ -f "$SG_CARDS/sgtest-w1.md" ]; then
  echo "ok   AC10 the writer at $SG_WRITER wrote $SG_CARDS/sgtest-w1.md from the linked worktree"; pass=$((pass+1))
  run_card "AC10 the writer's card unchanged (sentinel in place) -> deny naming the sentinel and the card path" 2 "any;;sentinel;;$SG_CARD_FIX/sgtest-w1.md" 'git commit -m x' session_id=sgtest-w1 "cwd=$SG_CWD_WT"
  sed -i "s/^READY — none yet\$/$SG_READY/" "$SG_CARDS/sgtest-w1.md"
  run_card "AC10 the sentinel replaced by a real READY line through sed -> allow, stderr EMPTY" 0 empty 'git commit -m x' session_id=sgtest-w1 "cwd=$SG_CWD_WT"
  rm -f "$SG_CARDS/sgtest-w1.md"
  run_card "AC10 the writer's card removed -> allow, the absence line" 0 "one;;absent;;sgtest-w1.md" 'git commit -m x' session_id=sgtest-w1 "cwd=$SG_CWD_WT"
  # THE FOLD ITSELF: a fresh card, then the writer's own `--card --append` with a real READY body
  # pinned at the worktree's HEAD — the append re-renders the `tree —` cell and replaces the sentinel
  # — and the hook reads that card. Every spelling both kits share is exercised end to end here.
  sg_w1_head=$(git -C "$SGWT" rev-parse HEAD)
  # The body's `## task` is the kickoff suite's own, all eight fields filled (TOOL-aOrientedCast-6
  # S9): the writer refuses an unfilled task since KICK-aOrientedCast-1. `render_task_section` is
  # taken from the suite beside the writer, or from the same SG_WRITER_BASE blob, and never typed
  # here; an empty extraction is a FAIL naming the helper and where it looked.
  if [ -n "${SG_WRITER_BASE:-}" ]; then
    sg_task_src="$SG_WRITER_BASE:skills/session-kickoff/manifest-check.test.sh"
    sg_task_def=$(git -C "$HERE" show "$sg_task_src" 2>/dev/null | tr -d '\r' | sed -n '/^render_task_section() {$/,/^}$/p')
  else
    sg_task_src="${SG_WRITER%/*}/manifest-check.test.sh"
    sg_task_def=$(tr -d '\r' < "$sg_task_src" 2>/dev/null | sed -n '/^render_task_section() {$/,/^}$/p')
  fi
  sg_task_ok=0
  [ -n "$sg_task_def" ] && eval "$sg_task_def" 2>/dev/null && [ -n "$(render_task_section 2>/dev/null)" ] && sg_task_ok=1
  if [ "$sg_task_ok" != 1 ]; then
    echo "FAIL AC10 render_task_section yielded no definition from $sg_task_src, so the READY body has no filled ## task to send"; fail=$((fail+1))
  elif (cd "$SGWT" && bash "$SG_WRITER" --card --write --session sgtest-w1 </dev/null >"$TMP/writer.out" 2>&1) \
     && { render_task_section; printf '## read\n- `README.md:1`\nREADY — sgtest · node a · sg-wt · base %s · Tier-1 · gates none\n' "$sg_w1_head"; } \
        | (cd "$SGWT" && bash "$SG_WRITER" --card --append --session sgtest-w1 >"$TMP/append.out" 2>&1); then
    echo "ok   AC10 the writer's --card --append landed a real READY body on sgtest-w1"; pass=$((pass+1))
  else
    echo "FAIL AC10 the writer's --card --append refused the real READY body:"; sed 's/^/     /' "$TMP/append.out" 2>/dev/null; fail=$((fail+1))
  fi
  run_card "AC10 the card the live writer wrote AND appended -> allow, stderr EMPTY (the cross-kit fold)" 0 empty 'git commit -m x' session_id=sgtest-w1 "cwd=$SG_CWD_WT"
  rm -f "$SG_CARDS/sgtest-w1.md"
else
  echo "FAIL AC10 the writer at $SG_WRITER did not run from the linked worktree, or wrote no card:"; sed 's/^/     /' "$TMP/writer.out" 2>/dev/null; fail=$((fail+1))
fi
write_card sgtest-w2 "$SG_TOP_WT_MSYS" write "$SG_READY"
run_card "AC10 the card holding /c/… and the payload C:\\… for one tree -> allow, stderr EMPTY" 0 empty 'git commit -m x' session_id=sgtest-w2 "cwd=$SG_CWD_WT"

# ---- AC12: a non-commit payload with a sentinel card never reaches the check --------------------
run_card "AC12 non-commit ls payload on a sentinel card -> allow, stderr EMPTY" 0 empty 'ls' session_id=sgtest-d1 "cwd=$SG_CWD_WT"

# ---- AC11: the shared common dir is clean, and the accepted modes are the driver's own -----------
sg_common=$(git -C "$HERE" rev-parse --git-common-dir 2>/dev/null)
sg_leaked=$(ls "$sg_common/gov/session-bindings" "$sg_common/orientation" 2>/dev/null | grep '^sgtest-' | tr '\n' ' ')
if [ -n "$sg_common" ] && [ -z "$sg_leaked" ]; then
  echo "ok   AC11 this repository's common dir holds no sgtest-* binding or legacy card after the run"; pass=$((pass+1))
else
  echo "FAIL AC11 a fixture card leaked into this repository's common dir: $sg_leaked"; fail=$((fail+1))
fi
# DERIVED, never spelled: the driver's path is a sibling kit's, which this file may not name by
# literal; `git ls-files` answers where it lives in THIS tree, and an empty answer is a refusal.
sg_driver=$(git -C "$ROOT" ls-files -- '*/unattended.sh' 2>/dev/null | head -1)
sg_modes_driver=$(sed -n 's/^SECOND_ANCHOR_MODES="\([^"]*\)".*/\1/p' "$ROOT/$sg_driver" 2>/dev/null | head -1)
sg_modes_hook=$(node -p "require(process.argv[1]).ANCHOR_MODES.join(' ')" "$HOOK")
if [ -z "$sg_driver" ] || [ -z "$sg_modes_driver" ]; then
  echo "FAIL AC11 the parity arm found no SECOND_ANCHOR_MODES in a tracked unattended.sh — an arm with no subject cannot pass"; fail=$((fail+1))
elif [ "$sg_modes_driver" = "$sg_modes_hook" ]; then
  echo "ok   AC11 the hook's accepted authorized-by: values equal the driver's SECOND_ANCHOR_MODES ($sg_modes_hook)"; pass=$((pass+1))
else
  echo "FAIL AC11 the hook accepts '$sg_modes_hook' but the driver's SECOND_ANCHOR_MODES is '$sg_modes_driver'"; fail=$((fail+1))
fi

# ==================================================================================================
# ---- the WRITE GATE (TOOL-aRoutedQuill-2): an Edit, Write, MultiEdit or NotebookEdit under -------
# ---- ROUTED_PATHS needs a card routing a BUILDABLE unit -------------------------------------------
# Over the orientation fixture: targets sit in the LINKED WORKTREE, CLAUDE_PROJECT_DIR is the PRIMARY
# by default, so every gated arm also proves the linked worktree shares the session's common dir.
# The product directory is spelled through a variable, because a kit file may not type a kit path.
# The base hook exits 0 on every write payload and has no readConfKey, so every DENY arm and every
# readConfKey arm below was observed RED against it; the allow arms are their near-misses.
SGP=tools
SG_PROJECT="$SG_CWD_FIX"
SG_CONF="$SGWT/.memory-tree.conf"
SG_CONF_SHOWN=$(build_comparable "$SG_CWD_WT")/.memory-tree.conf
write_conf() { # <ROUTED_PATHS value> [<MEMORY_ROOT value>] [<SPEC_TIER1_CUTOFF value>]
  printf 'MEMORY_ROOT=%s\nROUTED_PATHS="%s"\nSPEC_TIER1_CUTOFF="%s"\n' "${2-mem}" "$1" "${3-2026-10-01}" > "$SG_CONF"
}
write_conf "$SGP/ app.md"
# write_spec <repo-relative path> <H1 id> <status> <tier>
write_spec() {
  mkdir -p "$SGWT/$(dirname "$1")"
  printf '# %s — a fixture unit\n\n**Status:** %s · rev-1 · 2026-10-09 · node a · %s · base 0000000 · streams tooling · order 1\n' "$2" "$3" "$4" > "$SGWT/$1"
}
SG_SPECS=mem/builds/bxFix/spec
write_spec "$SG_SPECS/2026-10-09-spec-TOOL-xFix-1.md" TOOL-xFix-1 INPROGRESS Tier-2
write_spec "$SG_SPECS/2026-10-09-spec-TOOL-xFix-2.md" TOOL-xFix-2 SPECCED Tier-2
write_spec "$SG_SPECS/2026-10-09-spec-TOOL-xFix-3.md" TOOL-xFix-3 SPECCED Tier-1
write_spec "$SG_SPECS/2026-09-01-spec-TOOL-xFix-4.md" TOOL-xFix-4 SPECCED Tier-1
write_spec "$SG_SPECS/2026-10-09-spec-TOOL-xFix-5.md" TOOL-xFix-9 INPROGRESS Tier-2
write_spec "mem/builds/other/spec/2026-10-09-spec-TOOL-xFix-6.md" TOOL-xFix-6 INPROGRESS Tier-2
# write_route_card <sid> <writer-verb> <unit>=<spec path> ... — the writer's card with a real READY
# line, then a `## route` of one build, the given units and a brief, in KICK-aRoutedQuill-1's shape.
write_route_card() {
  local sid=$1 verb=$2; shift 2
  write_card "$sid" "$SG_TOP_WT" "$verb" "$SG_READY"
  { printf '## route\n- build: bxFix\n'
    for u in "$@"; do printf -- '- unit: %s · spec %s\n' "${u%%=*}" "${u#*=}"; done
    printf -- '- brief: mem/builds/bxFix/prompts/b.md\n'; } >> "$SG_CARDS/$sid.md"
}
# run_write <name> <want_exit> <stderr-expect> <tool> <target|-> [<field>=<value> ...] — <target> is
# the payload's file_path (notebook_path for NotebookEdit), `-` for neither; fields join the payload
# top level. stderr is graded as run_card grades it.
run_write() {
  local name=$1 want=$2 expect=$3 tool=$4 target=$5; shift 5
  local payload got
  payload=$("$TESTPY" -c 'import json,sys; t,p=sys.argv[1],sys.argv[2]; ti={} if p=="-" else {("notebook_path" if t=="NotebookEdit" else "file_path"):p}; d={"tool_name":t,"tool_input":ti}; d.update(kv.split("=",1) for kv in sys.argv[3:]); print(json.dumps(d))' "$tool" "$target" "$@")
  case "$payload" in *'"tool_name"'*) ;; *) echo "FAIL $name (the payload builder produced nothing)"; fail=$((fail+1)); return;; esac
  printf '%s' "$payload" \
    | HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" TMPDIR= CLAUDE_PROJECT_DIR="$SG_PROJECT" \
      node "$HOOK" >/dev/null 2>"$TMP/err"
  got=$?
  check_stderr "$name" "$want" "$got" "$expect"
}
SG_T="$SG_CWD_WT/$SGP/a.js"   # the product target, as node spells the worktree

# ---- AC1: the admission table, per tier and status, and a route of two units ---------------------
write_route_card sgtest-r1 write "TOOL-xFix-1=$SG_SPECS/2026-10-09-spec-TOOL-xFix-1.md"
run_write "W-AC1 Tier-2 at INPROGRESS -> allow, stderr EMPTY" 0 empty Write "$SG_T" session_id=sgtest-r1 "cwd=$SG_CWD_WT"
write_route_card sgtest-r2 write "TOOL-xFix-3=$SG_SPECS/2026-10-09-spec-TOOL-xFix-3.md"
run_write "W-AC1 Tier-1 at SPECCED dated on or after SPEC_TIER1_CUTOFF -> allow, stderr EMPTY" 0 empty Write "$SG_T" session_id=sgtest-r2 "cwd=$SG_CWD_WT"
write_route_card sgtest-r3 write "TOOL-xFix-2=$SG_SPECS/2026-10-09-spec-TOOL-xFix-2.md"
run_write "W-AC1 Tier-2 at SPECCED -> deny naming the unit, Tier-2 and INPROGRESS" 2 "any;;TOOL-xFix-2;;Tier-2;;INPROGRESS" Write "$SG_T" session_id=sgtest-r3 "cwd=$SG_CWD_WT"
write_route_card sgtest-r4 write "TOOL-xFix-4=$SG_SPECS/2026-09-01-spec-TOOL-xFix-4.md"
run_write "W-AC1 Tier-1 at SPECCED dated before SPEC_TIER1_CUTOFF -> deny naming the key" 2 "any;;TOOL-xFix-4;;SPEC_TIER1_CUTOFF" Write "$SG_T" session_id=sgtest-r4 "cwd=$SG_CWD_WT"
write_conf "$SGP/ app.md" mem ""
run_write "W-AC1 Tier-1 at SPECCED with SPEC_TIER1_CUTOFF blank -> deny naming the key" 2 "any;;TOOL-xFix-3;;SPEC_TIER1_CUTOFF;;blank" Write "$SG_T" session_id=sgtest-r2 "cwd=$SG_CWD_WT"
write_conf "$SGP/ app.md"
write_route_card sgtest-r5 write "TOOL-xFix-2=$SG_SPECS/2026-10-09-spec-TOOL-xFix-2.md" "TOOL-xFix-1=$SG_SPECS/2026-10-09-spec-TOOL-xFix-1.md"
run_write "W-AC1 a route of two units, the first unbuildable, the second buildable -> allow, stderr EMPTY" 0 empty Write "$SG_T" session_id=sgtest-r5 "cwd=$SG_CWD_WT"

# ---- AC2: an absent card, an unrouted one, untrustworthy route lines, and a replay-written card ---
run_write "W-AC2 no card for the session -> deny naming the card path, the session and --card --write" 2 "any;;$SG_CARD_FIX/sgtest-r0.md;;sgtest-r0;;--card --write --session sgtest-r0" Write "$SG_T" session_id=sgtest-r0 "cwd=$SG_CWD_WT"
write_card sgtest-r6 "$SG_TOP_WT" write "$SG_READY"
run_write "W-AC2 a card with no ## route -> deny naming ## route and /session-kickoff" 2 "any;;## route;;/session-kickoff" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
write_route_card sgtest-r7 write "TOOL-xFix-7=$SG_SPECS/2026-10-09-spec-TOOL-xFix-7.md"
run_write "W-AC2 a route line naming a missing spec -> deny naming the unit and the reason" 2 "any;;TOOL-xFix-7;;does not exist" Write "$SG_T" session_id=sgtest-r7 "cwd=$SG_CWD_WT"
write_route_card sgtest-r8 write "TOOL-xFix-6=mem/builds/other/spec/2026-10-09-spec-TOOL-xFix-6.md"
run_write "W-AC2 a spec outside builds/<slug>/spec/ -> deny naming the unit and the reason" 2 "any;;TOOL-xFix-6;;outside" Write "$SG_T" session_id=sgtest-r8 "cwd=$SG_CWD_WT"
write_route_card sgtest-r9 write "TOOL-xFix-5=$SG_SPECS/2026-10-09-spec-TOOL-xFix-5.md"
run_write "W-AC2 a spec whose H1 names another unit -> deny naming the unit and the reason" 2 "any;;TOOL-xFix-5;;H1 naming TOOL-xFix-9" Write "$SG_T" session_id=sgtest-r9 "cwd=$SG_CWD_WT"
write_route_card sgtest-ra replay "TOOL-xFix-1=$SG_SPECS/2026-10-09-spec-TOOL-xFix-1.md"
run_write "W-AC2 a replay-written card routing a buildable unit -> allow, stderr EMPTY" 0 empty Write "$SG_T" session_id=sgtest-ra "cwd=$SG_CWD_WT"

# ---- AC3: what is not the session's product is not gated; a linked worktree of it is -----------
mkdir -p "$TMP/norepo/$SGP"; SG_NOREPO=$(cd "$TMP/norepo" && node -p 'process.cwd()')
run_write "W-AC3 a target under the temp root and no repository, unrouted card -> allow, stderr EMPTY" 0 empty Write "$SG_NOREPO/$SGP/a.js" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
SGFIX2="$TMP/sgfix2"
if git init -q -b main "$SGFIX2" && printf 'MEMORY_ROOT=mem\nROUTED_PATHS="%s/"\n' "$SGP" > "$SGFIX2/.memory-tree.conf"; then
  echo "ok   W-AC3 the foreign fixture built: a second repository declaring ROUTED_PATHS"; pass=$((pass+1))
else
  echo "FAIL W-AC3 the foreign fixture could not be built"; fail=$((fail+1))
fi
SG_CWD_FIX2=$(cd "$SGFIX2" && node -p 'process.cwd()')
run_write "W-AC3 a product path of a second repository that is not the session's, unrouted card -> allow, stderr EMPTY" 0 empty Write "$SG_CWD_FIX2/$SGP/a.js" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
run_write "W-AC3 the session's repository outside every entry, unrouted card -> allow, stderr EMPTY" 0 empty Write "$SG_CWD_WT/docs/a.md" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
run_write "W-AC3 the linked worktree's product path, CLAUDE_PROJECT_DIR the primary, unrouted card -> deny" 2 "any;;## route" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
SG_PROJECT=""
run_write "W-AC3 no CLAUDE_PROJECT_DIR: the payload cwd places the session, unrouted card -> deny" 2 "any;;## route" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
SG_PROJECT="$SG_CWD_FIX"

# ---- AC4: every spelling of a product path is gated, and the boundary is a whole segment ---------
run_write "W-AC4 backslashed target -> deny" 2 "any;;## route" Write "$SG_CWD_WT\\$SGP\\a.js" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
run_write "W-AC4 upper-case segments -> deny" 2 "any;;## route" Write "$SG_CWD_WT/$(printf '%s' "$SGP" | tr a-z A-Z)/A.JS" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
run_write "W-AC4 relative file_path resolved against the payload cwd -> deny" 2 "any;;## route" Write "$SGP/a.js" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
run_write "W-AC4 NotebookEdit's notebook_path -> deny" 2 "any;;## route" NotebookEdit "$SG_CWD_WT/$SGP/n.ipynb" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
run_write "W-AC4 MultiEdit's file_path -> deny" 2 "any;;## route" MultiEdit "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
run_write "W-AC4 Edit's file_path -> deny" 2 "any;;## route" Edit "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
run_write "W-AC4 a file entry itself -> deny" 2 "any;;## route" Write "$SG_CWD_WT/app.md" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
run_write "W-AC4 near-miss: ${SGP}x beside $SGP/ -> allow, stderr EMPTY" 0 empty Write "$SG_CWD_WT/${SGP}x/a.js" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
run_write "W-AC4 near-miss: app.mdx beside the file entry app.md -> allow, stderr EMPTY" 0 empty Write "$SG_CWD_WT/app.mdx" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
run_write "W-AC4 near-miss: a Read is not a write tool -> allow, stderr EMPTY" 0 empty Read "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"

# ---- AC5: an UNARMED conf refuses every write but the one that arms it; no conf is a witness -----
write_conf ""
run_write "W-AC5 ROUTED_PATHS blank -> deny naming UNARMED, ROUTED_PATHS and the conf" 2 "any;;UNARMED;;ROUTED_PATHS;;$SG_CONF_SHOWN" Write "$SG_T" session_id=sgtest-r1 "cwd=$SG_CWD_WT"
run_write "W-AC5 ROUTED_PATHS blank, a non-product write -> deny (every write refuses)" 2 "any;;UNARMED" Write "$SG_CWD_WT/docs/a.md" session_id=sgtest-r1 "cwd=$SG_CWD_WT"
run_write "W-AC5 ROUTED_PATHS blank, the write to the conf itself -> allow, stderr EMPTY" 0 empty Edit "$SG_CWD_WT/.memory-tree.conf" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
write_conf "$SGP/" ""
run_write "W-AC5 MEMORY_ROOT blank -> deny naming UNARMED, ROUTED_PATHS and the conf" 2 "any;;UNARMED;;MEMORY_ROOT;;ROUTED_PATHS;;$SG_CONF_SHOWN" Write "$SG_T" session_id=sgtest-r1 "cwd=$SG_CWD_WT"
run_write "W-AC5 MEMORY_ROOT blank, the write to the conf itself -> allow, stderr EMPTY" 0 empty Write "$SG_CWD_WT/.memory-tree.conf" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
write_conf "$SGP/ ../up/"
run_write "W-AC5 an entry climbing through .. -> deny naming UNARMED" 2 "any;;UNARMED;;ROUTED_PATHS;;..;;$SG_CONF_SHOWN" Write "$SG_T" session_id=sgtest-r1 "cwd=$SG_CWD_WT"
write_conf "$SGP/ mem/"
run_write "W-AC5 an entry covering MEMORY_ROOT -> deny naming UNARMED" 2 "any;;UNARMED;;covers MEMORY_ROOT;;$SG_CONF_SHOWN" Write "$SG_T" session_id=sgtest-r1 "cwd=$SG_CWD_WT"
rm -f "$SG_CONF"
run_write "W-AC5 no conf at the target's toplevel -> allow, one witness line naming the absent conf" 0 "one;;no .memory-tree.conf" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"

# ---- AC6: the write branch fails CLOSED on a payload or a conf it cannot read --------------------
write_conf "$SGP/ app.md"
run_write "W-AC6 neither file_path nor notebook_path -> deny naming both fields" 2 "any;;file_path;;notebook_path" Write - session_id=sgtest-r1 "cwd=$SG_CWD_WT"
run_write "W-AC6 a relative file_path and no cwd -> deny naming the field and cwd" 2 "any;;file_path;;no cwd" Write "$SGP/a.js" session_id=sgtest-r1
rm -f "$SG_CONF"; mkdir -p "$SG_CONF"
run_write "W-AC6 the conf path is a directory (a read error other than ENOENT) -> deny naming the conf" 2 "any;;$SG_CONF_SHOWN;;cannot be read" Write "$SG_T" session_id=sgtest-r1 "cwd=$SG_CWD_WT"
rmdir "$SG_CONF"; write_conf "$SGP/ app.md"

# ---- AC7: a subagent's write is judged exactly as the main loop's ---------------------------------
run_write "W-AC7 agent_id with the parent's session_id, buildable route -> allow, stderr EMPTY" 0 empty Write "$SG_T" session_id=sgtest-r1 "cwd=$SG_CWD_WT" agent_id=sub-1
run_write "W-AC7 agent_id with the parent's session_id, unrouted card -> deny" 2 "any;;## route" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT" agent_id=sub-1

# ---- TOOL-aRoutedQuill-12: the H1 and depth reads R4 makes, every refusal reason, a junction, the --
# ---- two-way MEMORY_ROOT test and the fail-closed catch -------------------------------------------
# AC13 — the H1 read is R4's: the first UNFENCED `#` line, its token stripped of `*`, backticks and
# trailing `:.,;`. Each spelling below was refused by the raw-token read.
printf '# TOOL-xFix-11: title\n\n**Status:** INPROGRESS · rev-1 · 2026-10-09 · node a · Tier-2\n' > "$SGWT/$SG_SPECS/2026-10-09-spec-TOOL-xFix-11.md"
printf '# **TOOL-xFix-12** — title\n\n**Status:** INPROGRESS · rev-1 · 2026-10-09 · node a · Tier-2\n' > "$SGWT/$SG_SPECS/2026-10-09-spec-TOOL-xFix-12.md"
printf '```\n# TOOL-yFix-1\n```\n# TOOL-xFix-14 — title\n\n**Status:** INPROGRESS · rev-1 · 2026-10-09 · node a · Tier-2\n' > "$SGWT/$SG_SPECS/2026-10-09-spec-TOOL-xFix-14.md"
for sg_u in 11 12 14; do
  write_route_card "sgtest-h$sg_u" write "TOOL-xFix-$sg_u=$SG_SPECS/2026-10-09-spec-TOOL-xFix-$sg_u.md"
  run_write "W-RQ12 AC13 the H1 spelling of TOOL-xFix-$sg_u reads as the unit -> allow, stderr EMPTY" 0 empty Write "$SG_T" session_id="sgtest-h$sg_u" "cwd=$SG_CWD_WT"
done
# AC15 — a spec at any depth under the build's spec folder.
write_spec "$SG_SPECS/units/2026-10-09-spec-TOOL-xFix-15.md" TOOL-xFix-15 INPROGRESS Tier-2
write_route_card sgtest-h15 write "TOOL-xFix-15=$SG_SPECS/units/2026-10-09-spec-TOOL-xFix-15.md"
run_write "W-RQ12 AC15 a spec one folder below the spec folder -> allow, stderr EMPTY" 0 empty Write "$SG_T" session_id=sgtest-h15 "cwd=$SG_CWD_WT"
# AC17 — every buildable verdict this suite had not driven, one arm each.
write_spec "$SG_SPECS/2026-10-09-spec-TOOL-xFix-13.md" TOOL-xFix-13 INPROGRESS Tier-1
write_route_card sgtest-h13 write "TOOL-xFix-13=$SG_SPECS/2026-10-09-spec-TOOL-xFix-13.md"
run_write "W-RQ12 AC17 Tier-1 at INPROGRESS -> allow, stderr EMPTY" 0 empty Write "$SG_T" session_id=sgtest-h13 "cwd=$SG_CWD_WT"
printf '# TOOL-xFix-16 — no tier\n\n**Status:** INPROGRESS · rev-1 · 2026-10-09 · node a\n' > "$SGWT/$SG_SPECS/2026-10-09-spec-TOOL-xFix-16.md"
write_route_card sgtest-h16 write "TOOL-xFix-16=$SG_SPECS/2026-10-09-spec-TOOL-xFix-16.md"
run_write "W-RQ12 AC17 a spec with no Tier cell -> deny naming the missing tier" 2 "any;;TOOL-xFix-16;;names no Tier-1 or Tier-2" Write "$SG_T" session_id=sgtest-h16 "cwd=$SG_CWD_WT"
write_route_card sgtest-h17 write "TOOL-xFix-1=/$SG_SPECS/2026-10-09-spec-TOOL-xFix-1.md"
run_write "W-RQ12 AC17 an absolute spec path -> deny naming it not repo-relative" 2 "any;;TOOL-xFix-1;;is not a repo-relative path" Write "$SG_T" session_id=sgtest-h17 "cwd=$SG_CWD_WT"
write_card sgtest-h18 "$SG_TOP_WT" write "$SG_READY"
printf '## route\n- unit: TOOL-xFix-1 · spec %s/2026-10-09-spec-TOOL-xFix-1.md\n' "$SG_SPECS" >> "$SG_CARDS/sgtest-h18.md"
run_write "W-RQ12 AC17 a route with no - build: line -> deny naming it" 2 "any;;TOOL-xFix-1;;names no - build: line" Write "$SG_T" session_id=sgtest-h18 "cwd=$SG_CWD_WT"
write_card sgtest-h19 "$SG_TOP_WT" write "$SG_READY"
printf '## route\n- build: bxFix\n- unit: TOOL-xFix-1\n' >> "$SG_CARDS/sgtest-h19.md"
run_write "W-RQ12 AC17 a unit line with no spec -> deny naming it" 2 "any;;TOOL-xFix-1;;the route line names no spec" Write "$SG_T" session_id=sgtest-h19 "cwd=$SG_CWD_WT"
# AC8 — an entry UNDER MEMORY_ROOT covers it, as surely as one above it.
write_conf "$SGP/ mem/builds/"
run_write "W-RQ12 AC8 an entry under MEMORY_ROOT -> deny naming UNARMED and the entry" 2 "any;;UNARMED;;mem/builds/ covers MEMORY_ROOT" Write "$SG_T" session_id=sgtest-r1 "cwd=$SG_CWD_WT"
write_conf "$SGP/ app.md"
# AC5 — a product file reached through a junction (a symlink off Windows) is gated like its repository
# spelling. The link sits outside every repository, so a lexical walk finds no `.git` and admits.
sg_link="$TMP/sglink"; mkdir -p "$SGWT/$SGP"
if node -e 'require("fs").symlinkSync(process.argv[1], process.argv[2], "junction")' "$SGWT/$SGP" "$sg_link" 2>"$TMP/err"; then
  SG_LINK=$(node -p 'require("path").resolve(process.argv[1])' "$sg_link")   # the LINK's spelling; a cd would resolve it
  run_write "W-RQ12 AC5 the product path through a junction, unrouted card -> deny" 2 "any;;## route" Write "$SG_LINK/a.js" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
  run_write "W-RQ12 AC5 LIVENESS ...and through the repository spelling -> deny" 2 "any;;## route" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
else
  echo "FAIL W-RQ12 AC5 no junction could be made at $sg_link:"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1))
fi
# AC18 — a throw inside checkRouted fails CLOSED. Staged from OUTSIDE the hook: a preloaded stub makes
# every read of a `.git` path throw, which the linked worktree's `.git` FILE read reaches.
printf '%s\n' 'const fs = require("fs"); const r = fs.readFileSync' \
  'fs.readFileSync = function (p, ...a) { if (/[\\/]\.git$/.test(String(p))) throw new Error("stub: the .git read throws"); return r.call(this, p, ...a) }' > "$TMP/sgthrow.js"
printf '{"tool_name":"Edit","tool_input":{"file_path":"%s"},"session_id":"sgtest-r1","cwd":"%s"}' "$(printf '%s' "$SG_T" | sed 's/\\/\\\\/g')" "$(printf '%s' "$SG_CWD_WT" | sed 's/\\/\\\\/g')" \
  | HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" TMPDIR= CLAUDE_PROJECT_DIR="$SG_PROJECT" \
    node -r "$TMP/sgthrow.js" "$HOOK" >/dev/null 2>"$TMP/err"
check_stderr "W-RQ12 AC18 a throw inside checkRouted -> exit 2, failing closed" 2 "$?" "any;;fails closed"

# ---- AC10: readConfKey reads every spelling as the shell does -------------------------------------
# read_conf <name> <want> <bytes> <key> — `<null>` is the absent-assignment answer.
read_conf() {
  local got
  # Bracketed, so a node that died printing nothing cannot pass the blank-value arm.
  got=$(node -e 'const v=require(process.argv[1]).readConfKey(process.argv[2],process.argv[3]);console.log("["+(v===null?"<null>":v)+"]")' "$HOOK" "$3" "$4")
  if [ "$got" = "[$2]" ]; then echo "ok   $1"; pass=$((pass+1)); else echo "FAIL $1 (read '$got', want '$2')"; fail=$((fail+1)); fi
}
read_conf "W-AC10 two assignments: the last wins, an export prefix and a comment behind whitespace" 'dq val' "$(printf 'KEY=first\nexport KEY="dq val"  # c\n')" KEY
read_conf "W-AC10 single quotes and a trailing comment" 'sq val' "$(printf "KEY='sq val' # c\n")" KEY
read_conf "W-AC10 a # glued to a bare word is part of the word" '2026-09-21#c' 'KEY=2026-09-21#c' KEY
read_conf "W-AC10 a bare word and a comment behind whitespace" 'bare' 'KEY=bare # c' KEY
read_conf "W-AC10 a blank double-quoted value reads blank, not absent" '' 'KEY=""' KEY
read_conf "W-AC10 a key is matched whole: KEY_X and NOTKEY are not KEY" '<null>' "$(printf 'NOTKEY=x\nKEY_X=y\n')" KEY
read_conf "W-AC10 the key is compared as a string, never a regex: K.Y does not read KXY" '<null>' 'KXY=1' 'K.Y'

# ==================================================================================================
# ---- the ROLE ARM (TOOL-aOrientedCast-6): a spec write only from a `writes = spec` role, a product
# ---- write only from a `writes = product` role once the route admits it, and the status flip -----
# Over the write gate's fixture. Every arm ABOVE ran with no role index, which is S5's absent case:
# the gate exactly as aRoutedQuill left it. The base hook admits every spec write and admits a
# product write from any writer once a routed unit is buildable, so every exit-2 arm below was
# observed exiting 0 against it (2026-10-11, node a, a hand probe of the same payloads); the exit-0
# arms are their near-misses. The index is removed at the end of the block.
SG_ROLES="$SGWT/.claude/roles.json"
SG_ROLES_SHOWN=$(build_comparable "$SG_CWD_WT")/.claude/roles.json
# write_roles <ok|nospec|broken|absent> — the index in TOOL-aOrientedCast-3's shape, or not.
write_roles() {
  mkdir -p "$SGWT/.claude"
  case "$1" in
    ok)     printf '{"harnesses":["a.js"],"roles":{"gov-builder":{"agent":true,"workflow":"build","writes":"product"},"gov-fx-off":{"agent":false,"workflow":"handoff","writes":"none"},"gov-spec-writer":{"agent":true,"workflow":"spec","writes":"spec"}}}\n' > "$SG_ROLES" ;;
    nospec) printf '{"harnesses":[],"roles":{"gov-builder":{"agent":true,"workflow":"build","writes":"product"}}}\n' > "$SG_ROLES" ;;
    broken) printf '{' > "$SG_ROLES" ;;
    absent) rm -f "$SG_ROLES" ;;
  esac
}
# A spec with a section line beside its status, routed by sgtest-o1; TOOL-xFix-2's spec is routed by no card here.
SG_OSPEC="$SG_SPECS/2026-10-09-spec-TOOL-xFix-20.md"
printf '# TOOL-xFix-20 — a role-arm fixture unit\n\n**Status:** INPROGRESS · rev-1 · 2026-10-09 · node a · Tier-2 · base 0000000 · streams tooling · order 1\n\n## 2. Scope (IN)\n\n- **S1** — a line beside the status\n' > "$SGWT/$SG_OSPEC"
write_route_card sgtest-o1 write "TOOL-xFix-20=$SG_OSPEC"
SG_OS="$SG_CWD_WT/$SG_OSPEC"
SG_O2="$SG_CWD_WT/$SG_SPECS/2026-10-09-spec-TOOL-xFix-2.md"
# run_edit <name> <want_exit> <stderr-expect> <tool> <target> <edit> [<field>=<value> ...] — <edit> is
# `old>>new` for an Edit, `old>>new;;old>>new` for a MultiEdit's edits, `@<file>` for a Write's
# content and `-` for a Write of `x`; fields join the payload top level. Graded as run_write grades.
run_edit() {
  local name=$1 want=$2 expect=$3 tool=$4 target=$5 edit=$6; shift 6
  local payload got
  payload=$("$TESTPY" -c 'import json,sys
t,p,s=sys.argv[1:4]; ti={"file_path":p}
if t=="Write": ti["content"]="x" if s=="-" else open(s[1:],encoding="utf-8",newline="").read()
else:
    eds=[dict(zip(("old_string","new_string"),e.split(">>",1))) for e in s.split(";;")]
    if t=="Edit": ti.update(eds[0])
    else: ti["edits"]=eds
d={"tool_name":t,"tool_input":ti}; d.update(kv.split("=",1) for kv in sys.argv[4:]); print(json.dumps(d))' "$tool" "$target" "$edit" "$@")
  case "$payload" in *'"tool_name"'*) ;; *) echo "FAIL $name (the payload builder produced nothing)"; fail=$((fail+1)); return;; esac
  printf '%s' "$payload" \
    | HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" TMPDIR= CLAUDE_PROJECT_DIR="$SG_PROJECT" \
      node "$HOOK" >/dev/null 2>"$TMP/err"
  got=$?
  check_stderr "$name" "$want" "$got" "$expect"
}
write_roles ok
# ---- AC1: a spec write from the spec-writer only ------------------------------------------------
run_edit "R-AC1 gov-spec-writer writes a spec -> allow, stderr EMPTY" 0 empty Write "$SG_OS" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-spec-writer
run_edit "R-AC1 the main loop writes a spec -> deny naming gov-spec-writer, the index and handoff.py render" 2 "any;;gov-spec-writer;;$SG_ROLES_SHOWN;;handoff.py render;;--build bxFix" Write "$SG_OS" - session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_edit "R-AC1 workflow-subagent writes a spec -> deny naming gov-spec-writer, the index and handoff.py render" 2 "any;;gov-spec-writer;;$SG_ROLES_SHOWN;;handoff.py render" Write "$SG_OS" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=workflow-subagent
run_edit "R-AC1 gov-builder writes a spec -> deny naming gov-spec-writer, the index and handoff.py render" 2 "any;;gov-spec-writer;;$SG_ROLES_SHOWN;;handoff.py render" Write "$SG_OS" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-builder
# ---- AC2: a product write needs the buildable route AND the builder ------------------------------
run_edit "R-AC2 gov-builder, buildable route -> allow, stderr EMPTY" 0 empty Write "$SG_T" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-builder
run_edit "R-AC2 the main loop, buildable route -> deny naming gov-builder" 2 "any;;gov-builder;;$SG_ROLES_SHOWN" Write "$SG_T" - session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_edit "R-AC2 gov-spec-writer, buildable route -> deny naming gov-builder" 2 "any;;gov-builder;;$SG_ROLES_SHOWN" Write "$SG_T" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-spec-writer
run_edit "R-AC2 gov-builder, unrouted card -> deny with the ## route refusal" 2 "any;;## route;;/session-kickoff" Write "$SG_T" - session_id=sgtest-r6 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-builder
# ---- AC3: the status flip, and every near-miss that moves more than the status and date ----------
sed 's/^\*\*Status:\*\* INPROGRESS \(.*\) 2026-10-09 /**Status:** CLOSED \1 2026-10-11 /' "$SGWT/$SG_OSPEC" > "$TMP/flip.md"
sed 's/^\*\*Status:\*\* INPROGRESS/**Status:** CLOSED/; s/a line beside the status/a line moved beside the status/' "$SGWT/$SG_OSPEC" > "$TMP/flip-moved.md"
SG_TMP_N=$(cd "$TMP" && node -p 'process.cwd()')   # node's spelling, which the payload builder can open
run_edit "R-AC3 the main loop's Edit of the status cell -> allow, stderr EMPTY" 0 empty Edit "$SG_OS" 'INPROGRESS>>CLOSED' session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_edit "R-AC3 the main loop's Write changing only the status and date cells -> allow, stderr EMPTY" 0 empty Write "$SG_OS" "@$SG_TMP_N/flip.md" session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_edit "R-AC3 the main loop's MultiEdit of the status and the date -> allow, stderr EMPTY" 0 empty MultiEdit "$SG_OS" 'INPROGRESS>>CLOSED;;2026-10-09>>2026-10-11' session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_edit "R-AC3 gov-builder flips its routed unit's spec INPROGRESS to CLOSED -> allow, stderr EMPTY" 0 empty Edit "$SG_OS" 'INPROGRESS>>CLOSED' session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-builder
run_edit "R-AC3 gov-builder's same flip on a spec the card does not route -> deny" 2 "any;;gov-spec-writer;;status and date cells" Edit "$SG_O2" 'SPECCED>>CLOSED' session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-builder
run_edit "R-AC3 workflow-subagent's flip -> deny" 2 "any;;gov-spec-writer" Edit "$SG_OS" 'INPROGRESS>>CLOSED' session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=workflow-subagent
run_edit "R-AC3 the main loop's Edit moving the rev- cell -> deny" 2 "any;;gov-spec-writer" Edit "$SG_OS" 'rev-1>>rev-2' session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_edit "R-AC3 the main loop's Write moving a section 2 line beside the status -> deny" 2 "any;;gov-spec-writer" Write "$SG_OS" "@$SG_TMP_N/flip-moved.md" session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_edit "R-AC3 the main loop's MultiEdit whose old_string the file does not hold -> deny" 2 "any;;gov-spec-writer" MultiEdit "$SG_OS" 'NOT-IN-THE-FILE>>CLOSED' session_id=sgtest-o1 "cwd=$SG_CWD_WT"
# ---- AC4: arming — absent, broken, and an index naming no writer for one class -------------------
write_roles absent
run_edit "R-AC4 no index: the main loop writes a spec -> allow, stderr EMPTY" 0 empty Write "$SG_OS" - session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_edit "R-AC4 no index: the main loop's product write over a buildable route -> allow, stderr EMPTY" 0 empty Write "$SG_T" - session_id=sgtest-o1 "cwd=$SG_CWD_WT"
write_roles broken
run_edit "R-AC4 an index holding { : the main loop writes a spec -> deny naming the index" 2 "any;;$SG_ROLES_SHOWN;;is not JSON" Write "$SG_OS" - session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_edit "R-AC4 an index holding { : the main loop's product write -> deny naming the index" 2 "any;;$SG_ROLES_SHOWN;;is not JSON" Write "$SG_T" - session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_edit "R-AC4 an index holding { : a Write to the build's README.md -> allow, stderr EMPTY" 0 empty Write "$SG_CWD_WT/mem/builds/bxFix/README.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT"
write_roles nospec
run_edit "R-AC4 an index naming no spec role: gov-spec-writer writes a spec -> deny naming UNARMED and the class" 2 "any;;UNARMED for this write's class;;$SG_ROLES_SHOWN" Write "$SG_OS" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-spec-writer
run_edit "R-AC4 an index naming no spec role: gov-builder's product write -> allow, stderr EMPTY" 0 empty Write "$SG_T" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-builder
# ---- TOOL-dFurnishedOrders-37 AC14: `subject-reads` is graded by the loader as `gates` is ---------
# A string denies as a broken index naming the key; a list of strings, and every index above with no such key, loads.
# Staged red by dropping the key from the loader's loop. WHAT IT DOES NOT CHECK: which slots a role may name, the
# roles kit's own leg's to say.
printf '{"harnesses":[],"roles":{"gov-spec-writer":{"agent":true,"workflow":"spec","writes":"spec","subject-reads":"input:diff"}}}\n' > "$SG_ROLES"
run_edit "FO37-AC14 subject-reads a string: a spec write -> deny naming the index and the key" 2 "any;;$SG_ROLES_SHOWN;;gov-spec-writer's subject-reads is not a list of strings" Write "$SG_OS" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-spec-writer
printf '{"harnesses":[],"roles":{"gov-spec-writer":{"agent":true,"workflow":"spec","writes":"spec","subject-reads":["input:diff"]}}}\n' > "$SG_ROLES"
run_edit "FO37-AC14 subject-reads a list of strings: gov-spec-writer writes a spec -> allow, stderr EMPTY" 0 empty Write "$SG_OS" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-spec-writer
write_roles absent

# ---- TOOL-dBoundRoles-9: the `none` and `review` write classes, at step 6b on a target in neither ---
# ---- the spec nor the product class ---------------------------------------------------------------
# The plants none-other, review-in, review-out, review-default-dir, review-mem-root, review-no-classes
# and spec-role-other, over the write gate's fixture, whose conf sets MEMORY_ROOT=mem. Against a hook
# whose step 6b is reverted to step 6's null, the none-other, review-out, review-default-dir,
# review-mem-root and review-no-classes exit-2 rows exit 0; the exit-0 rows are their near-misses.
# write_class_roles <with|without> — an index naming a role of each class, with or without `classes`.
write_class_roles() {
  local classes=''
  [ "$1" = with ] && classes='"classes":{"product":"ROUTED_PATHS","records":"{{MEMORY_ROOT}}/","review":"{{MEMORY_ROOT}}/builds/<slug>/reviews/","spec":"{{MEMORY_ROOT}}/builds/<slug>/spec/"},'
  mkdir -p "$SGWT/.claude"
  printf '{%s"harnesses":[],"roles":{"gov-builder":{"agent":true,"workflow":"build","writes":"product"},"gov-researcher":{"agent":true,"workflow":"research","writes":"none"},"gov-spec-writer":{"agent":true,"workflow":"spec","writes":"spec"},"gov-synthesizer":{"agent":true,"workflow":"review","writes":"review"}}}\n' "$classes" > "$SG_ROLES"
}
write_class_roles with
run_edit "BR9-AC1 none-other: gov-researcher writes under a build's build/ -> deny naming the none class" 2 "any;;gov-researcher;;whose writes is none;;writes nothing in this repository" Write "$SG_CWD_WT/mem/builds/bxFix/build/a.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-researcher
run_edit "BR9-AC1 the main loop writes the same file -> allow, stderr EMPTY" 0 empty Write "$SG_CWD_WT/mem/builds/bxFix/build/a.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_edit "BR9-AC2 review-in: gov-synthesizer writes under a build's reviews/ -> allow, stderr EMPTY" 0 empty Write "$SG_CWD_WT/mem/builds/bxFix/reviews/r.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-synthesizer
run_edit "BR9-AC2 review-out: gov-synthesizer writes under a build's build/ -> deny naming the review folder" 2 "any;;gov-synthesizer;;whose writes is review;;mem/builds/<slug>/reviews/;;the driver's remedy" Write "$SG_CWD_WT/mem/builds/bxFix/build/r.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-synthesizer
run_edit "BR9-AC2 review-default-dir: gov-synthesizer writes under the root's reviews/ -> deny naming reviewDir" 2 "any;;whose writes is review;;reviewDir;;The caller's remedy" Write "$SG_CWD_WT/reviews/r.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-synthesizer
run_edit "BR9-AC3 review-mem-root: gov-synthesizer writes under memory/builds/xFix/reviews/ with MEMORY_ROOT=mem -> deny" 2 "any;;whose writes is review;;mem/builds/<slug>/reviews/" Write "$SG_CWD_WT/memory/builds/xFix/reviews/r.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-synthesizer
run_edit "BR9-AC4 spec-role-other: gov-spec-writer writes under a build's build/ -> allow, stderr EMPTY" 0 empty Write "$SG_CWD_WT/mem/builds/bxFix/build/a.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-spec-writer
run_edit "BR9-AC4 gov-researcher writes a spec -> the spec arm's deny naming gov-spec-writer" 2 "any;;a path of a class its writer may not write;;gov-spec-writer;;handoff.py render" Write "$SG_OS" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-researcher
run_edit "BR9-AC4 workflow-subagent, named by no index row, writes under build/ -> allow, stderr EMPTY" 0 empty Write "$SG_CWD_WT/mem/builds/bxFix/build/a.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=workflow-subagent
write_class_roles without
run_edit "BR9-AC7 review-no-classes: gov-synthesizer writes under reviews/ -> deny naming the re-render" 2 "any;;carries no classes map;;render_agents.py --write" Write "$SG_CWD_WT/mem/builds/bxFix/reviews/r.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-synthesizer
run_edit "BR9-AC7 no classes: gov-researcher writes under build/ -> deny naming the none class" 2 "any;;whose writes is none" Write "$SG_CWD_WT/mem/builds/bxFix/build/a.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-researcher
write_roles absent
run_edit "BR9-AC7 no index, not governed: gov-synthesizer writes under reviews/ -> allow, as the spec arm's absent verdict" 0 empty Write "$SG_CWD_WT/mem/builds/bxFix/reviews/r.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-synthesizer
run_edit "BR9-AC7 no index, not governed: the main loop writes a spec -> allow, stderr EMPTY" 0 empty Write "$SG_OS" - session_id=sgtest-o1 "cwd=$SG_CWD_WT"
printf '{"classes":3,"harnesses":[],"roles":{}}\n' > "$SG_ROLES"
run_edit "BR9-AC5 an index whose classes is 3: gov-synthesizer writes under reviews/ -> deny naming the index" 2 "any;;$SG_ROLES_SHOWN;;classes is not" Write "$SG_CWD_WT/mem/builds/bxFix/reviews/r.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-synthesizer
write_roles absent

# ==================================================================================================
# ---- the DISPATCH FALLBACK (TOOL-aSmoothedDispatch-6): a unit the build's run-state file records -
# ---- as dispatched counts as routed when its spec is buildable -----------------------------------
# The card routes a CLOSED unit, as a card does once the driver has dispatched the next one. Against
# the hook at ae6735c1 the D-AC1, D-AC4 and D-AC6 rows read RED (it reads the card alone and exports
# no RUN_STATE_FILE); the D-AC2 and D-AC3 rows are staged RED by a fallback that admits any unit a
# dispatch row names.
SG_RUNMD="$SGWT/mem/builds/bxFix/RUN.md"
write_spec "$SG_SPECS/2026-10-09-spec-TOOL-xFix-30.md" TOOL-xFix-30 CLOSED Tier-2
write_route_card sgtest-q1 write "TOOL-xFix-30=$SG_SPECS/2026-10-09-spec-TOOL-xFix-30.md"
# write_run_state <unit>... — a run-state file holding one driver dispatch row per unit; none → no row.
write_run_state() {
  { printf '# RUN — bxFix\n\n## Run facts\nphase: BUILDING\n\n## Log\n'
    for u in "$@"; do printf '2026-11-10T04:00:00Z dispatch · item 0123abcd %s · reason %s/a.js\n' "$u" "$SGP"; done; } > "$SG_RUNMD"
}
# check_no_runstate <name> — the last refusal carries no run-state file line.
check_no_runstate() {
  if grep -q 'run-state file' "$TMP/err"; then echo "FAIL $1"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1))
  else echo "ok   $1"; pass=$((pass+1)); fi
}
write_run_state TOOL-xFix-1
run_write "D-AC1 a CLOSED card unit, a dispatch row for the INPROGRESS TOOL-xFix-1 -> allow, stderr EMPTY" 0 empty Write "$SG_T" session_id=sgtest-q1 "cwd=$SG_CWD_WT"
rm -f "$SG_RUNMD"
run_write "D-AC2 the same card, no run-state file -> deny naming the CLOSED unit" 2 "any;;TOOL-xFix-30;;Tier-2 at CLOSED" Write "$SG_T" session_id=sgtest-q1 "cwd=$SG_CWD_WT"
check_no_runstate "D-AC2 no run-state file: the refusal carries no run-state file line"
write_run_state
run_write "D-AC2 the same card, a run-state file with no dispatch row -> deny naming the CLOSED unit" 2 "any;;TOOL-xFix-30;;Tier-2 at CLOSED" Write "$SG_T" session_id=sgtest-q1 "cwd=$SG_CWD_WT"
check_no_runstate "D-AC2 a row-less run-state file: the refusal carries no run-state file line"
write_run_state TOOL-xFix-2 TOOL-xFix-6
run_write "D-AC3 dispatch rows for a SPECCED Tier-2 unit and one whose spec is another build's -> deny naming the file and the count" 2 "any;;TOOL-xFix-30;;A dispatch is recorded by the run-state file" Write "$SG_T" session_id=sgtest-q1 "cwd=$SG_CWD_WT"
# TOOL-dWellOiledMachine-964: the count is a value line of its own in the rendered refusal.
if grep -qx '2' "$TMP/err"; then echo "ok   D-AC3 ...and the dispatch count, 2, is a line of its own"; pass=$((pass+1))
else echo "FAIL D-AC3 the refusal carries no line reading 2, the dispatch count"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
write_run_state TOOL-xFix-1
write_roles ok
run_edit "D-AC4 gov-builder under the dispatch fallback -> allow, stderr EMPTY" 0 empty Write "$SG_T" - session_id=sgtest-q1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-builder
run_edit "D-AC4 the main loop under the dispatch fallback -> deny naming gov-builder" 2 "any;;gov-builder;;$SG_ROLES_SHOWN" Write "$SG_T" - session_id=sgtest-q1 "cwd=$SG_CWD_WT"
write_roles absent
rm -f "$SG_RUNMD"
# D-AC6: the hook's run-state file name is the basename the driver's runmd_of spells, both DERIVED.
sg_runmd_driver=$(sed -n 's/^runmd_of() { _runmd="[^"]*\/\([^/"]*\)".*/\1/p' "$ROOT/$sg_driver" 2>/dev/null | head -1)
sg_runmd_hook=$(node -p "require(process.argv[1]).RUN_STATE_FILE" "$HOOK" 2>/dev/null)
if [ -n "$sg_runmd_driver" ] && [ "$sg_runmd_driver" = "$sg_runmd_hook" ]; then
  echo "ok   D-AC6 the hook's RUN_STATE_FILE equals the driver's runmd_of basename ($sg_runmd_hook)"; pass=$((pass+1))
else
  echo "FAIL D-AC6 the hook's RUN_STATE_FILE is '$sg_runmd_hook' and the driver's runmd_of basename is '$sg_runmd_driver'"; fail=$((fail+1))
fi

# ---- the RED-FIX LANE (TOOL-aNimbleMend-8): an open red in the gate ledger admits a product write --
# ---- the gate was about to refuse, with the lane key on; off, the refusal is the one composed ------
# The ledger sits under the linked worktree's OWN git dir. The lane key is read at the landed
# revision, which in a clone with no remote is the local branch GOV_DEFAULT_BRANCH names: the primary
# branch holds no policy file, so the key reads its default `on`; `sg-lane-off` holds one setting it
# `off`; a branch that does not exist is a refused read. Every arm ABOVE ran with that variable as
# the caller left it. Against the hook at 1d010f40 the L-AC1 and L-AC3 rows fail (no readOpenReds, no
# checkRedLane) and each exit-0 row below exits 2; the exit-2 rows are their near-misses.
# A row is an open red only when its own head places it on the branch's present state
# (TOOL-aNimbleMend-14): nine fields, a leg of the conf's LEG_MANIFEST, and a head that is HEAD or
# an ancestor of HEAD the landed revision does not reach. So the worktree's conf gains LEG_MANIFEST
# for this block, a manifest names the legs, and the worktree gains two commits above the landed
# tip: SG_C0 is the landed tip, SG_C1 the unlanded ancestor, SG_C2 the HEAD and SG_C3 a commit on
# another line of history. The block's last lines put the conf and the worktree's HEAD back.
SG_WT_GITDIR=$(unset GIT_DIR GIT_WORK_TREE; git -C "$SGWT" rev-parse --absolute-git-dir)
SG_LEDGER="$SG_WT_GITDIR/gate-ledger.tsv"
sg_lane_base=$(git -C "$SGWT" rev-parse HEAD)
SG_C0=$(git -C "$SGFIX" rev-parse HEAD)
SG_C3=$($SGGIT -C "$SGFIX" commit-tree "$SG_C0^{tree}" -p "$SG_C0" -m 'the lane fixture: another line of history')
$SGGIT -C "$SGWT" commit -q --allow-empty -m 'the lane fixture: an unlanded ancestor'
SG_C1=$(git -C "$SGWT" rev-parse HEAD)
$SGGIT -C "$SGWT" commit -q --allow-empty -m 'the lane fixture: the head'
SG_C2=$(git -C "$SGWT" rev-parse HEAD)
cp "$SG_CONF" "$TMP/lane-conf.bak"
printf 'LEG_MANIFEST="sg-legs.json"\n' >> "$SG_CONF"
printf '[{"name":"leg one"},{"name":"leg two"},{"name":"leg three"},{"name":"leg four"},{"name":"held leg","chunk":"selftests"}]\n' > "$SGWT/sg-legs.json"
# write_ledger <leg name>=<status>[@<head>] ... — a gate ledger of nine-field rows, one per argument.
# The head is the ninth field: SG_C2, the worktree's HEAD, where the argument names none, and EMPTY
# for a bare trailing `@`.
write_ledger() {
  local r st
  : > "$SG_LEDGER"
  for r in "$@"; do
    st=${r#*=}
    case "$st" in *@*) ;; *) st="$st@$SG_C2" ;; esac
    printf '%s\t1\t%s\tk\tt\tr\t0\tb\t%s\n' "${r%%=*}" "${st%%@*}" "${st#*@}" >> "$SG_LEDGER"
  done
}
sg_blob=$(printf '[bar]\ninline-red-fixes = "off"\n' | git -C "$SGFIX" hash-object -w --stdin)
sg_tree=$(printf '100644 blob %s\tpolicy.toml\n' "$sg_blob" | git -C "$SGFIX" mktree)
sg_top=$(printf '040000 tree %s\t.governance\n' "$sg_tree" | git -C "$SGFIX" mktree)
git -C "$SGFIX" update-ref refs/heads/sg-lane-off "$($SGGIT -C "$SGFIX" commit-tree "$sg_top" -m 'the lane key off')"
SG_LANE_ON=$(git -C "$SGFIX" symbolic-ref --short HEAD)
write_ledger "leg one=fail" "leg two=ok" "leg three=timeout" "leg four=retried"
printf 'a name alone\n' >> "$SG_LEDGER"
mkdir -p "$TMP/lane-empty"
sg_reds=$(node -p "JSON.stringify(require(process.argv[1]).readOpenReds(process.argv[2], process.argv[3]))" "$HOOK" "$SG_WT_GITDIR" "$SG_CWD_WT" 2>&1)
if [ "$sg_reds" = '["leg one","leg three"]' ]; then echo "ok   L-AC1 readOpenReds reads fail and timeout rows in ledger order, and skips ok, retried and a short row"; pass=$((pass+1))
else echo "FAIL L-AC1 readOpenReds over the fixture ledger printed: $sg_reds"; fail=$((fail+1)); fi
sg_reds=$(node -p "JSON.stringify(require(process.argv[1]).readOpenReds(process.argv[2], process.argv[3]))" "$HOOK" "$TMP/lane-empty" "$SG_CWD_WT" 2>&1)
if [ "$sg_reds" = '[]' ]; then echo "ok   L-AC1 readOpenReds over a directory holding no ledger is the empty list"; pass=$((pass+1))
else echo "FAIL L-AC1 readOpenReds over a directory holding no ledger printed: $sg_reds"; fail=$((fail+1)); fi
export GOV_DEFAULT_BRANCH="$SG_LANE_ON"
run_write "L-AC2 the key on, a red open, the main loop, an unrouted card -> allow, one witness line naming the legs and the trailer" 0 "one;;red-fix lane;;leg one, leg three;;Red-fix: <leg>" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
# TOOL-aNimbleMend-15 S11: the SAME row through a copy of the hook with NO policy kit beside it. Every
# other row runs the hook where the policy kit resolves, so the arm that opens the lane without
# reading its key ran nowhere. The copy sits under the suite's scratch dir with every script of this
# kit and no sibling, and the witness must carry the NOTE: a row that ran with the kit resolved
# prints none, so the NOTE is what says this branch was reached.
# WHAT THIS DOES NOT CHECK: the unknown-value arm, `bar.inline-red-fixes reads <value>, neither on
# nor off`, which is unreachable defence: the policy reader refuses a value outside the key's two
# before the hook sees one, so no fixture reaches it through a policy file.
mkdir -p "$TMP/nopol/hk"; cp "$HERE"/*.js "$HERE/messages.json" "$TMP/nopol/hk/"
sg_hook=$HOOK; HOOK="$TMP/nopol/hk/scratch-guard.js"
run_write "L15 no policy kit beside the hook, a red open, the main loop -> allow, the witness carrying the NOTE" 0 "one;;red-fix lane;;leg one, leg three;;NOTE — no policy kit resolves beside this hook, so bar.inline-red-fixes reads on" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
# TOOL-dDeclaredLoop-2 S10 (AC14): the policy file's arm. Through this copy, with no policy kit beside
# it, the arm does not fire and the policy file, neither product nor spec, prints nothing; through the
# real hook, where the policy kit resolves, a Write to it is denied naming the door. Red with
# checkPolicyFile's call taken out of checkRouted.
run_write "TDL2 AC14 no policy kit beside the hook, a Write to the policy file -> the arm does not fire, stderr EMPTY" 0 empty Write "$SG_CWD_WT/.governance/policy.toml" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
HOOK=$sg_hook
run_write "TDL2 AC14 a Write to the policy file -> deny naming policy_edit.py as its door" 2 "any;;the policy file;;policy_edit.py" Write "$SG_CWD_WT/.governance/policy.toml" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
# TOOL-aNimbleMend-15 S7: a BLANK LEG_MANIFEST reads as gate-legs.json beside the run-gates kit the
# hook's own resolver finds, as the commit grader reads it. The real hook's run-gates kit sits
# outside this fixture, so the two rows run a copy of the hook INSIDE the worktree, under sgk,
# beside a run-gates kit of one anchor file, with the conf put back to the form that names no
# manifest. The first row has the kit's manifest at sgk/gate-legs.json and the lane opens on the
# reds at HEAD; the second has that file removed and the lane stays shut. The copy has no policy
# kit beside it, so the first witness carries the NOTE as the S11 row's does. With the blank-key
# fallback taken out of the hook (`if (!rel) return []` restored) the first row exits 2.
# WHAT THIS DOES NOT CHECK: a manifest beside a kit OUTSIDE the worktree, which no row plants.
cp "$SG_CONF" "$TMP/lane-conf.named"; cp "$TMP/lane-conf.bak" "$SG_CONF"
# The two kit directories are named from variables, never typed: this kit's own directory name and
# the run-gates kit's, as the resolver printed it above (the install-prefix ban's rule 3).
sg_kh="$SGWT/sgk/${HERE##*/}"; sg_kr="$SGWT/sgk/$RUN_GATES"
mkdir -p "$sg_kh" "$sg_kr"; cp "$HERE"/*.js "$HERE/messages.json" "$sg_kh/"
: > "$sg_kr/run-gates.sh"; cp "$SGWT/sg-legs.json" "$SGWT/sgk/gate-legs.json"
HOOK="$sg_kh/scratch-guard.js"
run_write "L15 a blank LEG_MANIFEST, the run-gates kit's manifest present, a red at HEAD -> allow, the witness naming the legs" 0 "one;;red-fix lane;;leg one, leg three" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
rm -f "$SGWT/sgk/gate-legs.json"
run_write "L15 a blank LEG_MANIFEST, no manifest beside the run-gates kit, a red at HEAD -> deny with the ## route refusal" 2 "any;;## route;;/session-kickoff" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
HOOK=$sg_hook; rm -rf "$SGWT/sgk"; cp "$TMP/lane-conf.named" "$SG_CONF"
write_ledger "leg two=ok" "leg four=retried"
run_write "L-AC2 the key on, no red open -> deny with the ## route refusal" 2 "any;;## route;;/session-kickoff" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
cp "$TMP/err" "$TMP/lane-composed.err"
# The arm class "a carried-forward ledger row never opens the lane" (TOOL-aNimbleMend-14): the runner
# carries forward every row a run did not measure, so each row below is one a bound closes, sent
# through the real hook, and the last two are their near-misses. With the bound-free row test
# restored in the hook each of the five refusal arms exits 0.
write_ledger "leg one=fail@"
run_write "L14 a fail row with an empty head -> deny with the ## route refusal" 2 "any;;## route;;/session-kickoff" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
write_ledger "leg one=fail@$SG_C0"
run_write "L14 a fail row whose head is a landed commit -> deny with the ## route refusal" 2 "any;;## route;;/session-kickoff" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
write_ledger "leg gone=fail"
run_write "L14 a fail row at HEAD for a leg absent from the manifest -> deny with the ## route refusal" 2 "any;;## route;;/session-kickoff" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
printf 'leg one\t1\tfail\tk\tt\n' > "$SG_LEDGER"
run_write "L14 a legacy five-field fail row -> deny with the ## route refusal" 2 "any;;## route;;/session-kickoff" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
write_ledger "leg one=fail@$SG_C3"
run_write "L14 a fail row whose head is on another line of history -> deny with the ## route refusal" 2 "any;;## route;;/session-kickoff" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
write_ledger "held leg=fail"
run_write "L14 a held leg redded at HEAD -> allow, the witness naming the leg" 0 "one;;red-fix lane;;held leg" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
write_ledger "leg one=fail@$SG_C1"
run_write "L14 a fail row at an unlanded ancestor of HEAD -> allow, the witness naming the leg" 0 "one;;red-fix lane;;leg one" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
write_ledger "leg one=fail"
export GOV_DEFAULT_BRANCH=sg-lane-off
run_write "L-AC2 the key off, a red open -> deny with the ## route refusal" 2 "any;;## route;;/session-kickoff" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
if cmp -s "$TMP/err" "$TMP/lane-composed.err"; then echo "ok   L-AC2 under the key off the refusal is byte for byte the one composed with no red open"; pass=$((pass+1))
else echo "FAIL L-AC2 under the key off the refusal differs from the one composed with no red open"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
export GOV_DEFAULT_BRANCH=sg-no-such-branch
run_write "L-AC2 a refused key read, a red open -> deny, the reader's line appended to the refusal" 2 "any;;## route;;policy: refused" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
# TOOL-aNimbleMend-15 S14: the ledger and the role tests run BEFORE the key read. With no red open,
# and with a writer the lane would never admit, the key is not read, so a read that would be refused
# appends no line and the refusal is the one composed. The row above is the liveness half: the same
# refused read, with a red open and an admissible writer, does append its line. With the key read
# first again, as before this unit, both comparisons below fail.
write_ledger "leg two=ok"
run_write "L15 a refused key read, no red open -> deny with the ## route refusal" 2 "any;;## route;;/session-kickoff" Write "$SG_T" session_id=sgtest-r6 "cwd=$SG_CWD_WT"
if cmp -s "$TMP/err" "$TMP/lane-composed.err" && ! grep -q 'policy: refused' "$TMP/err"; then echo "ok   L15 with no red open the key is not read: the refusal is byte for byte the one composed and holds no policy: refused line"; pass=$((pass+1))
else echo "FAIL L15 with no red open a refused key read still appended its line to the refusal"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
write_ledger "leg one=fail"
write_roles ok
run_edit "L15 a refused key read, a red open, gov-spec-writer on a product path -> deny with the ## route refusal" 2 "any;;## route" Write "$SG_T" - session_id=sgtest-r6 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-spec-writer
if ! grep -q 'policy: refused' "$TMP/err"; then echo "ok   L15 for a writer the lane never admits the key is not read: the refusal holds no policy: refused line"; pass=$((pass+1))
else echo "FAIL L15 a writer the lane never admits still had the key read, and its refused read appended a line"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1)); fi
write_roles absent
export GOV_DEFAULT_BRANCH="$SG_LANE_ON"
write_roles ok
run_edit "L-AC2 a role index, the main loop on a buildable route (the role arm's refusal), a red open -> allow, the witness line" 0 "one;;red-fix lane;;leg one" Write "$SG_T" - session_id=sgtest-r1 "cwd=$SG_CWD_WT"
run_edit "L-AC2 gov-builder, an unrouted card, a red open -> allow, the witness line" 0 "one;;red-fix lane;;leg one" Write "$SG_T" - session_id=sgtest-r6 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-builder
run_edit "L-AC2 gov-spec-writer on a product path, a red open -> deny with the ## route refusal" 2 "any;;## route" Write "$SG_T" - session_id=sgtest-r6 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-spec-writer
run_edit "L-AC2 the untyped harness agent, a red open -> deny with the ## route refusal" 2 "any;;## route" Write "$SG_T" - session_id=sgtest-r6 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=workflow-subagent
run_edit "L-AC3 gov-builder writing a spec, a red open -> deny by the role arm: a spec write never reaches the lane" 2 "any;;a path of a class its writer may not write;;gov-spec-writer" Write "$SG_CWD_WT/$SG_SPECS/2026-10-09-spec-TOOL-xFix-2.md" - session_id=sgtest-r6 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-builder
write_roles broken
run_edit "L-AC2 a broken role index, the main loop, a red open -> deny with the ## route refusal" 2 "any;;## route" Write "$SG_T" - session_id=sgtest-r6 "cwd=$SG_CWD_WT"
write_roles absent
unset GOV_DEFAULT_BRANCH
rm -f "$SG_LEDGER" "$SGWT/sg-legs.json"
cp "$TMP/lane-conf.bak" "$SG_CONF"
git -C "$SGWT" reset -q --soft "$sg_lane_base"
sg_lane_at=$(node -p "const t = String(require(process.argv[1]).checkRouted); const s = t.indexOf(\"checkRoleWrite('spec'\"); s >= 0 && t.indexOf('readRedLane') > s" "$HOOK" 2>&1)
if [ "$sg_lane_at" = true ]; then echo "ok   L-AC3 checkRouted asks readRedLane, and only after the spec class has returned"; pass=$((pass+1))
else echo "FAIL L-AC3 checkRouted does not ask readRedLane after the spec class returns ($sg_lane_at)"; fail=$((fail+1)); fi

# ==================================================================================================
# ---- the ROLE-GATE ARM (TOOL-aOrientedCast-11): a role agent runs no gate its allowlist does not --
# ---- name; the main loop is never refused -------------------------------------------------------
# Over the linked worktree of the orientation fixture, with a role index carrying `gates` and a gate
# manifest at `kit/gate-legs.json`, so `{prefix}` is `kit`. Every arm ABOVE ran with no index or one
# without `gates`, so the arm was absent or its leg row unarmed there. Against the base hook every
# exit-2 arm below exits 0 (2026-10-12, node a, a hand probe of the spec's payloads over the
# repository's own index); the exit-0 arms are their near-misses and the main loop's controls.
# write_gate_manifest — six legs in the manifest's shape, one of them repo-relative with no {prefix}.
write_gate_manifest() {
  mkdir -p "$SGWT/kit"
  printf '[{"name":"memory hygiene","argv":["bash","{prefix}/memory-tree/check-memory-hygiene.sh"]},{"name":"lexicon naming predicates","argv":["python","{prefix}/lexicon/lexicon.py"]},{"name":"roles catalogue","argv":["python","{prefix}/roles/check_roles.py"]},{"name":"gotchas selftest","argv":["python3","{prefix}/memory-tree/gotchas.py","--selftest"]},{"name":"kickoff-manifest ratchet","argv":["bash","skills/session-kickoff/manifest-check.sh"]},{"name":"spec tokens (a spec'"'"'s own names resolve)","argv":["python","{prefix}/check-spec-tokens.py"]}]\n' > "$SGWT/kit/gate-legs.json"
  mkdir -p "$SGWT/.claude"
  printf '{"gates":{"manifest":"%s"},"harnesses":[],"roles":{"gov-builder":{"agent":true,"gates":["lexicon naming predicates"],"workflow":"build","writes":"product"},"gov-orienter":{"agent":true,"gates":[],"workflow":"orient","writes":"none"},"gov-skeptic":{"agent":true,"gates":[],"workflow":"closing-review","writes":"none"},"gov-spec-writer":{"agent":true,"gates":["memory hygiene","lexicon naming predicates"],"workflow":"spec-write","writes":"spec"}}}\n' "$1" > "$SG_ROLES"
}
# run_role_bash <name> <want_exit> <stderr-expect> <agent_type|-> <Bash|PowerShell> <command> [<cwd> [<CLAUDE_PROJECT_DIR>]]
# — graded as run_card grades. The cwd defaults to the linked worktree; CLAUDE_PROJECT_DIR is UNSET
# unless the arm names one, so a suite run inside a session never arms a role arm from the session's
# directory (TOOL-aOrientedCast-14 S7).
run_role_bash() {
  local name=$1 want=$2 expect=$3 type=$4 tool=$5 cmd=$6 cwd=${7:-$SG_CWD_WT} project=${8:-}
  local payload got
  payload=$("$TESTPY" -c 'import json,sys; d={"tool_name":sys.argv[2],"tool_input":{"command":sys.argv[3]},"cwd":sys.argv[4]}
if sys.argv[1] != "-": d["agent_type"]=sys.argv[1]
print(json.dumps(d))' "$type" "$tool" "$cmd" "$cwd")
  case "$payload" in *'"command"'*) ;; *) echo "FAIL $name (the payload builder produced nothing)"; fail=$((fail+1)); return;; esac
  if [ -n "$project" ]; then
    printf '%s' "$payload" | env -u CLAUDE_PROJECT_DIR CLAUDE_PROJECT_DIR="$project" HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" TMPDIR= \
      node "$HOOK" >/dev/null 2>"$TMP/err"
  else
    printf '%s' "$payload" | env -u CLAUDE_PROJECT_DIR HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" TMPDIR= \
      node "$HOOK" >/dev/null 2>"$TMP/err"
  fi
  got=$?
  check_stderr "$name" "$want" "$got" "$expect"
}
# The fixture's kit names are held in variables, the form the install-prefix gate's first DOES-NOT-CHECK
# row names: a kit name typed after the fixture's literal `kit/` prefix is what its rule 3 counts.
SG_K_HOOKS=hooks SG_K_GOVKIT=govkit SG_K_MEMORY_TREE=memory-tree SG_K_ROLES=roles
SG_K_LEXICON=lexicon SG_K_WORKFLOWS=workflows SG_K_UNATTENDED=unattended
write_gate_manifest kit/gate-legs.json
# ---- TOOL-dBoundRoles-6: the renders out of every writer's reach (S1), and an index removed beside --
# ---- its renders refused (S3) ---------------------------------------------------------------------
# AC1 over the role-gate index, which names gov-builder: a tool write to the index, or to the agent file
# of a role it names, refuses every writer at the write gate's step 5a, naming the renderer; an
# adopter's own agent file keeps today's verdict. Neither path is routed nor a spec, so against
# checkRouted with step 5a cut out the three exit-2 rows exit 0.
SG_AGENTS="$SGWT/.claude/agents"
mkdir -p "$SG_AGENTS"
printf -- '---\nname: gov-builder\ndescription: d\nworkflow: build\nwrites: product\n---\nbody\n' > "$SG_AGENTS/gov-builder.md"
run_edit "BR6-AC1 gov-builder's Edit of the role index -> deny naming render_agents.py --write" 2 "any;;.claude/roles.json;;render_agents.py --write" Edit "$SG_CWD_WT/.claude/roles.json" 'a>>b' session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-builder
run_edit "BR6-AC1 the main loop's Edit of the role index -> deny naming render_agents.py --write" 2 "any;;.claude/roles.json;;render_agents.py --write" Edit "$SG_CWD_WT/.claude/roles.json" 'a>>b' session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_edit "BR6-AC1 a Write to the agent file of a role the index names -> deny naming render_agents.py --write" 2 "any;;.claude/agents/gov-builder.md;;render_agents.py --write" Write "$SG_CWD_WT/.claude/agents/gov-builder.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_edit "BR6-AC1 a Write to an adopter's own agent file, named by no index row -> allow, stderr EMPTY" 0 empty Write "$SG_CWD_WT/.claude/agents/adopter-own.md" - session_id=sgtest-o1 "cwd=$SG_CWD_WT"
# AC3 — the index removed while a rendered agent file remains: a spec write and a role agent's suite run
# each refuse naming the absent index; with no rendered agent file, only an adopter's own, the same
# payloads keep today's exits. Against an absent index read as no arm, the two exit-2 rows exit 0.
write_roles absent
run_edit "BR6-AC3 governed, no index: the main loop writes a spec -> deny naming the absent index" 2 "any;;$SG_ROLES_SHOWN;;is absent while this tree carries rendered role agents;;render_agents.py --write" Write "$SG_OS" - session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_role_bash "BR6-AC3 governed, no index: gov-builder runs a .test.sh suite -> deny naming the absent index" 2 "any;;is absent while this tree carries rendered role agents;;render_agents.py --write" gov-builder Bash "bash kit/$SG_K_HOOKS/format-guard.test.sh"
rm -f "$SG_AGENTS/gov-builder.md"
printf -- '---\nname: adopter-own\ndescription: d\n---\nbody\n' > "$SG_AGENTS/adopter-own.md"
run_edit "BR6-AC3 not governed, no index: the main loop writes a spec -> allow, stderr EMPTY" 0 empty Write "$SG_OS" - session_id=sgtest-o1 "cwd=$SG_CWD_WT"
run_role_bash "BR6-AC3 not governed, no index: gov-builder runs a .test.sh suite -> allow, stderr EMPTY" 0 empty gov-builder Bash "bash kit/$SG_K_HOOKS/format-guard.test.sh"
rm -rf "$SG_AGENTS"
write_gate_manifest kit/gate-legs.json
# ---- AC1: the REFUSED payloads for gov-builder, each naming its row; the main loop's controls -----
run_role_bash "G-AC1 the bar runner -> deny naming G2" 2 "any;;G2 runner;;gov-builder;;$SG_ROLES_SHOWN;;merge or push threshold" gov-builder Bash "bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "G-AC1 the bar under a GATE_ prefix -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "GATE_SELFTESTS=1 bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "G-AC1 the self-test runner -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash kit/$RUN_GATES/run-selftests.sh --pooled"
run_role_bash "G-AC1 the unattended gates runner -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash kit/$SG_K_UNATTENDED/run-unattended-gates.sh --checks"
run_role_bash "G-AC1 a *.test.sh suite -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "bash kit/$SG_K_HOOKS/format-guard.test.sh"
run_role_bash "G-AC1 a selftest.py script -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "python kit/$SG_K_GOVKIT/selftest.py"
run_role_bash "G-AC1 a script carrying --selftest -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "python3 kit/$SG_K_MEMORY_TREE/gotchas.py --selftest"
run_role_bash "G-AC1 a leg the allowlist does not name -> deny naming G1 and the leg" 2 "any;;G1 leg;;roles catalogue" gov-builder Bash "python kit/$SG_K_ROLES/check_roles.py"
run_role_bash "G-AC1 a suite inside bash -c -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "bash -c 'bash kit/$SG_K_HOOKS/format-guard.test.sh'"
run_role_bash "G-AC1 PowerShell: the bar after an env assignment -> deny naming G2" 2 "any;;G2 runner" gov-builder PowerShell "\$env:GATE_FULL=1; bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "G-AC1 the main loop runs the bar -> allow, stderr EMPTY" 0 empty - Bash "bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "G-AC1 the main loop runs a suite -> allow, stderr EMPTY" 0 empty - Bash "bash kit/$SG_K_HOOKS/format-guard.test.sh"
run_role_bash "G-AC1 the main loop runs a leg -> allow, stderr EMPTY" 0 empty - Bash "python kit/$SG_K_ROLES/check_roles.py"
# ---- TOOL-aNimbleMend-6: the pass-leg runner is row G2 for a role agent and the main loop's -------
# ---- Against a GATE_RUNNERS without the name, each exit-2 row below exits 0. ----------------------
SG_PASS_LEGS=pass-legs.sh
run_role_bash "N-AC1 the pass-leg runner -> deny naming G2" 2 "any;;G2 runner;;gov-builder" gov-builder Bash "bash kit/$RUN_GATES/$SG_PASS_LEGS --base HEAD~1"
run_role_bash "N-AC1 the pass-leg runner behind env -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "env bash kit/$RUN_GATES/$SG_PASS_LEGS --base HEAD~1"
run_role_bash "N-AC1 the pass-leg runner behind timeout 600 -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "timeout 600 bash kit/$RUN_GATES/$SG_PASS_LEGS --base HEAD~1"
run_role_bash "N-AC1 PowerShell: the pass-leg runner -> deny naming G2" 2 "any;;G2 runner" gov-builder PowerShell "bash kit/$RUN_GATES/$SG_PASS_LEGS --base HEAD~1"
run_role_bash "N-AC2 the main loop runs the pass-leg runner -> allow, stderr EMPTY" 0 empty - Bash "bash kit/$RUN_GATES/$SG_PASS_LEGS --base HEAD~1"
# ---- AC1: BY ROLE — the allowlist decides ---------------------------------------------------------
run_role_bash "G-AC1 gov-spec-writer runs memory hygiene -> allow, stderr EMPTY" 0 empty gov-spec-writer Bash "bash kit/$SG_K_MEMORY_TREE/check-memory-hygiene.sh"
run_role_bash "G-AC1 gov-builder runs memory hygiene -> deny naming the leg" 2 "any;;G1 leg;;memory hygiene" gov-builder Bash "bash kit/$SG_K_MEMORY_TREE/check-memory-hygiene.sh"
run_role_bash "G-AC1 workflow-subagent runs memory hygiene -> deny naming the leg" 2 "any;;G1 leg;;memory hygiene" workflow-subagent Bash "bash kit/$SG_K_MEMORY_TREE/check-memory-hygiene.sh"
run_role_bash "G-AC1 gov-builder runs the lexicon -> allow, stderr EMPTY" 0 empty gov-builder Bash "python kit/$SG_K_LEXICON/lexicon.py"
run_role_bash "G-AC1 gov-spec-writer runs the lexicon -> allow, stderr EMPTY" 0 empty gov-spec-writer Bash "python kit/$SG_K_LEXICON/lexicon.py"
run_role_bash "G-AC1 gov-skeptic runs the lexicon -> deny naming the leg" 2 "any;;G1 leg;;lexicon naming predicates" gov-skeptic Bash "python kit/$SG_K_LEXICON/lexicon.py"
# TOOL-aSmoothedDispatch-5 AC7: the spec-token leg is not on gov-spec-writer's allowlist, so its bare
# run and its suite stay refused while the --spec run below is admitted.
run_role_bash "G-AC1 gov-spec-writer runs the bare spec-token leg -> deny naming the leg" 2 "any;;G1 leg;;spec tokens (a spec's own names resolve)" gov-spec-writer Bash "python kit/check-spec-tokens.py"
run_role_bash "G-AC1 gov-spec-writer runs the spec-token suite -> deny naming G3" 2 "any;;G3 suite" gov-spec-writer Bash "bash kit/check-spec-tokens.test.sh"
# ---- AC2: the NEAR-MISSES — a mention, a scoped variant or a render is not a gate run --------------
run_role_bash "G-AC2 gotchas.py --for-diff -> allow, stderr EMPTY" 0 empty gov-builder Bash "python3 kit/$SG_K_MEMORY_TREE/gotchas.py --for-diff HEAD~1..HEAD"
run_role_bash "G-AC2 lexicon.py --suggest -> allow, stderr EMPTY" 0 empty gov-builder Bash "python3 kit/$SG_K_LEXICON/lexicon.py --suggest checkRoleGate --as js.function"
run_role_bash "G-AC2 gov-spec-writer runs the spec-token checker with --spec -> allow, stderr EMPTY" 0 empty gov-spec-writer Bash "python kit/check-spec-tokens.py --spec memory/builds/xFix/spec/y.md"
run_role_bash "G-AC2 a *.test.sh carrying --render -> allow, stderr EMPTY" 0 empty gov-builder Bash "bash kit/$SG_K_WORKFLOWS/check-protocol-parity.test.sh --render"
run_role_bash "G-AC2 bash -n on a suite -> allow, stderr EMPTY" 0 empty gov-builder Bash "bash -n kit/$SG_K_HOOKS/format-guard.test.sh"
run_role_bash "G-AC2 git log naming a suite -> allow, stderr EMPTY" 0 empty gov-builder Bash "git log --oneline -- kit/$SG_K_HOOKS/format-guard.test.sh"
run_role_bash "G-AC2 grep for the runner's name -> allow, stderr EMPTY" 0 empty gov-builder Bash 'grep -n run-gates.sh AGENTS.md'
run_role_bash "G-AC2 a commit message naming the bar -> allow, stderr EMPTY" 0 empty gov-builder Bash "git commit -m \"names bash kit/$RUN_GATES/run-gates.sh\""
run_role_bash "G-AC2 gov-orienter's manifest-check --card (a leg's script, more words) -> allow, stderr EMPTY" 0 empty gov-orienter Bash 'bash skills/session-kickoff/manifest-check.sh --card --path'
# ---- TOOL-aOrientedCast-14 AC1: every launcher option and prefix-word option is stepped past by ----
# ---- the rule table. Against a walk of one option per launcher with no prefix-word options, each --
# ---- exit-2 row below exits 0 except the node row: its `--selftest` refuses whichever word heads --
run_role_bash "O-AC1 bash -o pipefail <runner> -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash -o pipefail kit/$RUN_GATES/run-gates.sh"
run_role_bash "O-AC1 bash -O extglob <runner> -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash -O extglob kit/$RUN_GATES/run-gates.sh"
run_role_bash "O-AC1 bash -e -x <suite> -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "bash -e -x kit/$SG_K_HOOKS/format-guard.test.sh"
run_role_bash "O-AC1 bash -e -c '<runner>' -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash -e -c 'bash kit/$RUN_GATES/run-gates.sh'"
run_role_bash "O-AC1 python -X utf8 <selftest.py> -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "python -X utf8 kit/$SG_K_GOVKIT/selftest.py"
run_role_bash "O-AC1 env -u FOO bash <runner> -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "env -u FOO bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "O-AC1 exec bash <runner> -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "exec bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "O-AC1 nice -n 10 bash <runner> -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "nice -n 10 bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "O-AC1 node -r <preload> <script> --selftest -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash 'node -r kit/p.js kit/x.js --selftest'
# ---- AC2: the near-misses — a syntax check, a lookup and an inline program run no script ----------
run_role_bash "O-AC2 bash -n <suite> -> allow, stderr EMPTY" 0 empty gov-builder Bash "bash -n kit/$SG_K_HOOKS/scratch-guard.test.sh"
run_role_bash "O-AC2 bash -e -n <suite> -> allow, stderr EMPTY" 0 empty gov-builder Bash "bash -e -n kit/$SG_K_HOOKS/format-guard.test.sh"
run_role_bash "O-AC2 command -v <runner> -> allow, stderr EMPTY" 0 empty gov-builder Bash "command -v kit/$RUN_GATES/run-gates.sh"
run_role_bash "O-AC2 python -c <program> <selftest.py> -> allow, stderr EMPTY" 0 empty gov-builder Bash "python -c \"print(1)\" kit/$SG_K_GOVKIT/selftest.py"
run_role_bash "O-AC2 node -e <program> <script> --selftest -> allow, stderr EMPTY" 0 empty gov-builder Bash 'node -e "1" kit/x.js --selftest'
# ---- TOOL-aTrimmedWait-6: a shell option cluster takes one word per o or O, and a role agent's ----
# ---- polling wait is refused by its P row. Against the base hook R1, R2 and R5 exited 0 ----------
# ---- (2026-11-14, node a, the spec's pass probe); every R row exits 0 with the polling step -------
# ---- removed, and R1 with the bare -o back in takes and no clusterTakes --------------------------
run_role_bash "W-AC2 R1 bash -eo pipefail <suite> -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "bash -eo pipefail kit/$SG_K_HOOKS/format-guard.test.sh"
run_role_bash "W-AC2 R2 timeout 590 tail -f -> deny naming P1" 2 "any;;P1 tail follow;;run_in_background" gov-builder Bash 'timeout 590 tail -f /c/x.log'
run_role_bash "W-AC2 R3 tail --pid -f | grep -> deny naming P1" 2 "any;;P1 tail follow" gov-builder Bash 'tail --pid=4242 -f /c/x.log | grep -m1 exit='
run_role_bash "W-AC2 R4 until ...; do sleep 1; done -> deny naming P2" 2 "any;;P2 sleep in a loop" gov-builder Bash 'until [ -s /c/x.out ]; do sleep 1; done'
run_role_bash "W-AC2 R5 sleep 240; cat -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash 'sleep 240; cat /c/x.out'
run_role_bash "W-AC2 R6 sleep \"\$W\" -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash 'sleep "$W"; cat /c/x.out'
run_role_bash "W-AC2 R7 bash -c 'sleep 30' -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash "bash -c 'sleep 30'"
run_role_bash "W-AC3 N1 kill; sleep 1; ps -> allow, stderr EMPTY" 0 empty gov-builder Bash 'kill 4242; sleep 1; ps -ef'
run_role_bash "W-AC3 N2 tail -n 5 -> allow, stderr EMPTY" 0 empty gov-builder Bash 'tail -n 5 /c/x.log'
run_role_bash "W-AC3 N3 tail -5; grep -f -> allow, stderr EMPTY" 0 empty gov-builder Bash 'tail -5 /c/x.log; grep -f /c/p.txt /c/x.log'
run_role_bash "W-AC3 N4 the main loop's tail -f -> allow, stderr EMPTY" 0 empty - Bash 'timeout 590 tail -f /c/x.log'
run_role_bash "W-AC3 N5 for ...; do sleep 1; done -> allow, stderr EMPTY" 0 empty gov-builder Bash 'for i in 1 2 3; do sleep 1; done'
run_role_bash "W-AC3 N6 bash -no pipefail <suite> -> allow, stderr EMPTY" 0 empty gov-builder Bash "bash -no pipefail kit/$SG_K_HOOKS/format-guard.test.sh"
run_role_bash "W-AC3 N7 bash -o pipefail <runner> -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash -o pipefail kit/$RUN_GATES/run-gates.sh"
# ---- TOOL-aTrimmedWait-9, review items M2 and L2: a shell comment is read by no row, and P3 is ----
# ---- tested at its floor. With the comment cut removed from scanCommandHeads, C1 and C3 exit 2 ----
# ---- and C6 exits 0; with the cut opening at any #, C5 exits 0. With >= become > in -------------
# ---- checkPollWait F1 exits 0, and with the m multiplier become 1 F2 exits 0 ----------------------
run_role_bash "W9-AC1 C1 sleep 3 # brief pause -> allow, stderr EMPTY" 0 empty gov-builder Bash 'sleep 3 # brief pause'
run_role_bash "W9-AC1 C2 sleep 9 # x -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash 'sleep 9 # x'
run_role_bash "W9-AC1 C3 a comment's ; starts no command -> allow, stderr EMPTY" 0 empty gov-builder Bash 'sleep 3 # a; sleep 9'
run_role_bash "W9-AC1 C4 a quoted ' #' opens no comment -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash "echo ' #'; sleep 9"
run_role_bash "W9-AC1 C5 a # inside a word opens no comment -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash 'sleep 3#x'
run_role_bash "W9-AC2 C6 <suite> # --render -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "bash kit/$SG_K_HOOKS/format-guard.test.sh # --render"
run_role_bash "W9-AC4 F1 sleep 5, at the floor -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash 'sleep 5'
run_role_bash "W9-AC4 F2 sleep 1m -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash 'sleep 1m'
run_role_bash "W9-AC4 F3 sleep 1h -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash 'sleep 1h'
run_role_bash "W9-AC4 F4 sleep 1d -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash 'sleep 1d'
run_role_bash "W9-AC4 F5 sleep infinity -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash 'sleep infinity'
run_role_bash "W9-AC4 F6 sleep 4.9, under the floor -> allow, stderr EMPTY" 0 empty gov-builder Bash 'sleep 4.9'
run_role_bash "W9-AC4 F7 sleep 4s, under the floor -> allow, stderr EMPTY" 0 empty gov-builder Bash 'sleep 4s'
# ---- TOOL-dBoundRoles-93: a PowerShell block is a command of its own, and the gate and polling arms read --
# ---- PowerShell's quoting. With the block scan cut the first row reds; with the tool cut from checkRoleGate's
# ---- scanCommandHeads call the second, and from its checkPollWait call the third. --------------------------
run_role_bash "BR93-AC2 PowerShell: the bar in a glued block -> deny naming G2" 2 "any;;G2 runner" gov-builder PowerShell "if (\$c) {bash kit/$RUN_GATES/run-gates.sh}"
run_role_bash "BR93-AC8 PowerShell: the bar after a quoted path ending in a backslash -> deny naming G2" 2 "any;;G2 runner" gov-builder PowerShell "ls \"C:\\x\\\"; bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "BR93-AC8 PowerShell: sleep 30 after the same word -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder PowerShell 'ls "C:\x\"; sleep 30'
# ---- TOOL-aSharpLatch-1 AC1 AC2: the command a leading PowerShell assignment runs, %BAR% the bar's command and --
# ---- %PATH% its script. With `assigned` cut from checkRoleGate's scanCommandHeads call each G2 and G3 row but the --
# ---- last two of the first loop exits 0, and cut from its checkPollWait call the `sleep` row does. With the last ---
# ---- lookahead cut from ASSIGN_LEAD each row of the second loop holding %PATH% exits 2. Against the pattern of ----
# ---- 61e4d73f the forms from the generic cast to the last chain exit 0, and those from `1,` to `+` exit 2. The -----
# ---- `3rd/` row exits 0 where a digit alone, with no comma after its number, ends the step. ---------------------
sg1_bar="bash kit/$RUN_GATES/run-gates.sh"
for sg1_form in '$o = %BAR%' '$o=%BAR%' '$o += %BAR%' '[string]$o = %BAR%' '[string[]]$o = %BAR%' '$env:X = %BAR%' \
  '${x} = %BAR%' '$a = $b = %BAR%' "\$h['k'] = %BAR%" '$o.P = %BAR%' '$a, $b = %BAR%' \
  '[Dictionary[string,int]]$o = %BAR%' '[object[,]]$o = %BAR%' '[A+B]$o = %BAR%' '[List`1[int]]$o = %BAR%' '$h."k" = %BAR%' \
  "\$h.'k' = %BAR%" '$h.$k = %BAR%' '$h[$a[0]] = %BAR%' '$h[$a[$b[0]]] = %BAR%' '$x = $y = $h."k" = %BAR%' \
  '$o = 3rd/%BAR%' '$o = & %BAR%' '$o = $(%BAR%)'; do
  run_role_bash "SL1-AC1 PowerShell: $sg1_form -> deny naming G2" 2 "any;;G2 runner" gov-builder PowerShell "${sg1_form/\%BAR\%/$sg1_bar}"
done
run_role_bash "SL1-AC1 PowerShell: a suite's output assigned -> deny naming G3" 2 "any;;G3 suite" gov-builder PowerShell "\$o = bash kit/$SG_K_HOOKS/format-guard.test.sh"
run_role_bash "SL1-AC1 PowerShell: sleep 30 assigned -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder PowerShell '$o = sleep 30'
for sg1_form in '$p = "%PATH%"' "[string]\$p = '%PATH%'" '$p = [string]"%PATH%"' '$p = ,"%PATH%"' '$a = $b = "%PATH%"' '$p = $r+"/%PATH%"' '$p = $r,"%PATH%"' \
  '$p = 1,"%PATH%"' '$p = [int]1,"%PATH%"' '$p = .5,"%PATH%"' '$p = ,,"%PATH%"' '$h = @{a="%PATH%"; b=1}' '$h = [ordered]@{a="%PATH%"; b=1}' \
  '$p = !"%PATH%"' '$p = -"%PATH%"' '$p = +"%PATH%"' '$o = git status'; do
  run_role_bash "SL1-AC2 PowerShell: $sg1_form -> allow, stderr EMPTY" 0 empty gov-builder PowerShell "${sg1_form/\%PATH\%/${sg1_bar#bash }}"
done
run_role_bash "SL1-AC2 Bash: \$o = <the bar>, no assignment there -> allow, stderr EMPTY" 0 empty gov-builder Bash "\$o = $sg1_bar"
# ---- AC4: 5,000 repeats of a piece of a left side, the best of three calls under 100 ms. No ` = ` follows, since a ---
# ---- match that succeeds never backtracks. With the dot admitted in ASSIGN_TARGET's name class `.P` reds. Not ------
# ---- checked: a piece not in the list. ----------------------------------------------------------------------------
for sg1_piece in '[string]' "['k']" '.P' ', $b'; do
  sg1_ms=$(node -e 'const [, hook, piece] = process.argv, { checkRoleGate } = require(hook)
const cmd = (piece === "[string]" ? "" : "$a") + piece.repeat(5000) + (piece === "[string]" ? "$a" : "")
const times = [0, 0, 0].map(() => { const t = process.hrtime.bigint(); checkRoleGate(cmd, { agent_type: "gov-builder", tool_name: "PowerShell" }, {}); return Number(process.hrtime.bigint() - t) / 1e6 })
console.log(Math.ceil(Math.min(...times)))' "$HOOK" "$sg1_piece" 2>&1)
  case "$sg1_ms" in
    ''|*[!0-9]*) echo "FAIL SL1-AC4 5,000 of $sg1_piece printed no time: ${sg1_ms:0:200}"; fail=$((fail+1)) ;;
    *) if [ "$sg1_ms" -lt 100 ]; then echo "ok   SL1-AC4 5,000 of $sg1_piece read in under 100 ms"; pass=$((pass+1))
       else echo "FAIL SL1-AC4 5,000 of $sg1_piece took $sg1_ms ms, not under 100"; fail=$((fail+1)); fi ;;
  esac
done
# ---- TOOL-aCountedHours-26 AC6: `handoff.py frame` is the prompt writer's alone, for every other caller, ---
# ---- the main session among them, and in each form the scan reads. Against a checkFrameCaller returning --
# ---- null each deny row exits 0. The prompt writer's own rows sit below, over a planted transcript. -------
# ---- TOOL-aCountedHours-29 AC3 AC4: a new launch form is one more line of SG26_FORMS, and a new near-miss one -
# ---- of SG26_NEAR. Against the predicate at base each form from the fifth on exits 0; against a walk of a ----
# ---- launched script's arguments the recall row exits 2, and against a walk of a `-c` program the two -------
# ---- `python -c` rows do. TOOL-aCountedHours-31 AC1 AC2: against an empty COMMAND_RUNNERS the last eight ----
# ---- forms and the `eval` one exit 0, and against the walk of every quoted word each near-miss from the ninth on,
# ---- but the heredoc commit and the open quote, exits 2. Set-Content's operands each hold a variable, since ---
# ---- a role agent's write to a path the arm can place prints the allowance witness. --------------------------
# ---- TOOL-aCountedHours-33 AC1 AC2 AC6: the last thirteen forms are a parenthesised argument, a runner behind a
# ---- command option, a split call and a typographic quote. The near-misses after the open quote are, in order, a
# ---- word that only spells a runner, a quoted `case`, an unclear `#`, and one per rule of buildLexedView that a ----
# ---- cut of it would read as open. Each reds with its own rule cut from the hook. The CR stands in a variable: --
# ---- Git's bash drops a CR quoted as $'..' inside an array literal, and the row would then hold none. -----------
sg31_nl=$'\n' sg33_cr=$'\r'
sg26_handoff="kit/$SG_K_ROLES/handoff.py"
sg26_frame="python $sg26_handoff frame mem/builds/xFix/prompts/p.md"
sg33_check="python $sg26_handoff check mem/frame/p.md"
SG26_FORMS=(
  "Bash;$sg26_frame"
  "Bash;out=\$($sg26_frame)"
  "Bash;bash -c '$sg26_frame'"
  "PowerShell;$sg26_frame"
  "Bash;python $sg26_handoff -- frame x"
  "PowerShell;\$o = $sg26_frame"
  "PowerShell;[string]\$o = $sg26_frame"
  "PowerShell;\$o=$sg26_frame"
  "Bash;\"\$PY\" $sg26_handoff frame x"
  "Bash;uv run $sg26_frame"
  "Bash;echo x | xargs python $sg26_handoff frame"
  "Bash;eval \"$sg26_frame\""
  "Bash;cd kit/$SG_K_ROLES && python -m handoff frame x"
  "PowerShell;\$o = bash -c '$sg26_frame'"
  "Bash;bash -c \"bash -c '$sg26_frame'\""
  "Bash;xargs bash -c '$sg26_frame'"
  "Bash;find . -name x -exec sh -c '$sg26_frame' \\;"
  "Bash;zsh -c \"$sg26_frame\""
  "Bash;/bin/zsh -c \"$sg26_frame\""
  "Bash;/usr/bin/env -S \"$sg26_frame\""
  "Bash;watch \"$sg26_frame\""
  "PowerShell;pwsh -Command \"$sg26_frame\""
  "PowerShell;cmd /c \"$sg26_frame\""
  "PowerShell;iex (\"$sg26_frame\")"
  "PowerShell;Invoke-Expression(\"$sg26_frame\")"
  "PowerShell;iex (\$p + \"$sg26_frame\")"
  "PowerShell;iex ((Get-X) + \"$sg26_frame\")"
  "Bash;docker exec c sh -c \"$sg26_frame\""
  "Bash;\"\$R\" bash -lc \"$sg26_frame\""
  "Bash;git bisect run bash -c \"$sg26_frame\""
  "Bash;sudo su bob -c \"$sg26_frame\""
  "Bash;winpty cmd //c \"$sg26_frame\""
  "PowerShell;gci | xargs pwsh -Command \"$sg26_frame\""
  "Bash;python $sg26_handoff \\${sg31_nl}frame x"
  "PowerShell;python $sg26_handoff \`${sg31_nl}frame x"
  "PowerShell;iex “$sg26_frame”"
)
for sg26_form in "${SG26_FORMS[@]}"; do
  for sg26_type in - gov-builder general-purpose; do
    run_role_bash "CH26-AC6 $sg26_type, $sg26_form -> deny naming frame-caller" 2 "any;;rule — frame-caller;;--for <role>" "$sg26_type" "${sg26_form%%;*}" "${sg26_form#*;}"
  done
done
SG26_NEAR=(
  "Bash;python $sg26_handoff render --role gov-prompt-writer --for gov-builder --build frame"
  "Bash;python $sg26_handoff check mem/frame/p.md"
  "Bash;grep -rn 'handoff.py frame' help"
  "PowerShell;\$h = rg 'handoff.py frame' help"
  "Bash;git commit -m \"the writer runs handoff.py frame itself\""
  "Bash;python kit/ask.py \"why does handoff.py frame refuse\""
  "Bash;python -c \"print('handoff.py frame')\""
  "Bash;python -c \"w = 'handoff.py frame x'\""
  "Bash;git ls-files | xargs grep -n 'handoff.py frame'"
  "Bash;find . -name '*.md' -exec grep -l 'handoff.py frame' {} +"
  "Bash;zgrep 'handoff.py frame' x"
  "Bash;ack 'handoff.py frame' x"
  "PowerShell;gci | sls 'handoff.py frame'"
  "PowerShell;gc x | findstr \"handoff.py frame\""
  "PowerShell;gc x | Where-Object { \$_ -match 'handoff.py frame' }"
  "PowerShell;if (\$s -cmatch 'handoff.py frame') { 1 }"
  "PowerShell;if (\$s -eq 'handoff.py frame') { 1 }"
  "PowerShell;\$s -replace 'handoff.py frame x','y'"
  "Bash;[ \"\$x\" = \"handoff.py frame x\" ]"
  "Bash;[[ \$x == 'handoff.py frame' ]]"
  "Bash;case \$x in 'handoff.py frame x') echo y;; esac"
  "Bash;for p in 'handoff.py frame' b; do grep \$p x; done"
  "PowerShell;Set-Content \$p -Value \"\$n handoff.py frame x\""
  "PowerShell;Write-Error \"handoff.py frame x\""
  "Bash;\"\$GIT\" commit -m \"handoff.py frame x\""
  "Bash;\$N --text \"handoff.py frame x\""
  "Bash;./kit/ask.sh \"why does handoff.py frame refuse\""
  "Bash;\"\$PY\" kit/query.py \"why does handoff.py frame refuse\""
  "Bash;git commit -m \"\$(cat <<'EOF'${sg31_nl}the writer's own handoff.py frame x${sg31_nl}EOF${sg31_nl})\""
  'Bash;echo "it'
  "Bash;rg -c -t sh \"handoff.py frame\""
  "Bash;grep -rn -e bash -e \"handoff.py frame\" tools"
  "Bash;git log --grep env --grep \"handoff.py frame\""
  "Bash;git commit -m \"fix tools/sh\" -m \"handoff.py frame is refused\""
  "Bash;rg 'handoff.py frame x' -t bash -c"
  "PowerShell;iex (gc x); git commit -m \"handoff.py frame x\""
  "Bash;v=\"\$(case \$x in a) echo \"it's\";; esac)\"${sg31_nl}grep 'handoff.py frame' f"
  "Bash;v=\"\$(case \$x in a) echo \"it's\";; esac)\"; echo \"handoff frame\""
  "Bash;v=\"\$(echo in case; echo \"it's\")\"; echo \"handoff frame\""
  "Bash;v=\"\$(for a in b; do case \$a in b) echo \"it's\";; esac; done)\"; echo \"handoff frame\""
  "PowerShell;\$x = \"a\"#don't${sg31_nl}echo \"handoff frame\""
  "Bash;x=\${a}; ls # $sg26_frame"
  "Bash;echo \$((1<<n))$sg31_nl$sg33_check"
  "Bash;cat <<-EOF$sg31_nl"$'\t'"it's$sg31_nl"$'\t'"EOF$sg31_nl$sg33_check"
  "Bash;cat <<EOF$sg31_nl"$'\t'"EOF${sg31_nl}it's${sg31_nl}EOF$sg31_nl$sg33_check"
  "Bash;cat <<EOF$sg33_cr${sg31_nl}it's$sg33_cr${sg31_nl}EOF$sg33_cr$sg31_nl$sg33_check"
  "Bash;cat <<A <<B${sg31_nl}x${sg31_nl}A${sg31_nl}it's${sg31_nl}B$sg31_nl$sg33_check"
  "Bash;echo \$((1+2)); cat <<E${sg31_nl}it's${sg31_nl}E$sg31_nl$sg33_check"
  "Bash;echo \"a \\\" b\"$sg31_nl$sg33_check"
  "Bash;echo \"\$( (echo a) ; echo \"it's\")\"$sg31_nl$sg33_check"
  "PowerShell;if (\$a) {# don't$sg31_nl}$sg31_nl$sg33_check"
  "PowerShell;foo a,# don't$sg31_nl$sg33_check"
  "Bash;cat <<<x${sg31_nl}git log --grep 'handoff.py frame'"
)
for sg26_form in "${SG26_NEAR[@]}"; do
  for sg26_type in - gov-builder; do
    run_role_bash "CH29-AC4 $sg26_type, $sg26_form -> allow, stderr EMPTY" 0 empty "$sg26_type" "${sg26_form%%;*}" "${sg26_form#*;}"
  done
done
# ---- TOOL-aCountedHours-31 AC3 AC4: each quoting form once, %CALL% where the call stands, `frame` for the main --
# ---- session and the builder and `render` for the prompt writer; a new quoting form is one more line. A form ----
# ---- marked `open` ends inside a quote or a heredoc. Against buildCommandView in place of buildLexedView each ---
# ---- form but the two whose heredoc ends exits 0; against a dropped open entry the open ones do. ---------------
# ---- TOOL-aCountedHours-33 AC1 AC4 AC6: from `v=${line%% #*}` on, an unclear `#` that is text, one that is a -----
# ---- comment, a quoted `case`, and one form per rule of buildLexedView whose cut hides the call. Against the hook -
# ---- before it the hidden ones exit 0. ---------------------------------------------------------------------------
SG31_QUOTES=(
  "Bash;# it's a frame${sg31_nl}%CALL%"
  "Bash;# don't retry${sg31_nl}%CALL%"
  "Bash;# don't${sg31_nl}%CALL%${sg31_nl}# can't"
  "Bash;printf %s don\\'t | %CALL%"
  "Bash;echo \$'don\\'t'; %CALL%"
  "Bash;echo \"\$(echo \"it's\")\"; %CALL%"
  "Bash;cat <<'EOF'${sg31_nl}it's${sg31_nl}EOF${sg31_nl}%CALL%"
  "Bash;echo \"\$(cat <<'EOF'${sg31_nl}it's${sg31_nl}EOF${sg31_nl})\"; %CALL%"
  "PowerShell;# don't retry${sg31_nl}%CALL%"
  "PowerShell;# don't${sg31_nl}%CALL%${sg31_nl}# can't"
  "PowerShell;<# don't #> %CALL%"
  "PowerShell;Write-Output don\`'t; %CALL%"
  "PowerShell;Write-Output \"a \`\" b\"; %CALL%"
  "PowerShell;@'${sg31_nl}it's${sg31_nl}'@ | %CALL%"
  "PowerShell;\$f = @'${sg31_nl}it's${sg31_nl}'@${sg31_nl}\$f | %CALL%"
  "PowerShell;@\"${sg31_nl}a \" b${sg31_nl}\"@ | %CALL%"
  "Bash open;echo 'it; %CALL%"
  "Bash open;echo \"it; %CALL%"
  "Bash open;cat <<EOF${sg31_nl}x${sg31_nl}%CALL%"
  "Bash;v=\${line%% #*}; %CALL%"
  "Bash;v=\${l/ #/}; %CALL%"
  "Bash;while read l; do [[ \$l =~ ^(#|\$) ]] && continue; %CALL%; done < f"
  "Bash;echo \$(date)#t; %CALL%"
  "PowerShell;echo \${x}#y; %CALL%"
  "PowerShell;echo \$(\$x)#don't${sg31_nl}%CALL%${sg31_nl}# don't"
  "PowerShell;\$x = \"a\"#don't${sg31_nl}%CALL%${sg31_nl}#can't"
  "PowerShell;\$x = \$a.b#don't${sg31_nl}%CALL%${sg31_nl}#can't"
  "Bash;v=\"\$(case \$x in a) echo \"it's\";; esac)\"${sg31_nl}%CALL%${sg31_nl}# don't"
  "Bash;v=\"\$(case \$x in a) echo \"it's\";; esac)\"; %CALL% # it's"
  "Bash;v=\"\$( (case \$x in a) echo \"it's\";; esac); echo \"it's\")\"${sg31_nl}%CALL%${sg31_nl}# don't"
  "Bash;(# don't${sg31_nl}%CALL%${sg31_nl}# can't${sg31_nl})"
  "Bash;echo a;# don't${sg31_nl}%CALL%${sg31_nl}# can't"
  "Bash;echo \"\`echo \"it's\"\`\"; %CALL%"
  "Bash;echo 'a\\'; %CALL%"
  "Bash;echo a#b; %CALL%"
  "Bash;[ \$# -gt 0 ] && %CALL%"
  "PowerShell open;@'${sg31_nl}x${sg31_nl}%CALL%"
)
for sg31_form in "${SG31_QUOTES[@]}"; do
  sg31_tool=${sg31_form%%;*} sg31_text=${sg31_form#*;}
  for sg31_type in - gov-builder gov-prompt-writer; do
    sg31_call="python $sg26_handoff frame x" sg31_want='rule — frame-caller'
    [ "$sg31_type" != gov-prompt-writer ] || { sg31_call="python $sg26_handoff render --role gov-builder --framed-by a1"; sg31_want='never runs render'; }
    [ "$sg31_tool" = "${sg31_tool% open}" ] || sg31_want='is left open'
    printf -v sg31_name %q "$sg31_text"
    run_role_bash "CH31-AC3 $sg31_type, $sg31_tool, $sg31_name -> deny naming frame-caller" 2 "any;;$sg31_want" "$sg31_type" "${sg31_tool% open}" "${sg31_text/\%CALL\%/$sg31_call}"
  done
done
# ---- AC3: the anchor — a cwd under no checkout falls back to CLAUDE_PROJECT_DIR; against a ---------
# ---- checkRoleGate reading the payload cwd alone, the first row exits 0 and the third says nothing -
run_role_bash "O-AC3 cwd under no checkout, CLAUDE_PROJECT_DIR the fixture -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash kit/$RUN_GATES/run-gates.sh" "$SG_NOREPO" "$SG_CWD_WT"
# TOOL-dBoundRoles-8 S1 turned the next row from an admit into G2's refusal, the runner's own
# directory sitting in no checkout either, and the witness row onto a script no row names.
run_role_bash "O-AC3 cwd and the runner under no checkout, no CLAUDE_PROJECT_DIR -> deny naming G2 and no checkout root" 2 "any;;G2 runner;;no checkout root was found" gov-builder Bash "bash kit/$RUN_GATES/run-gates.sh" "$SG_NOREPO"
run_role_bash "O-AC3 cwd, CLAUDE_PROJECT_DIR and the script under no checkout -> allow, one witness" 0 "one;;role-gate rows G1 leg and P1 to P3 unarmed;;G2 runner and G3 suite still bind" gov-builder Bash "python kit/$SG_K_ROLES/check_roles.py" "$SG_NOREPO" "$SG_NOREPO/$SGP"
# ---- TOOL-dBoundRoles-8: a gate run by absolute path from outside every checkout. The index is read --
# ---- at the checkout holding the script; with none, G2 and G3 bind with an empty allowlist. Against --
# ---- step 3 returning null with no root, as at base, both BR8-AC1/AC2 exit-2 rows exit 0, the -------
# ---- --help row prints nothing, and BR8-AC3's broken-index row below exits 0. The leg row passes ----
# ---- at base too: it is the control against G2 and G3 binding with no third start, which ---------
# ---- prints the witness for it, and the broken-index row's refusal would name no index ------------
SG_NOREPO_FWD=${SG_NOREPO//\\//}
SG_CWD_WT_FWD=${SG_CWD_WT//\\//}
run_role_bash "BR8-AC1 the bar runner by absolute path in no checkout, cwd in none, no CLAUDE_PROJECT_DIR -> deny naming G2" 2 "any;;G2 runner;;no checkout root was found" gov-builder Bash "bash $SG_NOREPO_FWD/$SGP/run-gates.sh" "$SG_NOREPO"
run_role_bash "BR8-AC2 a suite by absolute path in no checkout -> deny naming G3" 2 "any;;G3 suite;;no checkout root was found" gov-builder Bash "bash $SG_NOREPO_FWD/$SGP/x.test.sh" "$SG_NOREPO"
run_role_bash "BR8-AC2 the same suite carrying --help -> allow, one witness naming the unarmed rows" 0 "one;;G1 leg and P1 to P3 unarmed" gov-builder Bash "bash $SG_NOREPO_FWD/$SGP/x.test.sh --help" "$SG_NOREPO"
run_role_bash "BR8-AC3 an allowlisted leg by absolute path in the fixture checkout, cwd in none -> allow, stderr EMPTY" 0 empty gov-builder Bash "python $SG_CWD_WT_FWD/kit/$SG_K_LEXICON/lexicon.py" "$SG_NOREPO"
sg8_rr=$(env -u CLAUDE_PROJECT_DIR node -p "require(process.argv[1]).resolveRoleRoot(process.argv[2], {})" "$HOOK" "$SG_NOREPO" 2>&1)
if [ "$sg8_rr" = null ]; then echo "ok   BR8-AC3 agent-cap's call, resolveRoleRoot with no candidates from a cwd in no checkout -> null, as at base"; pass=$((pass+1))
else echo "FAIL BR8-AC3 resolveRoleRoot with no candidates from a cwd in no checkout returned $sg8_rr"; fail=$((fail+1)); fi
# AC4: three field shapes that only NAME a gate script, read inside the checkout; each is admitted.
run_role_bash "BR8-AC4 a suite path assigned to a variable and read with sed -> allow, stderr EMPTY" 0 empty gov-builder Bash "f=kit/$SG_K_ROLES/adopt-roles.test.sh && sed -n 1,5p \"\$f\""
run_role_bash "BR8-AC4 a grep -E whose quoted alternation names the bar runner -> allow, stderr EMPTY" 0 empty gov-builder Bash "grep -E 'serve.sh|run-gates.sh|await.sh' AGENTS.md"
run_role_bash "BR8-AC4 a sed read of a suite file -> allow, stderr EMPTY" 0 empty gov-builder Bash "sed -n 5p kit/$SG_K_HOOKS/format-guard.test.sh"
# ---- TOOL-aDistantLatch-1: row G1 at the checkout holding the script. Five checkouts beside the fixture, -
# ---- each named for its state; the leg names differ from the fixture's own, so a row names the index it --
# ---- met. Against the hook that reads one index, the four a rows and d1 exit 0, d2 and d3 print nothing --
# ---- and g1 reads no file; b1, c1, c2, e1, e2 and f2 pass there too, as the controls beside them. ---------
SG_FAR="$TMP/sgfar"
for sgd1_t in far bare gone torn mute; do mkdir -p "$SG_FAR/$sgd1_t/.git" "$SG_FAR/$sgd1_t/.claude" "$SG_FAR/$sgd1_t/kit"; done
for sgd1_t in far mute; do
  printf '{"gates":{"manifest":"kit/gate-legs.json"},"harnesses":[],"roles":{"gov-builder":{"agent":true,"writes":"product","gates":["granted leg","granted suite"]}}}\n' > "$SG_FAR/$sgd1_t/.claude/roles.json"
done
printf '[{"name":"granted leg","argv":["python","{prefix}/granted.py"]},{"name":"held leg","argv":["python","{prefix}/held.py"]},{"name":"sized leg","argv":["bash","{prefix}/size.sh","memory/a.md"]},{"name":"granted suite","argv":["bash","{prefix}/granted.test.sh"]}]\n' > "$SG_FAR/far/kit/gate-legs.json"
printf '{' > "$SG_FAR/torn/.claude/roles.json"
mkdir "$SG_FAR/gone/.claude/agents"
printf -- '---\nname: gov-builder\nworkflow: build\nwrites: product\n---\n' > "$SG_FAR/gone/.claude/agents/gov-builder.md"
SG_FAR_N=$(cd "$SG_FAR" && node -p 'process.cwd()'); SG_FAR_N=${SG_FAR_N//\\//}
SG_FAR_C=$(build_comparable "$SG_FAR_N")
run_role_bash "DL1-AC1 a1 a leg by absolute path into another checkout -> deny naming G1, the leg and that index" 2 "any;;G1 leg;;\"held leg\";;$SG_FAR_C/far/.claude/roles.json" gov-builder Bash "python $SG_FAR_N/far/kit/held.py"
run_role_bash "DL1-AC1 a2 a leg whose row carries a path argument, typed as the row has it -> deny naming it" 2 "any;;G1 leg;;\"sized leg\";;$SG_FAR_C/far/.claude/roles.json" gov-builder Bash "bash $SG_FAR_N/far/kit/size.sh memory/a.md"
run_role_bash "DL1-AC1 a3 the same leg from a checkout with no index -> deny naming G1 and that index" 2 "any;;G1 leg;;\"held leg\";;$SG_FAR_C/far/.claude/roles.json" gov-builder Bash "python $SG_FAR_N/far/kit/held.py" "$SG_FAR_N/bare"
run_role_bash "DL1-AC1 a4 the same leg behind an allowlisted leg of the own checkout -> deny naming G1 and that index" 2 "any;;G1 leg;;\"held leg\";;$SG_FAR_C/far/.claude/roles.json" gov-builder Bash "python $SG_CWD_WT_FWD/kit/$SG_K_LEXICON/lexicon.py; python $SG_FAR_N/far/kit/held.py"
run_role_bash "DL1-AC2 b1 a leg the other checkout's allowlist names -> allow, stderr EMPTY" 0 empty gov-builder Bash "python $SG_FAR_N/far/kit/granted.py"
run_role_bash "DL1-AC3 c1 a script in a checkout with no index -> allow, stderr EMPTY" 0 empty gov-builder Bash "python $SG_FAR_N/bare/kit/held.py"
run_role_bash "DL1-AC3 c2 a script in a checkout with rendered role agents and no index -> allow, stderr EMPTY" 0 empty gov-builder Bash "python $SG_FAR_N/gone/kit/held.py"
run_role_bash "DL1-AC4 d1 a script in a checkout whose index holds { -> deny naming that index" 2 "any;;$SG_FAR_C/torn/.claude/roles.json;;is not JSON" gov-builder Bash "python $SG_FAR_N/torn/kit/held.py"
run_role_bash "DL1-AC4 d2 a script in a checkout whose manifest is missing -> allow, one witness naming it, G2 and G3 bind" 0 "end;;G1 leg unarmed;;$SG_FAR_C/mute/kit/gate-legs.json;;G3 suite still bind" gov-builder Bash "python $SG_FAR_N/mute/kit/held.py"
run_role_bash "DL1-AC4 d3 the same from a checkout with no index -> allow, one witness claiming no G2 or G3" 0 "end;;G1 leg unarmed;;$SG_FAR_C/mute/kit/gate-legs.json does not read (ENOENT)" gov-builder Bash "python $SG_FAR_N/mute/kit/held.py" "$SG_FAR_N/bare"
run_role_bash "DL1-AC5 e1 a suite the other checkout's allowlist names -> deny naming G3 and the own index" 2 "any;;G3 suite;;$SG_ROLES_SHOWN" gov-builder Bash "bash $SG_FAR_N/far/kit/granted.test.sh"
run_role_bash "DL1-AC5 e2 the bar runner in the other checkout -> deny naming G2 and the own index" 2 "any;;G2 runner;;$SG_ROLES_SHOWN" gov-builder Bash "bash $SG_FAR_N/far/kit/run-gates.sh"
run_role_bash "DL1-AC6 f2 a leg by absolute path into the own checkout -> deny naming G1 and the own index" 2 "any;;G1 leg;;roles catalogue;;$SG_ROLES_SHOWN" gov-builder Bash "python $SG_CWD_WT_FWD/kit/$SG_K_ROLES/check_roles.py"
sgd1_reads=$(node -e 'const [, hook, far, cwd] = process.argv, fs = require("fs"), real = fs.readFileSync, seen = []
fs.readFileSync = (p, ...a) => { const s = String(p).replace(/\\/g, "/"); if (s.includes("/sgfar/far/")) seen.push(s.split("/sgfar/far/")[1]); return real(p, ...a) }
const cmd = ["granted.py", "granted.py --x", "other.py"].map((w) => `python ${far}/far/kit/${w}`).join("; ")
const got = require(hook).checkRoleGate(cmd, { agent_type: "gov-builder", tool_name: "Bash", cwd }, {})
console.log(`${JSON.stringify(got)} ${seen.join(" ")}`)' "$HOOK" "$SG_FAR_N" "$SG_CWD_WT" 2>&1)
if [ "$sgd1_reads" = "null .claude/roles.json kit/gate-legs.json" ]; then echo "ok   DL1-AC7 g1 three candidates in one other checkout -> its index and its manifest read once each"; pass=$((pass+1))
else echo "FAIL DL1-AC7 g1 three candidates in one other checkout read '$sgd1_reads'"; fail=$((fail+1)); fi
rm -rf "$SG_FAR"
# ---- AC3: arming — no index, a broken index, a manifest that does not read ------------------------
write_roles absent
run_role_bash "G-AC3 no index: gov-builder runs the bar -> allow, stderr EMPTY" 0 empty gov-builder Bash "bash kit/$RUN_GATES/run-gates.sh"
write_roles broken
run_role_bash "G-AC3 an index holding { : gov-builder runs the bar -> deny naming the index" 2 "any;;$SG_ROLES_SHOWN;;is not JSON" gov-builder Bash "bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "G-AC3 an index holding { : gov-builder runs ls -> allow, stderr EMPTY (no candidate reads no index)" 0 empty gov-builder Bash 'ls'
run_role_bash "BR8-AC3 an index holding { in the script's checkout, cwd in none -> deny naming that index" 2 "any;;$SG_ROLES_SHOWN;;is not JSON" gov-builder Bash "bash $SG_CWD_WT_FWD/kit/$RUN_GATES/run-gates.sh" "$SG_NOREPO"
write_gate_manifest kit/missing.json
run_role_bash "G-AC3 a manifest that does not read: a leg's exact argv -> allow, one witness naming the unarmed row" 0 "one;;G1 leg unarmed" gov-builder Bash "python kit/$SG_K_ROLES/check_roles.py"
run_role_bash "G-AC3 a manifest that does not read: the bar runner still -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash kit/$RUN_GATES/run-gates.sh"
write_roles absent
rm -rf "$SGWT/kit"

# ==================================================================================================
# ---- the SHELL-WRITE ARM (TOOL-dBoundRoles-7): a role agent's Bash or PowerShell write meets the --
# ---- verdict an Edit or Write of its target meets, and its work order's allowance ----------------
# The plants sed-in-place, py-write, node-write, ps-write, git-apply-file, git-apply-heredoc and
# home-sed read the exported scanner and checkCommand; none-role-shell, allowance-in, allowance-out
# and allowance-absent run the hook over the write gate's fixture, whose conf sets MEMORY_ROOT=mem,
# with a fixture agent transcript. Against a copy of the hook whose checkShellWrites call is cut from
# main, the none-role-shell, allowance-out and throw exit-2 rows exit 0; against the scanner at base,
# every BR7-AC1 to AC3 row naming a target and the home-sed row read none. The exit-0 rows are the
# near-misses and the main loop's controls.
# scan_targets <name> <want> <command> [<cwd> [<tool>]] — scanWriteTargets' answer as `value:why` pairs joined by `;`.
scan_targets() {
  local got
  got=$(node -e 'const t=require(process.argv[1]).scanWriteTargets(process.argv[2],process.argv[3]||"",process.argv[4]||undefined);console.log("["+t.map((x)=>x.value+":"+x.why).join(";")+"]")' "$HOOK" "$3" "${4:-}" "${5:-}" 2>&1)
  if [ "$got" = "[$2]" ]; then echo "ok   $1"; pass=$((pass+1)); else echo "FAIL $1 (read '$got', want '[$2]')"; fail=$((fail+1)); fi
}
scan_targets "BR7-AC1 sed-in-place: sed -i names its file operand" 'a.py:sed -i' "sed -i 's/a/b/' a.py"
scan_targets "BR7-AC1 sed without -i writes nothing" '' "sed 's/a/b/' a.py"
scan_targets "BR7-AC2 py-write: a python -c open in w mode" 'a.py:interpreter write' "python -c \"open('a.py','w').write('x')\""
scan_targets "BR7-AC2 py-write: a python3 - heredoc's Path.write_text" 'b.txt:interpreter write' "python3 - <<'EOF'
from pathlib import Path
Path('b.txt').write_text('x')
EOF"
scan_targets "BR7-AC2 node-write: a node -e writeFileSync" 'c.js:interpreter write' "node -e \"require('fs').writeFileSync('c.js','')\""
scan_targets "BR7-AC2 a read-mode open writes nothing" '' "python -c \"print(open('a.py').read())\""
scan_targets "BR7-AC2 ps-write: PowerShell's [IO.File]::WriteAllText" 'ps.txt:interpreter write' "[IO.File]::WriteAllText('ps.txt', 'x')"
printf 'diff --git a/d.py b/d.py\n--- a/d.py\n+++ b/d.py\n@@ -1 +1 @@\n-a\n+b\n' > "$TMP/sw7.patch"
scan_targets "BR7-AC3 git-apply-file: a patch file's +++ b/ path, the file placed against the cwd" 'd.py:git apply' 'git apply sw7.patch' "$SG_TMP_N"
scan_targets "BR7-AC3 git-apply-heredoc: the same patch in a heredoc" 'd.py:git apply' "git apply <<'EOF'
$(cat "$TMP/sw7.patch")
EOF"
scan_targets "BR7-AC3 git apply --check writes nothing" '' 'git apply --check sw7.patch' "$SG_TMP_N"
# ---- TOOL-dBoundRoles-92: a perl switch that takes a value ends its cluster, and `--` ends the options ----
# ---- alone. Against the walk at base every value row reads a target, and the two script rows after `--` --
# ---- read the script as a file beside it. Then one row per shape the scan names and no row held: with ----
# ---- that alternative of INTERPRETER_WRITES, the `rename to` regex or the perl branch cut, its row reds. -
scan_targets "BR92-AC1 perl -MList::Util is no in-place edit" '' 'perl -MList::Util=sum -ne print x.py'
scan_targets "BR92-AC1 perl -MTime::Piece is no in-place edit" '' 'perl -MTime::Piece -e 1 a.txt'
scan_targets "BR92-AC1 perl -Ilib is no in-place edit" '' 'perl -Ilib -ne print f'
for sg92_c in M m I F C D x V; do
  scan_targets "BR92-AC1 perl -${sg92_c}i: the i is -$sg92_c's value" '' "perl -${sg92_c}i -e 1 x.py"
done
scan_targets "BR92-AC1 perl -pi is in place" 'x.py:perl -i' 'perl -pi -e 1 x.py'
scan_targets "BR92-AC1 a bare -I takes the next word, and the -pi after it is in place" 'x.py:perl -i' 'perl -I lib -pi s/a/b/ x.py'
scan_targets "BR92-AC2 sed -i --: the script is no file" 'out.txt:sed -i' 'sed -i -- s/a/b/ out.txt'
scan_targets "BR92-AC2 perl -pi --: the script is no file" 'out.txt:perl -i' 'perl -pi -- s/a/b/ out.txt'
scan_targets "BR92-AC2 sed -i -e --: the first word after it is a file" 'out.txt:sed -i' 'sed -i -e s/a/b/ -- out.txt'
for sg92_c in a x r+; do
  scan_targets "BR92-AC4 a python -c open in $sg92_c mode" 'a.py:interpreter write' "python -c \"open('a.py','$sg92_c').write('x')\""
done
scan_targets "BR92-AC4 Path.write_bytes" 'b.bin:interpreter write' "python -c \"Path('b.bin').write_bytes(b'x')\""
scan_targets "BR92-AC4 a node -e appendFileSync" 'c.js:interpreter write' "node -e \"require('fs').appendFileSync('c.js','')\""
scan_targets "BR92-AC4 [IO.File]::WriteAllBytes" 'ps.bin:interpreter write' "[IO.File]::WriteAllBytes('ps.bin', \$b)"
scan_targets "BR92-AC4 [IO.File]::AppendAllText" 'ps.txt:interpreter write' "[IO.File]::AppendAllText('ps.txt', 'x')"
scan_targets "BR92-AC4 sed --in-place" 'f:sed -i' 'sed --in-place s/a/b/ f'
scan_targets "BR92-AC4 sed --in-place=<suffix>" 'f:sed -i' 'sed --in-place=.bak s/a/b/ f'
scan_targets "BR92-AC4 perl -i" 'f:perl -i' 'perl -i -pe s/a/b/ f'
scan_targets "BR92-AC4 a patch's rename to line" 'e.py:git apply' "git apply <<'EOF'
diff --git a/d.py b/e.py
similarity index 100%
rename from d.py
rename to e.py
EOF"
# ---- TOOL-dBoundRoles-86: the exact value of each redirect operator, of the target-directory option --
# ---- and of a substitution. Against a REDIRECT that needs a separator before it, as at base, the glued -
# ---- rows read none; with the target-directory loop cut from scanWriteOperands, its rows read `a` -------
scan_targets "BR86 redirect: a glued > after a word" 'f:redirect' 'echo a>f'
scan_targets "BR86 redirect: a glued >> after a word" 'f:redirect' 'echo a>>f'
scan_targets "BR86 redirect: a digit run ending a word is no descriptor" 'f:redirect' 'echo a2>f'
scan_targets "BR86 redirect: n>" 'f:redirect' 'x 2>f'
scan_targets "BR86 redirect: n>> spaced" 'f:redirect' 'x 2>> f'
scan_targets "BR86 redirect: {v}>" 'f:redirect' 'x {v}>f'
scan_targets "BR86 redirect: >|" 'f:redirect' 'x >|f'
scan_targets "BR86 redirect: &>" 'f:redirect' 'x &>f'
scan_targets "BR86 redirect: &>>" 'f:redirect' 'x &>>f'
scan_targets "BR86 redirect: <>" 'f:redirect' 'x <>f'
scan_targets "BR86 redirect: >&f" 'f:redirect' 'x >&f'
scan_targets "BR86 redirect: >& f" 'f:redirect' 'x >& f'
scan_targets "BR86 redirect: PowerShell's *> takes the star" 'f:redirect;d:mkdir' 'mkdir d *>f' '' PowerShell
scan_targets "BR86 redirect: two on one word" 'f:redirect;g:redirect' 'x >f>g'
scan_targets "BR86 redirect: the word past a line continuation" 'f:redirect' 'x > \
 f'
scan_targets "BR86 redirect: a -c body's" 'f:redirect' "bash -c 'echo x > f'"
scan_targets "BR86 redirect: a quoted arrow of a -c body is none" '' 'bash -c "echo \"see > b\""'
scan_targets "BR86 redirect: duplications and closes are none" '' 'x 2>&1 3>&- 4<&5 >& 2'
scan_targets "BR86 redirect: input redirects and a here-string are none" '' 'x <f <<<g'
scan_targets "BR86 redirect: process substitutions are none" '' 'tee >(cat) <(y)'
scan_targets "BR86 target directory: -t <dir>" 'd:cp destination' 'cp -t d a'
scan_targets "BR86 target directory: a cluster ending in t" 'd:mv destination' 'mv -vt d a'
scan_targets "BR86 target directory: -t<dir>" 'd:install destination' 'install -td a'
scan_targets "BR86 target directory: --target-directory <dir>" 'd:cp destination' 'cp --target-directory d a'
scan_targets "BR86 target directory: --target-directory=<dir>" 'd:cp destination' 'cp --target-directory=d a'
scan_targets "BR86 target directory: rsync's -t is none" 'd:rsync destination' 'rsync -t a d'
scan_targets "BR86 substitution: an operand after one is read" 'd:cp destination' 'cp $(echo a) d'
# ---- TOOL-dBoundRoles-93: a PowerShell block. Against the scan at base a spaced block reads its brace and a --
# ---- glued one reads nothing or keeps it; with the block made a separator, Set-Content loses its operand; ----
# ---- with the `$`, the `@` or the backtick step cut from scanScriptBlocks, that row's operand splits. Then ---
# ---- the -c body's escaped quote, red where readWordText keeps the backslash, and the parts of the -----------
# ---- PowerShell reading, each red under its own cut: the block comment, the copy `>&1`, the open quote. ------
scan_targets "BR93-AC1 block: a spaced sed -i" 'q:sed -i' '{ sed -i s/a/b/ q }' '' PowerShell
scan_targets "BR93-AC1 block: an if's perl -pi" 'q:perl -i' 'if ($c) { perl -pi -e s/a/b/ q }' '' PowerShell
scan_targets "BR93-AC1 block: a glued sed -i" 'q:sed -i' '{sed -i s/a/b/ q}' '' PowerShell
scan_targets "BR93-AC1 block: a spaced cp" 'q:cp destination' '{ cp a q }' '' PowerShell
scan_targets "BR93-AC1 block: a glued cp" 'q:cp destination' '{cp a q}' '' PowerShell
scan_targets "BR93-AC1 block: a glued redirect" 'q:redirect' '{echo a >q}' '' PowerShell
scan_targets "BR93-AC1 block: an operand after one is read" 'q:Set-Content' 'Set-Content -Value {a} q' '' PowerShell
scan_targets "BR93-AC1 no block: a braced variable" '${d}/x:cp destination' 'cp a ${d}/x' '' PowerShell
scan_targets "BR93-AC1 no block: a hash literal" '@{}:cp destination' 'cp a @{}' '' PowerShell
scan_targets "BR93-AC1 no block: a stash name" 'stash@{0}:cp destination' 'cp a stash@{0}' '' PowerShell
scan_targets "BR93-AC1 no block: braces behind backticks" '`{0`}:cp destination' 'cp a `{0`}' '' PowerShell
scan_targets "BR93-AC7 a -c body's escaped quotes: an in-place operand" 'q.py:sed -i' 'bash -c "sed -i s/a/b/ \"q.py\""'
scan_targets "BR93-AC7 a -c body's escaped quotes: a redirect's word" 'q r:redirect' 'bash -c "echo x > \"q r\""'
scan_targets "BR93-AC8 PowerShell: a block comment over lines holds no redirect" '' '<# x
y > f
#> ls' '' PowerShell
scan_targets "BR93-AC8 PowerShell: a command after a block comment" 'q:touch' '<# c #> touch q' '' PowerShell
scan_targets "BR93-AC8 PowerShell: *>&1 is a copy" 'd:mkdir' 'mkdir d *>&1' '' PowerShell
scan_targets "BR93-AC8 no tool: a quote left open takes the rest" 'C:\x\:cp destination' 'cp a "C:\x\"'
# ---- the shell-read scan (TOOL-dFurnishedOrders-14 AC2) ----
# scan_reads <name> <want> <command> — scanShellReads' answer over a file of nine lines, `<file> <lo>-<hi>` or `none`.
# RED, owed at the close: scanShellReads reading the first entry of a command of several, under which the pipe, list and
# redirect rows read a range. The last eight rows are no read, so each runs.
scan_reads() {
  local got
  got=$(node -e 'const r=require(process.argv[1]).scanShellReads(process.argv[2]);console.log(r?r.file+" "+r.span(9).join("-"):"none")' "$HOOK" "$3" 2>&1)
  if [ "$got" = "$2" ]; then echo "ok   $1"; pass=$((pass+1)); else echo "FAIL $1 (read '$got', want '$2')"; fail=$((fail+1)); fi
}
scan_reads "FO14-AC2 cat" 'a.txt 1-9' "cat a.txt"
scan_reads "FO14-AC2 head -n" 'a.txt 1-4' "head -n 4 a.txt"
scan_reads "FO14-AC2 head with no count" 'a.txt 1-9' "head a.txt"
scan_reads "FO14-AC2 tail -n" 'a.txt 8-9' "tail -n 2 a.txt"
scan_reads "FO14-AC2 tail -n +k" 'a.txt 7-9' "tail -n +7 a.txt"
scan_reads "FO14-AC2 sed -n one range" 'a.txt 5-7' "sed -n '5,7p' a.txt"
scan_reads "FO14-AC2 grep over one file" 'a.txt 1-9' "grep x a.txt"
scan_reads "FO14-AC2 a bash -c body" 'a.txt 1-9' "bash -c 'cat a.txt'"
scan_reads "FO14-AC2 a pipe is no read" 'none' "cat a.txt | grep x"
scan_reads "FO14-AC2 a list is no read" 'none' "cat a.txt; cat b.txt"
scan_reads "FO14-AC2 sed -i is a write, never a read" 'none' "sed -i 's/x/y/' a.txt"
scan_reads "FO14-AC2 two files are no read" 'none' "cat a.txt b.txt"
scan_reads "FO14-AC2 an option outside the table is no read" 'none' "grep -n x a.txt"
scan_reads "FO14-AC2 a redirected output is no read" 'none' "cat a.txt > b.txt"
scan_reads "FO14-AC2 a command that moves its directory is no read" 'none' "env -C sub cat a.txt"
scan_reads "FO14-AC2 a program outside the table is no read" 'none' "awk 1 a.txt"
sg7_k=$(HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" TMPDIR= \
  node -e 'console.log(require(process.argv[1]).checkCommand(process.argv[2],process.env).bad.map((b)=>b.kind+":"+b.why).join(";"))' "$HOOK" "sed -i 's/a/b/' ~/x" 2>&1)
[ "$sg7_k" = 'home:sed -i' ] && { echo "ok   BR7-AC8 home-sed: checkCommand reads sed -i on ~/x as a home finding"; pass=$((pass+1)); } \
  || { echo "FAIL BR7-AC8 home-sed: checkCommand read '$sg7_k', want 'home:sed -i'"; fail=$((fail+1)); }
# write_sw7_transcript <allowance body> — the fixture agent transcript: sw7sess.jsonl names the
# session, and the agent a7's record, its prompt a work order's marker and ## Task, lies under it.
SG7_TP="$SG_TMP_N/sw7sess.jsonl"
write_sw7_transcript() {
  "$TESTPY" -c 'import json,os,sys
d=os.path.join(sys.argv[1],"subagents"); os.makedirs(d,exist_ok=True)
p="<!-- gov:handoff role=gov-spec-writer build=bxFix unit=TOOL-xFix-20 path=mem/builds/bxFix/prompts/p.md -->\n\n## Task\n\n### allowance\n\n"+sys.argv[2]+"\n\n### return\n\nnone\n"
open(os.path.join(d,"agent-a7.jsonl"),"w",encoding="utf-8",newline="\n").write(json.dumps({"type":"user","message":{"role":"user","content":p}})+"\n")' "$SG_TMP_N/sw7sess" "$1"
}
# run_shell_write <name> <want_exit> <stderr-expect> <agent_type|-> <command> [<field>=<value> ...] —
# a Bash payload from the linked worktree, fields joining its top level; graded as run_card grades.
# SG7_PRELOAD, when set, is a script node preloads into the hook, and SG7_PROJECT its CLAUDE_PROJECT_DIR.
run_shell_write() {
  local name=$1 want=$2 expect=$3 type=$4 cmd=$5; shift 5
  local payload got
  payload=$("$TESTPY" -c 'import json,sys; d={"tool_name":"Bash","tool_input":{"command":sys.argv[2]},"cwd":sys.argv[3]}
if sys.argv[1] != "-": d["agent_type"]=sys.argv[1]
d.update(kv.split("=",1) for kv in sys.argv[4:]); print(json.dumps(d))' "$type" "$cmd" "$SG_CWD_WT" "$@")
  case "$payload" in *'"command"'*) ;; *) echo "FAIL $name (the payload builder produced nothing)"; fail=$((fail+1)); return;; esac
  printf '%s' "$payload" | env -u CLAUDE_PROJECT_DIR ${SG7_PROJECT:+CLAUDE_PROJECT_DIR="$SG7_PROJECT"} HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" TMPDIR= \
    node ${SG7_PRELOAD:+-r "$SG7_PRELOAD"} "$HOOK" >/dev/null 2>"$TMP/err"
  got=$?
  check_stderr "$name" "$want" "$got" "$expect"
}
write_class_roles with
run_shell_write "BR7-AC4 none-role-shell: gov-researcher's sed -i at the fixture root -> deny naming the target, sed -i and the driver" 2 "any;;/a.py;;sed -i;;whose writes is none;;the remedy is the driver's" gov-researcher "sed -i 's/a/b/' a.py" session_id=sgtest-o1 agent_id=a7
run_shell_write "BR7-AC4 gov-researcher's sed with no -i -> allow, stderr EMPTY" 0 empty gov-researcher "sed 's/a/b/' a.py" session_id=sgtest-o1 agent_id=a7
run_shell_write "BR7-AC7 the main loop's sed -i at the fixture root -> allow, stderr EMPTY" 0 empty - "sed -i 's/a/b/' a.py" session_id=sgtest-o1
write_sw7_transcript '- mem/builds/bxFix/spec/'
run_shell_write "BR7-AC5 allowance-in: gov-spec-writer redirects under its allowance -> allow, stderr EMPTY" 0 empty gov-spec-writer 'echo x > mem/builds/bxFix/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
run_shell_write "BR7-AC5 allowance-out: gov-spec-writer redirects under another build's spec/ -> deny naming the allowance and the work order" 2 "any;;outside the allowance;;mem/builds/bxFix/spec/;;agent-a7.jsonl;;gov:handoff;;the remedy is the driver's" gov-spec-writer 'echo x > mem/builds/other/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
write_sw7_transcript 'none'
run_shell_write "BR7-AC5 a none allowance: the same write under mem/builds/bxFix/spec/ -> deny naming none" 2 "any;;outside the allowance;;none, which admits no repository write" gov-spec-writer 'echo x > mem/builds/bxFix/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
run_shell_write "BR7-AC6 allowance-absent: no transcript_path -> allow, one witness naming allowance not located" 0 "one;;allowance not located" gov-spec-writer 'echo x > mem/builds/other/spec/sw7.md' session_id=sgtest-o1 agent_id=a7
# TOOL-aCountedHours-25 AC7 — write_sw7_pointer <allowance body> <lead>: a prompt file in the payload's checkout holding the
# work order, and a transcript whose prompt is <lead>, the file's marker and the pointer line, so the allowance is the
# file's. `edit` widens the block in the file after the spawn, `gone` removes the file. Against the reader at base each
# deny row is admitted with the not-located witness; with the digest compare cut out the edited row is admitted.
# Three more arguments, each optional (TOOL-aCountedHours-29): the marker's role, gov-spec-writer by default, the line
# ending after the marker in the prompt, LF by default, and the prompt file, SG7_PF by default, its path from `mem/` on.
SG7_PF="$SG_CWD_WT/mem/builds/bxFix/prompts/sw7-pointer.md"
write_sw7_pointer() {
  local eol=${4:-}; [ -n "$eol" ] || eol=$'\n'
  "$TESTPY" -c 'import hashlib,json,os,sys
d=os.path.join(sys.argv[1],"subagents"); os.makedirs(d,exist_ok=True); os.makedirs(os.path.dirname(sys.argv[4]),exist_ok=True)
rel="mem/"+sys.argv[4].rsplit("/mem/",1)[1]
task="## Task\n\n### allowance\n\n"+sys.argv[2]+"\n\n### return\n\nnone\n"
m="<!-- gov:handoff role=%s build=bxFix unit=TOOL-xFix-20 path=%s role-sha=0123456789ab task-sha=%s -->" % (sys.argv[5],rel,hashlib.sha256(task.encode()).hexdigest()[:12])
open(sys.argv[4],"w",encoding="utf-8",newline="\n").write("# a handoff\n\n"+m+"\n\n## Role\n\nYou write.\n\n"+task)
p=sys.argv[3]+m+sys.argv[6]+"Your task is in "+rel+", from line 9, its \"## Task\" line, to the end of the file. Read all of it, in as many reads as it takes, before you act.\n"
open(os.path.join(d,"agent-a7.jsonl"),"w",encoding="utf-8",newline="\n").write(json.dumps({"type":"user","message":{"role":"user","content":p}})+"\n")' "$SG_TMP_N/sw7sess" "$1" "$2" "${5:-$SG7_PF}" "${3:-gov-spec-writer}" "$eol"
}
write_sw7_pointer '- mem/builds/bxFix/spec/' ''
run_shell_write "CH25-AC7 a pointer prompt: a write under the allowance of its prompt file -> allow, stderr EMPTY" 0 empty gov-spec-writer 'echo x > mem/builds/bxFix/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
run_shell_write "CH25-AC7 ...and a write outside it -> deny naming the allowance and the prompt file" 2 "any;;outside the allowance;;mem/builds/bxFix/spec/;;prompts/sw7-pointer.md;;gov:handoff" gov-spec-writer 'echo x > mem/builds/other/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
write_sw7_pointer '- mem/builds/bxFix/spec/' $'\n\n'
run_shell_write "CH25-AC7 ...and so under blank lines the spawn guard trims -> deny naming the allowance" 2 "any;;outside the allowance;;prompts/sw7-pointer.md" gov-spec-writer 'echo x > mem/builds/other/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
sed 's|^- mem/builds/bxFix/spec/$|&\n- mem/|' "$SG7_PF" > "$TMP/sw7-pointer.edit" && cp "$TMP/sw7-pointer.edit" "$SG7_PF"
run_shell_write "CH25-AC7 ...its file's allowance widened after the spawn -> deny naming the path and the digest it lacks" 2 "any;;prompts/sw7-pointer.md, and no file there holds a ## Task section hashing to" gov-spec-writer 'echo x > mem/builds/other/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
rm -f "$SG7_PF"
run_shell_write "CH25-AC7 ...its file gone -> deny naming the path and the digest" 2 "any;;prompts/sw7-pointer.md, and no file there holds a ## Task section hashing to" gov-spec-writer 'echo x > mem/builds/bxFix/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
# ---- TOOL-aCountedHours-29 AC5: the marker line ends as the spawn guard ends it, and one marker with no ----
# ---- `## Task` line fails closed wherever it stands. Against the reader at base the CR CR LF row and the -----
# ---- second-line row are each admitted with the not-located witness. -----------------------------------------
sg29_n=0
for sg29_eol in $'\r\n' $'\r\r\n'; do
  sg29_n=$((sg29_n+1))
  write_sw7_pointer '- mem/builds/bxFix/spec/' '' '' "$sg29_eol"
  run_shell_write "CH29-AC5 the marker line ends in $sg29_n CR and an LF, a write outside the allowance -> deny naming it" 2 "any;;outside the allowance;;prompts/sw7-pointer.md" gov-spec-writer 'echo x > mem/builds/other/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
done
write_sw7_pointer '- mem/builds/bxFix/spec/' $'a line first\n'
rm -f "$SG7_PF"
run_shell_write "CH29-AC5 the marker on line two, its file gone -> deny naming the path and the digest" 2 "any;;prompts/sw7-pointer.md, and no file there holds a ## Task section hashing to" gov-spec-writer 'echo x > mem/builds/bxFix/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
# ---- TOOL-aCountedHours-29 AC6: the prompt file read through CLAUDE_PROJECT_DIR, the primary checkout, while the
# ---- cwd is the linked one. With data.cwd alone read, the first row is refused; with a read that stops at the
# ---- first file found, the second, whose project copy carries another allowance and so another task-sha, is. ---
SG7_PROJECT="$SG_CWD_FIX"
write_sw7_pointer '- mem/builds/bxFix/spec/' '' '' '' "$SG7_PROJECT/mem/builds/bxFix/prompts/sw7-pointer.md"
run_shell_write "CH29-AC6 the prompt file under the project checkout alone -> allow, stderr EMPTY" 0 empty gov-spec-writer 'echo x > mem/builds/bxFix/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
write_sw7_pointer '- mem/' '' '' '' "$SG7_PROJECT/mem/builds/bxFix/prompts/sw7-pointer.md"
write_sw7_pointer '- mem/builds/bxFix/spec/' ''
run_shell_write "CH29-AC6 the project's copy hashes to another task-sha, the cwd holds the marker's -> allow, stderr EMPTY" 0 empty gov-spec-writer 'echo x > mem/builds/bxFix/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
unset SG7_PROJECT
rm -rf "$SGFIX/mem"
# ---- TOOL-aCountedHours-29 AC1 AC2: a prompt writer runs `frame` on the work order its own transcript opens with,
# ---- and never `render`. The role-gate index stands here, since the class index names no gate manifest and the G1
# ---- witness would fill stderr. Against a checkFrameOrder returning null the frame deny rows exit 0, against a
# ---- check of the first call alone the two-call row does, and with the verb `render` dropped its row does. --------
write_gate_manifest kit/gate-legs.json
sg29_own=mem/builds/bxFix/prompts/sw7-pointer.md sg29_other=mem/builds/bxFix/prompts/sw7-other.md
write_sw7_pointer '- mem/builds/other/spec/' '' gov-prompt-writer '' "$SG_CWD_WT/$sg29_other"
write_sw7_pointer '- mem/builds/bxFix/spec/' '' gov-prompt-writer
sg29_frame="python $sg26_handoff frame"
# run_writer <name> <want_exit> <stderr-expect> <command> [<field>=<value> ...] — run_shell_write as the prompt writer a7
run_writer() { run_shell_write "$1" "$2" "$3" gov-prompt-writer "$4" agent_id=a7 "transcript_path=$SG7_TP" "${@:5}"; }
run_writer "CH29-AC1 its own work order -> allow, stderr EMPTY" 0 empty "$sg29_frame $sg29_own"
run_writer "CH29-AC1 its own, spelled absolute -> allow, stderr EMPTY" 0 empty "$sg29_frame \"$SG_CWD_WT/$sg29_own\""
run_writer "CH29-AC1 its own, in a substitution -> allow, stderr EMPTY" 0 empty "out=\$($sg29_frame $sg29_own)"
run_writer "CH29-AC1 its own, in a bash -c body -> allow, stderr EMPTY" 0 empty "bash -c '$sg29_frame $sg29_own'"
run_writer "CH29-AC1 its own, assigned in PowerShell -> allow, stderr EMPTY" 0 empty "\$o = $sg29_frame $sg29_own" tool_name=PowerShell
run_writer "CH29-AC1 another prompt writer's valid work order -> deny naming its own" 2 "any;;its own work order is $sg29_own;;rule — frame-caller" "$sg29_frame $sg29_other"
run_writer "CH29-AC1 its own, then another's -> deny naming its own" 2 "any;;its own work order is $sg29_own" "$sg29_frame $sg29_own && $sg29_frame $sg29_other"
run_writer "CH29-AC1 no file word -> deny" 2 "any;;the command names no work order" "$sg29_frame"
run_writer "CH29-AC1 no transcript -> deny" 2 "any;;its own work order is not known" "$sg29_frame $sg29_own" transcript_path=
run_writer "CH29-AC2 handoff.py render --framed-by -> deny" 2 "any;;never runs render;;rule — frame-caller" "python $sg26_handoff render --role gov-builder --framed-by a7"
run_writer "CH29-AC2 handoff.py check -> allow, stderr EMPTY" 0 empty "python $sg26_handoff check $sg29_own"
run_writer "CH29-AC2 handoff.py facts -> allow, stderr EMPTY" 0 empty "python $sg26_handoff facts --build bxFix"
sed 's/ task-sha=[0-9a-f]* / task-sha=ba9876543210 /' "$SG7_PF" > "$TMP/sw7-pointer.edit" && cp "$TMP/sw7-pointer.edit" "$SG7_PF"
run_writer "CH29-AC1 its own file rendered again after the spawn -> deny" 2 "any;;rendered again after the spawn" "$sg29_frame $sg29_own"
rm -f "$SG7_PF" "$SG_CWD_WT/$sg29_other"
# ---- TOOL-aCountedHours-31 AC5: a framing whose text holds an apostrophe, a double quote, a `#` and a render call,
# ---- on a heredoc and on a here-string. With either rule cut from buildLexedView its rows exit 2. ----------------
write_sw7_pointer '- mem/builds/bxFix/spec/' '' gov-prompt-writer
sg31_text="the builder's 1\" job # then${sg31_nl}python $sg26_handoff render --role gov-builder"
run_writer "CH31-AC5 its own, the framing on a heredoc -> allow, stderr EMPTY" 0 empty "$sg29_frame $sg29_own <<'EOF'$sg31_nl$sg31_text${sg31_nl}EOF"
run_writer "CH31-AC5 its own, the framing piped from a here-string -> allow, stderr EMPTY" 0 empty "@'$sg31_nl$sg31_text$sg31_nl'@ | $sg29_frame $sg29_own" tool_name=PowerShell
run_writer "CH31-AC5 its own, the framing in a variable -> allow, stderr EMPTY" 0 empty "\$f = @'$sg31_nl$sg31_text$sg31_nl'@$sg31_nl\$f | $sg29_frame $sg29_own" tool_name=PowerShell
# ---- TOOL-aCountedHours-31 AC7: the refusals of checkFrameOrder no row reached. Each row reds with its own -------
# ---- condition cut: no root, the read's catch, the role, the first line, and `marks.length`, in that order. ------
run_writer "CH31-AC7 a cwd in no checkout -> deny" 2 "any;;no checkout root was found" "$sg29_frame $sg29_own" "cwd=$SG_NOREPO"
rm -f "$SG7_PF"
run_writer "CH31-AC7 its own work order removed -> deny" 2 "any;;cannot be read under" "$sg29_frame $sg29_own"
write_sw7_pointer '- mem/builds/bxFix/spec/' ''
run_writer "CH31-AC7 a marker of another role -> deny" 2 "any;;does not open with the one marker" "$sg29_frame $sg29_own"
write_sw7_pointer '- mem/builds/bxFix/spec/' $'a line first\n' gov-prompt-writer
run_writer "CH31-AC7 a line before the marker -> deny" 2 "any;;does not open with the one marker" "$sg29_frame $sg29_own"
write_sw7_pointer '- mem/builds/bxFix/spec/' '' gov-prompt-writer $'\n<!-- gov:handoff role=gov-builder build=bxFix unit=TOOL-xFix-20 path=mem/x.md role-sha=0123456789ab task-sha=0123456789ab -->\n'
run_writer "CH31-AC7 a second marker on a later line -> deny" 2 "any;;does not open with the one marker" "$sg29_frame $sg29_own"
rm -f "$SG7_PF"
# ---- TOOL-aCountedHours-29 AC7: a throw in the frame check refuses every caller through main's catch. The stub makes
# ---- Array.prototype.map, which the walk calls, throw only below checkFrameCaller, since the refusal's own
# ---- rendering calls it too. With that catch setting null the row exits 0. -------------------------------------
printf '%s\n' 'const real = Array.prototype.map; Array.prototype.map = function (...a) { if (new Error().stack.includes("checkFrameCaller")) throw new Error("stub: map throws"); return real.apply(this, a) }' > "$TMP/sg29throw.js"
SG7_PRELOAD="$SG_TMP_N/sg29throw.js"
run_shell_write "CH29-AC7 a throw in the frame check, the main loop -> deny naming the throw" 2 "any;;the check threw: stub: map throws;;rule — frame-caller" - "$sg26_frame"
unset SG7_PRELOAD
write_class_roles with
# TOOL-dBoundRoles-43 AC35 AC39 — write_sw7_prompt <task body> [truncate] [pad bytes]: the same transcript, its
# `## Task` body given whole, the prompt padded to the given byte count with a `### spec` block before it, and
# the first record cut mid-JSON with `truncate`. `allowance-shadowed`: a handed block whose fence quotes a wider
# `### allowance` ahead of the authored one, the narrower authored block governs; a second authored block
# outside every fence denies naming the count. A 300 KB first record with its allowance at its end narrows the
# write; that record cut mid-JSON denies the typed agent rather than fall back to the class verdict. Against a
# first-match reader the shadowed write-in row admits nothing and the two-block row admits; against the 256 KiB
# head read the large row reads no record and the cut row admits on the class verdict.
write_sw7_prompt() {
  "$TESTPY" -c 'import json,os,sys
d=os.path.join(sys.argv[1],"subagents"); os.makedirs(d,exist_ok=True)
pad=int(sys.argv[4] or 0); head="<!-- gov:handoff role=gov-spec-writer build=bxFix unit=TOOL-xFix-20 path=mem/builds/bxFix/prompts/p.md -->\n\n## Task\n\n"
filler="### spec\n\n"+"x"*max(0,pad-len(head)-len(sys.argv[2]))+"\n\n" if pad else ""
rec=json.dumps({"type":"user","message":{"role":"user","content":head+filler+sys.argv[2]+"\n\n### return\n\nnone\n"}})
rec=rec[:len(rec)//2] if sys.argv[3]=="truncate" else rec
open(os.path.join(d,"agent-a7.jsonl"),"w",encoding="utf-8",newline="\n").write(rec+"\n")' "$SG_TMP_N/sw7sess" "$1" "${2:-}" "${3:-}"
}
sw7_fence='```'
write_sw7_prompt "### spec

$sw7_fence
### allowance

- mem/
$sw7_fence

### allowance

- mem/builds/bxFix/spec/"
run_shell_write "BR43-AC35 allowance-shadowed: a wider fenced block ahead of the authored one, a write outside the authored -> deny" 2 "any;;outside the allowance;;mem/builds/bxFix/spec/" gov-spec-writer 'echo x > mem/builds/other/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
run_shell_write "BR43-AC35 allowance-shadowed: ...and a write under the authored block -> allow, stderr EMPTY" 0 empty gov-spec-writer 'echo x > mem/builds/bxFix/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
write_sw7_prompt "### allowance

- mem/

### allowance

- mem/builds/bxFix/spec/"
run_shell_write "BR43-AC35 two allowance headings outside every fence -> deny naming the count" 2 "any;;carries 2 ### allowance headings" gov-spec-writer 'echo x > mem/builds/bxFix/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
write_sw7_prompt "### allowance

- mem/builds/bxFix/spec/" "" 300000
run_shell_write "BR43-AC39 a 300 KB first record, its allowance at its end, a write outside it -> deny naming the allowance" 2 "any;;outside the allowance;;mem/builds/bxFix/spec/" gov-spec-writer 'echo x > mem/builds/other/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
write_sw7_prompt "### allowance

- mem/builds/bxFix/spec/" truncate 300000
run_shell_write "BR43-AC39 ...that record cut mid-JSON -> deny for the typed agent, naming the record that does not parse" 2 "any;;does not parse" gov-spec-writer 'echo x > mem/builds/bxFix/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
# ---- TOOL-dBoundRoles-92 AC3: the harness-run transcript folder and the first record's bound. With the ----
# ---- run-folder candidates cut the first row admits with the not-located witness; with the over-bound ----
# ---- deny cut the second, whose target its allowance holds, admits. ---------------------------------------
write_sw7_transcript '- mem/builds/bxFix/spec/'
mkdir -p "$TMP/sw7sess/subagents/workflows/wf_x"
mv "$TMP/sw7sess/subagents/agent-a7.jsonl" "$TMP/sw7sess/subagents/workflows/wf_x/agent-a8.jsonl"
run_shell_write "BR92-AC3 a transcript under subagents/workflows/wf_x/, a write outside its allowance -> deny naming the allowance" 2 "any;;outside the allowance;;mem/builds/bxFix/spec/;;workflows/wf_x/agent-a8.jsonl" gov-spec-writer 'echo x > mem/builds/other/spec/sw7.md' session_id=sgtest-o1 agent_id=a8 "transcript_path=$SG7_TP"
write_sw7_prompt "### allowance

- mem/builds/bxFix/spec/" "" $((8 * 1024 * 1024 + 1))
run_shell_write "BR92-AC3 a first record past the bound -> deny naming the bound" 2 "any;;runs past $((8 * 1024 * 1024)) bytes" gov-spec-writer 'echo x > mem/builds/bxFix/spec/sw7.md' session_id=sgtest-o1 agent_id=a7 "transcript_path=$SG7_TP"
write_sw7_transcript '- mem/builds/bxFix/spec/'
# AC7: a throw inside the arm refuses a role agent through main's catch and never the main loop. The
# preloaded stub makes fs.existsSync throw on the arm's own target alone, the first path the arm's placing
# walk probes on this command. Every other path resolves, so the message loader's kit walk still finds
# render-message.js and the refusal is the arm's own text, never the loader's stand-in.
printf '%s\n' 'const fs = require("fs"); const real = fs.existsSync; fs.existsSync = function (f) { if (String(f).endsWith("a.py")) throw new Error("stub: existsSync throws"); return real(f) }' > "$TMP/sw7throw.js"
SG7_PRELOAD="$SG_TMP_N/sw7throw.js"
run_shell_write "BR7-AC7 a throw in the arm, gov-builder -> deny naming the shell-write arm" 2 "any;;the shell-write arm threw" gov-builder "sed -i 's/a/b/' a.py" session_id=sgtest-o1 agent_id=a7
run_shell_write "BR7-AC7 a throw in the arm, the main loop -> allow, stderr EMPTY" 0 empty - "sed -i 's/a/b/' a.py" session_id=sgtest-o1
unset SG7_PRELOAD
# check_program_rows <label> <file> — count a node program's printed `ok ` and `FAIL ` rows; its last line is
# `rows <count>`, and a program that printed none, or a line of another shape, fails.
check_program_rows() {
  local l rows=0
  while IFS= read -r l; do
    case $l in
      ok\ *) echo "$l"; pass=$((pass+1)) ;;
      rows\ *) rows=${l#rows } ;;
      FAIL\ *) echo "$l"; fail=$((fail+1)) ;;
      *) echo "FAIL $1 printed: $l"; fail=$((fail+1)) ;;
    esac
  done < "$2"
  [ "$rows" -gt 0 ] || { echo "FAIL $1 printed no row count"; fail=$((fail+1)); }
}
# ---- TOOL-dBoundRoles-86: the spelling family. One node program calls checkShellWrites over the write --
# ---- gate's fixture: each row is a verdict, a role, a tool and a spelling whose @ is the target, run at --
# ---- a path of the fixture outside the role's class, and at a path in no repository, which is null under -
# ---- any row. A `deny` row refuses the first naming it; an `admit` row admits both. -
# ---- A new spelling is one row here and owes both runs. Against the scanner at base every spelling of ---
# ---- the closing review's B1 fails its deny run or its admit run, but the backslash-continued cp, which -
# ---- base reads and a walk ended at any newline loses, and the quoted arrow, the near-miss. --------------
# ---- TOOL-dBoundRoles-93's rows red one part each: the write-inside rows with the recursive push of -------
# ---- scanCommandHeads cut, `cp $(echo $(echo a)) @` with the pop of scanSubstitutions cut, the arithmetic --
# ---- row with the `$((` bounds made a plain body's, the sudo, xargs and git mv rows with a head-only test in
# ---- scanWriteOperands, the grep rows with a dequoted compare, and the two PowerShell rows with the ---------
# ---- backslash rule of buildCommandView and the `tool: undefined` of a -c body cut. ------------------------
scan_shell_spellings() {
  cat > "$TMP/sw86.js" <<'SW86'
const [hook, top, product, outside] = process.argv.slice(2)
const g = require(hook)
const rows = [
  ['deny', 'gov-spec-writer', 'Bash', 'cp a @'],
  ['deny', 'gov-spec-writer', 'Bash', 'cp a @ 2>/dev/null'],
  ['deny', 'gov-spec-writer', 'Bash', 'cp a @ 2>&1'],
  ['deny', 'gov-spec-writer', 'Bash', 'cp a @\necho hi'],
  ['deny', 'gov-spec-writer', 'Bash', 'cp a \\\n @'],
  ['deny', 'gov-spec-writer', 'Bash', 'cp a @ # note'],
  ['deny', 'gov-spec-writer', 'Bash', 'cp a 2>&1 @'],
  ['deny', 'gov-spec-writer', 'Bash', 'cp a >|/dev/null @'],
  ['deny', 'gov-spec-writer', 'Bash', 'cp $(echo a) @'],
  ['deny', 'gov-spec-writer', 'Bash', 'cp -t @ a'],
  ['deny', 'gov-spec-writer', 'Bash', 'if cp a @; then :; fi'],
  ['deny', 'gov-spec-writer', 'PowerShell', 'cp a `\n @'],
  ['deny', 'gov-researcher', 'Bash', 'cp a.py @ 2>/dev/null'],
  ['deny', 'gov-researcher', 'Bash', 'cp a.py @\ngrep x b'],
  ['deny', 'gov-researcher', 'Bash', 'mkdir -p @ 2>/dev/null'],
  ['deny', 'gov-researcher', 'Bash', 'mkdir -p @\ngit status'],
  ['deny', 'gov-researcher', 'Bash', 'echo a>@'],
  ['deny', 'gov-researcher', 'Bash', 'cat>@'],
  ['deny', 'gov-researcher', 'Bash', 'echo x >|@'],
  ['deny', 'gov-researcher', 'Bash', 'echo x &>>@'],
  ['deny', 'gov-researcher', 'Bash', 'echo x >&@'],
  ['deny', 'gov-researcher', 'Bash', 'echo a=>@'],
  ['deny', 'gov-researcher', 'Bash', 'echo -> @'],
  ['deny', 'gov-researcher', 'Bash', 'echo [[ a > @ ]]'],
  ['deny', 'gov-researcher', 'Bash', '[[ a > b ]] && echo x > @'],
  ['deny', 'gov-researcher', 'Bash', '((echo x) > @; (true))'],
  ['deny', 'gov-researcher', 'PowerShell', '((echo x > @))'],
  ['deny', 'gov-researcher', 'PowerShell', 'x *>@'],
  ['deny', 'gov-researcher', 'Bash', 'x=$(touch @)'],
  ['deny', 'gov-researcher', 'Bash', 'echo $(echo x > @)'],
  ['deny', 'gov-researcher', 'Bash', 'cat <(touch @)'],
  ['deny', 'gov-researcher', 'Bash', '$(echo $(touch @))'],
  ['deny', 'gov-researcher', 'Bash', 'cp $(echo $(echo a)) @'],
  ['deny', 'gov-researcher', 'Bash', 'sudo cp a @'],
  ['deny', 'gov-researcher', 'Bash', 'xargs touch @'],
  ['deny', 'gov-researcher', 'Bash', 'git mv a @'],
  ['deny', 'gov-researcher', 'PowerShell', 'ls "C:\\x\\"; touch @'],
  ['deny', 'gov-researcher', 'PowerShell', `bash -c 'echo "a\\"b"; touch @'`],
  ['admit', 'gov-researcher', 'Bash', 'echo "a->@"'],
  ['admit', 'gov-researcher', 'Bash', 'echo a \\> @'],
  ['admit', 'gov-researcher', 'Bash', '[[ a > @ ]]'],
  ['admit', 'gov-researcher', 'Bash', 'if [[ a > @ ]]; then :; fi'],
  ['admit', 'gov-researcher', 'Bash', '(( a > @ ))'],
  ['admit', 'gov-researcher', 'Bash', 'ls 2>&1 # a > @'],
  ['admit', 'gov-researcher', 'Bash', 'echo $(( 3>2 ))'],
  ['admit', 'gov-researcher', 'Bash', "grep -n 'install' @"],
  ['admit', 'gov-researcher', 'Bash', 'grep -n "install" @'],
]
const run = (cmd, type, tool) => g.checkShellWrites(cmd, { tool_name: tool, cwd: top, agent_type: type, session_id: 'sgtest-o1' }, {})
for (const [verdict, role, tool, spelling] of rows) {
  // outside the role's class: a product path for the spec role; for the none role a path no card is read for
  const inside = role === 'gov-spec-writer' ? product : 'sw86.py'
  for (const [where, target] of [['a path outside its class', inside], ['a path in no repository', outside]]) {
    let got
    try { got = run(spelling.split('@').join(target), role, tool) } catch (e) { got = { threw: String(e) } }
    const want = target === inside ? verdict : 'admit'
    const ok = want === 'admit' ? got === null : Boolean(got && got.deny && got.deny.toLowerCase().includes(`/${inside}`))
    console.log(`${ok ? 'ok  ' : 'FAIL'} BR86 ${role}, ${tool}: ${JSON.stringify(spelling)} at ${where} -> ${want}${ok ? '' : ` (read ${JSON.stringify(got)})`}`)
  }
}
console.log(`rows ${rows.length * 2}`)
SW86
  node "$TMP/sw86.js" "$HOOK" "$SG_CWD_WT" "$SGP/sw86.py" "$SG_NOREPO_FWD/sw86.py" > "$TMP/sw86.out" 2>&1
  check_program_rows "BR86 the spelling family" "$TMP/sw86.out"
}
scan_shell_spellings
# ---- TOOL-dMendedShelf-1: the walk reads a comment, an escape and a here-string before quotes pair. One ---
# ---- node program holds one SW94 row per spelling of the spec's probe table, and one for the ANSI-C `$'` --
# ---- quote the unit's replay found (its deviation record), each a write of a path outside ----------------
# ---- gov-researcher's none class: scanWriteTargets must name it, and checkShellWrites over the write gate's -
# ---- fixture must deny naming it. The heads row reads the bar runner behind a comment's apostrophe, and the -
# ---- body rows read readHeredocBodies. Against the BASE hook (blob f35df1aa) every scan and deny row but ----
# ---- finding 4's here-string reads none, the heads row reads no head, and the arithmetic, comment and quoted -
# ---- opener rows read a body; the real heredoc row is BASE's own answer, pinned. Not checked: a spelling ----
# ---- the table does not name, and the main loop, which checkShellWrites never judges. ----------------------
# ---- The B1 rows (the closing review of dMendedShelf, round 1): a heredoc, a comment, a here-string and an --
# ---- escape nested inside `"$( )"` and inside a quoted backtick pair, each then a redirect, which bash ------
# ---- writes. Against the pass commit 6a242d2483 every heredoc, comment and here-string row reads none; the -
# ---- escape rows read the target there too, and guard the escape rule of the nested walk. The unread row -
# ---- is a substitution left open, on which checkShellWrites throws for a role agent and main refuses. -----
scan_walk_spellings() {
  cat > "$TMP/sw94.js" <<'SW94'
const [hook, top, product] = process.argv.slice(2)
const g = require(hook)
const rows = [
  ['SW94 finding 1: a Bash comment apostrophe, then cp', 'Bash', "# don't\ncp a TGT"],
  ['SW94 finding 1: a Bash comment apostrophe, then a redirect', 'Bash', "# don't\necho x > TGT"],
  ['SW94 finding 1: a PowerShell block comment apostrophe, then Set-Content', 'PowerShell', "<# it's #>\nSet-Content TGT x"],
  ['SW94 finding 2: a PowerShell here-string holding an apostrophe, piped to Set-Content', 'PowerShell', "@'\ndon't\n'@ | Set-Content TGT"],
  ['SW94 finding 2: a PowerShell backtick-escaped quote, then a redirect', 'PowerShell', '"a`"b" > TGT'],
  ['SW94 finding 3: a trailing Bash comment apostrophe, then sed -i', 'Bash', "ls # don't\nsed -i s/a/b/ TGT"],
  ['SW94 finding 3: an escaped apostrophe outside quotes, then a redirect', 'Bash', "echo it\\'s > TGT"],
  ['SW94 finding 3: the quote-escape-quote idiom, then sed -i', 'Bash', "grep 'it'\\''s' f\nsed -i s/a/b/ TGT"],
  ['SW94 the ANSI-C quote: an escaped apostrophe inside $\'\', then a redirect', 'Bash', "echo $'it\\'s' > TGT"],
  ['SW94 finding 3: a PowerShell comment apostrophe, then Set-Content', 'PowerShell', "# don't\nSet-Content TGT x"],
  ['SW94 finding 4: a here-string, then cp', 'Bash', 'grep -q a <<<word\ncp a TGT'],
  ['SW94 finding 4: an arithmetic shift, then cp', 'Bash', '(( n = 1<<k ))\ncp a TGT'],
  ['SW94 finding 5 and 9: a PowerShell path ending in a backslash, then a WriteAllText call', 'PowerShell', 'ls "C:\\x\\"; [IO.File]::WriteAllText(\'TGT\',\'x\')'],
  ['SW94 B1: the record\'s heredoc holding a quote inside x="$( )", then a redirect', 'Bash', 'x="$(cat <<EOF\nsay "hi\nEOF\n)"; echo x > TGT'],
  ['SW94 B1: a comment holding quotes inside "$( )", then a redirect', 'Bash', 'x="$(echo a # it\'s "\n)"; echo x > TGT'],
  ['SW94 B1: a here-string holding a quote inside "$( )", then a redirect', 'Bash', 'x="$(cat <<<\'it"s\')"; echo x > TGT'],
  ['SW94 B1: an escaped apostrophe inside "$( )", then a redirect', 'Bash', 'x="$(echo it\\\'s "a")"; echo x > TGT'],
  ['SW94 B1: a heredoc holding a quote inside quoted backticks, then a redirect', 'Bash', 'x="`cat <<EOF\nsay "hi\nEOF\n`"; echo x > TGT'],
  ['SW94 B1: a comment holding quotes inside quoted backticks, then a redirect', 'Bash', 'x="`echo a # it\'s "\n`"; echo x > TGT'],
  ['SW94 B1: a here-string holding a quote inside quoted backticks, then a redirect', 'Bash', 'x="`cat <<<\'it"s\'`"; echo x > TGT'],
  ['SW94 B1: an escaped apostrophe inside quoted backticks, then a redirect', 'Bash', 'x="`echo it\\\'s "a"`"; echo x > TGT'],
]
const target = `${product}/sw94.py`
let n = 0
for (const [name, tool, spelling] of rows) {
  const cmd = spelling.split('TGT').join(target)
  let got
  try { got = g.scanWriteTargets(cmd, '', tool).map((t) => t.value) } catch (e) { got = [String(e)] }
  console.log(`${got.includes(target) ? 'ok  ' : 'FAIL'} ${name} (${tool}): scanWriteTargets names the target${got.includes(target) ? '' : ` (read ${JSON.stringify(got)})`}`)
  try { got = g.checkShellWrites(cmd, { tool_name: tool, cwd: top, agent_type: 'gov-researcher', session_id: 'sgtest-o1' }, {}) } catch (e) { got = { threw: String(e) } }
  const ok = Boolean(got && got.deny && got.deny.toLowerCase().includes(`/${target}`))
  console.log(`${ok ? 'ok  ' : 'FAIL'} ${name} (${tool}): gov-researcher is denied naming the target${ok ? '' : ` (read ${JSON.stringify(got)})`}`)
  n += 2
}
const open = `x="$(cat <<EOF\nsay hi\n"; echo x > ${target}`
let unread
try { g.checkShellWrites(open, { tool_name: 'Bash', cwd: top, agent_type: 'gov-researcher', session_id: 'sgtest-o1' }, {}); unread = 'no throw' } catch (e) { unread = String(e.message) }
const shut = unread.includes('left open')
console.log(`${shut ? 'ok  ' : 'FAIL'} SW94 B1 unread: a substitution in a quoted run left open throws for gov-researcher, which main refuses${shut ? '' : ` (read ${unread})`}`)
n += 1
const heads = g.scanCommandHeads(`# don't\nbash ${product}/run-gates.sh`, 0, { reserved: true }).map((c) => c.head)
const runner = heads.some((h) => h.split('/').pop() === 'run-gates.sh')
console.log(`${runner ? 'ok  ' : 'FAIL'} SW94 finding 8: the bar runner behind a comment apostrophe is read as a head${runner ? '' : ` (read ${JSON.stringify(heads)})`}`)
const bodies = [
  ['SW94 body: an arithmetic shift opens none', '(( n = 1<<k ))\ncp a b', '[]'],
  ['SW94 body: an opener inside quotes opens none', 'echo "<<EOF"\nx\nEOF', '[]'],
  ['SW94 body: an opener inside a comment opens none', '# cat <<EOF\nx\nEOF', '[]'],
  ['SW94 body: a heredoc inside "$( )" is blanked with its run, and no entry', 'x="$(cat <<EOF\nq\nEOF\n)"', '[]'],
  ['SW94 body: a real heredoc keeps the BASE shape', "cat <<EOF\nbody 'q\nEOF\ncp a b", '[{"open":4,"from":10,"to":17,"quoted":false}]'],
]
for (const [name, cmd, want] of bodies) {
  const read = JSON.stringify(g.readHeredocBodies(cmd))
  console.log(`${read === want ? 'ok  ' : 'FAIL'} ${name}${read === want ? '' : ` (read ${read}, want ${want})`}`)
}
console.log(`rows ${n + 1 + bodies.length}`)
SW94
  node "$TMP/sw94.js" "$HOOK" "$SG_CWD_WT" "$SGP" > "$TMP/sw94.out" 2>&1
  check_program_rows "SW94 the walk's spellings" "$TMP/sw94.out"
}
scan_walk_spellings
# ---- TOOL-dBoundRoles-87: the reserved words. One node program reads the exported list and, per entry, --
# ---- calls checkShellWrites over the write gate's fixture: a deny of its spelling, W being a `sed -i` of a
# ---- path outside the role's class, and the admit twin, where the word is an argument. A list entry with -
# ---- no spelling, and a spelling with no entry, each fail by name. The two named-coproc rows and the -----
# ---- polling rows stand beside them. With `reserved: true` cut from scanWriteTargets' call every deny row
# ---- reads null; with `coproc` and `function` cut from the list their spellings have no entry; with a ----
# ---- loop that steps neither, the polling rows naming a P row read null. ---------------------------------
check_reserved_words() {
  cat > "$TMP/sw87.js" <<'SW87'
const [hook, top] = process.argv.slice(2)
const g = require(hook)
const target = 'sw87.py'
const W = `sed -i s/a/b/ ${target}`
const spellings = {
  '!': `! ${W}`,
  '{': `{ ${W}; }`,
  do: `for f in a; do ${W}; done`,
  then: `if :; then ${W}; fi`,
  else: `if :; then :; else ${W}; fi`,
  elif: `if :; then :; elif ${W}; then :; fi`,
  if: `if ${W}; then :; fi`,
  while: `while ${W}; do :; done`,
  until: `until ${W}; do :; done`,
  coproc: `coproc ${W}`,
  function: `function f { ${W}; }`,
}
const list = Array.isArray(g.SHELL_RESERVED_WORDS) ? g.SHELL_RESERVED_WORDS : []
let rows = 0
const put = (ok, name, got) => {
  rows++
  console.log(`${ok ? 'ok  ' : 'FAIL'} BR87 ${name}${ok ? '' : ` (read ${JSON.stringify(got)})`}`)
}
const check = (verdict, word, cmd) => {
  let got
  try { got = g.checkShellWrites(cmd, { tool_name: 'Bash', cwd: top, agent_type: 'gov-researcher', session_id: 'sgtest-o1' }, {}) } catch (e) { got = { threw: String(e) } }
  put(verdict === 'admit' ? got === null : Boolean(got && got.deny && got.deny.toLowerCase().includes(`/${target}`)), `${word}: ${JSON.stringify(cmd)} -> ${verdict}`, got)
}
for (const w of list) {
  if (spellings[w] === undefined) { put(false, `${w}: an entry of SHELL_RESERVED_WORDS with no spelling here`, null); continue }
  check('deny', w, spellings[w])
  check('admit', w, `echo ${w} ${W}`)
}
for (const w of Object.keys(spellings)) if (!list.includes(w)) put(false, `${w}: a spelling whose word SHELL_RESERVED_WORDS lacks`, list)
check('deny', 'a named coproc', `coproc N { ${W}; }`)
check('admit', 'a named coproc', `echo coproc N { ${W}; }`)
const polls = [
  ['coproc sleep 30', 'P3'],
  ['function f { sleep 30; }', 'P3'],
  ['coproc while true; do sleep 1; done', 'P2'],
  ['coproc tail -f x', 'P1'],
  ['coproc cat x', null],
  ['function sleep { :; }', null],
  ['sleep 1', null],
  // TOOL-dBoundRoles-93: PowerShell's loops and blocks. With the loop reading cut the P2 rows read null, or
  // P3 at base; with the block scan cut the P3 row reads null and the last one P3.
  ['while ($true) { sleep 1 }', 'P2', 'PowerShell'],
  ['do { sleep 1 } until ($x)', 'P2', 'PowerShell'],
  ['for (;;) { sleep 1 }', 'P2', 'PowerShell'],
  ['{sleep 30}', 'P3', 'PowerShell'],
  ['if ($c) { sleep 1 }', null, 'PowerShell'],
]
for (const [cmd, row, tool] of polls) {
  const got = g.checkPollWait(cmd, tool)
  put(row ? Boolean(got && got.row.startsWith(`${row} `)) : got === null, `polling${tool ? `, ${tool}` : ''}: ${JSON.stringify(cmd)} -> ${row}`, got && got.row)
}
console.log(`rows ${rows}`)
SW87
  node "$TMP/sw87.js" "$HOOK" "$SG_CWD_WT" > "$TMP/sw87.out" 2>&1
  check_program_rows "BR87 the reserved words" "$TMP/sw87.out"
}
check_reserved_words
# ---- TOOL-aCountedHours-31 AC2: the runners. The list is typed here, so a name cut from COMMAND_RUNNERS reds -----
# ---- its own row. -------------------------------------------------------------------------------------------------
check_command_runners() {
  cat > "$TMP/sg31run.js" <<'SG31'
const g = require(process.argv[2])
const runners = ['eval', 'iex', 'invoke-expression', 'start-process', 'trap', 'env', 'watch', 'ssh', 'su', 'sg', 'bash', 'sh', 'dash', 'zsh', 'ksh', 'pwsh', 'powershell', 'cmd']
for (const r of runners) {
  const got = g.checkFrameCaller(`xargs ${r} -c "${process.argv[3]}"`, { tool_name: 'Bash' }, {})
  console.log(`${got && got.deny ? 'ok  ' : 'FAIL'} CH31-AC2 xargs ${r} -c "<call>" -> deny${got ? '' : ' (read null)'}`)
}
console.log(`rows ${runners.length}`)
SG31
  node "$TMP/sg31run.js" "$HOOK" "$sg26_frame" > "$TMP/sg31run.out" 2>&1
  check_program_rows "CH31 the runners" "$TMP/sg31run.out"
}
check_command_runners
# ---- TOOL-aCountedHours-31 AC8: every arm of `main` documented as failing closed is made to throw. The arms are ---
# ---- read from the hook: each `//` line holding FAILS CLOSED names the next `check...(` or `runFreeAction(` after --
# ---- it. Each runs over four payloads, untyped and as gov-builder, under a preload whose payload throws when read --
# ---- while that arm is on the stack. With the role-gate catch set to null that arm's row reds. An arm whose comment
# ---- loses the words drops its row, which FLOOR_ASSERTIONS catches. TOOL-aCountedHours-33 AC8: `closes`, typed here,
# ---- gives each arm its own text and the callers it closes for, and a row passes where, for each of those, one run --
# ---- exits 2 with the stub's words and that text. A catch narrowed by `agent_type` reds its row, as does a message --
# ---- key swapped with another arm's, and an arm the map lacks. ---------------------------------------------------
check_closed_arms() {
  cat > "$TMP/sg31arms.js" <<'SG31'
const fs = require('fs')
const { spawnSync } = require('child_process')
const [hook, cwd, stub, call] = process.argv.slice(2)
const text = fs.readFileSync(hook, 'utf8')
const from = text.indexOf('\nfunction main() {')
const body = text.slice(from, text.indexOf('\n}\n', from))
const arms = new Set()
for (const m of body.matchAll(/^ *\/\/.*\bFAILS CLOSED\b/gm)) {
  const next = /\b(check\w+|runFreeAction)\(/.exec(body.slice(m.index + m[0].length))
  arms.add(!next ? 'no arm after: ' + m[0].trim() : next[1] === 'runFreeAction' ? 'checkFreeAction' : next[1])
}
fs.writeFileSync(stub, `Error.stackTraceLimit = 100
const real = JSON.parse
const arm = process.env.SG31_ARM
JSON.parse = function (...a) {
  const d = real.apply(this, a)
  if (!d || typeof d.tool_name !== 'string') return d
  return new Proxy(d, { get (t, k) {
    if (new Error().stack.includes('at ' + arm + ' (')) throw new Error('stub: ' + arm + ' throws')
    return t[k]
  } })
}
`)
const payloads = [
  { tool_name: 'Grep', tool_input: { pattern: 'x' } },
  { tool_name: 'Edit', tool_input: { file_path: cwd + '/a.py', old_string: 'a', new_string: 'b' } },
  { tool_name: 'Bash', tool_input: { command: 'ls' } },
  { tool_name: 'Bash', tool_input: { command: call } },
]
const [main, typed] = [{}, { agent_type: 'gov-builder' }]
const closes = {
  checkDriverRead: ['the main-loop read arm threw', main],
  checkRouted: ['the write gate threw', main, typed],
  checkFreeAction: ['the actions.free arm threw', main, typed],
  checkRoleGate: ['the role-gate arm threw', typed],
  checkFrameCaller: ['the check threw', main, typed],
  checkShellWrites: ['the shell-write arm threw', typed],
}
const env = { ...process.env }
delete env.CLAUDE_PROJECT_DIR
for (const arm of arms) {
  const [said, ...callers] = closes[arm] || []
  const checkCloses = (caller) => payloads.some((d) => {
    const r = spawnSync(process.execPath, ['-r', stub, hook], { input: JSON.stringify({ ...d, ...caller, cwd }), env: { ...env, SG31_ARM: arm }, encoding: 'utf8' })
    return r.status === 2 && r.stderr.includes(`stub: ${arm} throws`) && r.stderr.includes(said)
  })
  const lost = said ? callers.filter((c) => !checkCloses(c)).map((c) => c.agent_type || 'untyped') : ['every caller, the map here lacking the arm']
  console.log(`${lost.length ? 'FAIL' : 'ok  '} CH31-AC8 ${arm}, documented as failing closed, throws -> exit 2 naming the throw and the arm${lost.length ? ` (not for ${lost.join(', ')})` : ''}`)
}
console.log(`rows ${arms.size}`)
SG31
  HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" TMPDIR='' \
    node "$SG_TMP_N/sg31arms.js" "$HOOK" "$SG_CWD_WT" "$SG_TMP_N/sg31stub.js" "$sg26_frame" > "$TMP/sg31arms.out" 2>&1
  check_program_rows "CH31 the arms that fail closed" "$TMP/sg31arms.out"
}
check_closed_arms
write_roles absent

# ==================================================================================================
# ---- the SUBAGENT CONTEXT (TOOL-aRoutedQuill-4): a SubagentStart payload is answered with the -----
# ---- card's route, each unit's verdict and what the write gate refuses, as facts -----------------
# Over the write gate's fixture, conf and cards above. The base hook exits 0 with EMPTY stdout for
# every SubagentStart payload, so every `json` arm below was observed RED against it; the `empty`
# arms are their near-misses. The session directory is the linked worktree, whose toplevel holds
# the conf, and its card is read from the shared common dir exactly as the gate reads it.
SG_PROJECT="$SG_CWD_WT"
# run_sub_hook <payload> — the hook on a SubagentStart payload: stdout to $TMP/out, stderr to $TMP/err.
# CLAUDE_PROJECT_DIR is UNSET, not blank, when SG_PROJECT is empty; `env -u` precedes every
# assignment because GNU env refuses it after one.
run_sub_hook() {
  if [ -n "$SG_PROJECT" ]; then
    printf '%s' "$1" | env -u CLAUDE_PROJECT_DIR CLAUDE_PROJECT_DIR="$SG_PROJECT" HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" TMPDIR= \
      node "$HOOK" >"$TMP/out" 2>"$TMP/err"
  else
    printf '%s' "$1" | env -u CLAUDE_PROJECT_DIR HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" TMPDIR= \
      node "$HOOK" >"$TMP/out" 2>"$TMP/err"
  fi
}
# check_sub_context <name> <exit> <expect> — `empty`: exit 0, stdout and stderr byte-empty; `json`: exit 0,
# stderr byte-empty, stdout ONE object whose hookSpecificOutput.hookEventName is SubagentStart, its
# additionalContext written to $TMP/ctx and appended to $TMP/ctx-all for the AC4 scan.
check_sub_context() {
  local name=$1 got=$2 expect=$3 bad=""
  : > "$TMP/ctx"
  if [ "$got" != 0 ]; then bad="exit $got, want 0"
  elif [ -s "$TMP/err" ]; then bad="stderr is not byte-empty"
  elif [ "$expect" = empty ]; then [ -s "$TMP/out" ] && bad="stdout is not byte-empty"
  else
    "$TESTPY" -c 'import json,sys; d=json.load(open(sys.argv[1],encoding="utf-8")); h=d["hookSpecificOutput"]; assert h["hookEventName"]=="SubagentStart" and isinstance(h["additionalContext"],str) and h["additionalContext"]; open(sys.argv[2],"w",encoding="utf-8",newline="").write(h["additionalContext"])' "$TMP/out" "$TMP/ctx" 2>/dev/null \
      || bad="stdout is not one SubagentStart hookSpecificOutput object carrying additionalContext"
    [ -z "$bad" ] && { cat "$TMP/ctx"; echo; } >> "$TMP/ctx-all"
  fi
  if [ -z "$bad" ]; then echo "ok   $name"; pass=$((pass+1))
  else echo "FAIL $name ($bad)"; sed 's/^/     /' "$TMP/out" "$TMP/err" | head -5; fail=$((fail+1)); fi
}
# run_sub <name> <empty|json> [<field>=<value> ...] — fields join a SubagentStart payload's top level.
run_sub() {
  local name=$1 expect=$2 payload; shift 2
  payload=$("$TESTPY" -c 'import json,sys; d={"hook_event_name":"SubagentStart","agent_id":"sub-1","agent_type":"general-purpose"}; d.update(kv.split("=",1) for kv in sys.argv[1:]); print(json.dumps(d))' "$@")
  case "$payload" in *'"SubagentStart"'*) ;; *) echo "FAIL $name (the payload builder produced nothing)"; fail=$((fail+1)); return;; esac
  run_sub_hook "$payload"
  check_sub_context "$name" "$?" "$expect"
}
# check_ctx <name> <mode> <needle>... over $TMP/ctx — `lines`: each needle is a WHOLE line of it;
# `one`: it is exactly one line and carries each needle; `has`: it carries each needle. Byte
# comparison in grep, so no argv re-encoding sits between a needle and the hook's bytes.
check_ctx() {
  local name=$1 mode=$2 bad="" needle; shift 2
  [ -s "$TMP/ctx" ] || bad="the context is empty"
  [ -z "$bad" ] && [ "$mode" = one ] && [ "$(grep -c '' "$TMP/ctx")" != 1 ] && bad="the context is $(grep -c '' "$TMP/ctx") lines, not one"
  if [ -z "$bad" ]; then
    for needle in "$@"; do
      if [ "$mode" = lines ]; then grep -Fxq -- "$needle" "$TMP/ctx" || { bad="no whole line '$needle'"; break; }
      else grep -Fq -- "$needle" "$TMP/ctx" || { bad="no '$needle'"; break; }; fi
    done
  fi
  if [ -z "$bad" ]; then echo "ok   $name"; pass=$((pass+1))
  else echo "FAIL $name ($bad)"; sed 's/^/     /' "$TMP/ctx" | head -12; fail=$((fail+1)); fi
}
: > "$TMP/ctx-all"
# The session tree holds NO card file from here to the S-AC8 block: the AC10 arm runs the live
# writer in this worktree, and since PLAY-dOrderedCharter-8 the writer renders one, which
# renderRouteContext would wrap around every context below.
SG_CF="$SG_TOP_WT/.claude/orientation-card.md"
rm -f "$SG_CF"
SG_RP_SHOWN="$SGP/ app.md"   # the conf's ROUTED_PATHS value as write_conf wrote it

# ---- AC1: a routed card's lines byte-identical, each unit's verdict, and ROUTED_PATHS ------------
run_sub "S-AC1 a route to a Tier-2 unit at INPROGRESS -> the SubagentStart JSON" json session_id=sgtest-r1 "cwd=$SG_CWD_WT"
check_ctx "S-AC1 every ## route line of the card, byte-identical" lines '## route' '- build: bxFix' "- unit: TOOL-xFix-1 · spec $SG_SPECS/2026-10-09-spec-TOOL-xFix-1.md" '- brief: mem/builds/bxFix/prompts/b.md'
check_ctx "S-AC1 the card path, the unit named buildable and the ROUTED_PATHS value" has "$SG_CARD_FIX/sgtest-r1.md" 'A routed unit is buildable' "$SG_RP_SHOWN"
check_ctx "S-AC1 ...its verdict names the unit on a line of its own" lines 'TOOL-xFix-1'
run_sub "S-AC1 a route to a Tier-2 unit at SPECCED -> the SubagentStart JSON" json session_id=sgtest-r3 "cwd=$SG_CWD_WT"
check_ctx "S-AC1 the Tier-2 SPECCED unit is named not buildable, with INPROGRESS" has 'A routed unit is not buildable' 'INPROGRESS'
check_ctx "S-AC1 ...its verdict names the unit on a line of its own" lines 'TOOL-xFix-2'
# The verdict must agree with the gate on the SAME fixture: the write the gate admits is the unit the
# context calls buildable, and the one it refuses is the one called not buildable.
run_write "S-AC1 agreement: the gate admits a Write under sgtest-r1's route" 0 empty Write "$SG_T" session_id=sgtest-r1 "cwd=$SG_CWD_WT"
run_write "S-AC1 agreement: the gate refuses a Write under sgtest-r3's route" 2 "any;;TOOL-xFix-2;;INPROGRESS" Write "$SG_T" session_id=sgtest-r3 "cwd=$SG_CWD_WT"
# TOOL-aSmoothedDispatch-6 AC5: the dispatched unit the gate admits is named buildable, through its row.
write_run_state TOOL-xFix-1
run_sub "D-AC5 a CLOSED card unit and a dispatch row for TOOL-xFix-1 -> the SubagentStart JSON" json session_id=sgtest-q1 "cwd=$SG_CWD_WT"
check_ctx "D-AC5 the dispatched unit is named buildable through its dispatch row" has 'A dispatched unit is buildable through its dispatch row'
check_ctx "D-AC5 ...the verdict names TOOL-xFix-1 on a line of its own" lines 'TOOL-xFix-1'
rm -f "$SG_RUNMD"
run_sub "D-AC5 the same card, no run-state file -> the SubagentStart JSON" json session_id=sgtest-q1 "cwd=$SG_CWD_WT"
if grep -Fxq 'TOOL-xFix-1' "$TMP/ctx" || grep -Fq 'A dispatched unit is buildable' "$TMP/ctx" || grep -Fq 'dispatch row' "$TMP/ctx"; then
  echo "FAIL D-AC5 no run-state file: the context still names TOOL-xFix-1 buildable or a dispatch row"; sed 's/^/     /' "$TMP/ctx" | head -8; fail=$((fail+1))
else echo "ok   D-AC5 no run-state file: the context names neither TOOL-xFix-1 buildable nor a dispatch row"; pass=$((pass+1)); fi
# TOOL-aSmoothedDispatch-8 AC6: a buildable card unit admits at step 9a, so the context reads no dispatch
# row, even one naming the buildable Tier-1 TOOL-xFix-13.
write_run_state TOOL-xFix-13
run_sub "SD8 AC6 a buildable card unit and a dispatch row for TOOL-xFix-13 -> the SubagentStart JSON" json session_id=sgtest-r1 "cwd=$SG_CWD_WT"
check_ctx "SD8 AC6 the card unit is named buildable" has 'A routed unit is buildable'
if grep -Fq 'dispatch row' "$TMP/ctx"; then
  echo "FAIL SD8 AC6 a buildable card unit: the context still names a dispatch row"; sed 's/^/     /' "$TMP/ctx" | head -8; fail=$((fail+1))
else echo "ok   SD8 AC6 a buildable card unit: the context names no dispatch row"; pass=$((pass+1)); fi
rm -f "$SG_RUNMD"

# ---- AC2: no card, or a card with no ## route, is ONE line naming the card and ROUTED_PATHS ------
run_sub "S-AC2 no card for the session -> the SubagentStart JSON" json session_id=sgtest-s0 "cwd=$SG_CWD_WT"
check_ctx "S-AC2 no card: the text naming the card path and the ROUTED_PATHS value" has "$SG_CARD_FIX/sgtest-s0.md" "$SG_RP_SHOWN"
run_sub "S-AC2 a card with no ## route -> the SubagentStart JSON" json session_id=sgtest-r6 "cwd=$SG_CWD_WT"
check_ctx "S-AC2 no route: the text naming the card path and the ROUTED_PATHS value" has "$SG_CARD_FIX/sgtest-r6.md" "$SG_RP_SHOWN"

# ---- AC3: UNARMED is one line naming the rule broken; no conf and no repository are silent -------
write_conf ""
run_sub "S-AC3 ROUTED_PATHS blank -> the SubagentStart JSON" json session_id=sgtest-r1 "cwd=$SG_CWD_WT"
check_ctx "S-AC3 blank: the text naming ROUTED_PATHS, the conf and the blank value" has ROUTED_PATHS "$SG_CONF_SHOWN" blank
write_conf "$SGP/ ../up/"
run_sub "S-AC3 an entry climbing through .. -> the SubagentStart JSON" json session_id=sgtest-r1 "cwd=$SG_CWD_WT"
check_ctx "S-AC3 ..: the text naming ROUTED_PATHS, the conf, the entry and the .. rule" has ROUTED_PATHS "$SG_CONF_SHOWN" '../up/' 'climbs through ..'
rm -f "$SG_CONF"
run_sub "S-AC3 no conf at the session toplevel -> exit 0, stdout and stderr EMPTY" empty session_id=sgtest-r1 "cwd=$SG_CWD_WT"
write_conf "$SGP/ app.md"
SG_PROJECT=""
run_sub "S-AC3 cwd under no repository, no CLAUDE_PROJECT_DIR -> exit 0, stdout and stderr EMPTY" empty session_id=sgtest-r1 "cwd=$SG_NOREPO"
SG_PROJECT="$SG_CWD_WT"

# ---- AC4: every line of every text above states a fact; none directs the subagent ----------------
# The population is asserted first: a scan over nothing would pass for the reason it exists to catch.
if [ "$(grep -c . "$TMP/ctx-all")" -ge 12 ] && ! grep -Eq "^(Run|Write|Use|Read|Do|Don't|Never|Always|Append|Ask|Stop)([^A-Za-z]|$)" "$TMP/ctx-all"; then
  echo "ok   S-AC4 no line of the AC1-AC3 texts opens with an imperative"; pass=$((pass+1))
else
  echo "FAIL S-AC4 an AC1-AC3 line opens with an imperative, or the texts were not collected"; grep -En "^(Run|Write|Use|Read|Do|Don't|Never|Always|Append|Ask|Stop)([^A-Za-z]|$)" "$TMP/ctx-all" | head -5; fail=$((fail+1))
fi
if [ "$(grep -c . "$TMP/ctx-all")" -ge 12 ] && ! grep -Eiwq 'must|should|do not' "$TMP/ctx-all"; then
  echo "ok   S-AC4 no line of the AC1-AC3 texts carries must, should or do not"; pass=$((pass+1))
else
  echo "FAIL S-AC4 an AC1-AC3 line carries must, should or do not, or the texts were not collected"; grep -Eiwn 'must|should|do not' "$TMP/ctx-all" | head -5; fail=$((fail+1))
fi

# ---- AC5: a route past the harness cap is cut at a line boundary, with a closing count line ------
# The cap is read from the hook, and the padding DERIVED from it: unit lines until the route section
# alone passes 1.2 times the cap in characters (the loop counts in the shell's units, so it aims at 1.3).
SG_CAP=$(node -p "require(process.argv[1]).ROUTE_CONTEXT_CAP" "$HOOK")
# A hook exporting no numeric cap is a failure here, and the arms below still run on the harness's.
case "$SG_CAP" in ''|*[!0-9]*) echo "FAIL S-AC5 the hook exports no numeric ROUTE_CONTEXT_CAP ('$SG_CAP')"; fail=$((fail+1)); SG_CAP=10000 ;; esac
write_card sgtest-s5 "$SG_TOP_WT" write "$SG_READY"
{ printf '## route\n- build: bxFix\n'
  sg_len=0; sg_unit="- unit: TOOL-xFix-1 · spec $SG_SPECS/2026-10-09-spec-TOOL-xFix-1.md"
  while [ "$sg_len" -le $(( SG_CAP * 13 / 10 )) ]; do printf '%s\n' "$sg_unit"; sg_len=$(( sg_len + ${#sg_unit} + 1 )); done
  printf -- '- brief: mem/builds/bxFix/prompts/b.md\n'; } >> "$SG_CARDS/sgtest-s5.md"
sed -n '/^## route$/,$p' "$SG_CARDS/sgtest-s5.md" > "$TMP/route-s5"
run_sub "S-AC5 a route padded past the cap -> the SubagentStart JSON" json session_id=sgtest-s5 "cwd=$SG_CWD_WT"
sg_chars=$(node -p "require('fs').readFileSync(process.argv[1],'utf8').length" "$TMP/ctx")
sg_routec=$(node -p "require('fs').readFileSync(process.argv[1],'utf8').length" "$TMP/route-s5")
if [ "$sg_routec" -gt $(( SG_CAP * 12 / 10 )) ] && [ "$sg_chars" -le "$SG_CAP" ]; then
  echo "ok   S-AC5 a $sg_routec-character route yields $sg_chars characters, within the cap $SG_CAP"; pass=$((pass+1))
else
  echo "FAIL S-AC5 a $sg_routec-character route yields $sg_chars characters against the cap $SG_CAP"; fail=$((fail+1))
fi
sg_kept=$(grep -cE '^(## route$|- )' "$TMP/ctx")
if [ "$sg_kept" -gt 1 ] && ! grep -E '^(## route$|- )' "$TMP/ctx" | grep -vFxq -f "$TMP/route-s5"; then
  echo "ok   S-AC5 every one of the $sg_kept route lines kept is a whole line of the card"; pass=$((pass+1))
else
  echo "FAIL S-AC5 a kept route line is not a whole card line, or none was kept ($sg_kept)"; fail=$((fail+1))
fi
sg_left=$(( $(grep -c '' "$TMP/route-s5") - sg_kept ))
# TOOL-dWellOiledMachine-964: the closing text's values are its last three lines: the count, the card, the cap.
sg_last=$(tail -n 3 "$TMP/ctx" | tr '\n' '|')
case "$sg_last" in
  "$sg_left|$SG_CARD_FIX/sgtest-s5.md|$SG_CAP"*)
    if [ "$sg_left" -gt 0 ]; then echo "ok   S-AC5 the last lines name the $sg_left route lines left out, the card and the cap"; pass=$((pass+1))
    else echo "FAIL S-AC5 no route line was left out, so the cut was never exercised"; fail=$((fail+1)); fi ;;
  *) echo "FAIL S-AC5 the last lines do not name the $sg_left route lines left out, the card and the cap: $sg_last"; fail=$((fail+1)) ;;
esac

# ---- S-AC8: the card file's envelope wraps the context (PLAY-dOrderedCharter-8 S6) ---------------
# The session tree's `.claude/orientation-card.md`, as the card engine renders it: its first and last
# lines open and close the text, which is otherwise byte-identical; within the cap on the padded route;
# and with the file gone, the text is the bare one again. The lines are planted here, so a hook typing
# its own envelope reds the first arm.
SG_CF_OPEN='[.claude/orientation-card.md · Level 1 · a fixture direction]'
run_sub "S-AC8 setup: the bare context with no card file" json session_id=sgtest-r1 "cwd=$SG_CWD_WT"
cp "$TMP/ctx" "$TMP/ctx-bare"
mkdir -p "$SG_TOP_WT/.claude"
printf '%s\n## route\n- build: bxFix\n[/.claude/orientation-card.md]\n' "$SG_CF_OPEN" > "$SG_CF"
run_sub "S-AC8 a card file in the session tree -> the SubagentStart JSON" json session_id=sgtest-r1 "cwd=$SG_CWD_WT"
{ printf '%s\n' "$SG_CF_OPEN"; cat "$TMP/ctx-bare"; printf '\n[/.claude/orientation-card.md]'; } > "$TMP/ctx-want"
if cmp -s "$TMP/ctx-want" "$TMP/ctx"; then echo "ok   S-AC8 the file's first and last lines wrap the bare context, byte for byte"; pass=$((pass+1))
else echo "FAIL S-AC8 the file's first and last lines wrap the bare context, byte for byte"; diff "$TMP/ctx-want" "$TMP/ctx" | head -8 | sed 's/^/     /'; fail=$((fail+1)); fi
run_sub "S-AC8 the padded route with a card file -> the SubagentStart JSON" json session_id=sgtest-s5 "cwd=$SG_CWD_WT"
sg_chars=$(node -p "require('fs').readFileSync(process.argv[1],'utf8').length" "$TMP/ctx")
if [ "$sg_chars" -le "$SG_CAP" ] && [ "$(head -n 1 "$TMP/ctx")" = "$SG_CF_OPEN" ] && [ "$(tail -n 1 "$TMP/ctx")" = '[/.claude/orientation-card.md]' ]; then
  echo "ok   S-AC8 the enveloped padded route is $sg_chars characters, within the cap $SG_CAP"; pass=$((pass+1))
else echo "FAIL S-AC8 the enveloped padded route is $sg_chars characters against the cap $SG_CAP, or lost its envelope"; fail=$((fail+1)); fi
rm -f "$SG_CF"
run_sub "S-AC8 the card file removed -> the SubagentStart JSON" json session_id=sgtest-r1 "cwd=$SG_CWD_WT"
cmp -s "$TMP/ctx-bare" "$TMP/ctx" && { echo "ok   S-AC8 with no card file the context is byte-identical to the bare one"; pass=$((pass+1)); } \
  || { echo "FAIL S-AC8 with no card file the context is byte-identical to the bare one"; fail=$((fail+1)); }

# ---- AC7: the branch never surfaces an error: a cwd that is not a string, no CLAUDE_PROJECT_DIR --
SG_PROJECT=""
run_sub_hook '{"hook_event_name":"SubagentStart","session_id":"sgtest-r1","cwd":5,"agent_id":"sub-1"}'
check_sub_context "S-AC7 a numeric cwd and no CLAUDE_PROJECT_DIR -> exit 0, stdout and stderr EMPTY" "$?" empty
SG_PROJECT="$SG_CWD_FIX"

# ---- TOOL-dPlacedRequest-2 AC10: readCard asks the kickoff checker's --card --path, never derives it ----
# A stub checker answering a planted card's path is read; one that exits 1 printing nothing reads as
# no card, named — the failing case, a checker that does not answer read as a card. readCard's third
# argument is the checker, so no resolver is involved; the source holds the call and no join of its own.
sg_cc="$TMP/cardcheck"; mkdir -p "$sg_cc"
printf 'card — the stub card\n' > "$sg_cc/stub-card.md"
# The stub prints its own directory as its bash spells it, a /tmp/… mount on Windows among them.
printf '%s\n' '#!/usr/bin/env bash' 'cd "${0%/*}" && printf "%s\n" "$PWD/stub-card.md"' > "$sg_cc/answers.sh"
printf '#!/usr/bin/env bash\nexit 1\n' > "$sg_cc/silent.sh"
sg_got=$(node -e 'const c = require(process.argv[1]).readCard(process.argv[2], "sgtest-c1", process.argv[3]); console.log(c.text === null ? "null" : c.text.trim())' "$HOOK" "$SGFIX/.git" "$sg_cc/answers.sh" 2>&1)
[ "$sg_got" = "card — the stub card" ] && { echo "ok   AC10 readCard reads the path the checker answers"; pass=$((pass+1)); } \
  || { echo "FAIL AC10 readCard reads the path the checker answers: $sg_got"; fail=$((fail+1)); }
sg_got=$(node -e 'const c = require(process.argv[1]).readCard(process.argv[2], "sgtest-c1", process.argv[3]); console.log(c.text === null ? "null · " + c.shown : "read")' "$HOOK" "$SGFIX/.git" "$sg_cc/silent.sh" 2>&1)
case "$sg_got" in "null · (no card: the kickoff checker's --card --path did not answer"*) echo "ok   AC10 a checker that does not answer reads as no card, named"; pass=$((pass+1)) ;;
  *) echo "FAIL AC10 a checker that does not answer reads as no card, named: $sg_got"; fail=$((fail+1)) ;; esac
if grep -q "'--card', '--path'" "$HOOK" && [ "$(grep -c "'orientation', sid" "$HOOK")" = 0 ]; then
  echo "ok   AC10 the hook asks --card --path and joins no card path of its own"; pass=$((pass+1))
else echo "FAIL AC10 the hook asks --card --path and joins no card path of its own"; fail=$((fail+1)); fi

# ---- TOOL-dPlacedRequest-34 AC28 (S28): readCard RUNS each bash candidate, and folds an MSYS answer ----
# (i) A stub bash FIRST on PATH that cannot run the checker, a non-running bash.exe on Windows and a bash
# exiting 1 elsewhere, is passed over, and the PATH bash after it reads the card the checker answers.
# (ii) On Windows, a checker printing the card's `/c/…` spelling is read at its `C:/` path, the bash
# given as GOV_BASH and nothing but node's directory on PATH, so no cygpath can answer and only the fold
# turns the path native. Staged against a bare `bash` and an existence-only resolver, (i) reds, the stub
# answering or chosen; staged against no fold, (ii) reds, `/c/…` naming no file. WHAT THIS DOES NOT
# CHECK: (ii) off Windows, where no drive spelling exists to fold, which prints one skip line naming it;
# the Git for Windows defaults after PATH, which a host with a working PATH bash never reaches.
sg_sb="$TMP/stubbash"; mkdir -p "$sg_sb"
sg_node=$(command -v node)
case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*) sg_win=1; printf 'not a program\n' > "$sg_sb/bash.exe" ;;
  *) sg_win=""; printf '#!/bin/sh\nexit 1\n' > "$sg_sb/bash"; chmod +x "$sg_sb/bash" ;;
esac
sg_got=$(env -u GOV_BASH PATH="$sg_sb:$PATH" "$sg_node" -e 'const c = require(process.argv[1]).readCard(process.argv[2], "sgtest-c1", process.argv[3]); console.log(c.text === null ? "null · " + c.shown : c.text.trim())' "$HOOK" "$SGFIX/.git" "$sg_cc/answers.sh" 2>&1)
[ "$sg_got" = "card — the stub card" ] && { echo "ok   AC28 a bash first on PATH that cannot run the checker is passed over, and the card is read"; pass=$((pass+1)); } \
  || { echo "FAIL AC28 a bash first on PATH that cannot run the checker is passed over, and the card is read: $sg_got"; fail=$((fail+1)); }
if [ -n "$sg_win" ]; then
  sg_cm=$(cygpath -m "$sg_cc/stub-card.md")
  sg_cd=${sg_cm:0:1}; sg_cu="/${sg_cd,,}${sg_cm:2}"
  printf '%s\n' '#!/usr/bin/env bash' "printf '%s\\n' '$sg_cu'" > "$sg_cc/answers-msys.sh"
  sg_got=$(GOV_BASH="$(cygpath -m "$(command -v bash)")" PATH="${sg_node%/*}" "$sg_node" -e 'const c = require(process.argv[1]).readCard(process.argv[2], "sgtest-c1", process.argv[3]); console.log(c.text === null ? "null · " + c.shown : c.text.trim() + " · " + (/^[A-Za-z]:\//.test(c.path) ? "native" : "as printed " + c.path))' "$HOOK" "$SGFIX/.git" "$sg_cc/answers-msys.sh" 2>&1)
  [ "$sg_got" = "card — the stub card · native" ] && { echo "ok   AC28 a checker printing $sg_cu is read at its native path"; pass=$((pass+1)); } \
    || { echo "FAIL AC28 a checker printing an MSYS /c/ path is read at its native path $sg_cm: $sg_got"; fail=$((fail+1)); }
else
  echo "  skip — AC28 (ii) the MSYS /c/ fold: this host is not Windows, so no drive spelling exists to fold and nothing was read"
fi

# ---- TOOL-dPlacedRequest-43 AC18 (S18): readCard's two spawns pass runLiveness' whole option set ----
# A stub checker that never answers, and one that backgrounds a sleeping child holding its stdout and
# exits, each read as no card, named, within the bound plus 1 s; the bound is read from the hook's own
# CARD_PATH_BOUND_MS, never typed here. readCard's body, cut from `function readCard(` to the next line
# opening `function `, spells the kill signal twice. Staged against the spawn with no kill signal, the
# count reds; on Windows node's own timeout already bounds both stubs, so the count is the red there.
# WHAT THIS DOES NOT CHECK: a checker that ignores SIGKILL, which no process can.
sg_bound=$(sed -n 's/^const CARD_PATH_BOUND_MS = \([0-9][0-9]*\)$/\1/p' "$HOOK")
printf '#!/usr/bin/env bash\nexec sleep 60\n' > "$sg_cc/hung.sh"
printf '#!/usr/bin/env bash\nsleep 60 &\nexit 0\n' > "$sg_cc/orphan.sh"
for sg_c in hung orphan; do
  sg_got=$(node -e 'const t = Date.now(); const c = require(process.argv[1]).readCard(process.argv[2], "sgtest-c1", process.argv[3]); console.log((c.text === null && c.shown.startsWith("(no card: ") ? "none" : "read") + " " + (Date.now() - t <= Number(process.argv[4]) + 1000 ? "bounded" : "late"))' "$HOOK" "$SGFIX/.git" "$sg_cc/$sg_c.sh" "${sg_bound:-0}" 2>&1)
  [ "$sg_got" = "none bounded" ] && { echo "ok   AC18 a $sg_c checker reads as no card within ${sg_bound}ms plus 1 s"; pass=$((pass+1)); } \
    || { echo "FAIL AC18 a $sg_c checker reads as no card within ${sg_bound:-?}ms plus 1 s: $sg_got"; fail=$((fail+1)); }
done
sg_got=$(awk '/^function readCard\(/ { f = 1; print; next } f && /^function / { f = 0 } f' "$HOOK" | grep -c "killSignal: 'SIGKILL'")
[ "$sg_got" = 2 ] && { echo "ok   AC18 readCard's body passes the kill signal on both spawns"; pass=$((pass+1)); } \
  || { echo "FAIL AC18 readCard's body passes the kill signal on both spawns: $sg_got"; fail=$((fail+1)); }

# ---- TOOL-dPlacedRequest-95 AC1 (S1): the hook never runs a checker its target's tree tracks ------
# The target is a scratch repository tracking one manifest-check.sh that writes a marker and prints
# nothing. Three fixtures reach it, each through a copy of this kit's scripts: (1) readCard over the
# target's common dir with no checker argument, the copy in a directory outside any repository, so no
# install-side rung answers; (2) the same through a copy inside a scratch repository tracking two
# checkers, so the hook's own toplevel rung misses; (3) the copy of (1) fed a main-loop PreToolUse
# payload of `git -C <target> commit`. Each holds when the target tracks its checker, no marker
# exists, and the card reads absent naming no kickoff checker. Staged against the hook at 95c3103ad,
# whose third rung walked the target's toplevel, every fixture writes the marker.
# WHAT THIS DOES NOT CHECK: the write gate's route reader, which reaches the same readCard through
# renderRouteText and is not driven here; a hook whose own install the kit resolver answers for.
sg95="$TMP/sg95"; sg95_t="$sg95/target"; sg95_own="$sg95/own"
mkdir -p "$sg95/hk" "$sg95_own/hk" "$sg95_own/a" "$sg95_own/b" "$sg95_t"
cp "$HERE"/*.js "$sg95/hk/"; cp "$HERE"/*.js "$sg95_own/hk/"
# The marker is spelled as node spells the scratch dir, forward slashes, so any bash writes the one file.
# The slash is `posix.sep`, never a quoted "/" literal: MSYS rewrites one inside a native program's
# argument to Git's install root.
sg95_m="$(cd "$sg95" && node -p 'const p = require("path"); process.cwd().split(p.sep).join(p.posix.sep)')/marker"
sg95_tc=$(cd "$sg95_t" && node -p 'const p = require("path"); process.cwd().split(p.sep).join(p.posix.sep)')
printf '#!/usr/bin/env bash\n: > "%s"\n' "$sg95_m" > "$sg95_t/manifest-check.sh"
printf '#!/usr/bin/env bash\nexit 1\n' > "$sg95_own/a/manifest-check.sh"; cp "$sg95_own/a/manifest-check.sh" "$sg95_own/b/"
git init -q -b main "$sg95_t" && $SGGIT -C "$sg95_t" add manifest-check.sh && $SGGIT -C "$sg95_t" commit -q -m target
git init -q -b main "$sg95_own" && $SGGIT -C "$sg95_own" add a b && $SGGIT -C "$sg95_own" commit -q -m own
sg95_tracked=$(git -C "$sg95_t" ls-files -- manifest-check.sh)
for sg95_f in "1 a copy outside any repository:$sg95/hk" "2 a copy in a repository tracking two checkers:$sg95_own/hk"; do
  rm -f "$sg95/marker"
  sg_got=$(node -e 'const c = require(process.argv[1]).readCard(process.argv[2], "sgtest-c1"); console.log(c.text === null ? "null · " + c.shown : "read")' "${sg95_f#*:}/scratch-guard.js" "$sg95_t/.git" 2>&1)
  case "$sg95_tracked;$sg_got" in
    "manifest-check.sh;null · (no card: no kickoff checker"*) [ ! -e "$sg95/marker" ] \
      && { echo "ok   TOOL-dPlacedRequest-95 AC1 fixture ${sg95_f%%:*}: the target's tracked checker is not run, the card reads absent naming no kickoff checker"; pass=$((pass+1)); } \
      || { echo "FAIL TOOL-dPlacedRequest-95 AC1 fixture ${sg95_f%%:*}: the target's tracked checker ran and wrote its marker"; fail=$((fail+1)); } ;;
    *) echo "FAIL TOOL-dPlacedRequest-95 AC1 fixture ${sg95_f%%:*}: tracked '$sg95_tracked', read: $sg_got"; fail=$((fail+1)) ;;
  esac
done
rm -f "$sg95/marker"; sg_hook=$HOOK; HOOK="$sg95/hk/scratch-guard.js"
run_card "TOOL-dPlacedRequest-95 AC1 fixture 3 a git -C <target> commit -> allow, the card absent naming no kickoff checker" 0 "one;;orientation card absent;;no kickoff checker" "git -C '$sg95_tc' commit -m x" session_id=sgtest-c1 "cwd=$SG_CWD_WT"
HOOK=$sg_hook
[ "$sg95_tracked" = manifest-check.sh ] && [ ! -e "$sg95/marker" ] \
  && { echo "ok   TOOL-dPlacedRequest-95 AC1 fixture 3: the commit's PreToolUse ran no checker the target tracks"; pass=$((pass+1)); } \
  || { echo "FAIL TOOL-dPlacedRequest-95 AC1 fixture 3: tracked '$sg95_tracked', or the target's checker ran and wrote its marker"; fail=$((fail+1)); }

# ---- TOOL-dBoundRoles-10 AC1 AC2 (S1, S2): the main-loop read arm, driver.reads over Read, Grep, Glob ----
# A fresh repository whose primary branch holds no policy file, so driver.reads reads its default
# state-reads-only; `sgdr-none` and `sgdr-probes` each commit a .governance/policy.toml setting
# none-scout-only and read-only-probes. The key is read at the landed revision, which in a clone with no
# remote is the local branch GOV_DEFAULT_BRANCH names, given per row; a branch that does not exist is a
# refused read. Every row pipes its payload through the hook's main, so against a copy of the hook whose
# read dispatch is cut from main the main-grep-default, main-read-none and policy-absent rows red: each
# read then exits 0 with nothing said. policy-absent runs the L15 copy, every script of this kit and no
# policy kit beside it. WHAT THIS DOES NOT CHECK: a value outside the key's three, which the policy
# reader refuses before the hook sees one; and the main loop's grep, find or cat run through Bash.
SGDR="$TMP/sgdr"
git init -q -b main "$SGDR" && $SGGIT -C "$SGDR" commit -q --allow-empty -m init
SGDR_MAIN=$(git -C "$SGDR" symbolic-ref --short HEAD)
SGDR_CWD=$(cd "$SGDR" && node -p 'process.cwd()')
for sgdr_v in none:none-scout-only probes:read-only-probes; do
  sgdr_blob=$(printf '[driver]\nreads = "%s"\n' "${sgdr_v#*:}" | git -C "$SGDR" hash-object -w --stdin)
  sgdr_tree=$(printf '100644 blob %s\tpolicy.toml\n' "$sgdr_blob" | git -C "$SGDR" mktree)
  sgdr_top=$(printf '040000 tree %s\t.governance\n' "$sgdr_tree" | git -C "$SGDR" mktree)
  git -C "$SGDR" update-ref "refs/heads/sgdr-${sgdr_v%%:*}" "$($SGGIT -C "$SGDR" commit-tree "$sgdr_top" -m "driver.reads ${sgdr_v#*:}")"
done
# run_read <name> <expected exit> <branch> <tool> <needle, empty for an empty stderr> [agent_type] [hook];
# SG7_PRELOAD, when set, is preloaded as run_shell_write preloads it.
run_read() {
  local payload got
  payload=$(node -e 'const d = { tool_name: process.argv[1], cwd: process.argv[2], session_id: "sgtest-dr", tool_input: { pattern: "x" } }; if (process.argv[3]) d.agent_type = process.argv[3]; console.log(JSON.stringify(d))' "$4" "$SGDR_CWD" "${6:-}")
  printf '%s' "$payload" | GOV_DEFAULT_BRANCH="$3" node ${SG7_PRELOAD:+-r "$SG7_PRELOAD"} "${7:-$HOOK}" >/dev/null 2>"$TMP/err"; got=$?
  if [ "$got" = "$2" ] && { if [ -z "$5" ]; then [ ! -s "$TMP/err" ]; else grep -qF -- "$5" "$TMP/err"; fi; }; then
    echo "ok   $1 (exit $got)"; pass=$((pass+1))
  else
    echo "FAIL $1 (exit $got, want $2${5:+, stderr carrying '$5'})"; sed 's/^/     /' "$TMP/err"; fail=$((fail+1))
  fi
}
run_read "DR-AC1 main-grep-default: the main loop's Grep, driver.reads unset -> deny naming the key and its value" 2 "$SGDR_MAIN" Grep 'driver.reads is state-reads-only'
run_read "DR-AC1 main-grep-default: ...and the scout as the driver's remedy" 2 "$SGDR_MAIN" Grep 'dispatch a scout, the gov-researcher role'
run_read "DR-AC1 the main loop's Glob, driver.reads unset -> deny" 2 "$SGDR_MAIN" Glob 'driver.reads is state-reads-only'
run_read "DR-AC1 main-read-default: the main loop's Read, driver.reads unset -> allow, nothing said" 0 "$SGDR_MAIN" Read ''
run_read "DR-AC1 the main loop's Grep under read-only-probes -> allow, nothing said" 0 sgdr-probes Grep ''
run_read "DR-AC1 main-read-none: the main loop's Read under none-scout-only -> deny naming the value" 2 sgdr-none Read 'driver.reads is none-scout-only'
run_read "DR-AC2 worker-grep: gov-researcher's Grep, driver.reads unset -> allow, nothing said" 0 "$SGDR_MAIN" Grep '' gov-researcher
run_read "DR-AC2 worker-grep: gov-researcher's Grep under none-scout-only -> allow, nothing said" 0 sgdr-none Grep '' gov-researcher
run_read "DR-AC2 policy-absent: no policy kit beside the hook, the main loop's Grep -> allow with the unarmed witness" 0 "$SGDR_MAIN" Grep 'driver.reads unarmed' '' "$TMP/nopol/hk/scratch-guard.js"
# TOOL-dBoundRoles-43 AC40 policy-refusal: the reader refuses the key, a branch that does not exist; against the
# arm that denied a refused read, both rows exit 2.
run_read "BR43-AC40 policy-refusal: the reader refuses, the main loop's Read -> allow with one witness naming the refusal" 0 sgdr-no-such-branch Read 'driver.reads unread'
run_read "BR43-AC40 policy-refusal: ...and the main loop's Grep too -> allow with the witness" 0 sgdr-no-such-branch Grep 'driver.reads unread'
# TOOL-dBoundRoles-92 AC4: a throw in the read arm refuses the main loop through main's catch and never a
# worker; with the catch's deny cut the first row exits 0. The preloaded stub makes fs.existsSync throw on the
# policy reader alone, as BR7-AC7's stub throws on its own target alone: a stub that threw on every path would
# end in the kit resolver's own catch instead.
printf '%s\n' 'const fs = require("fs"); const real = fs.existsSync; fs.existsSync = function (f) { if (String(f).endsWith("policy-mirror.js")) throw new Error("stub: existsSync throws"); return real(f) }' > "$TMP/sgdrthrow.js"
SG7_PRELOAD="$SG_TMP_N/sgdrthrow.js"
run_read "BR92-AC4 a throw in the read arm, the main loop's Grep -> deny naming the arm" 2 "$SGDR_MAIN" Grep 'the main-loop read arm threw'
run_read "BR92-AC4 a throw in the read arm, gov-researcher's Grep -> allow, nothing said" 0 "$SGDR_MAIN" Grep '' gov-researcher
unset SG7_PRELOAD

# ---- TOOL-dBoundRoles-50 AC9 AC16 AC17 (S9, S16, S17): the hooks kit's one fence walker. `readUnfencedLines`
# over a four-backtick fence holding a three-backtick line, then a separate five-backtick fence, yields only
# the lines outside both; a line opening with three backticks that holds a backtick after the run is text,
# CommonMark's info-string rule. `checkBuildable` over a spec whose quoted `# TOOL-bXFix-9` line sits inside
# a four-backtick fence holding a three-backtick line reads the real H1 after it, `TOOL-bXFix-1`.
# `readWorkOrderAllowance` over a prompt whose walk ends inside a fence denies the write, naming the line
# the fence opened at, and throws nothing. The failing case, owed at the close and not observed by the
# pass that wrote this: a walker that closes a fence on any run of three, under which the first, third and
# fourth rows red. WHAT IT DOES NOT CHECK: a tilde fence holding backticks, which the walker never
# closes on a backtick run whatever its length.
SGBR50="$TMP/sgbr50"
mkdir -p "$SGBR50/mem/builds/bXFix/spec" "$SGBR50/sess/subagents"
printf '%s\n' '````' '```' '# TOOL-bXFix-9 — the quoted one' '```' '````' '# TOOL-bXFix-1 — the real one' '' \
  '**Status:** INPROGRESS · rev-1 · 2026-11-23 · Tier-2' > "$SGBR50/mem/builds/bXFix/spec/2026-11-23-spec-TOOL-bXFix-1.md"
node -e '
const fs = require("fs"), path = require("path")
const sg = require(process.argv[1]), dir = process.argv[2], tick = "`"
const fence = (n) => tick.repeat(n)
const say = (name, ok, got) => console.log((ok ? "ok   " : "FAIL ") + name + (ok ? "" : " — got " + JSON.stringify(got)))
let got = [...sg.readUnfencedLines(["a", fence(4), "in", fence(3), "still in", fence(4), "b", fence(5), "x", fence(5), "c"].join("\n"))]
say("BR50-AC16 readUnfencedLines: a three-backtick line inside a four-backtick fence closes nothing, and a five-backtick fence yields nothing from inside",
    JSON.stringify(got) === JSON.stringify([[1, "a"], [7, "b"], [11, "c"]]), got)
got = [...sg.readUnfencedLines(["a", fence(3) + "run " + tick + "x" + tick, "b"].join("\n"))]
say("BR50-AC9 readUnfencedLines: a three-backtick run whose line holds a backtick after it opens no fence",
    got.length === 3 && got.every(([, l]) => l !== null), got)
got = sg.checkBuildable({ unit: "TOOL-bXFix-1", spec: "mem/builds/bXFix/spec/2026-11-23-spec-TOOL-bXFix-1.md" }, "bXFix", dir, "mem", Buffer.from(""))
say("BR50-AC9 checkBuildable: an H1 quoted inside a four-backtick fence holding a three-backtick line is content, the real H1 admits",
    got === "", got)
fs.writeFileSync(path.join(dir, "sess.jsonl"), "{}\n")
const prompt = ["<!-- gov:handoff role=gov-builder -->", "## Task", "", "### allowance", "", "- src/a.py", "", "### input:spec", "", fence(4), "open"].join("\n")
fs.writeFileSync(path.join(dir, "sess", "subagents", "agent-br50.jsonl"), JSON.stringify({ type: "user", message: { role: "user", content: prompt } }) + "\n")
try { got = sg.readWorkOrderAllowance({ transcript_path: path.join(dir, "sess.jsonl"), agent_id: "br50" }) } catch (e) { got = { threw: String(e) } }
say("BR50-AC17 readWorkOrderAllowance: a prompt ending inside a fence denies the write, naming the line it opened at, and throws nothing",
    typeof got.deny === "string" && got.deny.includes("a fence opened at line 10") && !got.entries, got)
// TOOL-dFurnishedOrders-6 S2: the locator the allowance reader shares with the answered-call hook.
got = sg.readWorkOrderText({ transcript_path: path.join(dir, "sess.jsonl"), agent_id: "br50" })
say("FO6-S2 readWorkOrderText: the first user record, whole, with the transcript it came from",
    got.text === prompt && String(got.from).endsWith("agent-br50.jsonl"), got)
fs.writeFileSync(path.join(dir, "sess", "subagents", "agent-fo6.jsonl"), "{\n")
got = sg.readWorkOrderText({ transcript_path: path.join(dir, "sess.jsonl"), agent_id: "fo6" })
say("FO6-S2 readWorkOrderText: a first record that does not parse is broken, and yields no text",
    typeof got.broken === "string" && got.broken.includes("does not parse") && got.text === undefined, got)
' "$HOOK" "$SGBR50" > "$TMP/br50.out" 2>&1
while IFS= read -r sgbr50_l; do
  case $sgbr50_l in
    ok\ *) echo "$sgbr50_l"; pass=$((pass+1)) ;;
    FAIL\ *) echo "$sgbr50_l"; fail=$((fail+1)) ;;
    *) echo "FAIL BR50 the walker program printed: $sgbr50_l"; fail=$((fail+1)) ;;
  esac
done < "$TMP/br50.out"
[ "$(grep -c '^ok   BR50-' "$TMP/br50.out")" = 4 ] || { echo "FAIL BR50 the walker program printed $(grep -c '^ok   BR50-' "$TMP/br50.out") ok rows of 4"; fail=$((fail+1)); }

# ---- TOOL-dBoundRoles-56 AC1 (S5): the three readers of a spec's H1 share the length rule. Five fixture specs,
# each one fence edge, go to `parse_spec_h1`, to the exported `checkBuildable` and to the kickoff writer's R4, which
# `--card --append` runs; each must read the live H1 and none the decoy a fence holds. The fixture tracks a stand-in
# id reader defining every id, as the kickoff suite's flat-reader arm does, so R3 never answers for R4. The staged break, owed at the close: R4's `fence = !fence` toggle back, which admits the first fixture's
# decoy. WHAT IT DOES NOT CHECK: a spec holding two live H1s, where R4 takes either and the other two the first.
SGBR56="$TMP/sgbr56"; SGBR56_MT="$HERE/../$SG_K_MEMORY_TREE"
if [ ! -f "$SG_WRITER" ] || [ ! -f "$SGBR56_MT/tree_lib.py" ]; then
  echo "SKIP BR56 the kickoff kit's writer is not at $SG_WRITER or memory-tree's tree_lib.py is not at $SGBR56_MT, so there are not three readers to compare"
else
  sgbr56_build=mem/builds/zHeadParity
  sgbr56_st='**Status:** INPROGRESS · rev-1 · 2026-11-24 · node d · Tier-2'
  mkdir -p "$SGBR56/$sgbr56_build/spec" "$SGBR56/$sgbr56_build/prompts" "$SGBR56/kit"
  printf 'print("# id-ere: TOOL-zHeadParity-[0-9]+")\nfor n in (1, 2, 3, 5, 11, 12, 14): print("TOOL-zHeadParity-" + str(n))\n' > "$SGBR56/kit/corpus_ids.py"
  printf 'MEMORY_ROOT=mem\n' > "$SGBR56/.memory-tree.conf"
  printf '# a brief\n' > "$SGBR56/$sgbr56_build/prompts/b.md"
  printf '%s\n' '````' '```' '# TOOL-zHeadParity-11 — quoted' '````' '# TOOL-zHeadParity-1 — live' '' "$sgbr56_st" > "$SGBR56/$sgbr56_build/spec/f1.md"
  printf '%s\n' '~~~' '```' '# TOOL-zHeadParity-12 — quoted' '~~~' '# TOOL-zHeadParity-2 — live' '' "$sgbr56_st" > "$SGBR56/$sgbr56_build/spec/f2.md"
  printf '%s\n' '```run `x`' '# TOOL-zHeadParity-3 — live' '' "$sgbr56_st" > "$SGBR56/$sgbr56_build/spec/f3.md"
  printf '%s\n' '```' '# TOOL-zHeadParity-14 — quoted' '' "$sgbr56_st" > "$SGBR56/$sgbr56_build/spec/f4.md"
  printf '%s\n' '    ```' '# TOOL-zHeadParity-5 — live' '' "$sgbr56_st" > "$SGBR56/$sgbr56_build/spec/f5.md"
  git init -q -b main "$SGBR56" && $SGGIT -C "$SGBR56" add -A 2>/dev/null && $SGGIT -C "$SGBR56" commit -q -m fixture
  write_card_store "$SGBR56"
  (cd "$SGBR56" && bash "$SG_WRITER" --card --write --session sgtest-br56 </dev/null >"$TMP/br56.out" 2>&1)
  sed -i "s/^READY — none yet\$/$SG_READY/" "$SGBR56/.git/gov/session-bindings/sgtest-br56.md"
  # Each of the three answers with one word per route asked: `admit`, `refuse` for a refusal by the H1
  # itself, or the refusal's own words, which match no expectation below.
  for sgbr56_row in \
    'f1 1 11 a decoy after a three-backtick line inside a four-backtick fence' \
    'f2 2 12 a decoy after a backtick line inside a tilde fence' \
    'f3 3 - a backtick line whose info string holds a backtick' \
    'f4 - 14 a fence never closed holding the only H1' \
    'f5 5 - a four-space-indented backtick line'; do
    read -r sgbr56_f sgbr56_live sgbr56_decoy sgbr56_label <<< "$sgbr56_row"
    sgbr56_rel="$sgbr56_build/spec/$sgbr56_f.md"; sgbr56_want="" sgbr56_kick="" sgbr56_ids=""
    sgbr56_id=none; [ "$sgbr56_live" = - ] || sgbr56_id="TOOL-zHeadParity-$sgbr56_live"
    for sgbr56_n in "$sgbr56_live=admit" "$sgbr56_decoy=refuse"; do
      [ "${sgbr56_n%%=*}" = - ] && continue
      sgbr56_want="$sgbr56_want ${sgbr56_n#*=}"; sgbr56_u="TOOL-zHeadParity-${sgbr56_n%%=*}"; sgbr56_ids="$sgbr56_ids $sgbr56_u"
      if printf '## route\n- build: zHeadParity\n- unit: %s · spec %s\n- brief: %s/prompts/b.md\n' "$sgbr56_u" "$sgbr56_rel" "$sgbr56_build" \
           | (cd "$SGBR56" && bash "$SG_WRITER" --card --append --session sgtest-br56 >"$TMP/br56.out" 2>&1); then
        sgbr56_kick="$sgbr56_kick admit"
      elif grep -qF "route R4 REFUSED" "$TMP/br56.out" && grep -qF "carries no unfenced H1 whose first token is $sgbr56_u;" "$TMP/br56.out"; then
        sgbr56_kick="$sgbr56_kick refuse"
      else
        sgbr56_kick="$sgbr56_kick $(tail -1 "$TMP/br56.out")"
      fi
    done
    sgbr56_py=$("$TESTPY" -c 'import sys; sys.path.insert(0, sys.argv[1]); from tree_lib import parse_spec_h1, read_text; hit = parse_spec_h1(sys.argv[3], read_text(sys.argv[2]), "mem", ["TOOL"]); print(hit[1] if hit else "none")' \
      "$SGBR56_MT" "$SGBR56/$sgbr56_rel" "$sgbr56_rel" 2>&1 | tr -d '\r')
    sgbr56_js=$(node -e '
const [hook, dir, spec, ...units] = process.argv.slice(1), sg = require(hook)
for (const unit of units) {
  const why = sg.checkBuildable({ unit, spec }, "zHeadParity", dir, "mem", Buffer.from(""))
  process.stdout.write(" " + (why === "" ? "admit" : / has H1 naming /.test(why) ? "refuse" : why))
}' "$HOOK" "$SGBR56" "$sgbr56_rel" $sgbr56_ids 2>&1)
    for sgbr56_n in "parse_spec_h1 reads $sgbr56_id;$sgbr56_py;$sgbr56_id" "checkBuildable answers$sgbr56_want;$sgbr56_js;$sgbr56_want" "R4 answers$sgbr56_want;$sgbr56_kick;$sgbr56_want"; do
      IFS=';' read -r sgbr56_name sgbr56_got sgbr56_exp <<< "$sgbr56_n"
      if [ "$sgbr56_got" = "$sgbr56_exp" ]; then echo "ok   BR56-AC1 $sgbr56_label: $sgbr56_name"; pass=$((pass+1))
      else echo "FAIL BR56-AC1 $sgbr56_label: $sgbr56_name — got '$sgbr56_got'"; fail=$((fail+1)); fi
    done
  done
fi

# ---- KICK-dKeptSession-13 AC5 (S7): the item-boundary step starts the verb detached, at a moved HEAD alone ----
# A scratch repository whose card file is owned by session sgtest-ib, routes the build tIb and holds an
# `item —` line. checkItemBoundary is called with a stub checker per case, each stub appending its argv to
# its own calls file, sleeping 5 s, then writing its done file. Holds when: `at` equal to HEAD, a role
# agent's payload, and a card another session owns start no stub; a stale `at` starts one, with the
# boundary verb's flags and `--out` naming `<common dir>/orientation/sgtest-ib.boundary`, the step
# returning before the stub is done; and a waiting `.boundary` file is returned and unlinked. Staged
# against a step that compares nothing, the at-equal-to-HEAD row reds; against a synchronous spawn, the
# return row. WHAT THIS DOES NOT CHECK: the verb the real checker runs, which the card-store plants cover.
sgib="$TMP/sgib"; sgib_r="$sgib/repo"; mkdir -p "$sgib/stubs" "$sgib_r/.claude"
git init -q -b main "$sgib_r" && printf 'x\n' > "$sgib_r/x.txt" && $SGGIT -C "$sgib_r" add x.txt && $SGGIT -C "$sgib_r" commit -q -m one
sgib_h=$(git -C "$sgib_r" rev-parse --short=8 HEAD)
sgib_c=$(cd "$sgib_r" && node -p 'process.cwd()')
mkdir -p "$sgib_r/.git/orientation"
# write_sgib_card <owner> <at, or none for no section>
write_sgib_card() {
  { printf '[.claude/orientation-card.md · Level 1 · a fixture direction]\ncard-owner — %s · absent\n## route\n- build: tIb\n' "$1"
    [ "$2" = none ] || printf '## pointers\nrecords — none\nforks — none\nitem — item.build.base@TOOL-tIb-1#aaaa0001 · at %s\n' "$2"
    printf 'READY — tIb\n[/.claude/orientation-card.md]\n'; } > "$sgib_r/.claude/orientation-card.md"
}
for sgib_s in equal role other stale ctx bare; do
  printf '#!/usr/bin/env bash\nprintf "%%s\\n" "$*" >> "%s"\nsleep 5\n: > "%s"\n' "$sgib/calls-$sgib_s" "$sgib/done-$sgib_s" > "$sgib/stubs/$sgib_s.sh"
done
# run_sgib <stub> <agent_type or -> — the step's elapsed ms, its return and whether the stub is done, one line
run_sgib() {
  node -e 'const m = require(process.argv[1]); const d = { hook_event_name: "PreToolUse", tool_name: "Bash", tool_input: { command: "true" }, session_id: "sgtest-ib", cwd: process.argv[2] }
    if (process.argv[4] !== "-") d.agent_type = process.argv[4]
    const t = Date.now(); const out = m.checkItemBoundary(d, {}, process.argv[3]); const ms = Date.now() - t
    console.log(ms + " " + JSON.stringify(out) + " " + require("fs").existsSync(process.argv[5]))' "$HOOK" "$sgib_c" "$sgib/stubs/$1.sh" "$2" "$sgib/done-$1" 2>&1
}
write_sgib_card sgtest-ib "$sgib_h"; run_sgib equal - > "$sgib/out-equal"
write_sgib_card sgtest-ib 00000000; run_sgib role gov-builder > "$sgib/out-role"
write_sgib_card sgtest-other 00000000; run_sgib other - > "$sgib/out-other"
write_sgib_card sgtest-ib 00000000; run_sgib stale - > "$sgib/out-stale"
write_sgib_card sgtest-ib none; run_sgib bare - > "$sgib/out-bare"
printf 'boundary — K1 → K2\n' > "$sgib_r/.git/orientation/sgtest-ib.boundary"
write_sgib_card sgtest-ib "$sgib_h"; run_sgib ctx - > "$sgib/out-ctx"
for sgib_i in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do [ -f "$sgib/calls-stale" ] && [ -f "$sgib/calls-bare" ] && break; sleep 1; done
sleep 1
for sgib_s in equal role other ctx; do
  [ ! -e "$sgib/calls-$sgib_s" ] && { echo "ok   KICK-dKeptSession-13 AC5 case $sgib_s starts no boundary verb"; pass=$((pass+1)); } \
    || { echo "FAIL KICK-dKeptSession-13 AC5 case $sgib_s started the boundary verb: $(<"$sgib/calls-$sgib_s") · $(<"$sgib/out-$sgib_s")"; fail=$((fail+1)); }
done
sgib_want="--card --boundary --build tIb --session sgtest-ib --out "
case "$(grep -c . "$sgib/calls-stale" 2>/dev/null);$(<"$sgib/calls-stale")" in
  "1;$sgib_want"*/orientation/sgtest-ib.boundary) echo "ok   KICK-dKeptSession-13 AC5 a stale at starts one detached --card --boundary, --out naming the .boundary file"; pass=$((pass+1)) ;;
  *) echo "FAIL KICK-dKeptSession-13 AC5 a stale at starts one detached --card --boundary: $(cat "$sgib/calls-stale" 2>&1) · $(<"$sgib/out-stale")"; fail=$((fail+1)) ;;
esac
case "$(<"$sgib/out-stale")" in
  *' "" false') echo "ok   KICK-dKeptSession-13 AC5 the step returned before the stub was done"; pass=$((pass+1)) ;;
  *) echo "FAIL KICK-dKeptSession-13 AC5 the step returned before the stub was done: $(<"$sgib/out-stale")"; fail=$((fail+1)) ;;
esac
[ "$(grep -c . "$sgib/calls-bare" 2>/dev/null)" = 1 ] && { echo "ok   KICK-dKeptSession-13 AC5 a card with no ## pointers starts the verb"; pass=$((pass+1)); } \
  || { echo "FAIL KICK-dKeptSession-13 AC5 a card with no ## pointers starts the verb: $(<"$sgib/out-bare")"; fail=$((fail+1)); }
case "$(<"$sgib/out-ctx")" in
  *' "boundary — K1 → K2" '*) [ ! -e "$sgib_r/.git/orientation/sgtest-ib.boundary" ] \
    && { echo "ok   KICK-dKeptSession-13 AC5 a waiting .boundary file is returned and unlinked"; pass=$((pass+1)); } \
    || { echo "FAIL KICK-dKeptSession-13 AC5 the .boundary file was returned and left in place"; fail=$((fail+1)); } ;;
  *) echo "FAIL KICK-dKeptSession-13 AC5 a waiting .boundary file is returned: $(<"$sgib/out-ctx")"; fail=$((fail+1)) ;;
esac
for sgib_i in 1 2 3 4 5 6 7 8; do [ -f "$sgib/done-stale" ] && [ -f "$sgib/done-bare" ] && break; sleep 1; done

# ---- KICK-dKeptSession-8 AC1-AC4, AC6, AC7: the actions.free arm over each value and pointer ----
# Each case of actions-free.fixture.sh, beside this file, builds its own scratch repository holding
# copies of this kit's hooks, a card file whose ## pointers the case writes, and stubs of the policy
# reader and the kickoff checker, then prints one line per call: `<case> · <value> · <call> · exit
# <code> · <stderr>`. Each row reads one line. Staged against the base hook, which admits a Bash write
# with no item in flight, every refusal row exits 0 and reds, and the unarmed rows print no line.
# WHAT THIS DOES NOT CHECK: the real policy reader, the real kickoff checker, or a card file the card
# engine wrote; rule 9's spawn rows are the spawn guard's own suite's.
sgaf="$TMP/sgaf"; mkdir -p "$sgaf"
for sgaf_p in probes-none probes-item reads-none anything-none no-pointers no-route other-owner throw no-helper refusal item-skipped item-malformed commit-item commit-tree commit-unoriented commit-unreadable lane-open lane-shut records-write records-commit commit-stages routes-values device-targets commit-unready; do
  bash "$HERE/actions-free.fixture.sh" --plant "$sgaf_p" > "$sgaf/$sgaf_p" 2>&1
done
# check_free_line <name> <case> <value> <call> <what follows the call: exit <code>, or the log's count> [needle ...]:
# every needle present, a `!needle` absent
check_free_line() {
  local name=$1 out="$sgaf/$2" pre="$2 · $3 · $4 · " want=$5 line ok=1 nd; shift 5
  line=$(grep -F -- "$pre" "$out" | head -n 1)
  case $line in "$pre$want · "*) ;; *) ok=0 ;; esac
  for nd in "$@"; do
    case $nd in
      '!'*) case $line in *"${nd#!}"*) ok=0 ;; esac ;;
      *) case $line in *"$nd"*) ;; *) ok=0 ;; esac ;;
    esac
  done
  if [ "$ok" = 1 ]; then echo "ok   $name"; pass=$((pass+1))
  else echo "FAIL $name: ${line:-no line for $pre in $(head -c 400 "$out")}"; fail=$((fail+1)); fi
}
check_free_line "KICK-dKeptSession-8 AC1 git status at item none under read-only-probes is admitted" probes-none read-only-probes 'git status' "exit 0" '(empty stderr)'
check_free_line "KICK-dKeptSession-8 AC1 echo x > f is refused, class write" probes-none read-only-probes 'echo x > f' "exit 2" 'actions.free (read-only-probes)' 'this Bash write' 'item — none'
check_free_line "KICK-dKeptSession-8 AC1 git commit is refused, class commit" probes-none read-only-probes 'git commit -m x' "exit 2" 'actions.free (read-only-probes)' 'this Bash commit' 'item — none'
check_free_line "KICK-dKeptSession-8 AC1 git push is refused, class push" probes-none read-only-probes 'git push' "exit 2" 'actions.free (read-only-probes)' 'this Bash push' 'item — none'
check_free_line "KICK-dKeptSession-8 AC1 an Edit the route admits is refused, class write" probes-none read-only-probes 'Edit src/a.js' "exit 2" 'actions.free (read-only-probes)' 'this Edit write' 'item — none'
# dBoundRoles' reconcile, the review's M2 and M3: the class reads this kit's one write scan with the payload's cwd
# and tool, and the git shapes and heads over the same tool's view. Staged red: the scan's two arguments cut reds the
# apply and {cp a q} rows, the old scanner the sed and [[ ]] rows, and a view or head scan without the tool the rest.
check_free_line "RECONCILE M2 sed -i is refused, class write" probes-none read-only-probes 'sed -i s/a/b/ f' "exit 2" 'this Bash write'
check_free_line "RECONCILE M2 a comparison is a read" probes-none read-only-probes '[[ 2 > 1 ]] && ls' "exit 0" '(empty stderr)'
check_free_line "RECONCILE M2 a patch file relative to the payload cwd is refused, class write" probes-none read-only-probes 'git apply p.diff' "exit 2" 'this Bash write'
check_free_line "RECONCILE M3 a write inside a PowerShell block is refused, class write" probes-none read-only-probes 'ps {cp a q}' "exit 2" 'this PowerShell write'
check_free_line "RECONCILE M3 a PowerShell push after a trailing backslash is refused, class push" probes-none read-only-probes 'ps ls; git push' "exit 2" 'this PowerShell push'
check_free_line "RECONCILE M3 a PowerShell commit after a trailing backslash is refused, class commit" probes-none read-only-probes 'ps ls; git commit' "exit 2" 'this PowerShell commit'
check_free_line "RECONCILE M3 a push inside a PowerShell block comment is a read" probes-none read-only-probes 'ps <# git push #> ls' "exit 0" '(empty stderr)'
check_free_line "RECONCILE M3 a boundary command in a PowerShell block is admitted under item-reads-only" reads-none item-reads-only 'ps { position.py }' "exit 0" '(empty stderr)'
for sgaf_v in read-only-probes item-reads-only recorded-anything; do
  for sgaf_c in 'echo x > f' 'git commit -m x' 'git push' 'Edit src/a.js'; do
    check_free_line "KICK-dKeptSession-8 AC2 $sgaf_c inside the item in flight is admitted under $sgaf_v" probes-item "$sgaf_v" "$sgaf_c" "exit 0" '(empty stderr)'
  done
done
check_free_line "KICK-dKeptSession-8 AC3 git status at item none under item-reads-only is refused, class read" reads-none item-reads-only 'git status' "exit 2" 'actions.free (item-reads-only)' 'this Bash read'
check_free_line "KICK-dKeptSession-8 AC3 the position engine's --boundary is admitted" reads-none item-reads-only 'position.py --boundary' "exit 0" '(empty stderr)'
check_free_line "KICK-dKeptSession-8 AC3 the kickoff checker's --card --boundary is admitted" reads-none item-reads-only 'manifest-check.sh --card --boundary' "exit 0" '(empty stderr)'
check_free_line "KICK-dKeptSession-8 AC4 echo x > f under recorded-anything is admitted" anything-none recorded-anything 'echo x > f' "exit 0" '(empty stderr)'
check_free_line "KICK-dKeptSession-8 AC4 git status under recorded-anything is admitted" anything-none recorded-anything 'git status' "exit 0" '(empty stderr)'
check_free_line "KICK-dKeptSession-8 AC4 the log holds one line, the write, naming the session" anything-none recorded-anything 'log' '1 line(s)' ' · tFixSession-1 · write · Bash · item none' '!· read ·'
check_free_line "KICK-dKeptSession-8 AC6 a card file with no ## pointers adds no arm and prints nothing" no-pointers read-only-probes 'echo x > f' "exit 0" '(empty stderr)'
check_free_line "KICK-dKeptSession-8 AC6 pointers and no route admit with the unarmed line" no-route read-only-probes 'echo x > f' "exit 0" 'scratch-guard: actions.free unarmed — ' 'routes no build'
check_free_line "KICK-dKeptSession-8 AC6 pointers owned by another session admit with the unarmed line" other-owner read-only-probes 'echo x > f' "exit 0" 'scratch-guard: actions.free unarmed — ' 'tFixOther-2'
check_free_line "KICK-dKeptSession-8 AC6 a card file that does not read refuses, naming the arm" throw read-only-probes 'echo x > f' "exit 2" 'the actions.free arm threw'
check_free_line "KICK-dKeptSession-8 AC7 no policy reader reads the default, refusing with one NOTE" no-helper '(no policy reader)' 'echo x > f' "exit 2" 'actions.free (read-only-probes) refuses this Bash write' 'NOTE — no policy kit resolves beside this hook, so actions.free reads read-only-probes'
check_free_line "KICK-dKeptSession-8 AC7 a refused read reads the default, refusing with one NOTE" refusal '(a PolicyRefusal)' 'echo x > f' "exit 2" 'actions.free (read-only-probes) refuses this Bash write' 'NOTE — actions.free could not be read (' ', so it reads read-only-probes'
# KICK-dKeptSession-43 AC1-AC3: the card engine's `item — skipped: <why> · at <sha8>` line leaves the arm
# unarmed and says so, and any other line refuses naming it. Staged against KICK-dKeptSession-8's arm,
# which parses the skipped line as malformed, the two skipped rows exit 2 and red.
check_free_line "KICK-dKeptSession-43 AC1 echo x > f at a skipped item pointer admits with the unarmed line" item-skipped read-only-probes 'echo x > f' "exit 0" 'scratch-guard: actions.free unarmed — item pointer skipped: no loop kit position.py resolves in this tree'
check_free_line "KICK-dKeptSession-43 AC2 git commit at a skipped item pointer admits with the unarmed line" item-skipped read-only-probes 'git commit -m x' "exit 0" 'scratch-guard: actions.free unarmed — item pointer skipped: no loop kit position.py resolves in this tree'
check_free_line "KICK-dKeptSession-43 AC3 a malformed item pointer refuses, naming the line" item-malformed read-only-probes 'echo x > f' "exit 2" 'the actions.free arm threw' 'item pointer malformed: item — ???'
# KICK-aKeptRoute-2 AC2-AC5: a commit refused for a card reason ends with every unmet card precondition,
# one `  <key> — <what>: <command>` line each under one heading. Each of the four commit- cases plants its
# own stored card and card file; a row's needle opens with the fixture's line joint, so the arm's own
# `item — none` is no item row. Staged against the base hook every commit exits 2 with no heading, so
# all five rows red. WHAT THIS DOES NOT CHECK: a card the real engine wrote (KICK-aKeptRoute-3), or
# that a listed command succeeds.
sgaf_h='Card preconditions this commit does not meet, each with the command that meets it:'
check_free_line "KICK-aKeptRoute-2 AC2 a commit refused at item none lists the item row and its command" commit-item read-only-probes 'git commit -m x' "exit 2" 'actions.free (read-only-probes) refuses this Bash commit' 'Run the act inside the item that owns it, or file it as an intake.' "$sgaf_h" ' ¶   item — ' '--card --boundary --build tFix' '! ¶   ready — ' '! ¶   tree — ' '! ¶   route — '
check_free_line "KICK-aKeptRoute-2 AC2 a write refused at item none carries no list" commit-item read-only-probes 'echo x > f' "exit 2" 'this Bash write' '!Card preconditions'
check_free_line "KICK-aKeptRoute-2 AC3 a commit from another tree lists the tree and the item together" commit-tree read-only-probes 'git commit -m x' "exit 2" 'BLOCKED by scratch-guard: orientation card' 'the card was written in another tree' "$sgaf_h" ' ¶   tree — ' ' ¶   item — ' '! ¶   ready — ' '! ¶   route — '
check_free_line "KICK-aKeptRoute-2 AC4 an un-oriented card in another tree lists READY, the tree and the route" commit-unoriented read-only-probes 'git commit -m x' "exit 2" 'BLOCKED by scratch-guard: orientation card' 'this session has not kicked off' "$sgaf_h" ' ¶   ready — ' ' ¶   tree — ' ' ¶   route — ' 'under ## route: /session-kickoff' '! ¶   item — '
check_free_line "KICK-aKeptRoute-2 AC5 a card file that does not read leaves the refusal standing, the item unjudged" commit-unreadable read-only-probes 'git commit -m x' "exit 2" 'BLOCKED by scratch-guard: orientation card' ' ¶   ready — ' ' ¶   route — ' '! ¶   item — ' '! ¶   tree — '
# TOOL-dSettledFork-3 AC1-AC6: at item none the default admits a red fix and the routed build's records, every
# path the act names covered, and refuses the rest with two more lines. Staged against the base hook
# every row admitted under the default exits 2 and reds, and every commit or write it refuses lacks the
# two added lines and reds; the push row and the five AC6 rows hold what the base answers.
# WHAT THIS DOES NOT CHECK: the real ledger, descriptor or lane key, or a card the real engine wrote.
# These 37 rows raise FLOOR_ASSERTIONS from 889 to 926: 4 for AC1, 6 each for AC2, AC3 and AC4, 10 for
# AC5 and 5 for AC6, counted by hand under the pin's rule.
sgaf_two='Two acts are admitted at item — none: a red fix, while a leg is recorded red on this branch, and the records of tFix, below memory/builds/tFix/.'
sgaf_stage='stage first, then commit in a call of its own'
check_free_line "TOOL-dSettledFork-3 AC1 an Edit of a product path passes while a leg is red" lane-open read-only-probes 'Edit src/a.js' "exit 0" 'open red leg(s): tFix leg'
check_free_line "TOOL-dSettledFork-3 AC1 a commit staging it alone passes" lane-open read-only-probes 'commit src/a.js' "exit 0" 'open red leg(s): tFix leg'
check_free_line "TOOL-dSettledFork-3 AC1 another build's record beside the fix refuses" lane-open read-only-probes 'commit src/a.js and tOther' "exit 2" "$sgaf_two" 'neither: memory/builds/tOther/build/r.md'
check_free_line "TOOL-dSettledFork-3 AC1 an Edit of another build's record refuses" lane-open read-only-probes 'Edit tOther' "exit 2" "$sgaf_two" 'outside the records of tFix'
for sgaf_v in absent ok off; do
  for sgaf_c in 'Edit src/a.js' 'commit src/a.js'; do
    check_free_line "TOOL-dSettledFork-3 AC2 $sgaf_c refuses, the red row or the lane key reading $sgaf_v" lane-shut read-only-probes "$sgaf_c, $sgaf_v" "exit 2" "$sgaf_two" 'the red-fix lane is shut'
  done
done
check_free_line "TOOL-dSettledFork-3 AC3 a Write of the routed build's record passes" records-write read-only-probes 'Write tFix' "exit 0" 'the records of tFix' '!Two acts'
check_free_line "TOOL-dSettledFork-3 AC3 a redirect into its folder passes" records-write read-only-probes 'echo > tFix' "exit 0" 'the records of tFix' '!Two acts'
check_free_line "TOOL-dSettledFork-3 AC3 a Write of another build's record refuses" records-write read-only-probes 'Write tOther' "exit 2" "$sgaf_two" 'outside the records of tFix'
check_free_line "TOOL-dSettledFork-3 AC3 a Write of a generated index refuses" records-write read-only-probes 'Write LIVE.md' "exit 2" "$sgaf_two" 'memory/LIVE.md'
check_free_line "TOOL-dSettledFork-3 AC3 a redirect to a computed path refuses" records-write read-only-probes 'echo > $X' "exit 2" "$sgaf_two" 'cannot be placed'
check_free_line "TOOL-dSettledFork-3 AC3 one command writing a record and a product path refuses" records-write read-only-probes 'echo > tFix and src' "exit 2" "$sgaf_two" 'neither: src/a.js'
check_free_line "TOOL-dSettledFork-3 AC4 a commit staging a record alone passes" records-commit read-only-probes 'commit tFix' "exit 0" 'the records of tFix' '!Two acts'
check_free_line "TOOL-dSettledFork-3 AC4 a declared generated index beside it passes" records-commit read-only-probes 'commit tFix and LIVE.md' "exit 0" 'the records of tFix' '!Two acts'
check_free_line "TOOL-dSettledFork-3 AC4 another build's record beside it refuses" records-commit read-only-probes 'commit tOther' "exit 2" "$sgaf_two" 'neither: memory/builds/tOther/build/r.md'
check_free_line "TOOL-dSettledFork-3 AC4 a product path beside it refuses" records-commit read-only-probes 'commit tFix and src' "exit 2" "$sgaf_two" 'neither: src/a.js'
check_free_line "TOOL-dSettledFork-3 AC4 a commit with nothing staged refuses" records-commit read-only-probes 'commit nothing' "exit 2" "$sgaf_two" 'nothing is staged'
check_free_line "TOOL-dSettledFork-3 AC4 an index no descriptor declares refuses" records-commit read-only-probes 'commit LIVE.md undeclared' "exit 2" "$sgaf_two" 'neither: memory/LIVE.md'
for sgaf_c in 'git commit -am x' 'git commit -m x -- src/a.js' 'git commit --amend -m x' 'git -c core.hooksPath=/x commit -m x' 'git add src/a.js && git commit -m x' 'GIT_INDEX_FILE=.git/other git commit -m x' 'cd src && cd .. && git commit -m x'; do
  check_free_line "TOOL-dSettledFork-3 AC5 $sgaf_c refuses with the remedy" commit-stages read-only-probes "$sgaf_c" "exit 2" "$sgaf_two" "$sgaf_stage"
done
check_free_line "TOOL-dSettledFork-3 AC5 a commit and a push in one command refuse as a push" commit-stages read-only-probes 'git commit -m x && git push' "exit 2" 'this Bash push' '!Two acts'
check_free_line "TOOL-dSettledFork-3 AC5 a read beside the commit and a message naming git add pass" commit-stages read-only-probes 'git status && git commit -q -m "x; git add y" 2>&1 | tail -n 3' "exit 0" 'the records of tFix' '!Two acts'
check_free_line "TOOL-dSettledFork-3 AC5 a commit behind one cd inside the tree passes" commit-stages read-only-probes 'cd src && git commit --message=x' "exit 0" 'the records of tFix' '!Two acts'
check_free_line "TOOL-dSettledFork-3 AC6 Write tFix refuses under item-reads-only with the base text" routes-values item-reads-only 'Write tFix' "exit 2" 'actions.free (item-reads-only) refuses' '!Two acts'
check_free_line "TOOL-dSettledFork-3 AC6 Write tFix passes under recorded-anything" routes-values recorded-anything 'Write tFix' "exit 0" '(empty stderr)'
check_free_line "TOOL-dSettledFork-3 AC6 commit tFix refuses under item-reads-only with the base text" routes-values item-reads-only 'commit tFix' "exit 2" 'actions.free (item-reads-only) refuses' '!Two acts'
check_free_line "TOOL-dSettledFork-3 AC6 commit tFix passes under recorded-anything" routes-values recorded-anything 'commit tFix' "exit 0" '(empty stderr)'
check_free_line "TOOL-dSettledFork-3 AC6 the log holds both acts" routes-values recorded-anything 'log' "2 line(s)" ' · write · Write · ' ' · commit · Bash · '
# TOOL-dSettledFork-7 AC1-AC3, AC5: only a real device is set aside, every other target is placed where the
# shell writes it, and a refused commit of the routed build's records lists no item row. Staged with the
# BASE DEVICE_NAME `/^(?:nul|con|\/dev\/.+)$/i` restored, the /dev/.. and /dev/zero rows exit 0 and red, and
# so does the checkShellWrites row, which answers null; on win32 it reds too with the buildNativePath
# normalize cut. With the item reader's checkFreeRoutes read cut, the commit tFix row lists the item row
# and reds. WHAT THIS DOES NOT CHECK: a device spelling outside the set that a host treats as a device, a
# backslash spelling, or a symlink among the dot segments. These 7 rows raise FLOOR_ASSERTIONS from 940
# to 947: 4 device-targets rows, 2 commit-unready rows and the checkShellWrites row, counted by hand.
check_free_line "TOOL-dSettledFork-7 AC1 a record beside a /dev/.. spelling of a product path refuses" device-targets read-only-probes 'echo > tFix and /dev/..' "exit 2" "$sgaf_two" '/dev/..'
check_free_line "TOOL-dSettledFork-7 AC2 a record beside every real device passes" device-targets read-only-probes 'echo > tFix and devices' "exit 0" 'the records of tFix' '!Two acts'
check_free_line "TOOL-dSettledFork-7 AC2 a real device alone names no path" device-targets read-only-probes 'echo > /dev/null alone' "exit 2" 'it names no path this check can judge'
check_free_line "TOOL-dSettledFork-7 AC2 a record beside /dev/zero refuses" device-targets read-only-probes 'echo > tFix and /dev/zero' "exit 2" "$sgaf_two" '/dev/zero'
check_free_line "TOOL-dSettledFork-7 AC5 a records commit refused for its READY line lists no item row" commit-unready read-only-probes 'commit tFix' "exit 2" "$sgaf_h" ' ¶   ready — ' '! ¶   item — '
check_free_line "TOOL-dSettledFork-7 AC5 a product commit refused for its READY line lists the item row" commit-unready read-only-probes 'commit src' "exit 2" "$sgaf_h" ' ¶   ready — ' ' ¶   item — '
sgdv="$TMP/sgdv"; mkdir -p "$sgdv" && git -C "$sgdv" init -q -b main
sgdv_w=$(cd "$sgdv" && { pwd -W 2>/dev/null || pwd; })
sgdv_out=$(node -e '
const g = require(process.argv[1]); const w = process.argv[2]; const u = w.replace(/^([A-Za-z]):/, (m, l) => "/" + l)
const run = (c) => JSON.stringify(g.checkShellWrites(c, { tool_name: "Bash", cwd: w, agent_type: "gov-spec-writer", session_id: "s" }, { CLAUDE_PROJECT_DIR: w }))
console.log(run("echo x > /dev/.." + u + "/f.md")); console.log(run("echo x > /dev/null"))' "$HERE/scratch-guard.js" "$sgdv_w" 2>&1 | tr -d '\r')
case "$(printf '%s\n' "$sgdv_out" | sed -n 1p)|$(printf '%s\n' "$sgdv_out" | sed -n 2p)" in
  '{"witness":'*'allowance not located'*'|null') echo "ok   TOOL-dSettledFork-7 AC3 checkShellWrites places a /dev/.. target inside the repository and sets /dev/null aside"; pass=$((pass+1)) ;;
  *) echo "FAIL TOOL-dSettledFork-7 AC3 checkShellWrites over /dev/.. and /dev/null: $sgdv_out"; fail=$((fail+1)) ;;
esac

# ---- TOOL-aTetheredBrood-4: the leak rows of leak-rows.js and the wait that replaces them ---------
# Two drivers print `ok   <name>` and `FAIL <name>` lines, read by check_leak_lines, which reds on any
# other number of them than it was told, so a driver that died reads as a failure. The node driver
# asks checkLeak the two tables, then a copy of leak-rows.js per removed step, and each copy must
# answer its table WRONG: the removed steps are the arms' seen-red, re-observed on every run. WHAT
# THIS DOES NOT CHECK: the rows over real usage, which is the transcript count of the build's record;
# and wait.py on POSIX beyond what this host is.
sglk="$TMP/sglk"; mkdir -p "$sglk/breaks" "$sglk/lone" "$sglk/throws" "$sglk/uncalled"
SG_PM=process-monitor
SG_PM_DIR=$(resolve_kit_dir "$TESTPY" "$SG_PM" wait.py "$HERE") || exit 2
# check_leak_lines <file> <want> <name> — counts a driver's lines into pass and fail
check_leak_lines() {
  local line got=0
  while IFS= read -r line; do
    case $line in
      'ok   '*) pass=$((pass+1)); got=$((got+1)); printf '%s\n' "${line%$'\r'}" ;;
      'FAIL '*) fail=$((fail+1)); got=$((got+1)); printf '%s\n' "${line%$'\r'}" ;;
    esac
  done < "$1"
  [ "$got" = "$2" ] || { echo "FAIL $3: $got verdict lines, want $2"; head -c 600 "$1"; fail=$((fail+1)); }
}
node - "$HERE" "$sglk/breaks" > "$sglk/table.out" 2>&1 <<'LEAKJS'
const fs = require('fs')
const path = require('path')
const [hooks, breaks] = process.argv.slice(2)
const sg = require(path.join(hooks, 'scratch-guard.js'))
const src = path.join(hooks, 'leak-rows.js')
const hits = [
  ['for i in $(seq 1 20); do read -t 0.2 < <(tail -f /dev/null); done', 'R1'],
  ['read -t 5 < <(sleep 60)', 'R1'],
  ['mapfile -t a < <(while true; do sleep 1; done)', 'R1'],
  ["timeout 60 bash -c 'read -t 1 < <(tail -f /dev/null)'", 'R1'],
  ['tail -f x | grep -m1 hit', 'R2'],
  ['coproc tail -f /dev/null; echo ok', 'R2'],
  ['setsid tail -f x > o &', 'R2'],
  ["bash -c 'tail -f x'", 'R2'],
  ['timeout 5 tail -f x & tail -f y', 'R2'],
  ["bash -c \"bash -c 'tail -f x'\"", 'R2'],
  ['coproc W { tail -f x; }', 'R2'],
  ['/usr/bin/coproc tail -f x', 'R2'],
  ['read < <(until false; do :; done)', 'R1'],
]
const misses = [
  'timeout 590 tail -f x',
  "timeout 60 bash -c 'tail -f x | grep -m1 y'",
  'tail --pid=42 -f x',
  'tail -n 5 x',
  'echo setsid tail -f x',
  "echo 'tail -f x'",
  'cat <<EOF\ntail -f x\nread < <(tail -f x)\nEOF',
  'ls # tail -f x; read < <(tail -f x)',
  'diff <(sort a) <(sort b)',
  'while read -r l; do echo "$l"; done < <(grep x y)',
  'read x < <(sleep 1; echo done)',
  'head -1 < <(yes)',
  'sleep 300 &',
  'nohup sleep 300 &',
  'read < <(while true; do ls && break; done)',
  "echo bash -c 'read < <(tail -f x)'",
]
// TOOL-aTetheredBrood-10 AC6 AC7: each idiom in every context, generated. Where bash runs the command
// it wants the idiom's row, R1 in a process substitution; where it does not, null.
const runs = [(i) => `x=$(${i})`, (i) => `x="$(${i})"`, (i) => `x=\`${i}\``, (i) => `x="\`${i}\`"`,
  (i) => `cat <<EOF\n$(${i})\nEOF`, (i) => `cat <(${i})`]
const idles = [(i) => `echo '$(${i})'`, (i) => `cat <<'EOF'\n$(${i})\nEOF`, (i) => `ls # "$(${i})"`, (i) => `ls # \`${i}\``]
const idioms = [['read -t 5 < <(tail -f /dev/null)', 'R1'], ['tail -f x | grep -m1 y', 'R2']]
for (const [idiom, row] of idioms) {
  runs.forEach((f, k) => hits.push([f(idiom), k === runs.length - 1 ? 'R1' : row]))
  idles.forEach((f) => misses.push(f(idiom)))
}
hits.push(["timeout 60 bash -c 'x=\"$(read -t 1 < <(tail -f /dev/null))\"'", 'R1'])
misses.push("timeout 60 bash -c 'x=\"$(tail -f y)\"'")
// TOOL-aTetheredBrood-11 AC2 AC3: a substitution opened in a heredoc body ends inside that body.
misses.push('cat <<EOF\nX=$(pwd)\ntail -f x\nEOF', 'cat <<EOF\nX=$(pwd)\nread < <(sleep 5)\nEOF',
  "cat <<EOF\n$(echo it's\nEOF\necho '; tail -f x; '", "cat <<EOF\n`echo it's\nEOF\necho '; tail -f x; '")
// TOOL-aTetheredBrood-12 AC3: one miss per escape skip of the walk, each reported once its skip is gone.
misses.push("echo \\\"'$(tail -f x)'\\\"", "echo \"\\$(tail -f x)\"", "echo \"`echo \\``\" '$(tail -f x)'")
// TOOL-aTetheredBrood-13 M2: every heredoc form with a second << later on its opener line
for (const [form, row] of [['<<EOF', 'R2'], ['<<-EOF', 'R2'], ["<<'EOF'", null], ['<<"EOF"', null]]) {
  for (const after of [" | sed 's/<</x/' > a.md", ' # <<x']) {
    const c = `cat ${form}${after}\nuse \`tail -f log\` to watch\n${form === '<<-EOF' ? '\t' : ''}EOF`
    if (row) hits.push([c, row]); else misses.push(c)
  }
}
hits.push(
  ["bash -c 'x=\"$(tail -f y)\"'", 'R2'],            // M3, the unread disjunct
  ["bash -c 'x=`tail -f y`'", 'R2'],                  // M3, the unread disjunct
  ["# <<'E'\nx=\"$(tail -f y)\"\nE", 'R2'],           // M4, the opener filter
  ['grep a <<< hello\ntail -f log', 'R2'],            // M1, the anchor
  ['echo $((1+2))\ncat <<EOF\n$(tail -f x)\nEOF', 'R2'], // the end of an arithmetic
  ['read -t 5 <<< "$(tail -f /dev/null)"', 'R2'],     // L1, unit 10's AC6
  ['echo a#"$(tail -f x)"', 'R2'],                    // a # inside a word opens no comment
)
misses.push(
  "echo '<<E'\necho '$(tail -f x)'\nE",                              // M4, the opener filter
  "grep a <<< hello\ngit commit -m 'docs: never $(tail -f x) here'", // M1, the anchor
  "grep a <<< hello\necho 'see `tail -f y`'",                        // M1, the anchor
  "echo $((n<<shift))\necho 'x $(tail -f z)'",                       // M1, an arithmetic
  "((n<<shift))\necho 'x $(tail -f z)'",                             // M1, an arithmetic
  "echo \"$((n<<shift))\"\necho 'x $(tail -f z)'",                   // M1, an arithmetic in quotes
  "x=\"$(echo a)\"'`tail -f y`'",                                    // the close of a level
  "x=\"a\" '`tail -f y`'",                                            // the close of a quoted run
  '# "$(tail -f x)"',                                                // a comment at offset 0
)
// TOOL-aTetheredBrood-13 red fix: a quoted <<EOF whose span never ends hides no later heredoc's span.
misses.push("echo 'x <<EOF'\ncat <<'E'\nx=\"$(tail -f y)\"\nE")
hits.push(["echo 'x <<EOF'\ncat <<E\n$(tail -f y)\nE", 'R2'])
const both = 'tail -f x; read < <(sleep 5)'
const renderVerdict = (ok, name, why) => console.log(`${ok ? 'ok  ' : 'FAIL'} TOOL-aTetheredBrood-4 ${name}${ok ? '' : ': ' + why}`)
const scanWrong = (m, s = sg) => {
  const out = []
  for (const [c, row] of hits) { const g = m.checkLeak(c, s); if (!g || g.row !== row) out.push(`${c} -> ${g && g.row}`) }
  for (const c of misses) { const g = m.checkLeak(c, s); if (g) out.push(`${c} -> ${g.row}`) }
  const g = m.checkLeak(both, s)
  if (!g || g.row !== 'R1') out.push(`both rows -> ${g && g.row}`)
  return out
}
const real = require(src)
for (const [c, row] of hits) { const g = real.checkLeak(c, sg); renderVerdict(g && g.row === row, `AC1 ${c.replace(/\n/g, '\\n')} -> ${row}`, g && g.row) }
for (const c of misses) { const g = real.checkLeak(c, sg); renderVerdict(!g, `AC2 ${JSON.stringify(c)} -> null`, g && g.row) }
const g = real.checkLeak(both, sg)
renderVerdict(g && g.row === 'R1' && g.text === 'sleep 5', 'AC3 both rows, the R2 text first -> R1', g && g.row)
renderVerdict(real.scanLeaks(both, sg).map((h) => h.row).join() === 'R2,R1', 'AC3 scanLeaks answers both', 'not R2,R1')
const bodies = typeof real.scanExpansions === 'function'
  ? JSON.stringify(real.scanExpansions('cat <<EOF\n$(date)\nEOF\nls', sg).map((e) => e.text)) : 'no scanExpansions export'
renderVerdict(bodies === '["date"]', 'TOOL-aTetheredBrood-11 AC1 a heredoc body\'s $( ends in its body', bodies)
const text = fs.readFileSync(src, 'utf8')
const steps = {
  'the substitution scan': ['const out = scanSubstitutions(text, sg).map(', 'const out = [].map('],
  'the expansion scan': ['for (const e of scanExpansions(text, sg))', 'for (const e of [])'],
  'the coproc step': ['(coproc|setsid)$', '(coprocX|setsid)$'],
  'the -c recursion': ['const bodies = depth < 2 ?', 'const bodies = depth < 0 ?'],
  'the quoted-text view': ['return sg.buildCommandView(text)', 'return text'],
  'the R2 test at depth 0': ['(depth === 0 || unread || bodies.length)', '(unread || bodies.length)'],
  'the R2 test of an unread body': ['(depth === 0 || unread || bodies.length)', '(depth === 0 || bodies.length)'],
  'the R2 test of a segment holding a body': ['(depth === 0 || unread || bodies.length)', '(depth === 0 || unread)'],
  'the heredoc span of the walk': ['if (span) i = span.quoted', 'if (false) i = span.quoted'],
  'the opener filter': ['spans.push({ from: s.from + i, to: s.to + i, quoted: s.quoted })', ';'],
  'the quoted heredoc skip': ['i = span.quoted ? span.to : scanQuoted', 'i = false ? span.to : scanQuoted'],
  'the single-quote skip of the walk': ["else if (ch === \"'\") i =", 'else if (false) i ='],
  'the double-quoted run of the walk': ["else if (ch === '\"') i = scanQuoted", 'else if (false) i = scanQuoted'],
  'the backtick pair of the walk': ["else if (ch === '`') i = scanBacktick(i, found, end)\n      else if (ch === '#'", "else if (false) i = scanBacktick(i, found, end)\n      else if (ch === '#'"],
  'the comment at offset 0': ['(i === 0 || /[', '(/['],
  'the comment boundary': ['/[\\s;&|()<>]/.test(text[i - 1])', 'true'],
  'the close of a level': ["else if (ch === ')' && closes && depth === 0) return i", 'else if (false) return i'],
  'the depth count': ["depth += ch === '(' ? 1 : ch === ')' ? -1 : 0", 'depth += 0'],
  'the opener record': ["if (ch === '<' && text[i + 1] === '<' && text[i - 1] !== '<' && arith === null) {", 'if (false) {'],
  'the arithmetic of the walk': ["if (ch === '(' && text[i - 1] === '(' && arith === null) arith = depth", ''],
  'the end of an arithmetic': ['if (depth === arith) arith = null', ''],
  'the close of a double-quoted run': ['else if (text[i] === quote) return i + 1', 'else if (false) return i + 1'],
  'the substitution in a quoted run': ["else if (text[i] === '$' && text[i + 1] === '(') {", 'else if (false) {'],
  'the backtick pair in a quoted run': ["} else if (text[i] === '`') i = scanBacktick(i, found, end)", '} else if (false) i = scanBacktick(i, found, end)'],
  'the timeout test': ["some((c) => c.head === 'timeouX')", 'some(() => false)'],
  'the row order': ["hits.find((h) => h.row === 'R1') || hits[0]", 'hits[0]'],
  'the heredoc-body skip': [' && !(start >= s.from && start < s.to)', ''],
  'the heredoc-body end': ['scanCode(i + 2, null, true, end)', 'scanCode(i + 2, null, true)'],
  'the backtick end': ["text[i] === '`') i = scanBacktick(i, found, end)", "text[i] === '`') i = scanBacktick(i, found, text.length)"],
  "the comment skip of the walk": ["else if (ch === '#' && ", "else if (false && "],
  "the escape skip of the walk": ["else if (ch === '\\\\') i += 2", "else if (false) i += 2"],
  "the escape skip in double quotes": ["if (text[i] === '\\\\') i += 2", "if (false) i += 2"],
  "the escape skip in backticks": ["text[j] === '\\\\' ? 2 : 1", "false ? 2 : 1"],
}
let k = 0
for (const [name, [from, to]] of Object.entries(steps)) {
  const n = text.split(from).length - 1
  const copy = path.join(breaks, `b${k++}.js`)
  fs.writeFileSync(copy, text.replace(from, () => to), 'utf8')
  const wrong = n === 1 ? scanWrong(require(copy)) : []
  renderVerdict(wrong.length > 0, `AC1-AC3 red twin: with ${name} removed a table answers wrong`, n === 1 ? 'every row still answers right' : `the step's text stands ${n} times`)
}
// The comment cut lives in scratch-guard.js since TOOL-dMendedShelf-1: readCommandWalk's `#` rule is cut
// in a copy of the hook, and the real leak-rows.js reading that copy must answer the comment-led misses wrong.
const sgText = fs.readFileSync(path.join(hooks, 'scratch-guard.js'), 'utf8')
const cutFrom = "if (ch === '#' && checkWordStart(i)) {"
const nCut = sgText.split(cutFrom).length - 1
const sgCut = path.join(breaks, 'sg-comment-cut.js')
fs.writeFileSync(sgCut, sgText.replace(cutFrom, () => 'if (false) {'), 'utf8')
const wrongCut = nCut === 1 ? scanWrong(real, require(sgCut)) : []
renderVerdict(wrongCut.length > 0, 'AC1-AC3 red twin: with the comment cut of the walk removed a table answers wrong', nCut === 1 ? 'every row still answers right' : `the step's text stands ${nCut} times`)
// TOOL-aTetheredBrood-13 AC8: each command of the cross reads the same view as at the base 0a8c6151.
// A history without that commit throws here, and the count check then prints FAIL. The comment-led
// idles are no longer compared with that base: the walk blanks a `#` comment by design since
// TOOL-dMendedShelf-1, so each is held to its comment span blanked whole instead. WHAT THIS DOES NOT
// CHECK: that the view of a comment-led idle before its `#` is the base's beyond that comment span.
const baseSg = path.join(breaks, 'sg-base.js')
fs.writeFileSync(baseSg, require('child_process').execFileSync('git', ['-C', hooks, 'show', '0a8c6151:./scratch-guard.js']))
const old = require(baseSg)
for (const [idiom] of idioms) {
  for (const c of [...runs, ...idles].map((f) => f(idiom))) {
    const hash = c.startsWith('ls # ') ? c.indexOf('#') : -1
    if (hash >= 0) {
      const want = c.slice(0, hash) + ' '.repeat(c.length - hash)
      renderVerdict(sg.buildCommandView(c) === want, `L1 the view of ${JSON.stringify(c)} blanks its comment span whole`, 'it differs')
    } else renderVerdict(sg.buildCommandView(c) === old.buildCommandView(c), `L1 the view of ${JSON.stringify(c)} is the base's`, 'it differs')
  }
}
// TOOL-aTetheredBrood-11 AC4-AC6: every recursive walk of leak-rows.js has a cost row, each timed in a
// child of its own under a ceiling, so a hang or a throw reads as a FAIL. WHAT THIS DOES NOT CHECK: that
// a row reaches the walks it names, which are declared; a recursive call through a callback, a method,
// another definition form or a body off the file's indent; cost on a host slower than the one measured.
// scanRecursiveWalks <source> — the definitions that reach themselves in the source's call graph
const scanRecursiveWalks = (source) => {
  const lines = source.split('\n')
  const defs = []
  lines.forEach((line, n) => {
    const m = /^(\s*)(?:function (\w+)\(|const (\w+) = \([^)]*\) =>)/.exec(line)
    if (!m) return
    const name = m[2] || m[3]
    let last = n
    if (line.trimEnd().endsWith('{')) {
      last = lines.findIndex((l, j) => j > n && l.trimEnd() === `${m[1]}}`)
      if (last < 0) last = lines.length - 1
    }
    defs.push({ name, body: [line.slice(line.indexOf(name) + name.length), ...lines.slice(n + 1, last + 1)].join('\n') })
  })
  const calls = new Map(defs.map((d) => [d.name, defs.filter((o) => new RegExp(`(?<![\\w$])${o.name}\\(`).test(d.body)).map((o) => o.name)]))
  const reach = (from, to, seen) => (calls.get(from) || []).some((c) => c === to || (!seen.has(c) && seen.add(c) && reach(c, to, seen)))
  return defs.map((d) => d.name).filter((name) => reach(name, name, new Set())).sort()
}
const COST_BOUND_MS = 1000
const COST_CEILING_MS = 10000
const costChild = `const fs = require('fs')
const path = require('path')
try {
  const { hooks, src, cmd } = JSON.parse(fs.readFileSync(0, 'utf8'))
  const sg = require(path.join(hooks, 'scratch-guard.js'))
  const m = require(src)
  const t = process.hrtime.bigint()
  m.checkLeak(cmd, sg)
  console.log(Number(process.hrtime.bigint() - t) / 1e6)
} catch (e) { console.error(String((e && e.stack) || e).split('\\n')[0]); process.exit(1) }`
const costRows = [
  ['unquoted', 'x=$(date); '.repeat(5000), ['scanCode']],
  ['double-quoted', 'x="$(date)"; '.repeat(5000), ['scanQuoted', 'scanCode', 'scanLevel']],
  ['backtick', 'x=`date`; '.repeat(5000), ['scanLevel']],
  ['one heredoc', 'cat <<EOF\n' + 'echo $(date)\n'.repeat(5000) + 'EOF', ['scanQuoted', 'scanCode']],
  ['thirty heredocs', 'cat <<EOF\nline $(date) j\nEOF\n'.repeat(30), ['scanQuoted', 'scanCode']],
  ['-c body', "bash -c 'date'; ".repeat(5000), ['scanLevel']],
  ['setsid', 'setsid date; '.repeat(5000), ['scanSimple']],
  ['process substitution', "cat <(bash -c 'date'); ".repeat(5000), ['checkLone']],
]
// checkCostRow <row> — null when its child exits 0 under the bound, else the cause
const checkCostRow = ([, cmd]) => {
  const r = require('child_process').spawnSync(process.execPath, ['-e', costChild],
    { input: JSON.stringify({ hooks, src, cmd }), encoding: 'utf8', timeout: COST_CEILING_MS })
  if (r.error || r.signal) return `killed at the ${COST_CEILING_MS} ms ceiling (${(r.error && r.error.code) || r.signal})`
  if (r.status !== 0) return (r.stderr || '').split('\n')[0] || `exit ${r.status}`
  const out = r.stdout.trim()
  if (!/^\d/.test(out)) return `printed no time: ${out.slice(0, 80)}`
  return Number(out) < COST_BOUND_MS ? null : `took ${out} ms`
}
for (const row of costRows) {
  const why = checkCostRow(row)
  renderVerdict(!why, `TOOL-aTetheredBrood-11 AC4-AC6 cost row ${row[0]} under ${COST_BOUND_MS} ms`, why)
}
const walks = scanRecursiveWalks(text)
const named = [...new Set(costRows.flatMap((r) => r[2]))].sort()
renderVerdict(walks.length > 0 && walks.join() === named.join(), 'TOOL-aTetheredBrood-11 AC6 the cost rows name every recursive walk',
  `walks ${walks.join(' ') || 'none'}, rows ${named.join(' ')}`)
LEAKJS
# 149 = 147 + the 2 rows the red fix of TOOL-aTetheredBrood-13 added (1 miss and 1 R2 hit), counted by hand.
check_leak_lines "$sglk/table.out" 150 "TOOL-aTetheredBrood-4 AC1-AC3, TOOL-aTetheredBrood-11 AC1-AC7, TOOL-aTetheredBrood-12 AC1-AC4, TOOL-aTetheredBrood-13 AC3-AC10"

# ---- AC4 AC5 AC6: the hook driven end to end; a copy with the call removed, one with no file, one --
# ---- whose checkLeak throws. write_roles absent, so a role agent's payload meets no role index -----
SG_LEAK='for i in $(seq 1 20); do read -t 0.2 < <(tail -f /dev/null); done'
write_roles absent
run_role_bash "TOOL-aTetheredBrood-4 AC4 the main loop's R1 -> deny naming the row, the text and wait.py" 2 'any;;Row R1;;`tail -f /dev/null`;;/wait.py" --bound <seconds> --exists' - Bash "$SG_LEAK"
cp "$TMP/err" "$sglk/deny"
run_role_bash "TOOL-aTetheredBrood-4 AC4 a role no index holds -> deny" 2 "any;;Row R1" no-such-role Bash "$SG_LEAK"
run_role_bash "TOOL-aTetheredBrood-4 AC5 the main loop's tail -f -> deny naming R2" 2 "any;;Row R2" - Bash 'tail -f x.log'
run_role_bash "TOOL-aTetheredBrood-4 AC5 PowerShell: the main loop's R1 -> allow, stderr EMPTY" 0 empty - PowerShell "$SG_LEAK"
run_role_bash "TOOL-aTetheredBrood-4 AC5 PowerShell: the main loop's R2 -> allow, stderr EMPTY" 0 empty - PowerShell 'tail -f x.log'
write_gate_manifest kit/gate-legs.json
run_role_bash "TOOL-aTetheredBrood-4 AC5 a role agent's tail -f -> deny naming P1" 2 "any;;P1 tail follow" gov-builder Bash 'tail -f x.log'
if grep -q 'Row R2' "$TMP/err"; then echo "FAIL TOOL-aTetheredBrood-4 AC5 a role agent's tail -f names R2 too"; fail=$((fail+1))
else echo "ok   TOOL-aTetheredBrood-4 AC5 a role agent's tail -f names P1 alone"; pass=$((pass+1)); fi
write_roles absent
rm -rf "$SGWT/kit"
cp "$HOOK" "$sglk/lone/scratch-guard.js"; cp "$HOOK" "$sglk/throws/scratch-guard.js"
printf "exports.checkLeak = () => { throw new Error('planted') }\n" > "$sglk/throws/leak-rows.js"
cp "$HERE/leak-rows.js" "$sglk/uncalled/leak-rows.js"
sed "s|require('./leak-rows.js').checkLeak(|(() => null)(|" "$HOOK" > "$sglk/uncalled/scratch-guard.js"
sg_hook=$HOOK
HOOK="$sglk/lone/scratch-guard.js"
run_role_bash "TOOL-aTetheredBrood-4 AC6 no leak-rows.js beside the hook -> allow, stderr EMPTY" 0 empty - Bash "$SG_LEAK"
HOOK="$sglk/throws/scratch-guard.js"
run_role_bash "TOOL-aTetheredBrood-4 AC6 a checkLeak that throws -> allow, stderr EMPTY" 0 empty - Bash "$SG_LEAK"
HOOK="$sglk/uncalled/scratch-guard.js"
run_role_bash "TOOL-aTetheredBrood-4 AC4 red twin: the call removed from main -> the payload is admitted" 0 empty - Bash "$SG_LEAK"
HOOK=$sg_hook
if cmp -s "$HOOK" "$sglk/uncalled/scratch-guard.js"; then echo "FAIL TOOL-aTetheredBrood-4 AC4 red twin: the edit changed nothing"; fail=$((fail+1))
else echo "ok   TOOL-aTetheredBrood-4 AC4 red twin: the edit removed the call"; pass=$((pass+1)); fi

# ---- AC7: the file scan over every tracked shell file, a planted third line, no file, an absent one
git -C "$ROOT" ls-files -z -- '*.sh' '.githooks' > "$sglk/shells"
sglk_n=$(tr -cd '\0' < "$sglk/shells" | wc -c)
(cd "$ROOT" && xargs -0 node "$HERE/leak-rows.js" --scan < "$sglk/shells") > "$sglk/scan" 2>&1
sglk_rc=$?
if [ "$sglk_rc" = 0 ] && [ "$sglk_n" -gt 0 ] && [ ! -s "$sglk/scan" ]; then echo "ok   TOOL-aTetheredBrood-4 AC7 --scan over $sglk_n tracked shell files is clean"; pass=$((pass+1))
else echo "FAIL TOOL-aTetheredBrood-4 AC7 --scan over $sglk_n tracked shell files (exit $sglk_rc)"; head -5 "$sglk/scan"; fail=$((fail+1)); fi
printf '#!/usr/bin/env bash\n# a comment\n%s\n' "$SG_LEAK" > "$sglk/planted.sh"
sglk_out=$(cd "$sglk" && node "$HERE/leak-rows.js" --scan planted.sh); sglk_rc=$?
case "$sglk_rc $sglk_out" in
  '1 planted.sh'':3: R1 tail -f /dev/null'*) echo "ok   TOOL-aTetheredBrood-4 AC7 a planted third line exits 1 naming file and 3"; pass=$((pass+1)) ;;
  *) echo "FAIL TOOL-aTetheredBrood-4 AC7 a planted third line: exit $sglk_rc, $sglk_out"; fail=$((fail+1)) ;;
esac
node "$HERE/leak-rows.js" --scan > /dev/null 2>&1; sglk_rc=$?
node "$HERE/leak-rows.js" --scan "$sglk/absent.sh" > /dev/null 2>&1; sglk_rc="$sglk_rc $?"
if [ "$sglk_rc" = "2 2" ]; then echo "ok   TOOL-aTetheredBrood-4 AC7 no file and an absent file each exit 2"; pass=$((pass+1))
else echo "FAIL TOOL-aTetheredBrood-4 AC7 no file and an absent file: exits $sglk_rc, want 2 2"; fail=$((fail+1)); fi

# ---- AC8 to AC12: wait.py as a process, and the kit row. Its children are read by the process-monitor kit's ---
# ---- census, whose command-condition row is the control: that child IS seen before the bound ------
"$TESTPY" - "$SG_PM_DIR" "$sglk" "$sglk/deny" "$HERE/kit.toml" > "$sglk/wait.out" 2>&1 <<'WAITPY'
import pathlib
import shlex
import subprocess
import sys
import threading
import time
import tomllib

kit, tmp, deny, kit_toml = sys.argv[1:5]
tmp = pathlib.Path(tmp)
sys.path.insert(0, kit)
import census

WAIT = [sys.executable, str(pathlib.Path(kit) / "wait.py")]


def render_verdict(ok, name, why=""):
    print("%s TOOL-aTetheredBrood-4 %s%s" % ("ok  " if ok else "FAIL", name, "" if ok else ": %s" % why), flush=True)


def run_timed(args):
    start = time.monotonic()
    r = subprocess.run(WAIT + args, stdin=subprocess.DEVNULL, capture_output=True, timeout=60)
    return r.returncode, time.monotonic() - start


def scan_children(pid):
    rows, _ = census.scan_processes()
    return [(r["winpid"], r["command"] or "") for r in rows if r["win_ppid"] == pid and "conhost" not in (r["command"] or "").lower()]


def write_later(path, *parts):
    def write_parts():
        for wait, text in parts:
            time.sleep(wait)
            with open(path, "a", encoding="utf-8", newline="") as fh:
                fh.write(text)
    t = threading.Thread(target=write_parts)
    t.start()
    return t


t = write_later(tmp / "made", (1, "x"))
rc, took = run_timed(["--bound", "5", "--exists", str(tmp / "made")])
t.join()
render_verdict(rc == 0 and took < 3, "AC8 --exists meets a file made after 1 s", (rc, took))
t = write_later(tmp / "half", (0.5, "line one\nPA"), (2, "SS"))
rc, took = run_timed(["--bound", "10", "--matches", str(tmp / "half"), "PASS|FAIL"])
t.join()
render_verdict(rc == 0 and took >= 2.4, "AC8 --matches meets a line written in two halves, after the second", (rc, took))
rc, took = run_timed(["--bound", "2", "--exists", str(tmp / "absent")])
render_verdict(rc == 124 and 2 <= took < 4, "AC9 an absent file exits 124 at the bound", (rc, took))
made = str(tmp / "made")
for name, args in (("no --bound", ["--exists", made]), ("--bound 0", ["--bound", "0", "--exists", made]),
                   ("--bound inf", ["--bound", "inf", "--exists", made]),
                   ("two conditions", ["--bound", "9", "--exists", made, "--matches", made, "x"]),
                   ("no condition", ["--bound", "9"])):
    rc, took = run_timed(args)
    render_verdict(rc == 2 and took < 3, "AC9 %s exits 2 at once" % name, (rc, took))
p = subprocess.Popen(WAIT + ["--bound", "120", "--exists", str(tmp / "absent")], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
time.sleep(1)
kids, alive = scan_children(p.pid), p.poll() is None
p.kill()
p.wait()
render_verdict(alive and not kids, "AC10 a file wait holds no child but conhost", (alive, kids))
p = subprocess.Popen(WAIT + ["--bound", "20", "--", sys.executable, "-c", "import time; time.sleep(120)"],
                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
time.sleep(1)
kids, alive = scan_children(p.pid), p.poll() is None
rc = p.wait(timeout=60)
time.sleep(1)
now = {r[0] for r in scan_children(p.pid)}
render_verdict(alive and len(kids) >= 1, "AC10 control: a command wait's child is seen before the bound", (alive, kids))
render_verdict(rc == 124 and kids and not now & {k[0] for k in kids}, "AC10 the command exits 124 and its child is gone 1 s later", (rc, kids, now))
lines = [ln.strip() for ln in open(deny, encoding="utf-8") if "/wait.py\"" in ln]
(tmp / "held").write_text("ready\n", encoding="utf-8")
for ln in lines:
    ln = ln.replace("<seconds>", "5").replace("<file>", '"%s"' % (tmp / "held").as_posix()).replace("<regex>", "ready")
    ln = ln.replace("<command that exits 0 when it is time>", '"%s" -c pass' % pathlib.Path(sys.executable).as_posix())
    argv = shlex.split(ln)
    rc = subprocess.run([sys.executable] + argv[1:], stdin=subprocess.DEVNULL, capture_output=True, timeout=60).returncode
    render_verdict(rc == 0 and pathlib.Path(argv[1]).is_file(), "AC11 the refusal's line runs: %s" % " ".join(argv[4:6]), rc)
render_verdict(len(lines) == 3, "AC11 the refusal prints three wait.py lines", len(lines))
with open(kit_toml, "rb") as fh:
    files = {f["include"][0]: f for f in tomllib.load(fh)["files"]}
row, hook = files.get("leak-rows.js", {}), files["scratch-guard.js"]
render_verdict(row.get("role") == "engine" and row.get("to", "").rpartition("/")[0] == hook["to"].rpartition("/")[0],
               "AC12 one [[files]] row ships leak-rows.js beside the hook", row)
WAITPY
check_leak_lines "$sglk/wait.out" 16 "TOOL-aTetheredBrood-4 AC8-AC12"

# ---- the slow-suite grant (TOOL-aWarnedSuite-1): the phrase mints what the refusal block admits ----
# A round trip is the parity check between the writer and the reader: the phrase the canonical block
# prints, fed to the hook, mints a grant the block admits. The block is extracted from THIS suite's own
# inline copy (TOOL-aWarnedSuite-2), which the parity table holds to the canonical, so an install with
# no gov lib dir still runs the arm; a missing copy is a FAIL, never a skip.
SGG="$TMP/sgg"; SGG_CANON="$HERE/${0##*/}"
SGG_SID=0a1b2c3d-1111-2222-3333-444455556666; SGG_SID2=9f9f9f9f-0000-0000-0000-000000000002
git init -q -b main "$SGG" && git -C "$SGG" -c user.email=t@t -c user.name=t commit -q --allow-empty -m init
{ echo '#!/usr/bin/env bash'; echo 'set -euo pipefail'
  sed -n '/^# >>> check_suite_grant/,/^# <<< check_suite_grant/p' "$SGG_CANON" 2>/dev/null
  echo 'check_suite_grant "${0##*/}" "a fixture"'; echo 'echo BODY-RAN'; } > "$SGG/fxsuite.sh"
# Called bare, never inside $(...): sgg_out and sgg_rc are set in the CALLER's shell, so no caller reads a status
# a subshell set and threw away (memory/gotchas/status-set-in-a-subshell.md). It prints nothing.
run_grant_hook() { # <session id> <cwd> <prompt> -> the hook's stdout in sgg_out; its exit in sgg_rc
  local p
  p=$("$TESTPY" -c 'import json,sys; print(json.dumps({"hook_event_name":"UserPromptSubmit","session_id":sys.argv[1],"cwd":sys.argv[2],"prompt":sys.argv[3]}))' "$1" "$2" "$3")
  printf '%s' "$p" | env -u CLAUDE_PROJECT_DIR node "$HOOK" > "$TMP/sgg-hook.out" 2>/dev/null; sgg_rc=$?
  sgg_out=$(cat "$TMP/sgg-hook.out")
}
check_grant_suite() { if [ "$2" = 0 ]; then echo "ok   $1"; pass=$((pass+1)); else echo "FAIL $1"; fail=$((fail+1)); fi; }
SGG_GF="$SGG/.git/suite-grants/$SGG_SID.tsv"
run_grant_hook "$SGG_SID" "$SGG" $'go\nslow suites: alpha-suite.sh, beta-suite.sh'
[ "$sgg_rc" = 0 ] && [ -z "$sgg_out" ]; check_grant_suite "SGG AC1 a phrase payload -> exit 0, stdout EMPTY" $?
IFS=$'\t' read -r _e sgg_s sgg_n 2>/dev/null < "$SGG_GF"
[ "$(wc -l < "$SGG_GF" 2>/dev/null)" = 1 ] && [ "${sgg_s:-}" = "$SGG_SID" ] && [ "${sgg_n:-}" = "alpha-suite.sh beta-suite.sh" ]
check_grant_suite "SGG AC1 one grant line: epoch, session id, the names space-joined" $?
for sgg_case in "no phrase line|$SGG_SID|$SGG|go on" "a path-shaped name|$SGG_SID|$SGG|slow suites: ../x" \
                "a quoted line|$SGG_SID|$SGG|> slow suites: all" "a ../ session id|../escape|$SGG|slow suites: all" \
                "a cwd in no repository|$SGG_SID|$TMP|slow suites: all"; do
  IFS='|' read -r sgg_why sgg_sid sgg_cwd sgg_prompt <<< "$sgg_case"
  run_grant_hook "$sgg_sid" "$sgg_cwd" "$sgg_prompt" >/dev/null
  [ "$sgg_rc" = 0 ] && [ "$(wc -l < "$SGG_GF")" = 1 ] && [ "$(ls "$SGG/.git/suite-grants")" = "$SGG_SID.tsv" ] && [ ! -e "$TMP/escape.tsv" ]
  check_grant_suite "SGG AC2 $sgg_why -> exit 0, no grant line minted" $?
done
sgg_out=$(cd "$SGG" && CLAUDECODE=1 CLAUDE_CODE_SESSION_ID=$SGG_SID2 bash fxsuite.sh 2>&1); sgg_rc=$?
[ "$sgg_rc" = 77 ] && [ "${sgg_out%%$'\n'*}" = 'skipped — fxsuite.sh · owner opt-in absent' ] && [ "${sgg_out#*BODY-RAN}" = "$sgg_out" ]
check_grant_suite "SGG AC5 no grant -> the block refuses with 77 and its skipped line" $?
sgg_phrase="slow suites:${sgg_out##*slow suites:}"
run_grant_hook "$SGG_SID2" "$SGG" "$sgg_phrase" >/dev/null
sgg_out=$(cd "$SGG" && CLAUDECODE=1 CLAUDE_CODE_SESSION_ID=$SGG_SID2 bash fxsuite.sh 2>&1); sgg_rc=$?
[ "$sgg_rc" = 0 ] && [ "$sgg_out" = BODY-RAN ]
check_grant_suite "SGG AC5 the printed phrase fed to the hook mints a grant the block admits" $?
git -C "$SGG" worktree add -q -b sgg-wt "$TMP/sgg-wt" 2>/dev/null; cp "$SGG/fxsuite.sh" "$TMP/sgg-wt/" 2>/dev/null
run_grant_hook "sgtest-wt" "$TMP/sgg-wt" "slow suites: fxsuite.sh" >/dev/null
sgg_out=$(cd "$TMP/sgg-wt" 2>/dev/null && CLAUDECODE=1 CLAUDE_CODE_SESSION_ID=sgtest-wt bash fxsuite.sh 2>&1); sgg_rc=$?
[ "$sgg_rc" = 0 ] && [ "$sgg_out" = BODY-RAN ] && [ -f "$SGG/.git/suite-grants/sgtest-wt.tsv" ]
check_grant_suite "SGG AC5 from a linked worktree the grant lands in the common dir and the block admits it" $?
run_grant_tool() { # <label> <want exit> <tool> <input json> -> refused writes name suite-grants
  local p e r
  p=$("$TESTPY" -c 'import json,sys; print(json.dumps({"tool_name":sys.argv[1],"tool_input":json.loads(sys.argv[2]),"cwd":sys.argv[3]}))' "$3" "$4" "$SGG")
  e=$(printf '%s' "$p" | HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" env -u CLAUDE_PROJECT_DIR node "$HOOK" 2>&1 >/dev/null); r=$?
  [ "$r" = "$2" ] && { [ "$2" = 0 ] || [ "${e#*suite-grants}" != "$e" ]; }
  check_grant_suite "SGG AC9 $1 (exit $r, want $2)" $?
}
run_grant_tool "a Bash append to a grant file -> deny naming suite-grants" 2 Bash '{"command":"printf x >> .git/suite-grants/s"}'
run_grant_tool "a Write under the fixture's suite-grants -> deny naming suite-grants" 2 Write \
  "$("$TESTPY" -c 'import json,sys; print(json.dumps({"file_path":sys.argv[1]+"/.git/suite-grants/s","content":"x"}))' "$SGG")"
run_grant_tool "  near-miss: cat of a grant file is a read -> allow" 0 Bash '{"command":"cat .git/suite-grants/s"}'
# ---- TOOL-dSettledFork-5 AC7 AC8: the owner's typed refusal of slow suites ---------------------------
# Each wording, alone in a prompt, appends a refuse row naming the session and the fixture's branch to
# refusals.log and prints nothing; a `>` quotation of one does not; the prompt's last line decides
# between a refusal and a phrase line; a refusal after a grant empties the session's grant file, so the
# block refuses with 77; a plain phrase line creates no log, and one after a refusal appends a lift row.
# RED on the hook at 21816741, which reads no refusal: no log is written and the grant stands. What
# these do not check: a refusal in other words, and the stdout line a failed record prints.
SGR_SID=7e7e7e7e-0000-0000-0000-000000000003
SGR_L="$SGG/.git/suite-grants/refusals.log"; SGR_GF="$SGG/.git/suite-grants/$SGR_SID.tsv"
SGR_REF=$(git -C "$SGG" symbolic-ref -q HEAD)
for sgr_w in 'no slow suites' 'Without any slow suite' 'no further slow suites' "don't run any slow suites" \
             'don’t start the slow suites' 'never run more slow suites' 'do not start slow suite' 'slow suites: none'; do
  rm -f "$SGR_L"; run_grant_hook "$SGR_SID" "$SGG" "$sgr_w"
  [ "$sgg_rc" = 0 ] && [ -z "$sgg_out" ] && [ -n "$SGR_REF" ] && grep -qx "[0-9]*"$'\t'"refuse"$'\t'"$SGR_SID"$'\t'"$SGR_REF" "$SGR_L" 2>/dev/null
  check_grant_suite "SGR AC8 '$sgr_w' records a refuse row for the session and its branch, printing nothing" $?
done
rm -f "$SGR_L"; run_grant_hook "$SGR_SID" "$SGG" '> no slow suites' >/dev/null
[ ! -e "$SGR_L" ]; check_grant_suite "SGR AC8 a quoted refusal records nothing" $?
rm -f "$SGR_L" "$SGR_GF"; run_grant_hook "$SGR_SID" "$SGG" $'no slow suites\nslow suites: fxsuite.sh' >/dev/null
[ -s "$SGR_GF" ] && [ ! -e "$SGR_L" ]; check_grant_suite "SGR AC8 a refusal then a phrase line grants, the last line deciding" $?
rm -f "$SGR_L" "$SGR_GF"; run_grant_hook "$SGR_SID" "$SGG" $'slow suites: fxsuite.sh\nno slow suites' >/dev/null
[ ! -s "$SGR_GF" ] && [ -s "$SGR_L" ]; check_grant_suite "SGR AC8 a phrase line then a refusal refuses, the last line deciding" $?
rm -f "$SGR_L"; run_grant_hook "$SGR_SID" "$SGG" 'slow suites: all' >/dev/null
run_grant_hook "$SGR_SID" "$SGG" 'no slow suites' >/dev/null
sgg_out=$(cd "$SGG" && CLAUDECODE=1 CLAUDE_CODE_SESSION_ID=$SGR_SID bash fxsuite.sh 2>&1); sgg_rc=$?
[ -f "$SGR_GF" ] && [ ! -s "$SGR_GF" ] && [ "$sgg_rc" = 77 ]; check_grant_suite "SGR AC7 a refusal empties the session's grant file, so the block refuses with 77" $?
run_grant_hook "$SGR_SID" "$SGG" 'slow suites: fxsuite.sh' >/dev/null
[ "$(tail -n 1 "$SGR_L" | cut -f 2-3)" = "lift"$'\t'"$SGR_SID" ]; check_grant_suite "SGR AC7 a phrase line after a refusal appends a lift row" $?
rm -f "$SGR_L"; run_grant_hook "$SGR_SID" "$SGG" 'slow suites: fxsuite.sh' >/dev/null
[ ! -e "$SGR_L" ]; check_grant_suite "SGR AC8 a phrase line with no log creates none" $?

# ---- TOOL-dWellOiledMachine-964: every text is the table's, and a missing table or module still refuses ----------
# A copy of the kit, its table beside it: the /tmp refusal and the no-session SubagentStart context each open with the
# first line the kit's messages.json holds for their key, so a hook composing its text in code reds both rows. With
# the copy's messages.json absent, then its render-message.js, the refusal still exits 2, naming the key or the
# module, and ends with its rule line. WHAT THIS DOES NOT CHECK: every key's text, which the literal-to-key join of
# the spec's AC2 and the messages render check hold; or a text's wording, which is the units'.
sgm="$TMP/sgm/${HERE##*/}"; mkdir -p "$sgm"; cp "$HERE"/*.js "$HERE/messages.json" "$sgm/"
read_table_head() { node -e 'console.log(JSON.parse(require("fs").readFileSync(process.argv[1], "utf8")).messages[process.argv[2]].text.split("\n")[0])' "$HERE/messages.json" "$1"; }
run_table_bash() { printf '%s' '{"tool_name":"Bash","tool_input":{"command":"echo x > /tmp/sgm964"}}' | HOME="$FIX_HOME" USERPROFILE="$FIX_PROFILE" TEMP="$FIX_TEMP" TMP="$FIX_TEMP" node "$sgm/scratch-guard.js" 2>&1 >/dev/null; }
sgm_err=$(run_table_bash); sgm_rc=$?
if [ "$sgm_rc" = 2 ] && [ "$(printf '%s\n' "$sgm_err" | head -n 1)" = "$(read_table_head hooks.scratch-guard.scratch-root.deny)" ] \
   && [ "$(printf '%s\n' "$sgm_err" | tail -n 1)" = 'rule — scratch-root' ] && [ "${sgm_err#*/tmp/sgm964}" != "$sgm_err" ]; then
  echo "ok   DW964 AC4 the /tmp refusal is the table's text, carrying the target and ending with its rule line"; pass=$((pass+1))
else echo "FAIL DW964 AC4 the /tmp refusal is not the table's text (exit $sgm_rc)"; printf '%s\n' "$sgm_err" | sed 's/^/     /'; fail=$((fail+1)); fi
sgm_fx="$TMP/sgm-fx"; mkdir -p "$sgm_fx" && git init -q -b main "$sgm_fx" && printf 'MEMORY_ROOT="memory"\nROUTED_PATHS="src/"\n' > "$sgm_fx/.memory-tree.conf"
sgm_ctx=$(node -e 'console.log(JSON.stringify({ hook_event_name: "SubagentStart", agent_id: "a", agent_type: "x", cwd: process.argv[1] }))' "$(cd "$sgm_fx" && node -p 'process.cwd()')" \
  | env -u CLAUDE_PROJECT_DIR node "$sgm/scratch-guard.js" | node -e 'process.stdout.write(JSON.parse(require("fs").readFileSync(0, "utf8")).hookSpecificOutput.additionalContext)' 2>&1)
if [ "$(printf '%s\n' "$sgm_ctx" | head -n 1)" = "$(read_table_head hooks.scratch-guard-subagent.no-session)" ] \
   && [ "${sgm_ctx#*rule — }" = "$sgm_ctx" ] && printf '%s\n' "$sgm_ctx" | grep -qx 'src/'; then
  echo "ok   DW964 AC4 the no-session context is the table's text, naming ROUTED_PATHS and holding no rule line"; pass=$((pass+1))
else echo "FAIL DW964 AC4 the no-session context is not the table's text, or carries a rule line"; printf '%s\n' "$sgm_ctx" | sed 's/^/     /'; fail=$((fail+1)); fi
rm -f "$sgm/messages.json"; sgm_err=$(run_table_bash); sgm_rc=$?
if [ "$sgm_rc" = 2 ] && [ "${sgm_err#*message hooks.scratch-guard.scratch-root.deny unavailable}" != "$sgm_err" ] \
   && [ "$(printf '%s\n' "$sgm_err" | tail -n 1)" = 'rule — scratch-root' ]; then
  echo "ok   DW964 AC5 with no messages.json the refusal still refuses, naming the key and its rule"; pass=$((pass+1))
else echo "FAIL DW964 AC5 with no messages.json the call was not refused naming the key (exit $sgm_rc)"; printf '%s\n' "$sgm_err" | sed 's/^/     /'; fail=$((fail+1)); fi
cp "$HERE/messages.json" "$sgm/"; rm -f "$sgm/render-message.js"; sgm_err=$(run_table_bash); sgm_rc=$?
if [ "$sgm_rc" = 2 ] && [ "${sgm_err#*render-message.js not loaded}" != "$sgm_err" ] \
   && [ "$(printf '%s\n' "$sgm_err" | tail -n 1)" = 'rule — scratch-root' ]; then
  echo "ok   DW964 AC5 with no render-message.js the refusal still refuses, naming the module and its rule"; pass=$((pass+1))
else echo "FAIL DW964 AC5 with no render-message.js the call was not refused naming the module (exit $sgm_rc)"; printf '%s\n' "$sgm_err" | sed 's/^/     /'; fail=$((fail+1)); fi

n=$((pass+fail))
# FLOOR_ASSERTIONS — a shrink-only pin on the EXECUTED count, not on the written one. An arm stranded
# past an early exit is invisible to grep and to a reader; only the total moves. Lower it in a
# reviewed diff or not at all.
# 164 = 134 (the suite as landed by aReplayedCard) + the 27 assertions TOOL-aProbedUnit-5 added (26 in
# its block, 1 from re-targeting the /tmp near-miss) + the 3 its round-1 fold added (clusters J and K).
# 212 = 164 + the 48 the write gate added (TOOL-aRoutedQuill-2: 40 run_write arms, 7 readConfKey arms
# and the foreign fixture's build line).
# 236 = 212 + the 24 the subagent context added (TOOL-aRoutedQuill-4: 7 for AC1, 4 for AC2, 6 for
# AC3, 2 for AC4, 4 for AC5 and 1 for AC7).
# 260 = 236 + the 24 run_edit arms the role arm added (TOOL-aOrientedCast-6: 4 for AC1, 4 for AC2,
# 9 for AC3 and 7 for AC4); its AC10 fold change keeps that arm's one ok-or-FAIL line.
# 292 = 260 + the 32 run_role_bash arms the role-gate arm added (TOOL-aOrientedCast-11: 19 for AC1,
# 8 for AC2 and 5 for AC3), counted by hand: the owner's rule runs no suite in a pass, so the main
# loop confirms the executed count at the close.
# 309 = 292 + the 17 run_role_bash rows TOOL-aOrientedCast-14 added (9 for AC1, 5 for AC2 and 3 for
# AC3), counted by hand under the same rule.
# 325 = 309 + the 3 gov-spec-writer rows TOOL-aSmoothedDispatch-5 added without raising the pin + the
# 13 dispatch-fallback rows TOOL-aSmoothedDispatch-6 added (1 for AC1, 4 for AC2, 1 for AC3, 2 for
# AC4, 4 for AC5 and 1 for AC6), counted by hand under the same rule.
# 328 = 325 + the 3 context rows TOOL-aSmoothedDispatch-8 added for its AC6 (the run_sub, the check_ctx
# and the no-dispatch-row check), counted by hand under the same rule.
# 333 = 328 + the 5 run_role_bash rows TOOL-aNimbleMend-6 added for the pass-leg runner (4 for AC1 and
# 1 for AC2), counted by hand under the same rule.
# 347 = 333 + the 14 red-fix lane rows TOOL-aNimbleMend-8 added (2 for AC1, 10 for AC2 and 2 for AC3),
# counted by hand under the same rule.
# 354 = 347 + the 7 run_write rows of TOOL-aNimbleMend-14's arm class "a carried-forward ledger row
# never opens the lane" (5 refusals and 2 near-miss admits), counted by hand under the same rule.
# 359 = 354 + the 5 lane rows of TOOL-aNimbleMend-15: the hook with no policy kit beside it (1), and
# the key left unread with no red open (2) and for a writer the lane never admits (2), counted by
# hand under the same rule.
# 361 = 359 + the 2 blank-LEG_MANIFEST rows of TOOL-aNimbleMend-15 S7 (the kit's manifest present,
# and none found), counted by hand under the same rule.
# 363 = 361 + the 2 policy-file rows of TOOL-dDeclaredLoop-2 S10 (the arm silent with no policy kit
# beside the hook, and the deny naming policy_edit.py), counted by hand under the same rule.
# 375 = 361 + the 14 run_role_bash rows TOOL-aTrimmedWait-6 added (7 for AC2 and 7 for AC3), counted
# by hand under the same rule.
# 388 = 375 + the 13 run_role_bash rows TOOL-aTrimmedWait-9 added (6 for its S1 and 7 for its S2),
# counted by hand under the same rule.
# 390 = 388 + the 2 policy-file rows of TOOL-dDeclaredLoop-2 above, at dDeclaredLoop's reconcile of origin/main
# 4e6ac5f7c, counted by hand under the same rule.
# 393 = 390 + the 3 readCard rows TOOL-dPlacedRequest-2 added for its AC10 (the stub's path read, the
# silent checker read as no card, the source's one call), counted by hand under the same rule.
# 396 = 393 + the 3 readCard rows TOOL-dPlacedRequest-43 added for its AC18 (the hung checker, the
# orphaned grandchild, the body's two kill signals), counted by hand under the same rule.
# 400 = 396 + the 4 rows TOOL-dPlacedRequest-95 added for its AC1 (fixtures 1 and 2 one each, fixture 3
# its run_card row and its marker row), counted by hand under the same rule.
# 401 = 400 + the every-host TOOL-dPlacedRequest-34 AC28 row, left out of the count until TOOL-dPlacedRequest-99 S7;
# AC28's MSYS-fold row runs on a MINGW, MSYS or CYGWIN host alone, and its skip elsewhere keeps it out.
# 410 = 401 + the 9 rows TOOL-dBoundRoles-8 added (2 for AC1 and AC2's refusals, 1 for AC2's --help,
# 2 for AC3's leg row and the resolveRoleRoot check, 1 for AC3's broken index and 3 for AC4), counted
# by hand under the same rule; its two re-expected O-AC3 rows add none.
# 430 = 410 + the 20 rows TOOL-dBoundRoles-7 added (10 scan_targets rows for AC1 to AC3, 1 for AC8's
# home-sed, and 9 run_shell_write rows: 2 for AC4, 3 for AC5, 1 for AC6, and 3 for AC7, the main
# loop's sed -i and the throw for a role agent and for the main loop), counted by hand under the same rule.
# 440 = 430 + the 10 run_read rows TOOL-dBoundRoles-10 added (6 for AC1, 3 for AC2 and 1 for the refused
# key read), counted by hand under the same rule.
# 446 = 440 + the 6 rows TOOL-dBoundRoles-43 added (5 run_shell_write rows, 3 for AC35 and 2 for AC39, and
# the refused key read re-expected as AC40's policy-refusal, one row become two), counted by hand under the
# same rule.
# 450 = 446 + the 4 BR50 rows TOOL-dBoundRoles-50 added (2 walker rows, 1 checkBuildable row and 1
# allowance row; its count row prints only on a red), counted by hand under the same rule.
# 465 = 450 + the 15 BR56-AC1 rows TOOL-dBoundRoles-56 added (three readers over five fixtures), counted by
# hand under the same rule; a tree with no kickoff writer or no memory-tree kit skips them, as AC10's arm does.
# 560 = 465 + the 95 rows TOOL-dBoundRoles-86 added (27 scan_targets rows, and the 68 rows its spelling family
# prints, its count row printing only on a red), counted by hand under the same rule.
# 591 = 560 + the 31 rows TOOL-dBoundRoles-87 added (a deny and an admit row for each of the 11 entries of
# SHELL_RESERVED_WORDS, the 2 named-coproc rows and the 7 polling rows), counted by hand under the same rule.
# 622 = 591 + the 31 rows TOOL-dBoundRoles-92 added (13 for AC1, 3 for AC2, 2 for AC3, and 13 for AC4, 11
# scan_targets rows and 2 run_read rows), counted by hand under the same rule.
# 673 = 622 + the 51 rows TOOL-dBoundRoles-93 added (3 run_role_bash rows, 17 scan_targets rows, the 26 rows
# its 13 spellings print, one per run, and 5 polling rows), counted by hand under the same rule; the row whose
# command it replaced adds none.
# 702 = 673 + the 29 check_free_line rows KICK-dKeptSession-8 added (5 for AC1, 12 for AC2, 3 for AC3,
# 3 for AC4, 4 for AC6 and 2 for AC7), counted by hand under the same rule.
# 705 = 702 + the 3 check_free_line rows KICK-dKeptSession-43 added (1 each for AC1, AC2 and AC3),
# counted by hand under the same rule.
# 713 = 705 + the 8 RECONCILE rows, counted by hand under the same rule.
# 871 = 713 + the 158 node-driver lines aTetheredBrood added beside them (67 of TOOL-aTetheredBrood-4,
# 17 of -11, 9 of -12, 63 of -13 and 2 of -13's red fix), counted by hand under the same rule.
# 884 = 871 + the 13 slow-suite grant rows of TOOL-aWarnedSuite-1 (2 for AC1, 5 for AC2, 3 for AC5
# and 3 for AC9), counted by hand under the same rule, at aWarnedSuite's reconcile of origin/main.
# 889 = 884 + 5: RAISED by KICK-aKeptRoute-2 S6, the 5 check_free_line rows over the four commit- cases (2 for
# commit-item, 1 each for commit-tree, commit-unoriented and commit-unreadable), counted by hand under the same rule.
# 940 = 926 + 14: RAISED by TOOL-dSettledFork-5, the 14 SGR rows of the owner's refusal (8 wordings, the quoted
# line, the last line both ways, the emptied grant file, the lift row and no log after a plain grant), counted by hand.
# 947 = 940 + 7: RAISED by TOOL-dSettledFork-7, 4 device-targets rows, 2 commit-unready rows and the
# checkShellWrites row over a /dev/.. target, counted by hand under the same rule.
# 897 = 889 + 8: TOOL-dWellOiledMachine-964's rows, the 4 of its DW964 arm (2 for AC4, 2 for AC5) and the 4 its
# re-pointed matches split off (the D-AC3 count line, the two S-AC1 unit lines and the D-AC5 unit line), counted by
# hand under the same rule.
# 902 = 897 + 5: TOOL-dWellOiledMachine-38's rows, the linked worktree's copy of the binding writer and its four WOM38
# arms (1 for AC3, 1 for AC5, 2 for AC6), counted by hand under the same rule.
# MERGED 902 / 947 -> 960 at dWellOiledMachine's reconcile with origin/main 7ed4584d: dSettledFork's 947 and this
# branch's 13 over 889 (964's 8, 38's 5), counted by reading; no suite ran.
# 965 = 960 + 5: TOOL-aCountedHours-25's 5 run_shell_write rows over a pointer prompt (AC7), counted by hand under the
# same rule.
# 984 = 965 + 19: TOOL-aCountedHours-26's run_role_bash rows for its AC6 (4 forms by 4 callers, and 3 near-misses),
# counted by hand under the same rule.
# 1045 = 984 + 61: TOOL-aCountedHours-29's rows, the 15 launch forms by 3 callers and 8 near-misses by 2 (61, where
# the 19 above stood), 13 of the prompt writer's own, 3 for AC5, 2 for AC6 and 1 for AC7, counted by hand under the
# same rule.
# 1202 = 1045 + 157: TOOL-aCountedHours-31's rows, 8 launch forms by 3 callers, 22 near-misses by 2, 19 quoting forms
# by 3, 8 of the prompt writer's own, 18 runners and the 6 arms documented as failing closed, counted by hand under
# the same rule.
# 1341 = 1202 + 139: TOOL-aCountedHours-33's rows, 13 launch forms by 3 callers, 23 near-misses by 2 and 18 quoting
# forms by 3, counted by hand under the same rule.
# 1389 = 1341 + 48: TOOL-aSharpLatch-1's run_role_bash rows (26 for AC1 and 18 for AC2) and its 4 timed pieces for AC4,
# counted by hand under the same rule.
# 1409 = 1389 + 20: TOOL-dFurnishedOrders-14's 16 scan_reads rows, -6's 2 readWorkOrderText rows and -37's 2
# subject-reads rows, joined at the merge of the two builds.
# 1427 = 1409 + 18: TOOL-dMendedShelf-1's closing fix, the 8 B1 rows of the SW94 program at 2 verdicts each,
# its unread row and its body row, joined at dMendedShelf's reconcile with origin/main 0639f352; no suite ran.
# 1441 = 1427 + 14: TOOL-aDistantLatch-1's 13 run_role_bash rows and its one read-count row, counted by hand under the
# same rule.
# The pin sits alone on its line because the testsuite-counts leg reads it anchored.
FLOOR_ASSERTIONS=1441
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent"; fail=$((fail+1)); }
echo "---- $pass passed, $fail failed ----"
[ "$fail" = 0 ] && echo "PASS ($n assertions)"
[ "$fail" = 0 ]
