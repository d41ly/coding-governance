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
raw "unrelated tool -> allow"         0 '{"tool_name":"Read","tool_input":{"command":"echo x > ~/.litter"}}'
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
  *'$TMPDIR is EMPTY'*'lands at the filesystem root'*) echo "ok   the empty-var deny names \$TMPDIR and says where the bytes land"; pass=$((pass+1)) ;;
  *) echo "FAIL the empty-var deny does not name the variable, or does not say the write lands at the root"; fail=$((fail+1)) ;;
esac
case "$(cat "$TMP/err")" in
  *"BLOCKED by scratch-guard"*'$TMPDIR/y'*"appdata/local/temp"*) echo "ok   the empty-var deny keeps the BLOCKED prefix, the target and a resolved root"; pass=$((pass+1)) ;;
  *) echo "FAIL the empty-var deny dropped the shared prefix, the target or the roots list"; fail=$((fail+1)) ;;
esac
run "  \$TMPDIR set through the prelude -> allow"  0 'cp x $TMPDIR/y' Bash 'process.env.TMPDIR="C:/Users/FIXTUR~1/AppData/Local/Temp"'
run "\${TEMP} UNSET -> deny"                      2 'echo x > ${TEMP}/y' Bash 'delete process.env.TEMP'
case "$(cat "$TMP/err")" in
  *'$TEMP is EMPTY'*) echo "ok   the braced spelling is matched and the deny names \$TEMP"; pass=$((pass+1)) ;;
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
  *"BLOCKED by scratch-guard"*'/tmp/hyg'*"appdata/local/temp"*"$SENT_TMP"*) echo "ok   the tmp deny names the scratchpad and keeps the prefix, the target and a root"; pass=$((pass+1)) ;;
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
  *"BLOCKED by scratch-guard"*'/mir/x'*"appdata/local/temp"*"$SENT_POSIX"*) echo "ok   the posix-root deny names its set and keeps the prefix, the target and a root"; pass=$((pass+1)) ;;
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
if git init -q "$SGFIX" && $SGGIT -C "$SGFIX" commit -q --allow-empty -m init \
   && git -C "$SGFIX" worktree add -q "$SGWT" -b sg-wt 2>/dev/null; then
  echo "ok   the orientation fixture built: a scratch repository with one commit and a linked worktree"; pass=$((pass+1))
else
  echo "FAIL the orientation fixture could not be built (git init / commit / worktree add)"; fail=$((fail+1))
fi
SG_CWD_FIX=$(cd "$SGFIX" && node -p 'process.cwd()')
SG_CWD_WT=$(cd "$SGWT" && node -p 'process.cwd()')
SG_TOP_FIX=$(unset GIT_DIR GIT_WORK_TREE; git -C "$SGFIX" rev-parse --show-toplevel)     # git's spelling — what the writer's `tree —` cell carries
SG_TOP_WT=$(unset GIT_DIR GIT_WORK_TREE; git -C "$SGWT" rev-parse --show-toplevel)
SG_CARDS="$SGFIX/.git/orientation"
SG_READY='READY — sgtest · node a · sg-wt · base 0000000 · Tier-1 · gates none'
# The hook's one comparable form, read from the hook rather than re-spelled here — a second fold in
# the test would be the second normaliser the spec forbids in the hook, one file over.
build_comparable() { node -e 'console.log(require(process.argv[1]).buildComparablePath(process.argv[2]))' "$HOOK" "$1"; }
# write_card <sid> <tree-cell-toplevel> <writer-verb> <ready-line> — the writer's shape, by hand.
write_card() {
  mkdir -p "$SG_CARDS"
  printf 'orientation — %s · written 2026-09-14T00:00:00+0000 · by manifest-check.sh --card --%s\nnode — a · sgtest\ntree — %s · worktree · branch sg-wt · BASE 0000000 · clean\nworktrees — 2\nlive — skipped: no .memory-tree.conf in this tree\nrecent —\n%s\n' \
    "$1" "$3" "$2" "$4" > "$SG_CARDS/$1.md"
}
SG_CARD_FIX=$(build_comparable "$SG_CWD_FIX")/.git/orientation   # the card path as the hook prints it

# ---- AC1: an absent card, with and without the directory, and a replay-written sentinel card -----
rm -rf "$SG_CARDS"
run_card "AC1 absent card, no orientation/ dir -> allow, one witness line" 0 "one;;absent;;$SG_CARD_FIX/sgtest-a1.md" 'git commit -m x' session_id=sgtest-a1 "cwd=$SG_CWD_WT"
mkdir -p "$SG_CARDS"
run_card "AC1 absent card, orientation/ dir present -> allow, one witness line" 0 "one;;absent;;sgtest-a1.md" 'git commit -m x' session_id=sgtest-a1 "cwd=$SG_CWD_WT"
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
    run_card "AC9 engine span '$sg_span' on a sentinel card -> allow, stderr EMPTY" 0 empty "$sg_span" session_id=sgtest-d1 "cwd=$SG_CWD_WT"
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
run_card "F3 cd <wt> && git commit, cell = primary -> deny naming <wt> as the target and cd <wt> && /session-kickoff" 2 "any;;$SG_TOP_FIX;;this commit targets $(build_comparable "$SG_CWD_WT");;cd $(build_comparable "$SG_CWD_WT") && /session-kickoff" "cd $SG_TOP_WT && git commit -m y" session_id=sgtest-f3 "cwd=$SG_CWD_FIX"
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
if [ -n "$sg_common" ] && [ -z "$(ls "$sg_common/orientation" 2>/dev/null | grep '^sgtest-')" ]; then
  echo "ok   AC11 this repository's common dir holds no orientation/sgtest-* card after the run"; pass=$((pass+1))
else
  echo "FAIL AC11 a fixture card leaked into this repository's common dir: $(ls "$sg_common/orientation" 2>/dev/null | grep '^sgtest-' | tr '\n' ' ')"; fail=$((fail+1))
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
if git init -q "$SGFIX2" && printf 'MEMORY_ROOT=mem\nROUTED_PATHS="%s/"\n' "$SGP" > "$SGFIX2/.memory-tree.conf"; then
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
    ok)     printf '{"harnesses":["a.js"],"roles":{"gov-builder":{"agent":true,"workflow":"build","writes":"product"},"gov-session":{"agent":false,"workflow":"handoff","writes":"none"},"gov-spec-writer":{"agent":true,"workflow":"spec","writes":"spec"}}}\n' > "$SG_ROLES" ;;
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
run_edit "R-AC4 an index naming no spec role: gov-spec-writer writes a spec -> deny naming UNARMED and the class" 2 "any;;UNARMED;;spec class;;$SG_ROLES_SHOWN" Write "$SG_OS" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-spec-writer
run_edit "R-AC4 an index naming no spec role: gov-builder's product write -> allow, stderr EMPTY" 0 empty Write "$SG_T" - session_id=sgtest-o1 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-builder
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
run_write "D-AC3 dispatch rows for a SPECCED Tier-2 unit and one whose spec is another build's -> deny naming the file and the count" 2 "any;;TOOL-xFix-30;;the run-state file;;2 unit(s)" Write "$SG_T" session_id=sgtest-q1 "cwd=$SG_CWD_WT"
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
mkdir -p "$TMP/nopol/hk"; cp "$HERE"/*.js "$TMP/nopol/hk/"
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
mkdir -p "$sg_kh" "$sg_kr"; cp "$HERE"/*.js "$sg_kh/"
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
run_edit "L-AC3 gov-builder writing a spec, a red open -> deny by the role arm: a spec write never reaches the lane" 2 "any;;a spec path;;gov-spec-writer" Write "$SG_CWD_WT/$SG_SPECS/2026-10-09-spec-TOOL-xFix-2.md" - session_id=sgtest-r6 "cwd=$SG_CWD_WT" agent_id=sub-1 agent_type=gov-builder
write_roles broken
run_edit "L-AC2 a broken role index, the main loop, a red open -> deny with the ## route refusal" 2 "any;;## route" Write "$SG_T" - session_id=sgtest-r6 "cwd=$SG_CWD_WT"
write_roles absent
unset GOV_DEFAULT_BRANCH
rm -f "$SG_LEDGER" "$SGWT/sg-legs.json"
cp "$TMP/lane-conf.bak" "$SG_CONF"
git -C "$SGWT" reset -q --soft "$sg_lane_base"
sg_lane_at=$(node -p "const t = String(require(process.argv[1]).checkRouted); const s = t.indexOf(\"checkRoleWrite('spec'\"); s >= 0 && t.indexOf('checkRedLane') > s" "$HOOK" 2>&1)
if [ "$sg_lane_at" = true ]; then echo "ok   L-AC3 checkRouted asks checkRedLane, and only after the spec class has returned"; pass=$((pass+1))
else echo "FAIL L-AC3 checkRouted does not ask checkRedLane after the spec class returns ($sg_lane_at)"; fail=$((fail+1)); fi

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
# ---- AC1: the REFUSED payloads for gov-builder, each naming its row; the main loop's controls -----
run_role_bash "G-AC1 the bar runner -> deny naming G2" 2 "any;;G2 runner;;gov-builder;;$SG_ROLES_SHOWN;;merge or push threshold" gov-builder Bash "bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "G-AC1 the bar under a GATE_ prefix -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "GATE_SELFTESTS=1 bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "G-AC1 the self-test runner -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash kit/$RUN_GATES/run-selftests.sh --pooled"
run_role_bash "G-AC1 the unattended gates runner -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash kit/$SG_K_UNATTENDED/run-unattended-gates.sh --checks"
run_role_bash "G-AC1 a *.test.sh suite -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "bash kit/$SG_K_HOOKS/agent-cap.test.sh"
run_role_bash "G-AC1 a selftest.py script -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "python kit/$SG_K_GOVKIT/selftest.py"
run_role_bash "G-AC1 a script carrying --selftest -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "python3 kit/$SG_K_MEMORY_TREE/gotchas.py --selftest"
run_role_bash "G-AC1 a leg the allowlist does not name -> deny naming G1 and the leg" 2 "any;;G1 leg;;roles catalogue" gov-builder Bash "python kit/$SG_K_ROLES/check_roles.py"
run_role_bash "G-AC1 a suite inside bash -c -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "bash -c 'bash kit/$SG_K_HOOKS/agent-cap.test.sh'"
run_role_bash "G-AC1 PowerShell: the bar after an env assignment -> deny naming G2" 2 "any;;G2 runner" gov-builder PowerShell "\$env:GATE_FULL=1; bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "G-AC1 the main loop runs the bar -> allow, stderr EMPTY" 0 empty - Bash "bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "G-AC1 the main loop runs a suite -> allow, stderr EMPTY" 0 empty - Bash "bash kit/$SG_K_HOOKS/agent-cap.test.sh"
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
run_role_bash "G-AC2 bash -n on a suite -> allow, stderr EMPTY" 0 empty gov-builder Bash "bash -n kit/$SG_K_HOOKS/agent-cap.test.sh"
run_role_bash "G-AC2 git log naming a suite -> allow, stderr EMPTY" 0 empty gov-builder Bash "git log --oneline -- kit/$SG_K_HOOKS/agent-cap.test.sh"
run_role_bash "G-AC2 grep for the runner's name -> allow, stderr EMPTY" 0 empty gov-builder Bash 'grep -n run-gates.sh AGENTS.md'
run_role_bash "G-AC2 a commit message naming the bar -> allow, stderr EMPTY" 0 empty gov-builder Bash "git commit -m \"names bash kit/$RUN_GATES/run-gates.sh\""
run_role_bash "G-AC2 gov-orienter's manifest-check --card (a leg's script, more words) -> allow, stderr EMPTY" 0 empty gov-orienter Bash 'bash skills/session-kickoff/manifest-check.sh --card --path'
# ---- TOOL-aOrientedCast-14 AC1: every launcher option and prefix-word option is stepped past by ----
# ---- the rule table. Against a walk of one option per launcher with no prefix-word options, each --
# ---- exit-2 row below exits 0 except the node row: its `--selftest` refuses whichever word heads --
run_role_bash "O-AC1 bash -o pipefail <runner> -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash -o pipefail kit/$RUN_GATES/run-gates.sh"
run_role_bash "O-AC1 bash -O extglob <runner> -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash -O extglob kit/$RUN_GATES/run-gates.sh"
run_role_bash "O-AC1 bash -e -x <suite> -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "bash -e -x kit/$SG_K_HOOKS/agent-cap.test.sh"
run_role_bash "O-AC1 bash -e -c '<runner>' -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash -e -c 'bash kit/$RUN_GATES/run-gates.sh'"
run_role_bash "O-AC1 python -X utf8 <selftest.py> -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "python -X utf8 kit/$SG_K_GOVKIT/selftest.py"
run_role_bash "O-AC1 env -u FOO bash <runner> -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "env -u FOO bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "O-AC1 exec bash <runner> -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "exec bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "O-AC1 nice -n 10 bash <runner> -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "nice -n 10 bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "O-AC1 node -r <preload> <script> --selftest -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash 'node -r kit/p.js kit/x.js --selftest'
# ---- AC2: the near-misses — a syntax check, a lookup and an inline program run no script ----------
run_role_bash "O-AC2 bash -n <suite> -> allow, stderr EMPTY" 0 empty gov-builder Bash "bash -n kit/$SG_K_HOOKS/scratch-guard.test.sh"
run_role_bash "O-AC2 bash -e -n <suite> -> allow, stderr EMPTY" 0 empty gov-builder Bash "bash -e -n kit/$SG_K_HOOKS/agent-cap.test.sh"
run_role_bash "O-AC2 command -v <runner> -> allow, stderr EMPTY" 0 empty gov-builder Bash "command -v kit/$RUN_GATES/run-gates.sh"
run_role_bash "O-AC2 python -c <program> <selftest.py> -> allow, stderr EMPTY" 0 empty gov-builder Bash "python -c \"print(1)\" kit/$SG_K_GOVKIT/selftest.py"
run_role_bash "O-AC2 node -e <program> <script> --selftest -> allow, stderr EMPTY" 0 empty gov-builder Bash 'node -e "1" kit/x.js --selftest'
# ---- TOOL-aTrimmedWait-6: a shell option cluster takes one word per o or O, and a role agent's ----
# ---- polling wait is refused by its P row. Against the base hook R1, R2 and R5 exited 0 ----------
# ---- (2026-11-14, node a, the spec's pass probe); every R row exits 0 with the polling step -------
# ---- removed, and R1 with the bare -o back in takes and no clusterTakes --------------------------
run_role_bash "W-AC2 R1 bash -eo pipefail <suite> -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "bash -eo pipefail kit/$SG_K_HOOKS/agent-cap.test.sh"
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
run_role_bash "W-AC3 N6 bash -no pipefail <suite> -> allow, stderr EMPTY" 0 empty gov-builder Bash "bash -no pipefail kit/$SG_K_HOOKS/agent-cap.test.sh"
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
run_role_bash "W9-AC2 C6 <suite> # --render -> deny naming G3" 2 "any;;G3 suite" gov-builder Bash "bash kit/$SG_K_HOOKS/agent-cap.test.sh # --render"
run_role_bash "W9-AC4 F1 sleep 5, at the floor -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash 'sleep 5'
run_role_bash "W9-AC4 F2 sleep 1m -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash 'sleep 1m'
run_role_bash "W9-AC4 F3 sleep 1h -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash 'sleep 1h'
run_role_bash "W9-AC4 F4 sleep 1d -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash 'sleep 1d'
run_role_bash "W9-AC4 F5 sleep infinity -> deny naming P3" 2 "any;;P3 sleep at or over 5 s" gov-builder Bash 'sleep infinity'
run_role_bash "W9-AC4 F6 sleep 4.9, under the floor -> allow, stderr EMPTY" 0 empty gov-builder Bash 'sleep 4.9'
run_role_bash "W9-AC4 F7 sleep 4s, under the floor -> allow, stderr EMPTY" 0 empty gov-builder Bash 'sleep 4s'
# ---- AC3: the anchor — a cwd under no checkout falls back to CLAUDE_PROJECT_DIR; against a ---------
# ---- checkRoleGate reading the payload cwd alone, the first row exits 0 and the third says nothing -
run_role_bash "O-AC3 cwd under no checkout, CLAUDE_PROJECT_DIR the fixture -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash kit/$RUN_GATES/run-gates.sh" "$SG_NOREPO" "$SG_CWD_WT"
run_role_bash "O-AC3 cwd under no checkout, no CLAUDE_PROJECT_DIR -> allow, stderr EMPTY" 0 empty gov-builder Bash "bash kit/$RUN_GATES/run-gates.sh" "$SG_NOREPO"
run_role_bash "O-AC3 cwd and CLAUDE_PROJECT_DIR under no checkout -> allow, one witness" 0 "one;;role-gate unarmed" gov-builder Bash "bash kit/$RUN_GATES/run-gates.sh" "$SG_NOREPO" "$SG_NOREPO/$SGP"
# ---- AC3: arming — no index, a broken index, a manifest that does not read ------------------------
write_roles absent
run_role_bash "G-AC3 no index: gov-builder runs the bar -> allow, stderr EMPTY" 0 empty gov-builder Bash "bash kit/$RUN_GATES/run-gates.sh"
write_roles broken
run_role_bash "G-AC3 an index holding { : gov-builder runs the bar -> deny naming the index" 2 "any;;$SG_ROLES_SHOWN;;is not JSON" gov-builder Bash "bash kit/$RUN_GATES/run-gates.sh"
run_role_bash "G-AC3 an index holding { : gov-builder runs ls -> allow, stderr EMPTY (no candidate reads no index)" 0 empty gov-builder Bash 'ls'
write_gate_manifest kit/missing.json
run_role_bash "G-AC3 a manifest that does not read: a leg's exact argv -> allow, one witness naming the unarmed row" 0 "one;;G1 leg unarmed" gov-builder Bash "python kit/$SG_K_ROLES/check_roles.py"
run_role_bash "G-AC3 a manifest that does not read: the bar runner still -> deny naming G2" 2 "any;;G2 runner" gov-builder Bash "bash kit/$RUN_GATES/run-gates.sh"
write_roles absent
rm -rf "$SGWT/kit"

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
check_ctx "S-AC1 the card path, the unit named buildable and the ROUTED_PATHS value" has "$SG_CARD_FIX/sgtest-r1.md" 'TOOL-xFix-1 is buildable' "$SG_RP_SHOWN"
run_sub "S-AC1 a route to a Tier-2 unit at SPECCED -> the SubagentStart JSON" json session_id=sgtest-r3 "cwd=$SG_CWD_WT"
check_ctx "S-AC1 the Tier-2 SPECCED unit is named not buildable, with INPROGRESS" has 'TOOL-xFix-2 is not buildable' 'INPROGRESS'
# The verdict must agree with the gate on the SAME fixture: the write the gate admits is the unit the
# context calls buildable, and the one it refuses is the one called not buildable.
run_write "S-AC1 agreement: the gate admits a Write under sgtest-r1's route" 0 empty Write "$SG_T" session_id=sgtest-r1 "cwd=$SG_CWD_WT"
run_write "S-AC1 agreement: the gate refuses a Write under sgtest-r3's route" 2 "any;;TOOL-xFix-2;;INPROGRESS" Write "$SG_T" session_id=sgtest-r3 "cwd=$SG_CWD_WT"
# TOOL-aSmoothedDispatch-6 AC5: the dispatched unit the gate admits is named buildable, through its row.
write_run_state TOOL-xFix-1
run_sub "D-AC5 a CLOSED card unit and a dispatch row for TOOL-xFix-1 -> the SubagentStart JSON" json session_id=sgtest-q1 "cwd=$SG_CWD_WT"
check_ctx "D-AC5 the dispatched unit is named buildable through its dispatch row" has 'TOOL-xFix-1 is buildable' 'dispatch row'
rm -f "$SG_RUNMD"
run_sub "D-AC5 the same card, no run-state file -> the SubagentStart JSON" json session_id=sgtest-q1 "cwd=$SG_CWD_WT"
if grep -Fq 'TOOL-xFix-1 is buildable' "$TMP/ctx" || grep -Fq 'dispatch row' "$TMP/ctx"; then
  echo "FAIL D-AC5 no run-state file: the context still names TOOL-xFix-1 buildable or a dispatch row"; sed 's/^/     /' "$TMP/ctx" | head -8; fail=$((fail+1))
else echo "ok   D-AC5 no run-state file: the context names neither TOOL-xFix-1 buildable nor a dispatch row"; pass=$((pass+1)); fi
# TOOL-aSmoothedDispatch-8 AC6: a buildable card unit admits at step 9a, so the context reads no dispatch
# row, even one naming the buildable Tier-1 TOOL-xFix-13.
write_run_state TOOL-xFix-13
run_sub "SD8 AC6 a buildable card unit and a dispatch row for TOOL-xFix-13 -> the SubagentStart JSON" json session_id=sgtest-r1 "cwd=$SG_CWD_WT"
check_ctx "SD8 AC6 the card unit is named buildable" has 'TOOL-xFix-1 is buildable'
if grep -Fq 'dispatch row' "$TMP/ctx"; then
  echo "FAIL SD8 AC6 a buildable card unit: the context still names a dispatch row"; sed 's/^/     /' "$TMP/ctx" | head -8; fail=$((fail+1))
else echo "ok   SD8 AC6 a buildable card unit: the context names no dispatch row"; pass=$((pass+1)); fi
rm -f "$SG_RUNMD"

# ---- AC2: no card, or a card with no ## route, is ONE line naming the card and ROUTED_PATHS ------
run_sub "S-AC2 no card for the session -> the SubagentStart JSON" json session_id=sgtest-s0 "cwd=$SG_CWD_WT"
check_ctx "S-AC2 no card: one line naming the card path and the ROUTED_PATHS value" one "$SG_CARD_FIX/sgtest-s0.md" "$SG_RP_SHOWN"
run_sub "S-AC2 a card with no ## route -> the SubagentStart JSON" json session_id=sgtest-r6 "cwd=$SG_CWD_WT"
check_ctx "S-AC2 no route: one line naming the card path and the ROUTED_PATHS value" one "$SG_CARD_FIX/sgtest-r6.md" "$SG_RP_SHOWN"

# ---- AC3: UNARMED is one line naming the rule broken; no conf and no repository are silent -------
write_conf ""
run_sub "S-AC3 ROUTED_PATHS blank -> the SubagentStart JSON" json session_id=sgtest-r1 "cwd=$SG_CWD_WT"
check_ctx "S-AC3 blank: one line naming ROUTED_PATHS, the conf and the blank value" one ROUTED_PATHS "$SG_CONF_SHOWN" blank
write_conf "$SGP/ ../up/"
run_sub "S-AC3 an entry climbing through .. -> the SubagentStart JSON" json session_id=sgtest-r1 "cwd=$SG_CWD_WT"
check_ctx "S-AC3 ..: one line naming ROUTED_PATHS, the conf, the entry and the .. rule" one ROUTED_PATHS "$SG_CONF_SHOWN" '../up/' 'climbs through ..'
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
sg_last=$(tail -n 1 "$TMP/ctx")
case "$sg_last" in
  "$sg_left more route lines of $SG_CARD_FIX/sgtest-s5.md "*)
    if [ "$sg_left" -gt 0 ]; then echo "ok   S-AC5 the last line names the card and the $sg_left route lines left out"; pass=$((pass+1))
    else echo "FAIL S-AC5 no route line was left out, so the cut was never exercised"; fail=$((fail+1)); fi ;;
  *) echo "FAIL S-AC5 the last line does not name the card and the $sg_left route lines left out: $sg_last"; fail=$((fail+1)) ;;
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
git init -q "$sg95_t" && $SGGIT -C "$sg95_t" add manifest-check.sh && $SGGIT -C "$sg95_t" commit -q -m target
git init -q "$sg95_own" && $SGGIT -C "$sg95_own" add a b && $SGGIT -C "$sg95_own" commit -q -m own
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
git init -q "$sgib_r" && printf 'x\n' > "$sgib_r/x.txt" && $SGGIT -C "$sgib_r" add x.txt && $SGGIT -C "$sgib_r" commit -q -m one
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
# engine wrote; rule 9's spawn rows are agent-cap.test.sh's.
sgaf="$TMP/sgaf"; mkdir -p "$sgaf"
for sgaf_p in probes-none probes-item reads-none anything-none no-pointers no-route other-owner throw no-helper refusal item-skipped item-malformed; do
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
const scanWrong = (m) => {
  const out = []
  for (const [c, row] of hits) { const g = m.checkLeak(c, sg); if (!g || g.row !== row) out.push(`${c} -> ${g && g.row}`) }
  for (const c of misses) { const g = m.checkLeak(c, sg); if (g) out.push(`${c} -> ${g.row}`) }
  const g = m.checkLeak(both, sg)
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
  'the quoted-text view': ['return sg.buildCommandView(text).replace(', 'return text.replace('],
  'the comment cut': [".replace(/(^|[\\s;&|()<>])#[^\\n]*/g, (w, p) => p + ' '.repeat(w.length - p.length))", ''],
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
// TOOL-aTetheredBrood-13 AC8: each command of the cross reads the same view as at the base 0a8c6151.
// A history without that commit throws here, and the count check then prints FAIL.
const baseSg = path.join(breaks, 'sg-base.js')
fs.writeFileSync(baseSg, require('child_process').execFileSync('git', ['-C', hooks, 'show', '0a8c6151:./scratch-guard.js']))
const old = require(baseSg)
for (const [idiom] of idioms) {
  for (const c of [...runs, ...idles].map((f) => f(idiom))) {
    renderVerdict(sg.buildCommandView(c) === old.buildCommandView(c), `L1 the view of ${JSON.stringify(c)} is the base's`, 'it differs')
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
check_leak_lines "$sglk/table.out" 149 "TOOL-aTetheredBrood-4 AC1-AC3, TOOL-aTetheredBrood-11 AC1-AC7, TOOL-aTetheredBrood-12 AC1-AC4, TOOL-aTetheredBrood-13 AC3-AC10"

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
# 430 = 401 + the 29 check_free_line rows KICK-dKeptSession-8 added (5 for AC1, 12 for AC2, 3 for AC3,
# 3 for AC4, 4 for AC6 and 2 for AC7), counted by hand under the same rule.
# 433 = 430 + the 3 check_free_line rows KICK-dKeptSession-43 added (1 each for AC1, AC2 and AC3),
# counted by hand under the same rule.
# 500 = 433 + the 67 TOOL-aTetheredBrood-4 added (37 of the node driver, 11 of the hook's arms, 3 of the
# file scan and 16 of the wait driver), counted by hand under the same rule.
# 517 = 500 + the 17 node-driver lines TOOL-aTetheredBrood-11 added (1 body verdict, 4 misses, 3 twins,
# 8 cost rows and 1 coverage verdict), counted by hand under the same rule.
# 526 = 517 + the 9 node-driver lines TOOL-aTetheredBrood-12 added (2 net generated comment rows, 3
# escape misses and 4 skip twins), counted by hand under the same rule.
# 589 = 526 + the 63 node-driver lines TOOL-aTetheredBrood-13 added (24 rows, 19 twins and 20 view
# lines), counted by hand under the same rule.
# 591 = 589 + the 2 node-driver rows the red fix of TOOL-aTetheredBrood-13 added (1 miss and 1 R2 hit),
# counted by hand under the same rule.
# The pin sits alone on its line because the testsuite-counts leg reads it anchored.
FLOOR_ASSERTIONS=591
[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "FAIL executed $n assertions against a floor of $FLOOR_ASSERTIONS — arms are UNREACHABLE rather than absent"; fail=$((fail+1)); }
echo "---- $pass passed, $fail failed ----"
[ "$fail" = 0 ] && echo "PASS ($n assertions)"
[ "$fail" = 0 ]
