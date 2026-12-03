#!/usr/bin/env bash
# run-gates.runlog.test.sh — the gate runner's run-log line, observed from OUTSIDE the runner.
#
#   bash <this kit>/run-gates.runlog.test.sh                         # every arm, against the floor
#   RGRL_ARMS="AC3 CAP" bash <this kit>/run-gates.runlog.test.sh     # the named arms only, no floor
#   RGRL_BEFORE=<a runner> bash <this kit>/run-gates.runlog.test.sh  # AC4 against a named baseline
#
# TOOL-dLoggedFlight-3. Every bar appends one line to `runlog/gates.log` under the git common dir, from
# the runner's EXIT trap. Every arm below drives a COPY of the runner in a scratch clone and reads what
# it wrote; nothing here reads or writes the journal of the clone this file lives in, and no arm runs
# the real bar.
#
# WITHHELD FROM ADOPTERS, AND HELD ON GOV'S BAR. Its subject is the runner in this directory, which an
# adopter copy-installs and never edits, so `kit.toml` withholds this file with a `project-owned` rule
# and the registry carries its leg with an `[[exempt_leg]]` row, per TOOL-aQuenchedHarness-3.
#
# ONE ARM PER ACCEPTANCE CRITERION of the unit's spec, named by it:
#   AC1  a red bar under a pinned run id: one line, its counts, its failing leg, its head
#   AC2  a green bar, a wall-breached bar, an all-held bar and a bar over a moved tree each write their
#        own verdict and rc
#   AC3  TERM, INT and HUP each end a running bar with exactly ONE line, verdict=NONE and 128+n, and a
#        TERM held behind a command substitution still carries 143, not the command's 0
#   AC4  the writer adds one sanctioned exec after the last leg, its cat; a clone's first bar pays one mkdir
#   AC5  a failed append leaves rc and stdout alone and says so once; GOV_RUNLOG=0 writes nothing
#   AC6  this suite's own declarations: withheld, budgeted, a held leg with a ceiling
#   AC7  21 failing legs: fail.1 to fail.20, fail_more=1, and the line under the cap
#   AC8  both refusals after the trap write a pre-header line, and every exit after the trap has an
#        arm or a named exemption (EXITS, which runs last because it reads which arms ran)
#   AC9  a linked worktree and the primary tree write one COMMON journal
#   CAP  a line over the cap is fitted exactly as the runlog kit's `render_line` fits it, both steps
#   SPAWNS  the runner's own spawns per leg hold `SPAWN_CEILING`, one added fork in a worker reds it
#        naming its line, and an adopted process monitor costs no python before the first dispatch
#        (TOOL-aSparedSpawn-4 S8, its AC8 to AC10)
# AC10 is `gotchas.py --for-paths` over the runner, a command of its own, and is not repeated here.
#
# WHAT THIS DOES NOT CHECK. Whether a line MEANS anything past the fields named here: the run model is
# a later unit. The turnstile and the wall watcher are OFF in every bar but the wall arm, so their
# background ticks cannot outlive a bar holding this scratch open; the writer sits in `cleanup`, which
# runs the same with either on. An `exit` inside a function DEFINED above the trap and called below it
# is not enumerated, since the lexer keys on the line the `exit` sits on; such a function must run
# only above it, as `prof_die` and the turnstile ticker do. A SIGKILL, which runs no trap and leaves no
# line. Wall time, except where the verdict is the wall firing. The lexer is a COPY of the one in the
# unattended kit's run-log suite, because kits do not source each other's tests; each copy is graded
# by its own staged arms.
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
check_suite_grant "${0##*/}" "the run-gates run-log line leg"
unset CLAUDECODE
HERE="$(cd "$(dirname "$0")" && pwd)"
# 192 -> 197, TOOL-dDerivedDocket-25: AC2's moved-tree bar, five checks.
# 197 -> 210, TOOL-dDerivedDocket-26: AC2's HOST bar and its two new refusals, four checks each, and
# AC5's check that both bars printed the acquire line its stdout comparison filters.
# 210 -> 211, TOOL-aGraftedHelix-7: AC5's check that both bars printed the `memory: ` line its stdout
# comparison now filters too.
# 211 -> 220, TOOL-aSparedSpawn-4: the SPAWNS arm, nine checks.
# 211 -> 217, TOOL-aPairedSlots-7: TWO's six checks, two concurrent writers of the run log and the
# shared full green, COUNTED off the arm.
# 220 + 217 -> 226, TOOL-aSparedSpawn-34, the merge of local main: base 211, plus 9 and 6.
# 226 -> 230, TOOL-dRedressedBar-26: TWO's four new checks, one over a planted staging name of each
# spelling and three for its second pass on the helper's mktemp branch.
# 230 -> 234, TOOL-aMendedHold-24: AC2's opt-in bar, four checks.
FLOOR_ASSERTIONS=234
# Where the scratch clone installs the runner: a FIXTURE-INTERNAL path, bound once, never gov's prefix.
KR=kit/run-gates
n=0; st=0
ARMS_SEEN=" "

# THE AMBIENT SCOPING ENVIRONMENT IS CLEARED ONCE, for every nested bar below. A leg of the real bar
# inherits GATE_SELFTESTS, and a push boundary exports GATE_BASE; a nested runner reading either answers
# a question about the OUTER run, which is `memory/gotchas/inputs-inside-the-subjects-reach.md`.
unset GATE_BASE GATE_FULL GATE_REUSE GATE_JOBS GATE_PROFILES GATE_PROFILE GATE_RUN_ID GATE_SELFTESTS \
  GATE_WALL GATE_LEGS GATE_TURNSTILE GATE_TURNSTILE_HELD GATE_RUN_KEEP GOV_RUNLOG \
  GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_COMMON_DIR
# THE MEMORY PAUSE IS OFF for the same reason (TOOL-aGraftedHelix-7): the copied table turns it on and it
# reads the HOST's memory, which is no input of any arm here.
export GATE_MEMPAUSE=0

check() { # name · got · want
  n=$((n + 1))
  [ "$2" = "$3" ] && return 0
  echo "FAIL $1: expected [$3], got [$2]"; st=1; return 1
}

# An arm runs when no selection is made, or when the selection names it. A SELECTED run grades its
# arms and never the floor, and it says so at its end rather than printing a PASS it did not earn.
check_selected() { # arm name -> 0 when it runs
  [ -z "${RGRL_ARMS:-}" ] && return 0
  case " $RGRL_ARMS " in *" $1 "*) return 0 ;; esac
  return 1
}

add_arm_seen() { ARMS_SEEN="$ARMS_SEEN$1|"; }

# ------------------------------------------------------------------------------ the scratch clone
# A MISSING CAPABILITY IS A FAILURE HERE, not a skip: these arms are the only observation the writer
# has, and a suite that skipped them would print a count that proves nothing.
# TOOL-aRepatriatedFork-46: a kit is named by the name its directory has in THIS install, never
# as a literal segment: this suite's own from where it sits, a sibling's through the resolver,
# which reads the install receipt first. A fixture mirrors that layout by the resolved NAME.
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
PY=$(resolve_python 2>/dev/null) || PY=""
KIT="${HERE##*/}"
RUNLOG_KIT=""
[ -n "$PY" ] && RUNLOG_KIT=$(resolve_kit_dir "$PY" runlog runlog_lib.py "$HERE" 2>/dev/null) \
  && RUNLOG_KIT="$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel)/$RUNLOG_KIT"
[ -n "$PY" ] && [ -f "$RUNLOG_KIT/runlog_lib.py" ] || {
  echo "FAIL no python, or no runlog kit beside this one: the journal cannot be graded, so nothing below can be"; exit 1; }
# AC3 LAUNCHES THROUGH `timeout --foreground`, and INT is the reason. An `&` job of a shell with no job
# control starts with SIGINT ignored, and bash cannot trap a signal that was ignored when it started,
# so a runner launched with a bare `&` sleeps through INT and finishes green. `set -m` first fixes that
# only while this suite did not itself start with INT ignored, and a leg of the real bar always does.
# `timeout` installs its own INT handler whatever it inherited, which `exec` resets to the default in
# its child, so the runner can trap INT however this suite was launched: the class is
# `memory/gotchas/async-job-starts-with-sigint-ignored.md`. The launch below is itself an `&` job, so
# the INT arm grades that reset in a direct run as well as under the bar.
timeout --foreground 10 true >/dev/null 2>&1 || {
  echo "FAIL no runnable 'timeout --foreground' on this host: AC3 cannot deliver INT to a runner launched from a leg"; exit 1; }
WORK=$(mktemp -d 2>/dev/null) || { echo "FAIL no mktemp -d on this host"; exit 1; }
LEG_PIDS=""
remove_scratch() {
  local p
  for p in $LEG_PIDS; do kill "$p" 2>/dev/null; done
  cd / && rm -rf "$WORK"
}
trap remove_scratch EXIT
REPO="$WORK/repo"
JOURNAL="$REPO/.git/runlog/gates.log"
KITV=$(sed -n 's/^KIT_RUN_GATES_VERSION=\([0-9.]*\).*/\1/p' "$HERE/run-gates.sh")

# The journal reader is the runlog kit's own library. Written to a FILE, never fed on stdin.
cat > "$WORK/jl.py" <<'PYEOF'
import sys
sys.path.insert(0, sys.argv[1])
import runlog_lib as r

mode = sys.argv[2]
if mode == "grade":
    j = r.read_journal(sys.argv[3])
    print(f"state={j.state} lines={len(j.lines)} bad={j.bad}")
    for lineno, why in j.refusals[:3]:
        print(f"  refusal line {lineno}: {why}")
elif mode == "render":
    # ONE written line, rebuilt as the runner held it BEFORE the fit: its own fields in their order,
    # every failing leg's name from the manifest back in place of what the fit dropped, and an
    # uncut run id when one is given. The REFERENCE writer must fit that to the same bytes.
    raw = open(sys.argv[3], "rb").read().decode("utf-8").rstrip("\n")
    names = [x for x in open(sys.argv[4], "rb").read().decode("utf-8").split("\n") if x]
    fields = {}
    for part in raw.split("\t"):
        k, _, v = part.partition("=")
        fields[k] = r._parse_value(v)
    base = {k: v for k, v in fields.items()
            if not (k.startswith("fail.") or k in ("fail_more", "kit"))}
    if sys.argv[5] != "-":
        base["run"] = open(sys.argv[5], "rb").read().decode("utf-8")
    for i, nm in enumerate(names[:20], 1):
        base[f"fail.{i}"] = nm
    if len(names) > 20:
        base["fail_more"] = str(len(names) - 20)
    base["kit"] = fields.get("kit", "")
    same = r.render_line(base) == raw and r.check_line(raw) is None
    print(len(raw.encode("utf-8")), fields.get("fail_more", "-"), "SAME" if same else "DIFF")
PYEOF

build_scratch() {
  mkdir -p "$WORK/nohooks" "$WORK/ambient" || return 1
  git init -q -b main "$REPO" || return 1
  cd "$REPO" || return 1
  # Hooks pointed at an EMPTY directory rather than bypassed per commit, and autocrlf OFF: the global
  # conf on a Windows node would check the runner out with CRLF in the linked worktree AC9 makes.
  git config user.email t@t; git config user.name t; git config commit.gpgsign false
  git config core.autocrlf false; git config core.hooksPath "$WORK/nohooks"
  mkdir -p "$KR" fx
  cp "$HERE/run-gates.sh" "$HERE/gate-fingerprint.sh" "$HERE/gate-profiles.txt" "$KR/" || return 1
  printf '#!/usr/bin/env bash\necho ok\nexit 0\n' > fx/ok.sh
  printf '#!/usr/bin/env bash\necho boom\nexit 3\n' > fx/red.sh
  # The slow leg reports ready as its FIRST act, with its own pid, and then becomes the sleep. Ready
  # means the runner wrote its header and dispatched, so a signal sent after it lands mid-run.
  printf '#!/usr/bin/env bash\nif [ -n "${RGRL_READY:-}" ]; then echo $$ > "$RGRL_READY.tmp" && mv "$RGRL_READY.tmp" "$RGRL_READY"; fi\nexec sleep 30\n' > fx/slow.sh
  git add -A >/dev/null && git commit -qm base || return 1
  write_legs one '[{"name": "one", "argv": ["bash", "fx/ok.sh"]}]'
  return 0
}

write_legs() { printf '%s\n' "$2" > "$WORK/$1.json"; }   # name · JSON array -> $WORK/<name>.json

# One bar from the scratch clone, stdout and stderr OUTSIDE it: a file written inside would make the
# tree untracked-dirty and move the runner onto a different teardown path. Its ambient TMPDIR is this
# suite's own, because the runner prints a `TMPDIR entries <n>` count of it (TOOL-dDerivedDocket-25)
# and AC5 compares two bars' stdout byte for byte: under the bar the inherited ambient is shared with
# every other leg running beside this one, and its count would move between the two.
run_bar() { # NAME=VALUE... -> RC, OUT, ERR
  env TMPDIR="$WORK/ambient" GATE_PROFILE=minimal GATE_TURNSTILE=0 GATE_WALL=0 "$@" bash "$KR/run-gates.sh" \
    >"$WORK/out" 2>"$WORK/err"; RC=$?
  OUT=$(<"$WORK/out"); ERR=$(cat "$WORK/err")
}

measure_lines() { # -> the journal's line count, 0 when it is absent
  if [ -f "$JOURNAL" ]; then wc -l < "$JOURNAL" | tr -d ' '; else echo 0; fi
}

read_line() { sed -n "${1}p" "$JOURNAL"; }   # line number -> that line, raw

read_field() { # line number · key -> the value as written, or the literal <absent>
  awk -F'\t' -v l="$1" -v k="$2" 'NR == l { for (i = 1; i <= NF; i++) if (index($i, k "=") == 1) { print substr($i, length(k) + 2); f = 1 } }
    END { if (!f) print "<absent>" }' "$JOURNAL"
}

read_header_key() { # run id · key -> that key of the scratch run record's header
  awk -F'\t' -v k="$2" '$1 == k { print $2 }' "$REPO/.git/gate-run/$1/header" 2>/dev/null
}

check_journal() { # label -> every line in the journal parses under the runlog kit's reader
  local got
  got=$("$PY" "$WORK/jl.py" "$RUNLOG_KIT" grade "$JOURNAL" | head -1)
  check "$1: the journal reads" "${got%% *}" state=read
  check "$1: no bad line in the journal" "${got##* }" bad=0
}

# ------------------------------------------------------------------------------------------ AC1
check_ac1_red() {
  local l0 l
  # A PREVIOUS run first, so a writer that read a stale record — the last run's verdict rather than
  # this one's — has a green one to find.
  write_legs ac1-prev '[{"name": "passing leg", "argv": ["bash", "fx/ok.sh"]}]'
  run_bar GATE_LEGS="$WORK/ac1-prev.json"
  check "AC1 the previous bar is green" "$RC" 0
  # FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
  if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${st:-0}" = 0 ] && echo "PASS ($n assertions)" || echo "FAIL ($n assertions)"; [ "${st:-0}" = 0 ] && exit 0; exit 1; fi
  write_legs ac1 '[{"name": "passing leg", "argv": ["bash", "fx/ok.sh"]}, {"name": "failing leg", "argv": ["bash", "fx/red.sh"]}]'
  l0=$(measure_lines)
  run_bar GATE_LEGS="$WORK/ac1.json" GATE_RUN_ID=push-1-1
  l=$(measure_lines)
  check "AC1 the bar is red" "$RC" 1
  check "AC1 one bar, one line" "$l" "$((l0 + 1))"
  check "AC1 p" "$(read_field "$l" p)" gates
  check "AC1 ev" "$(read_field "$l" ev)" once
  check "AC1 run is the pinned id" "$(read_field "$l" run)" push-1-1
  check "AC1 verdict" "$(read_field "$l" verdict)" RED
  check "AC1 ran" "$(read_field "$l" ran)" 2
  check "AC1 failed" "$(read_field "$l" failed)" 1
  check "AC1 skipped" "$(read_field "$l" skipped)" 0
  check "AC1 held" "$(read_field "$l" held)" 0
  check "AC1 reused" "$(read_field "$l" reused)" 0
  check "AC1 fail.1 names the failing leg" "$(read_field "$l" fail.1)" "failing leg"
  check "AC1 no second fail field" "$(read_field "$l" fail.2)" "<absent>"
  check "AC1 no fail_more under the cap" "$(read_field "$l" fail_more)" "<absent>"
  check "AC1 the passing leg is named nowhere on the line" "$(read_line "$l" | grep -c 'passing leg')" 0
  check "AC1 head is the scratch HEAD" "$(read_field "$l" head)" "$(git rev-parse HEAD)"
  check "AC1 started is this run's own header value" "$(read_field "$l" started)" "$(read_header_key push-1-1 started)"
  check "AC1 wt is the scratch worktree" "$(read_field "$l" wt)" "$(git rev-parse --show-toplevel)"
  check "AC1 rc is the runner's own" "$(read_field "$l" rc)" "$RC"
  check "AC1 stage is empty once a header exists" "$(read_field "$l" stage)" ""
  check "AC1 full is the header's, empty without GATE_FULL" "$(read_field "$l" full)" ""
  check "AC1 kit is the runner's version" "$(read_field "$l" kit)" "$KITV"
  check "AC1 the previous bar wrote its own green line" "$(read_field $((l - 1)) verdict)" GREEN
  [ "$l" = "$((l0 + 1))" ] && [ "$(read_field "$l" verdict)" = RED ] && add_arm_seen "AC1 red"
  check_journal AC1
}

# ------------------------------------------------------------------------------------------ AC2
check_ac2_paths() {
  local l0 l
  write_legs ac2-green '[{"name": "one", "argv": ["bash", "fx/ok.sh"]}]'
  l0=$(measure_lines)
  run_bar GATE_LEGS="$WORK/ac2-green.json" GATE_SELFTESTS=1
  l=$(measure_lines)
  check "AC2 green bar exits 0" "$RC" 0
  check "AC2 green bar, one line" "$l" "$((l0 + 1))"
  check "AC2 green verdict" "$(read_field "$l" verdict)" GREEN
  check "AC2 green rc" "$(read_field "$l" rc)" 0
  check "AC2 green ran" "$(read_field "$l" ran)" 1
  check "AC2 green failed" "$(read_field "$l" failed)" 0
  check "AC2 green names no failing leg" "$(read_field "$l" fail.1)" "<absent>"
  check "AC2 green wall_breach is empty" "$(read_field "$l" wall_breach)" ""
  check "AC2 selftests carries GATE_SELFTESTS" "$(read_field "$l" selftests)" 1
  [ "$l" = "$((l0 + 1))" ] && [ "$(read_field "$l" verdict)" = GREEN ] && add_arm_seen "AC2 green"
  # THE WALL. The slow leg sleeps 30 s and the wall is 3 s, so the watcher fires, kills the leg's
  # tree and the runner takes its breach exit.
  write_legs ac2-wall '[{"name": "sleeper", "argv": ["bash", "fx/slow.sh"]}]'
  l0=$(measure_lines)
  run_bar GATE_LEGS="$WORK/ac2-wall.json" GATE_WALL=3
  l=$(measure_lines)
  check "AC2 the wall reds the bar" "$RC" 1
  check "AC2 the runner said the wall fired" "$(printf '%s\n' "$OUT" | grep -c 'wall fired')" 1
  check "AC2 wall bar, one line" "$l" "$((l0 + 1))"
  check "AC2 wall verdict" "$(read_field "$l" verdict)" RED
  check "AC2 wall_breach names the wall" "$(read_field "$l" wall_breach)" 3
  check "AC2 wall rc" "$(read_field "$l" rc)" 1
  [ "$l" = "$((l0 + 1))" ] && [ "$(read_field "$l" wall_breach)" = 3 ] && add_arm_seen "AC2 wall"
  # EVERY LEG HELD, which the runner refuses with exit 2 rather than calling green.
  write_legs ac2-held '[{"name": "held one", "argv": ["bash", "fx/ok.sh"], "subject": "kit"}]'
  l0=$(measure_lines)
  run_bar GATE_LEGS="$WORK/ac2-held.json"
  l=$(measure_lines)
  check "AC2 an all-held bar is refused" "$RC" 2
  check "AC2 held bar, one line" "$l" "$((l0 + 1))"
  check "AC2 held verdict" "$(read_field "$l" verdict)" REFUSED
  check "AC2 held rc" "$(read_field "$l" rc)" 2
  check "AC2 held count" "$(read_field "$l" held)" 1
  check "AC2 held ran" "$(read_field "$l" ran)" 0
  check "AC2 held selftests is empty without GATE_SELFTESTS" "$(read_field "$l" selftests)" ""
  [ "$l" = "$((l0 + 1))" ] && [ "$(read_field "$l" verdict)" = REFUSED ] && add_arm_seen "AC2 refused"
  # A MOVED TREE, TOOL-dDerivedDocket-25: a leg edits a TRACKED file mid-bar and nothing fails, so the
  # runner takes its TREE MOVED exit, 3, and the line reads that verdict and that status. The mover and
  # its target are committed first, so the tree is clean when the start fingerprint is taken.
  printf 'seed\n' > fx/target.txt
  printf '#!/usr/bin/env bash\necho moved >> fx/target.txt\nexit 0\n' > fx/move.sh
  git add fx/target.txt fx/move.sh >/dev/null && git commit -qm mover >/dev/null
  write_legs ac2-moved '[{"name": "mover", "argv": ["bash", "fx/move.sh"]}]'
  l0=$(measure_lines)
  run_bar GATE_LEGS="$WORK/ac2-moved.json"
  l=$(measure_lines)
  check "AC2 a bar over a moved tree exits 3" "$RC" 3
  check "AC2 the runner said the tree moved" "$(printf '%s\n' "$OUT" | grep -c '^gates TREE MOVED — ')" 1
  check "AC2 moved bar, one line" "$l" "$((l0 + 1))"
  check "AC2 moved verdict" "$(read_field "$l" verdict)" "TREE MOVED"
  check "AC2 moved rc" "$(read_field "$l" rc)" 3
  [ "$l" = "$((l0 + 1))" ] && [ "$(read_field "$l" verdict)" = "TREE MOVED" ] && add_arm_seen "AC2 moved"
  git checkout -q -- fx/target.txt
  check_journal AC2
}

# THE HONEST-VERDICT EXITS, TOOL-dDerivedDocket-26: a bar whose only failed leg timed out twice while a
# spawn cost more than the HOST ratio times the clone's floor exits 4; a bar that reported no leg line
# and a green whose verdict file was not written each exit 2. The fixture scripts live OUTSIDE the
# scratch clone, so none of these bars dirties the tree the later arms compare.
check_ac2_honest() {
  local l0 l hv="$WORK/fx-hv"
  mkdir -p "$hv"
  printf '#!/usr/bin/env bash\nsleep 30\n' > "$hv/hang.sh"
  printf '#!/usr/bin/env bash\nsleep 0.05\n' > "$hv/slow50.sh"
  printf '1.000\t2026-01-01T00:00:00Z\n' > "$hv/one-ms"
  write_legs ac2-host "[{\"name\": \"hang\", \"argv\": [\"bash\", \"$hv/hang.sh\"], \"ceiling\": 1}]"
  l0=$(measure_lines)
  run_bar GATE_LEGS="$WORK/ac2-host.json" GATE_SPAWN_FLOOR="$hv/one-ms" GATE_SPAWN_CMD="bash $hv/slow50.sh"
  l=$(measure_lines)
  check "AC2 a HOST-only bar exits 4" "$RC" 4
  check "AC2 host bar, one line" "$l" "$((l0 + 1))"
  check "AC2 host verdict" "$(read_field "$l" verdict)" HOST
  check "AC2 host rc" "$(read_field "$l" rc)" 4
  [ "$l" = "$((l0 + 1))" ] && [ "$(read_field "$l" verdict)" = HOST ] && add_arm_seen "AC2 host"
  write_legs ac2-empty '[]'
  l0=$(measure_lines)
  run_bar GATE_LEGS="$WORK/ac2-empty.json"
  l=$(measure_lines)
  check "AC2 an empty manifest is refused" "$RC" 2
  check "AC2 empty bar, one line" "$l" "$((l0 + 1))"
  check "AC2 empty verdict" "$(read_field "$l" verdict)" REFUSED
  check "AC2 empty rc" "$(read_field "$l" rc)" 2
  [ "$l" = "$((l0 + 1))" ] && [ "$(read_field "$l" verdict)" = REFUSED ] && add_arm_seen "AC2 refused-empty"
  l0=$(measure_lines)
  run_bar GATE_LEGS="$WORK/one.json" GATE_VERDICT_FAULT=1
  l=$(measure_lines)
  check "AC2 a green whose verdict file was not written is refused" "$RC" 2
  check "AC2 unwritten-verdict bar, one line" "$l" "$((l0 + 1))"
  check "AC2 unwritten-verdict line reads NONE, since no verdict file exists" "$(read_field "$l" verdict)" NONE
  check "AC2 unwritten-verdict rc" "$(read_field "$l" rc)" 2
  [ "$l" = "$((l0 + 1))" ] && [ "$RC" = 2 ] && [ "$(read_field "$l" verdict)" = NONE ] && add_arm_seen "AC2 refused-verdict"
  # THE OPT-IN CUT, TOOL-aMendedHold-24: a leg that exits 77, the grant block's status, is a skip that
  # turns an otherwise green bar into REFUSED with exit 77, and the trap still owes its line.
  printf '#!/usr/bin/env bash\nexit 77\n' > "$hv/optin.sh"
  write_legs ac2-optin "[{\"name\": \"optin\", \"argv\": [\"bash\", \"$hv/optin.sh\"]}]"
  l0=$(measure_lines)
  run_bar GATE_LEGS="$WORK/ac2-optin.json"
  l=$(measure_lines)
  check "AC2 a bar the opt-in cut exits 77" "$RC" 77
  check "AC2 optin bar, one line" "$l" "$((l0 + 1))"
  check "AC2 optin verdict" "$(read_field "$l" verdict)" REFUSED
  check "AC2 optin rc" "$(read_field "$l" rc)" 77
  [ "$l" = "$((l0 + 1))" ] && [ "$RC" = 77 ] && [ "$(read_field "$l" verdict)" = REFUSED ] && add_arm_seen "AC2 optin"
  check_journal AC2-honest
}

# ------------------------------------------------------------------------------------------ AC3
# THE SIGNAL IS SENT ONLY ONCE THE LEG IS PROVABLY RUNNING, and it is sent to the RUNNER. The leg
# writes the ready file as its first act, so the runner is past its header and waiting on it. The
# runner's pid is the tail of its default run id, which `gate-run/current` names: `timeout` is the
# process this suite started, and signalling it would test timeout's forwarding instead of the trap.
check_ac3_signals() {
  local sig want rp l0 l i lp id rpid tp rc
  write_legs ac3 '[{"name": "sleeper", "argv": ["bash", "fx/slow.sh"]}]'
  for sig in TERM INT HUP; do
    case $sig in TERM) want=143 ;; INT) want=130 ;; HUP) want=129 ;; esac
    rp="$WORK/ready.$sig"; rm -f "$rp"; l0=$(measure_lines)
    RGRL_READY="$rp" GATE_LEGS="$WORK/ac3.json" GATE_PROFILE=minimal GATE_TURNSTILE=0 GATE_WALL=0 \
      timeout --foreground 300 bash "$KR/run-gates.sh" >"$WORK/out.$sig" 2>&1 &
    tp=$!
    i=0; while [ ! -s "$rp" ] && [ "$i" -lt 600 ]; do sleep 0.1; i=$((i + 1)); done
    lp=$(cat "$rp" 2>/dev/null); LEG_PIDS="$LEG_PIDS $lp"
    id=$(cat "$REPO/.git/gate-run/current" 2>/dev/null); rpid=${id##*-}  # census: kept slug-grammar not a unit id: a process id
    check "AC3 $sig: the leg reported ready, so the bar is past its header" "$([ -n "$lp" ] && echo yes)" yes
    check "AC3 $sig: the run id names the runner's pid" "$(case "$rpid" in ''|*[!0-9]*) echo no ;; *) echo yes ;; esac)" yes
    check "AC3 $sig: no line before the signal" "$(measure_lines)" "$l0"
    kill -"$sig" "$rpid" 2>/dev/null
    wait "$tp"; rc=$?
    l=$(measure_lines)
    check "AC3 $sig: the bar exits with 128 plus the signal" "$rc" "$want"
    check "AC3 $sig: exactly ONE line" "$((l - l0))" 1
    check "AC3 $sig: verdict NONE, since no verdict file was written" "$(read_field "$l" verdict)" NONE
    check "AC3 $sig: rc is the signal's status" "$(read_field "$l" rc)" "$want"
    check "AC3 $sig: the line names the run that was killed" "$(read_field "$l" run)" "$id"
    check "AC3 $sig: stage is empty, since the header was written" "$(read_field "$l" stage)" ""
    check "AC3 $sig: head is still read back from the header" "$(read_field "$l" head)" "$(git rev-parse HEAD)"
    check "AC3 $sig: the counts are empty with no verdict to read" "$(read_field "$l" ran)" ""
    kill "$lp" 2>/dev/null
  done
  # A SIGNAL THAT LANDS IN A FOREGROUND COMMAND, and this is the case the explicit status exists for.
  # A signal that interrupts `wait -n` leaves `$?` at 128+n when the trap starts, so the three arms
  # above read the right status with or without it. One that lands while the runner waits on a command
  # substitution runs its trap only when that command ends, with `$?` at the command's own 0. The
  # runner here is a copy beside a fingerprint stub that reports ready and holds the first
  # `$(fingerprint)` open until the signal has been sent, which is after the trap and before the
  # header, so the same line also shows a run killed before its header.
  local fp="$WORK/fp-stub/run-gates"
  mkdir -p "$fp"
  cp "$HERE/run-gates.sh" "$HERE/gate-profiles.txt" "$fp/"
  printf '#!/usr/bin/env bash\nif [ -n "${RGRL_FP_READY:-}" ]; then\n  echo $$ > "$RGRL_FP_READY.tmp" && mv "$RGRL_FP_READY.tmp" "$RGRL_FP_READY"\n  i=0; while [ ! -e "$RGRL_FP_READY.sent" ] && [ "$i" -lt 300 ]; do sleep 0.1; i=$((i + 1)); done\nfi\necho fixture-fingerprint\n' \
    > "$fp/gate-fingerprint.sh"
  rp="$WORK/ready.fp"; rm -f "$rp" "$rp.sent"; l0=$(measure_lines)
  RGRL_FP_READY="$rp" GATE_LEGS="$WORK/one.json" GATE_PROFILE=minimal GATE_TURNSTILE=0 GATE_WALL=0 \
    timeout --foreground 300 bash "$fp/run-gates.sh" >"$WORK/out.fp" 2>&1 &
  tp=$!
  i=0; while [ ! -s "$rp" ] && [ "$i" -lt 600 ]; do sleep 0.1; i=$((i + 1)); done
  id=$(cat "$REPO/.git/gate-run/current" 2>/dev/null); rpid=${id##*-}  # census: kept slug-grammar not a unit id: a process id
  check "AC3 foreground: the stub holds the runner in a command substitution" "$([ -s "$rp" ] && echo yes)" yes
  kill -TERM "$rpid" 2>/dev/null
  : > "$rp.sent"
  wait "$tp"; rc=$?
  l=$(measure_lines)
  check "AC3 foreground: the bar exits 143" "$rc" 143
  check "AC3 foreground: exactly ONE line" "$((l - l0))" 1
  check "AC3 foreground: rc is the signal's status, not the command's" "$(read_field "$l" rc)" 143
  check "AC3 foreground: verdict NONE" "$(read_field "$l" verdict)" NONE
  check "AC3 foreground: killed before the header, so stage pre-header" "$(read_field "$l" stage)" pre-header
  check "AC3 foreground: the line names the run that was killed" "$(read_field "$l" run)" "$id"
  check_journal AC3
}

# ------------------------------------------------------------------------------------------ AC4
# THE EXEC COUNT, from an xtrace on ITS OWN DESCRIPTOR, so a command inside a `2>/dev/null` callee is
# still seen. A command word that is not an assignment, a builtin, a keyword or a function the traced
# runner defines is an external exec. The window opens at the first depth-one `remove_wall_watcher`,
# which follows the last leg's `wait`, and runs to the end of the trace, the EXIT trap included.
measure_execs() { # trace file · the runner it traced -> "<count> <sorted names>"
  local known l w c=0 names="" on="" pre
  known=" $(compgen -b | tr '\n' ' ') $(compgen -k | tr '\n' ' ') "
  known="$known$(sed -n 's/^[[:space:]]*\([A-Za-z_][A-Za-z0-9_]*\)[[:space:]]*()[[:space:]]*{.*/\1/p' "$2" | tr '\n' ' ') "
  while IFS= read -r l; do
    case "$l" in +*) ;; *) continue ;; esac
    pre=${l%%[!+]*}; l=${l#"$pre"}; l=${l# }
    w=${l%% *}; w=${w#\'}; w=${w%\'}
    if [ -z "$on" ]; then
      [ "$pre" = + ] && [ "$w" = remove_wall_watcher ] && on=1
      continue
    fi
    case "$w" in ""|*=*|\(*) continue ;; esac
    case "$known" in *" $w "*) continue ;; esac
    c=$((c + 1)); names="$names$w"$'\n'
  done < "$1"
  [ -n "$on" ] || { echo "nowindow"; return 0; }
  printf '%s %s\n' "$c" "$(printf '%s' "$names" | sort | tr '\n' ' ')"
}

build_traced_runner() { # side · runner source -> a copy with its siblings, OUTSIDE the scratch tree
  mkdir -p "$WORK/traced-$1/run-gates"
  cp "$2" "$WORK/traced-$1/${KIT}/run-gates.sh"
  cp "$HERE/gate-fingerprint.sh" "$HERE/gate-profiles.txt" "$WORK/traced-$1/run-gates/"
  printf '%s' "$WORK/traced-$1/${KIT}/run-gates.sh"
}

run_traced() { # trace file · runner · NAME=VALUE... -> one bar under xtrace into the file
  local tf=$1 rn=$2; shift 2
  env PS4='+ ' BASH_XTRACEFD=9 GATE_PROFILE=minimal GATE_TURNSTILE=0 GATE_WALL=0 GATE_RUN_KEEP=1000 \
    "$@" bash -x "$rn" 9>"$tf" >/dev/null 2>&1
}

check_ac4_spawns() {
  local before after l0 off on first extra rc
  write_legs ac4 '[{"name": "one", "argv": ["bash", "fx/ok.sh"]}, {"name": "two", "argv": ["bash", "fx/ok.sh"]}]'
  # WARM, so both traced bars find a ledger and a journal directory already there: the first bar in a
  # clone takes the ledger's no-merge branch and the one-time mkdir, which are not the writer's cost.
  run_bar GATE_LEGS="$WORK/ac4.json" GATE_RUN_KEEP=1000
  check "AC4 the journal directory exists before the traced bars" "$([ -d "$REPO/.git/runlog" ] && echo yes)" yes
  after=$(build_traced_runner after "$HERE/run-gates.sh")
  l0=$(measure_lines)
  # THE BASELINE NEVER CALLS THE WRITER. A copy whose `cleanup` has lost the call is the base teardown
  # byte for byte; `GOV_RUNLOG=0` is not, because it still runs whatever the writer does before it reads
  # the switch, and an exec placed there would be counted on both sides and never seen.
  if [ -n "${RGRL_BEFORE:-}" ]; then
    before=$(build_traced_runner before "$RGRL_BEFORE")
    echo "AC4 baseline: the runner named by RGRL_BEFORE"
  else
    sed 's/^cleanup() { write_runlog_verdict "\$?"; /cleanup() { /' "$HERE/run-gates.sh" > "$WORK/no-writer.sh"
    check "AC4 the baseline copy's cleanup no longer calls the writer" \
      "$(grep -c '^cleanup() {.*write_runlog_verdict' "$WORK/no-writer.sh")|$(grep -c '^cleanup() { run_outstanding_reap;' "$WORK/no-writer.sh")" "0|1"
    before=$(build_traced_runner before "$WORK/no-writer.sh")
  fi
  run_traced "$WORK/t.off" "$before" GATE_LEGS="$WORK/ac4.json"; rc=$?
  # BOTH SIDES DID THE WORK: equal counts from two bars that refused early would compare nothing.
  check "AC4 the baseline bar ran green" "$rc" 0
  check "AC4 the baseline bar wrote no line" "$(measure_lines)" "$l0"
  run_traced "$WORK/t.on" "$after" GATE_LEGS="$WORK/ac4.json"; rc=$?
  check "AC4 the writer's bar ran green" "$rc" 0
  check "AC4 the traced bar with the writer on wrote one line" "$(measure_lines)" "$((l0 + 1))"
  off=$(measure_execs "$WORK/t.off" "$before"); on=$(measure_execs "$WORK/t.on" "$after")
  check "AC4 the window opens in the baseline trace" "$([ "$off" != nowindow ] && echo yes)" yes
  check "AC4 the window opens in the writer's trace" "$([ "$on" != nowindow ] && echo yes)" yes
  check "AC4 the probe sees execs after the last leg" "$([ "${off%% *}" -gt 0 ] 2>/dev/null && echo yes)" yes
  echo "AC4 execs after the last leg: baseline ${off%% *}, writer on ${on%% *}"
  # THE WRITER'S ONE SANCTIONED EXEC IS ITS `cat`: it appends through `printf … | cat >>`, one write per
  # line, because two concurrent bars tore lines without it (TOOL-aPairedSlots-7). The difference must be
  # exactly that name and the count exactly one more, so any other exec in its place still reds.
  extra=$(comm -13 <(printf '%s\n' ${off#* } | sort) <(printf '%s\n' ${on#* } | sort) | tr '\n' ' ')
  check "AC4 the writer adds exactly one exec after the last leg, its cat" "$extra" "cat "
  check "AC4 and nothing else beside it" "${on%% *}" "$(( ${off%% *} + 1 ))"
  # The other sanctioned spawn: a clone's FIRST bar makes the journal directory, once.
  mv "$REPO/.git/runlog" "$WORK/runlog.keep"
  run_traced "$WORK/t.first" "$after" GATE_LEGS="$WORK/ac4.json"; rc=$?
  check "AC4 the first bar ran green" "$rc" 0
  first=$(measure_execs "$WORK/t.first" "$after")
  extra=$(comm -13 <(printf '%s\n' ${on#* } | sort) <(printf '%s\n' ${first#* } | sort) | tr '\n' ' ')
  check "AC4 a clone's first bar pays exactly one mkdir" "$extra" "mkdir "
  check "AC4 and nothing else" "${first%% *}" "$(( ${on%% *} + 1 ))"
  check "AC4 and that bar still wrote its line" "$(wc -l < "$REPO/.git/runlog/gates.log" | tr -d ' ')" 1
  cat "$REPO/.git/runlog/gates.log" >> "$WORK/runlog.keep/gates.log"
  rm -rf "$REPO/.git/runlog"; mv "$WORK/runlog.keep" "$REPO/.git/runlog"
  check_journal AC4
}

# ---------------------------------------------------------------------------------------- SPAWNS
# THE RUNNER'S OWN SPAWNS PER LEG, against a ceiling with no clock (TOOL-aSparedSpawn-4 S8). A fork
# costs 89 to 315 ms under MSYS and nothing in the source reads that way, so the bookkeeping a worker
# pays per leg — its clock, its output read, its log name, its redaction, its key — crept to 45 to 65
# events before anybody counted. Two bars traced on their own descriptor with a PS4 that carries
# `${BASHPID}`, over a one-leg and a two-leg manifest at width 1; the per-leg figure is the
# difference. A FORK is a pid that traces a command of its own, an EXEC a command word that is no
# assignment, builtin, keyword or function the traced runner defines, and an EVENT either.
# CALIBRATED FIRST: a specimen with five declared forks and one exec is counted, and a counter that
# reads it otherwise REFUSES, so a trace whose descriptor closed early reads as a refusal, never as
# a reassuring zero. The ceiling reds on growth, and reds as STALE when it sits more than max(3, 5 %)
# above the figure: a saving lands as a lowered constant in the commit that makes it.
# WHAT THIS DOES NOT CHECK: a subshell that traces no command of its own, and anything a leg or a
# python child spawns; the count is a lower bound and per leg only. The per-bar startup is the
# gate-lint kit's fork budget, which this kit does not name.
#
# PINNED 2026-10-12, node `a`, bash 5.3: 5 events per leg (2 forks, 3 execs: the worker's fork, the
# `timeout` fork and exec, and the two `mv`), read twice alike by the pass's own trace of the cut
# runner over these manifests, against 40 at its parent 4f1913b1. RAISE IT ONLY WITH A REASON LINE
# HERE naming the spawn that is worth its cost.
SPAWN_CEILING=5
SPAWN_PS4='+${BASHPID}|${BASH_SOURCE##*/}:${LINENO}|'
measure_spawns() { # trace · the runner it traced -> SP_FORKS SP_EXECS SP_SITES ("<site> <events>" lines); 2 when no line traced
  local line pid site cmd w root="" known
  local -A seen=() per=()
  SP_FORKS=0; SP_EXECS=0; SP_SITES=""
  [ -s "$1" ] || return 2
  known=" $(compgen -b | tr '\n' ' ') $(compgen -k | tr '\n' ' ') "
  known="$known$(sed -n 's/^[[:space:]]*\([A-Za-z_][A-Za-z0-9_]*\)[[:space:]]*()[[:space:]]*{.*/\1/p' "$2" | tr '\n' ' ') "
  while IFS= read -r line || [ -n "$line" ]; do
    case "$line" in +*'|'*'|'*) ;; *) continue ;; esac
    line=${line#"${line%%[!+]*}"}; pid=${line%%|*}; line=${line#*|}; site=${line%%|*}; cmd=${line#*|}
    case "$pid" in ''|*[!0-9]*) continue ;; esac
    [ -n "$root" ] || root=$pid
    if [ "$pid" != "$root" ] && [ -z "${seen[$pid]+x}" ]; then
      seen[$pid]=1; SP_FORKS=$((SP_FORKS + 1)); per[$site]=$(( ${per[$site]:-0} + 1 ))
    fi
    w=${cmd%% *}; w=${w#\'}; w=${w%\'}
    case "$w" in ''|*=*|\(*) continue ;; esac
    case "$known" in *" $w "*) continue ;; esac
    SP_EXECS=$((SP_EXECS + 1)); per[$site]=$(( ${per[$site]:-0} + 1 ))
  done < "$1"
  [ -n "$root" ] || return 2
  for site in "${!per[@]}"; do SP_SITES+="$site ${per[$site]}"$'\n'; done
}
check_spawn_calibration() { # specimen -> 0 when its trace counts the declared 5 forks and 1 exec, 2 otherwise
  env PS4="$SPAWN_PS4" BASH_XTRACEFD=9 bash -x "$1" 9>"$1.trace" >/dev/null 2>&1
  measure_spawns "$1.trace" "$1" || return 2
  [ "$SP_FORKS|$SP_EXECS" = "5|1" ] || return 2
}
measure_python_execs() { # trace -> the python execs it holds before the first `runleg` dispatch
  awk -F'|' -v py="$PY" '{ w = $3; sub(/ .*/, "", w); gsub(/\047/, "", w) } w == "runleg" { exit } w == py { n++ } END { print n + 0 }' "$1"
}
# One bar at width 1 traced on its own descriptor. The spawn floor is PINNED at one microsecond, so no
# bar's start measurement ever beats it: a floor a bar rewrites is a per-bar spawn that lands in one
# trace and not the other, which read as three phantom per-leg events in the pass that pinned the
# ceiling.
run_spawn_trace() { # trace file · runner · manifest [· output file]
  printf '0.001\t2026-01-01T00:00:00Z\n' > "$WORK/spawn-floor"
  env PS4="$SPAWN_PS4" BASH_XTRACEFD=9 GATE_PROFILE=minimal GATE_TURNSTILE=0 GATE_WALL=0 GATE_JOBS=1 \
    GATE_RUN_KEEP=1000 GATE_SPAWN_FLOOR="$WORK/spawn-floor" GATE_LEGS="$3" bash -x "$2" 9>"$1" >"${4:-/dev/null}" 2>&1
}
# check_spawn_ceiling <runner> <tag> -> SPAWN_VERDICT, one line; 0 within the ceiling, 1 red
check_spawn_ceiling() {
  local rn=$1 tg=$2 f1 e1 f2 e2 per slack
  SPAWN_VERDICT=""
  run_spawn_trace "$WORK/sp.$tg.one" "$rn" "$WORK/sp1.json" || { SPAWN_VERDICT="the one-leg bar did not run green"; return 1; }
  measure_spawns "$WORK/sp.$tg.one" "$rn" || { SPAWN_VERDICT="the one-leg trace is empty"; return 1; }
  f1=$SP_FORKS; e1=$SP_EXECS; printf '%s' "$SP_SITES" | sort > "$WORK/sp.$tg.one.sites"
  run_spawn_trace "$WORK/sp.$tg.two" "$rn" "$WORK/sp2.json" || { SPAWN_VERDICT="the two-leg bar did not run green"; return 1; }
  measure_spawns "$WORK/sp.$tg.two" "$rn" || { SPAWN_VERDICT="the two-leg trace is empty"; return 1; }
  f2=$SP_FORKS; e2=$SP_EXECS; printf '%s' "$SP_SITES" | sort > "$WORK/sp.$tg.two.sites"
  per=$(( (f2 - f1) + (e2 - e1) ))
  slack=$(( SPAWN_CEILING * 5 / 100 )); [ "$slack" -ge 3 ] || slack=3
  # The PER-LEG CONTRIBUTORS: every site whose events grew from the one-leg bar to the two-leg bar.
  SPAWN_SITES=$(join -a 2 -e 0 -o '0,1.2,2.2' "$WORK/sp.$tg.one.sites" "$WORK/sp.$tg.two.sites" \
    | awk '$3 > $2 { print ($3 - $2), $1 }' | sort -rn | head -10 | tr '\n' ' ')
  if [ "$per" -gt "$SPAWN_CEILING" ]; then
    SPAWN_VERDICT="per-leg events $per ($((f2 - f1)) forks, $((e2 - e1)) execs) over the ceiling $SPAWN_CEILING; per-leg sites: $SPAWN_SITES"
    return 1
  fi
  if [ $(( SPAWN_CEILING - per )) -gt "$slack" ]; then
    SPAWN_VERDICT="per-leg events $per sit more than $slack under the ceiling $SPAWN_CEILING: STALE, lower it to $per"
    return 1
  fi
  SPAWN_VERDICT="per-leg events $per ($((f2 - f1)) forks, $((e2 - e1)) execs) within the ceiling $SPAWN_CEILING"
}
check_spawns() {
  local rn plus pre d ln n_py0 n_py1 want pdir
  # AC8: the counter reads the specimen's declared figures, and refuses with its descriptor closed.
  printf '%s\n' 'f() { printf %s x; }' 'a=$(f)' 'b=$(f)' '( : )' "printf 'x\\n' | while IFS= read -r l; do :; done" \
    'cat </dev/null >/dev/null' > "$WORK/specimen.sh"
  check_spawn_calibration "$WORK/specimen.sh"
  check "SPAWNS the counter reads the specimen's declared 5 forks and 1 exec" "$?|$SP_FORKS|$SP_EXECS" "0|5|1" || return 1
  { printf 'exec 9>&-\n'; cat "$WORK/specimen.sh"; } > "$WORK/specimen-closed.sh"
  check_spawn_calibration "$WORK/specimen-closed.sh"
  check "SPAWNS a trace whose descriptor closed early refuses rather than reading zero" "$?" 2
  # The legs the ceiling was measured over: each declares a ceiling, as every gov leg does.
  write_legs sp1 '[{"name": "one", "argv": ["bash", "-c", "exit 0"], "ceiling": 60}]'
  write_legs sp2 '[{"name": "one", "argv": ["bash", "-c", "exit 0"], "ceiling": 60}, {"name": "two", "argv": ["bash", "-c", "exit 0"], "ceiling": 60}]'
  # WARM, so the traced bars find a ledger and a journal, as every bar after a clone's first does.
  run_bar GATE_LEGS="$WORK/sp2.json" GATE_RUN_KEEP=1000
  rn=$(build_traced_runner spawns "$HERE/run-gates.sh")
  check_spawn_ceiling "$rn" real
  check "SPAWNS the runner's per-leg events hold the ceiling: $SPAWN_VERDICT" "$?" 0
  echo "SPAWNS $SPAWN_VERDICT"
  # AC9: one added `$(date +%s)` as runleg's seconds line opens reds the arm, naming the figure, the
  # ceiling and that line. The substitution is spelled in pieces, so this file carries none of it.
  d=date; pre='  : "$('"$d"' +%s)"; '
  sed "s/^  local secs; printf -v secs/$pre&/" "$HERE/run-gates.sh" > "$WORK/plus-one.sh"
  ln=$(grep -n "^$pre" "$WORK/plus-one.sh" | cut -d: -f1)
  check "SPAWNS the staged copy carries one added substitution" "$(grep -c "^$pre" "$WORK/plus-one.sh")" 1
  plus=$(build_traced_runner plus "$WORK/plus-one.sh")
  check_spawn_ceiling "$plus" plus
  check "SPAWNS one added fork in runleg reds the arm" "$?" 1
  case "$SPAWN_VERDICT" in
    *"over the ceiling $SPAWN_CEILING"*"run-gates.sh:$ln "*) check "SPAWNS the red names the figure, the ceiling and the added line" yes yes ;;
    *) check "SPAWNS the red names the figure, the ceiling and the added line run-gates.sh:$ln" "$SPAWN_VERDICT" "over the ceiling, naming run-gates.sh:$ln" ;;
  esac
  # AC10: the process-monitor kit dir costs no python of its own. Python execs before the first
  # dispatch are the same with the conf as without it, and the line names the refusal exactly as the
  # resolver this suite carries, run as the runner's old wrapper ran it, words it.
  # The one-leg trace the ceiling read is the bar without the conf.
  n_py0=$(measure_python_execs "$WORK/sp.real.one")
  : > "$REPO/.process-monitor.conf"
  run_spawn_trace "$WORK/sp.pm1" "$rn" "$WORK/sp1.json" "$WORK/sp.pm1.out"
  rm -f "$REPO/.process-monitor.conf"
  n_py1=$(measure_python_execs "$WORK/sp.pm1")
  check "SPAWNS the trace sees python before the first dispatch" "$([ "$n_py0" -gt 0 ] && echo yes)" yes
  check "SPAWNS an adopted process monitor adds no python before the first dispatch" "$n_py1" "$n_py0"
  pdir=$(cd "${rn%/*}" && pwd)
  want="run-gates: process-monitor: adopted, but the kit is not found ($(resolve_kit_dir "$PY" process-monitor reap.py "$pdir" 2>&1)); tree kills use the runner's own depth-8 walk"
  check "SPAWNS a missing kit's line carries the resolver's refusal byte for byte" "$(grep '^run-gates: process-monitor:' "$WORK/sp.pm1.out")" "$want"
}

# ------------------------------------------------------------------------------------------ AC5
check_ac5_write_failure() {
  local out_off rc_off err_off l0
  write_legs ac5 '[{"name": "one", "argv": ["bash", "fx/ok.sh"]}]'
  mv "$REPO/.git/runlog" "$WORK/runlog.keep"
  : > "$REPO/.git/runlog"
  run_bar GATE_LEGS="$WORK/ac5.json" GOV_RUNLOG=0; out_off=$OUT; rc_off=$RC; err_off=$ERR
  check "AC5 the switch-off bar is green, so rc and stdout are compared between two bars that ran" "$rc_off" 0
  run_bar GATE_LEGS="$WORK/ac5.json"
  check "AC5 a failed append leaves rc alone" "$RC" "$rc_off"
  # THE ACQUIRE LINE names the instant each bar acquired (TOOL-dDerivedDocket-26), which two bars never
  # share, so it is filtered from the comparison and its presence checked on both sides instead.
  check "AC5 both bars print one acquire line" \
    "$(printf '%s\n' "$OUT" | grep -c '^gate queue: acquired ')|$(printf '%s\n' "$out_off" | grep -c '^gate queue: acquired ')" "1|1"
  # THE MEMORY LINE names the peak used memory each bar's dispatch decisions read (TOOL-aGraftedHelix-7),
  # a property of the host at that instant, so it is filtered too and its presence checked on both sides.
  check "AC5 both bars print one memory line" \
    "$(printf '%s\n' "$OUT" | grep -c '^memory: ')|$(printf '%s\n' "$out_off" | grep -c '^memory: ')" "1|1"
  check "AC5 a failed append leaves stdout alone" \
    "$(printf '%s\n' "$OUT" | grep -v '^gate queue: acquired ' | grep -v '^memory: ')" \
    "$(printf '%s\n' "$out_off" | grep -v '^gate queue: acquired ' | grep -v '^memory: ')"
  check "AC5 stderr carries ONE run-log line" "$(printf '%s\n' "$ERR" | grep -c '^run-gates: run log')" 1
  check "AC5 that line names the file it could not write" "$(printf '%s\n' "$ERR" | grep '^run-gates: run log' | grep -c 'runlog/gates.log')" 1
  check "AC5 and nothing else new on stderr" "$(printf '%s\n' "$ERR" | grep -v '^run-gates: run log')" "$err_off"
  # A RED bar too: its rc is the one a failed write must never turn into a green.
  write_legs ac5-red '[{"name": "one", "argv": ["bash", "fx/red.sh"]}]'
  run_bar GATE_LEGS="$WORK/ac5-red.json"
  check "AC5 a red bar keeps its rc when the append fails" "$RC" 1
  check "AC5 and says so once" "$(printf '%s\n' "$ERR" | grep -c '^run-gates: run log')" 1
  rm -f "$REPO/.git/runlog"; mv "$WORK/runlog.keep" "$REPO/.git/runlog"
  l0=$(measure_lines)
  run_bar GATE_LEGS="$WORK/ac5.json" GOV_RUNLOG=0
  check "AC5 GOV_RUNLOG=0 writes nothing" "$(measure_lines)" "$l0"
  check "AC5 and says nothing on stderr about the log" "$(printf '%s\n' "$ERR" | grep -c '^run-gates: run log')" 0
  run_bar GATE_LEGS="$WORK/ac5.json" GOV_RUNLOG=1
  check "AC5 any other value of the switch writes" "$(measure_lines)" "$((l0 + 1))"
  check_journal AC5
}

# ------------------------------------------------------------------------------------------ AC6
# THIS SUITE'S OWN DECLARATIONS, read from the files that make them. The version carriers, the
# deployer's resolution and the budget verdict are graded by their own legs after the build; what is
# asserted here is that each declaration EXISTS, so a suite that ships, runs unbudgeted or drops off
# the manifest reds here too.
check_ac6_declarations() {
  local legs="$HERE/../gate-legs.json"
  check "AC6 the suite is withheld by the kit's project-owned list" \
    "$(awk '/^\[\[files\]\]/ { inc = "" } /^include = \[/ { inc = $0 } /^role = "project-owned"/ && inc ~ /"run-gates\.runlog\.test\.sh"/ { print "withheld" }' "$HERE/kit.toml")" withheld
  check "AC6 the suite's leg has a budget row" \
    "$(awk -F'\t' '$1 == "run-gates run-log line" && $2 ~ /^[0-9]+$/ { print "budgeted" }' "$HERE/selftest-budgets.txt")" budgeted
  check "AC6 the suite's leg is held, guarded and bounded" "$("$PY" -c '
import json, sys
rows = [l for l in json.load(open(sys.argv[1], encoding="utf-8")) if l.get("name") == "run-gates run-log line"]
ok = (len(rows) == 1 and rows[0]["argv"][-1].endswith("/run-gates.runlog.test.sh")
      and rows[0].get("chunk") == "selftests" and rows[0].get("subject") == "kit"
      and isinstance(rows[0].get("ceiling"), int) and rows[0]["ceiling"] > 0
      and any(g.endswith("run-gates/") for g in rows[0].get("guard", [])))
print("declared" if ok else "not declared")
' "$legs")" declared
  check "AC6 the runner and its README carry one version" \
    "$(grep -c "gov:kit run-gates@$KITV\b" "$HERE/README.md")" 1
}

# ------------------------------------------------------------------------------------------ AC7
check_ac7_many_fails() {
  local legs="" i l0 l
  for i in $(seq -w 1 21); do legs="$legs${legs:+, }{\"name\": \"red $i\", \"argv\": [\"bash\", \"fx/red.sh\"]}"; done
  write_legs ac7 "[$legs]"
  l0=$(measure_lines)
  run_bar GATE_LEGS="$WORK/ac7.json" GATE_JOBS=4
  l=$(measure_lines)
  check "AC7 the bar is red" "$RC" 1
  check "AC7 one line" "$l" "$((l0 + 1))"
  check "AC7 failed counts all 21" "$(read_field "$l" failed)" 21
  check "AC7 fail.1 is the first failing leg in the manifest" "$(read_field "$l" fail.1)" "red 01"
  check "AC7 fail.20 is the twentieth" "$(read_field "$l" fail.20)" "red 20"
  check "AC7 no fail.21" "$(read_field "$l" fail.21)" "<absent>"
  check "AC7 fail_more counts the rest" "$(read_field "$l" fail_more)" 1
  check "AC7 the line is at or under 2048 bytes" "$(read_line "$l" | LC_ALL=C awk '{ print (length($0) <= 2048) ? "under" : "over" }')" under
  check_journal AC7
}

# ------------------------------------------------------------------------------------------ AC8
check_ac8_pre_header() {
  local l0 l
  # THE MANIFEST PARSE, the second refusal after the trap. The run directory exists and holds no
  # header, so `stage=pre-header` is read off the record rather than assumed.
  printf '[{"name": "one", "argv": \n' > "$WORK/ac8-bad.json"
  l0=$(measure_lines)
  run_bar GATE_LEGS="$WORK/ac8-bad.json" GATE_RUN_ID=bad-manifest
  l=$(measure_lines)
  check "AC8 a malformed manifest refuses" "$RC" 2
  check "AC8 manifest: one line" "$l" "$((l0 + 1))"
  check "AC8 manifest: verdict NONE" "$(read_field "$l" verdict)" NONE
  check "AC8 manifest: stage pre-header" "$(read_field "$l" stage)" pre-header
  check "AC8 manifest: rc 2" "$(read_field "$l" rc)" 2
  check "AC8 manifest: run is the pinned id" "$(read_field "$l" run)" bad-manifest
  check "AC8 manifest: the header's keys are empty" "$(read_field "$l" wt)|$(read_field "$l" head)|$(read_field "$l" started)" "||"
  check "AC8 manifest: the run directory exists with no header" \
    "$([ -d "$REPO/.git/gate-run/bad-manifest" ] && [ ! -e "$REPO/.git/gate-run/bad-manifest/header" ] && echo yes)" yes
  [ "$l" = "$((l0 + 1))" ] && [ "$(read_field "$l" stage)" = pre-header ] && add_arm_seen "AC8 manifest"
  # THE RUN-DIRECTORY MKDIR, the first refusal after the trap: a FILE where the run root must go.
  mv "$REPO/.git/gate-run" "$WORK/gate-run.keep"; : > "$REPO/.git/gate-run"
  l0=$(measure_lines)
  run_bar GATE_LEGS="$WORK/one.json" GATE_RUN_ID=no-dir
  l=$(measure_lines)
  check "AC8 an uncreatable run record refuses" "$RC" 2
  check "AC8 run-dir: the runner said why" "$(printf '%s\n' "$ERR" | grep -c 'cannot create the run record')" 1
  check "AC8 run-dir: one line" "$l" "$((l0 + 1))"
  check "AC8 run-dir: verdict NONE" "$(read_field "$l" verdict)" NONE
  check "AC8 run-dir: stage pre-header" "$(read_field "$l" stage)" pre-header
  check "AC8 run-dir: rc 2" "$(read_field "$l" rc)" 2
  check "AC8 run-dir: run is the pinned id" "$(read_field "$l" run)" no-dir
  [ "$l" = "$((l0 + 1))" ] && [ "$(read_field "$l" stage)" = pre-header ] && add_arm_seen "AC8 run-dir"
  rm -f "$REPO/.git/gate-run"; mv "$WORK/gate-run.keep" "$REPO/.git/gate-run"
  check_journal AC8
}

# THE EXIT-SITE ENUMERATION. A small lexer, because every cheaper predicate read something else: `exit`
# appears in the runner's awk and python programs, its messages and its comments. It tracks single,
# double and ANSI-C quotes and skips comments and here-document bodies, then reports each `exit` word in
# command position as `<file> <line> <marked> <text>`; the marked field is the copy's origin and unused.
scan_exit_sites() { # file... -> one TAB-separated row per shell exit
  awk '
    FNR == 1 { st = "N"; hd = ""; prevcode = "" }
    {
      line = $0; sub(/\r$/, "", line)
      if (hd != "") { t = line; sub(/^\t+/, "", t); if (t == hd) hd = ""; next }
      nl = length(line); i = 1; pend = ""
      while (i <= nl) {
        c = substr(line, i, 1)
        if (st == "S") { if (c == "\047") st = "N"; i++; continue }
        if (st == "A") { if (c == "\\") { i += 2; continue }; if (c == "\047") st = "N"; i++; continue }
        if (st == "D") { if (c == "\\") { i += 2; continue }; if (c == "\"") st = "N"; i++; continue }
        if (c == "\\") { i += 2; continue }
        if (c == "$" && substr(line, i + 1, 1) == "\047") { st = "A"; i += 2; continue }
        if (c == "\047") { st = "S"; i++; continue }
        if (c == "\"") { st = "D"; i++; continue }
        b = (i == 1) ? " " : substr(line, i - 1, 1)
        if (c == "#" && b ~ /[ \t;&|()]/) break
        if (c == "<" && substr(line, i, 3) ~ /^<<[^<]/) {
          rest = substr(line, i + 2); sub(/^-/, "", rest); sub(/^[ \t]*/, "", rest)
          if (match(rest, /^["\047]?[A-Za-z_][A-Za-z0-9_]*/)) { w = substr(rest, RSTART, RLENGTH); gsub(/["\047]/, "", w); pend = w }
          i += 2; continue
        }
        if (substr(line, i, 4) == "exit" && b ~ /[ \t;&|({!]/ && (i + 4 > nl || substr(line, i + 4, 1) ~ /[ \t;)}]/)) {
          pre = substr(line, 1, i - 1); sub(/[ \t]+$/, "", pre)
          # COMMAND POSITION, not merely a word: `f+=(rc "$rc" exit "$ex")` names a key.
          if (pre != "" && pre !~ /(;|&&|\|\||\||[{()!]|(^|[ \t])(then|else|do))$/) { i += 4; continue }
          text = line; sub(/^[ \t]+/, "", text); sub(/[ \t]+$/, "", text)
          printf "%s\t%d\t0\t%s\n", FILENAME, FNR, text
          i += 4; continue
        }
        i++
      }
      if (pend != "") hd = pend
    }' "$@"
}

# Every exit AFTER the trap line, by its trimmed TEXT and the number of sites carrying that text, joined
# to the table below. Text rather than a line number, because every edit above an exit moves its line;
# text AND count, because the red bar and the wall breach both end `exit 1`, and a third one must read
# as a count that moved rather than as a match.
cat > "$WORK/exits.tsv" <<'EXITS'
echo "run-gates: cannot create the run record at $RUNDIR" >&2; exit 2	1	AC8 run-dir
|| { echo "run-gates: cannot parse $LEGS_FILE"; exit 2; }	1	AC8 manifest
kill -0 "$_me" 2>/dev/null || exit 0	2	exempt: the wall watcher's and the census sampler's ( … ) & subshells, which run no trap of the runner's
[ -f "$_work/wall.disarm" ] && exit 0	1	exempt: the wall watcher's ( … ) & subshell, which runs no trap of the runner's
[ -f "$_work/census.disarm" ] && exit 0	1	exempt: the census sampler's ( … ) & subshell, from TOOL-aGraftedHelix-5, which runs no trap of the runner's
measure_foreign >> "$_f" 2>/dev/null || exit 0	1	exempt: the census sampler's ( … ) & subshell, from TOOL-aGraftedHelix-5, which runs no trap of the runner's
cd "$dir" || exit 97	1	exempt: run_leg_at's ( … ) subshell, from TOOL-dDerivedDocket-23's red attribution, which runs no trap of the runner's
git version 2>/dev/null || exit 1	1	exempt: the reuse digest's $( … ) substitution, from TOOL-aSparedSpawn-1 and TOOL-aSparedSpawn-33, which runs no trap of the runner's
{ mapfile -t evl < "$REUSE_ASK_DIGEST_ENV"; } 2>/dev/null || exit 1	1	exempt: the reuse digest's $( … ) substitution, from TOOL-aSparedSpawn-1 and TOOL-aSparedSpawn-33, which runs no trap of the runner's
[ -n "$vp" ] || exit 1	1	exempt: the reuse digest's $( … ) substitution, from TOOL-aSparedSpawn-1 and TOOL-aSparedSpawn-33, which runs no trap of the runner's
exit 77	1	exempt: check_suite_grant's refusal, called only in the hold pass's ( … ) subshell, from TOOL-aWarnedSuite-2, which runs no trap of the runner's
exit 1	2	AC2 wall|AC1 red
exit 2	1	AC2 refused
echo "gates GREEN — $ran/$ran legs passed$skipnote"; exit 0	1	AC2 green
echo "gates REFUSED — $ran/$ran legs passed$skipnote"; exit 77	1	AC2 optin
echo "gates TREE MOVED — the tree changed while the bar ran, so no verdict describes it"; exit 3	1	AC2 moved
echo "$HOST_LINE"; exit 4	1	AC2 host
echo "gates REFUSED — no leg line was reported, so this run has no verdict to give"; exit 2	1	AC2 refused-empty
echo "gates REFUSED — every leg that ran passed, but the verdict file ${RUNDIR:-<no run record>}/verdict was not written, so nothing can confirm this green"; exit 2	1	AC2 refused-verdict
EXITS

check_exit_table() { # runner -> EXIT_TRAP, EXIT_SITES, EXIT_UNKNOWN, EXIT_MISCOUNT, EXIT_STALE
  local cnt text want
  EXIT_TRAP=$(grep -n '^trap cleanup EXIT$' "$1" | head -1 | cut -d: -f1)
  scan_exit_sites "$1" | awk -F'\t' -v t="${EXIT_TRAP:-999999}" '$2 > t { print $4 }' \
    | LC_ALL=C sort | uniq -c > "$WORK/sites.txt"
  EXIT_SITES=0; EXIT_UNKNOWN=""; EXIT_MISCOUNT=""; EXIT_STALE=""
  while read -r cnt text; do
    [ -n "$text" ] || continue
    EXIT_SITES=$((EXIT_SITES + cnt))
    want=$(X="$text" awk -F'\t' '$1 == ENVIRON["X"] { print $2 }' "$WORK/exits.tsv")
    if [ -z "$want" ]; then EXIT_UNKNOWN="$EXIT_UNKNOWN[$text]"
    elif [ "$want" != "$cnt" ]; then EXIT_MISCOUNT="$EXIT_MISCOUNT[$text: $cnt sites, table $want]"; fi
  done < "$WORK/sites.txt"
  while IFS=$'\t' read -r text want _; do
    [ -n "$text" ] || continue
    X="$text" awk '{ sub(/^ *[0-9]+ /, "") } $0 == ENVIRON["X"] { f = 1 } END { exit !f }' "$WORK/sites.txt" \
      || EXIT_STALE="$EXIT_STALE[$text]"
  done < "$WORK/exits.tsv"
}

check_ac8_exits() {
  local text want arm a unarmed=""
  check_exit_table "$HERE/run-gates.sh"
  check "AC8 EXITS the trap line is found" "$([ -n "$EXIT_TRAP" ] && echo found)" found
  check "AC8 EXITS the scan sees the exits after the trap" "$([ "$EXIT_SITES" -ge 8 ] && echo yes)" yes
  check "AC8 EXITS every exit after the trap has a row" "${EXIT_UNKNOWN:-none}" none
  check "AC8 EXITS every row's site count holds" "${EXIT_MISCOUNT:-none}" none
  check "AC8 EXITS every row still names a site" "${EXIT_STALE:-none}" none
  # EVERY ARM A ROW NAMES RAN, AND SAW ITS LINE. A selected run did not run them all, so it says so.
  if [ -z "${RGRL_ARMS:-}" ]; then
    while IFS=$'\t' read -r text want arm; do
      case "$arm" in exempt:*) continue ;; esac
      while IFS= read -r a; do
        [ -n "$a" ] || continue
        case "$ARMS_SEEN" in *" $a|"*|*"|$a|"*) ;; *) unarmed="$unarmed[$a]" ;; esac
      done <<<"${arm//|/$'\n'}"
    done < "$WORK/exits.tsv"
    check "AC8 EXITS every arm the table names ran and saw its line" "${unarmed:-none}" none
  else
    echo "SKIP AC8 EXITS arm join: RGRL_ARMS selected [$RGRL_ARMS], so not every arm the table names ran"
  fi
  # THE ENUMERATION'S FAILING CASES, staged into COPIES every run: an exit nobody armed, directly
  # below the trap; a second copy of an armed text, which only the count can see; and the control.
  awk '{ print } /^trap cleanup EXIT$/ { print "exit 3" }' "$HERE/run-gates.sh" > "$WORK/mut.sh"
  check_exit_table "$WORK/mut.sh"
  check "AC8 EXITS staged: an unarmed exit below the trap is caught" "$EXIT_UNKNOWN" "[exit 3]"
  { cat "$HERE/run-gates.sh"; printf 'exit 2\n'; } > "$WORK/mut.sh"
  check_exit_table "$WORK/mut.sh"
  check "AC8 EXITS staged: a second copy of an armed text is caught" "$EXIT_MISCOUNT" "[exit 2: 2 sites, table 1]"
  awk '/^trap cleanup EXIT$/ { print "# exit 3 in a comment"; print "echo \"exit 3\"" } { print }' "$HERE/run-gates.sh" > "$WORK/mut.sh"
  check_exit_table "$WORK/mut.sh"
  check "AC8 EXITS control: a comment and a string are not exits" "${EXIT_UNKNOWN:-none}|${EXIT_MISCOUNT:-none}" "none|none"
}

# ------------------------------------------------------------------------------------------ AC9
check_ac9_worktree() {
  local wt="$WORK/wt2" l top gd
  git worktree add -q "$wt" -b side >/dev/null 2>&1
  write_legs ac9 '[{"name": "one", "argv": ["bash", "fx/ok.sh"]}]'
  (cd "$wt" && env GATE_PROFILE=minimal GATE_TURNSTILE=0 GATE_WALL=0 GATE_LEGS="$WORK/ac9.json" \
    GATE_RUN_ID=from-worktree bash "$KR/run-gates.sh" >/dev/null 2>&1)
  l=$(measure_lines)
  top=$(unset GIT_DIR GIT_WORK_TREE; git -C "$wt" rev-parse --show-toplevel)
  gd=$(git -C "$wt" rev-parse --path-format=absolute --git-dir)
  check "AC9 the linked worktree's line lands in the COMMON journal" "$(read_field "$l" run)" from-worktree
  check "AC9 and names the worktree it ran in" "$(read_field "$l" wt)" "$top"
  check "AC9 its own git dir is under worktrees" "$(case "$gd" in */.git/worktrees/*) echo yes ;; esac)" yes
  check "AC9 nothing is journaled under the worktree's git dir" "$([ -e "$gd/runlog" ] && echo present || echo none)" none
  check "AC9 its run record is its own" "$([ -f "$gd/gate-run/from-worktree/verdict" ] && echo yes)" yes
  run_bar GATE_LEGS="$WORK/ac9.json" GATE_RUN_ID=from-primary
  l=$(measure_lines)
  check "AC9 the primary tree writes the same file" "$(read_field "$l" run)" from-primary
  check "AC9 and names itself" "$(read_field "$l" wt)" "$(git rev-parse --show-toplevel)"
  # `-ef`, not a string compare: on a Windows node whose TEMP carries an 8.3 short name (`DAILY-~1`)
  # `mktemp -d` and `pwd` keep that spelling while git's absolute answer is the long one, so the
  # two spellings of ONE directory compared unequal and this arm was red on that node alone.
  check "AC9 the journal is the one under the common dir" \
    "$([ "$(git rev-parse --path-format=absolute --git-common-dir)/runlog" -ef "$REPO/.git/runlog" ] && echo yes)" yes
  git worktree remove --force "$wt" >/dev/null 2>&1
  check_journal AC9
}

# ------------------------------------------------------------------------------------------ CAP
# BOTH STEPS OF THE FIT, each re-rendered by the runlog kit's reference writer from what the runner held
# before it fitted the line, and each required to come back byte-identical.
#   Step one: 21 failing legs whose names are long enough that twenty of them overflow the cap, so
#   whole fail.<i> fields drop, highest first, into the fail_more the runner already wrote.
#   Step two: a run id over the filesystem's name limit, so the run-directory mkdir refuses, the line
#   is pre-header, and the id is the longest value: plain ASCII, a three-byte character behind a zero-,
#   one- and two-byte prefix so a cut lands INSIDE a character, and TABs, whose two-byte escape a cut
#   can halve, behind the same three prefixes.
check_cap_fit() {
  local legs="" i nm res id pre short=0 halved=0 l
  : > "$WORK/names.txt"
  for i in $(seq -w 1 21); do
    nm="leg $i $(printf 'n%.0s' $(seq 1 110))"
    printf '%s\n' "$nm" >> "$WORK/names.txt"
    legs="$legs${legs:+, }{\"name\": \"$nm\", \"argv\": [\"bash\", \"fx/red.sh\"]}"
  done
  write_legs cap "[$legs]"
  run_bar GATE_LEGS="$WORK/cap.json" GATE_JOBS=4 GATE_RUN_ID=cap-drop
  l=$(measure_lines); read_line "$l" > "$WORK/one.log"
  res=$("$PY" "$WORK/jl.py" "$RUNLOG_KIT" render "$WORK/one.log" "$WORK/names.txt" -)
  check "CAP step one: the line is cut as render_line cuts it" "${res##* }" SAME
  check "CAP step one: fields dropped into the fail_more already there" "$(read_field "$l" fail_more | awk '{ print ($1 > 1) ? "added" : "not added" }')" added
  check "CAP step one: fail.1 survives the drop" "$(read_field "$l" fail.1)" "$(head -1 "$WORK/names.txt")"
  : > "$WORK/nonames.txt"
  for pre in ascii "" a ab tab tab.a tab.aa; do
    case "$pre" in
      ascii) id=$(printf 'X%.0s' $(seq 1 2500)) ;;
      tab*)  id="${pre#tab}"; id="${id#.}$(printf 'a\t%.0s' $(seq 1 1100))" ;;
      *)     id="$pre$(printf '€%.0s' $(seq 1 900))" ;;
    esac
    printf '%s' "$id" > "$WORK/full"
    run_bar GATE_LEGS="$WORK/one.json" GATE_RUN_ID="$id"
    l=$(measure_lines); read_line "$l" > "$WORK/one.log"
    check "CAP step two [$pre]: an over-long run id refuses the run directory" "$RC|$(read_field "$l" stage)" "2|pre-header"
    res=$("$PY" "$WORK/jl.py" "$RUNLOG_KIT" render "$WORK/one.log" "$WORK/nonames.txt" "$WORK/full")
    check "CAP step two [$pre]: the run id is cut as render_line cuts it" "${res##* }" SAME
    case "$pre" in
      tab*) case "$res" in "2047 "*) halved=$((halved + 1)) ;; esac ;;
      ascii) ;;
      *) case "$res" in "2048 "*) ;; *) short=$((short + 1)) ;; esac ;;
    esac
  done
  check "CAP a cut landed inside a character at least once" "$([ "$short" -gt 0 ] && echo yes)" yes
  check "CAP a cut halved an escape at least once" "$([ "$halved" -gt 0 ] && echo yes)" yes
  check_journal CAP
}

build_scratch || { echo "FAIL the scratch clone could not be built"; exit 1; }

# TWO WRITERS (TOOL-aPairedSlots-7 AC1, AC3). Two bars of one repository share its common dir, so the
# run-log append and the shared full green each meet a second concurrent writer. The arm runs the
# RUNNER'S OWN statements, extracted from `run-gates.sh`, so it grades what ships. AC1: three writers
# of 20000-byte lines. Tearing through the `printf` builtin's redirection is LIKELY, not certain: on
# node a it tore 2 of 120 lines at 8000 bytes and 8 of 120 at 20000, and 146 of 3200 at 2000 bytes on
# a busier host, while `cat` tore none at any size; 180 lines makes a red near-certain. AC3: two
# stampers, each its own PROCESS as two bars are, stage under two different names, and after both
# stamp concurrently the shared file is one whole stamp with no staging file left. The statement is
# found by its `derive_temp_path` call and runs with the runner's helper line prepended, and the
# helper run in two processes names two different temps (TOOL-dRedressedBar-24 S8). The leftover check
# counts a staging name of either spelling the helper writes, and the stamp half runs a second time on
# the helper's `mktemp` branch, the only one a bash before 5.1 has (TOOL-dRedressedBar-26 S19).
check_two_writers() {
  local t rl sg hp w i line pad dir p1 p2 a b stg
  t=$(mktemp -d) || { check "TWO scratch" no yes; return; }
  rl=$(grep -F '"$dir/gates.log"; } 2>/dev/null && return 0' "$HERE/run-gates.sh" | sed 's/ && return 0$//; s/^ *\[ -n "\$dir" \] && //')
  check "TWO the runner's run-log append statement is found" "$([ -n "$rl" ] && echo found)" found
  dir=$t; pad=$(printf '%*s' 20000 '' | tr ' ' x)
  for w in 1 2 3; do ( for i in $(seq 1 60); do line="w=$w	i=$i	pad=$pad"; eval "$rl"; done ) & done
  wait
  check "TWO 180 concurrent 20000-byte run-log lines landed whole" \
    "$(awk -F'\t' 'NF == 3 && length($3) == 20004 { c++ } END { print c + 0 }' "$t/gates.log" 2>/dev/null)" 180
  # The stamp statement runs from its helper call to the first line that does not continue, and runs
  # with the helper's own one-line definition ahead of it.
  hp=$(sed -n '/^derive_temp_path()/p' "$HERE/run-gates.sh")
  sg=$(sed -n '/derive_temp_path _tp "\$_gcd_abs\/gate-full-green\.shared"/,/[^\\]$/p' "$HERE/run-gates.sh" | sed 's/^ *//; s/\\$//' | tr '\n' ' ')
  check "TWO the runner's shared-green stamp statement is found" "$([ -n "$hp" ] && [ -n "$sg" ] && echo found)" found
  sg="$hp
$sg"
  p1=$(bash -c "$hp"'
derive_temp_path _tp stage && printf %s "$_tp"'); p2=$(bash -c "$hp"'
derive_temp_path _tp stage && printf %s "$_tp"')
  check "TWO two stamping processes stage under two different names" "$([ -n "$p1" ] && [ "$p1" != "$p2" ] && echo distinct)" distinct
  export _gcd_abs=$t/common; mkdir -p "$_gcd_abs" "$t/gA" "$t/gB"
  printf 'stamp A\n' > "$t/gA/gate-full-green"; printf 'stamp B\n' > "$t/gB/gate-full-green"
  ( export gd=$t/gA; for i in $(seq 1 25); do bash -c "$sg"; done ) &
  ( export gd=$t/gB; for i in $(seq 1 25); do bash -c "$sg"; done ) &
  wait
  a=$(cat "$_gcd_abs/gate-full-green.shared" 2>/dev/null)
  check "TWO after two concurrent stampers the shared green is one whole stamp" \
    "$(case "$a" in 'stamp A'|'stamp B') echo whole ;; *) echo "torn:$a" ;; esac)" whole
  # A staging name of either spelling the helper writes: <dest>.<digits>.tmp from SRANDOM, and
  # <dest>.XXXXXXXX from its mktemp fallback (TOOL-dRedressedBar-26).
  stg='^gate-full-green\.shared\.'
  mkdir -p "$t/plant"
  : > "$t/plant/gate-full-green.shared"; : > "$t/plant/gate-full-green.shared.123.tmp"; : > "$t/plant/gate-full-green.shared.AbCd1234"
  check "TWO the leftover pattern counts one staging name of each spelling and not the destination" \
    "$(ls "$t/plant" | grep -c "$stg")" 2
  b=$(ls "$_gcd_abs" | grep -c "$stg")
  check "TWO no staging file is left behind" "$b" 0
  # THE SECOND PASS, on the helper's mktemp branch: every process is handed `unset SRANDOM` on the line
  # above the helper, so a 5.1 host grades the branch a host before 5.1 ships with.
  rm -f "$_gcd_abs"/gate-full-green.shared*
  p1=$(bash -c "unset SRANDOM
$hp"'
derive_temp_path _tp stage && printf %s "$_tp"'); p2=$(bash -c "unset SRANDOM
$hp"'
derive_temp_path _tp stage && printf %s "$_tp"')
  check "TWO on the mktemp branch two stamping processes stage under two different names" "$([ -n "$p1" ] && [ "$p1" != "$p2" ] && echo distinct)" distinct
  ( export gd=$t/gA; for i in $(seq 1 25); do bash -c "unset SRANDOM
$sg"; done ) &
  ( export gd=$t/gB; for i in $(seq 1 25); do bash -c "unset SRANDOM
$sg"; done ) &
  wait
  a=""; { a=$(<"$_gcd_abs/gate-full-green.shared"); } 2>/dev/null
  check "TWO on the mktemp branch the shared green is one whole stamp" \
    "$(case "$a" in 'stamp A'|'stamp B') echo whole ;; *) echo "torn:$a" ;; esac)" whole
  b=$(ls "$_gcd_abs" | grep -c "$stg")
  check "TWO on the mktemp branch no staging file is left behind" "$b" 0
  unset _gcd_abs
  rm -rf "$t"
}

check_selected AC1 && check_ac1_red
check_selected AC2 && check_ac2_paths
check_selected AC2 && check_ac2_honest
check_selected AC3 && check_ac3_signals
check_selected AC4 && check_ac4_spawns
check_selected AC5 && check_ac5_write_failure
check_selected AC6 && check_ac6_declarations
check_selected AC7 && check_ac7_many_fails
check_selected AC8 && check_ac8_pre_header
check_selected AC9 && check_ac9_worktree
check_selected CAP && check_cap_fit
check_selected SPAWNS && check_spawns
check_selected AC8 && check_ac8_exits
check_selected TWO && check_two_writers

if [ -n "${RGRL_ARMS:-}" ]; then
  echo "SELECTED ($n assertions, arms [$RGRL_ARMS]; the floor of $FLOOR_ASSERTIONS grades only a full run)"
  exit "$st"
fi
if [ "$n" -lt "$FLOOR_ASSERTIONS" ]; then
  echo "FAIL $n assertions ran, under the floor of $FLOOR_ASSERTIONS: an arm stopped asserting"; st=1
fi
[ "$st" = 0 ] && echo "PASS ($n assertions)"
[ "$st" = 0 ] || echo "FAILED ($n assertions)"
exit "$st"
