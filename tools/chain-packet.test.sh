#!/usr/bin/env bash
# chain-packet.test.sh — red/green arms for <prefix>/chain-packet.py (TOOL-aBatchedPacket-1).
#
#   bash <prefix>/chain-packet.test.sh    # "PASS (N assertions)" + exit 0 = good
#
# The door runs the dClosedLoop packet instrument's own `main` with four of its reads answered by the
# door, and falls back to the instrument as a child when an instrument's blob is not the one its
# shortcuts were read against. So the arms are of two kinds:
#
#   CP1, CP2   fixture S, a scratch repository holding only a STUB at the packet instrument's path.
#              The blob binding must send the stub down the fallback, and no instrument at all must
#              be the door's own refusal.
#   CP3-CP9,   fixture T, a scratch clone of this repository at HEAD with the REAL instruments, its
#   CP11-CP13  chain specs trimmed to two of $SLUG and every spec of $PARENT that holds a carry
#              line, so the instrument's own walk costs seconds and the parent's state in T, yes
#              and yes, depends on those specs' text, and its pins file set to its own HEAD's blobs,
#              so a pin this repository has yet to move reds nothing here. The door and the instrument
#              must print the same stdout and exit alike on a packet one moved pin reds and on a green
#              one, and must each write the same packet bytes, holding the parent's line. `--parity`
#              must say identical, a moved instrument must fall back, and a spec revision that is not
#              UTF-8 must move neither path, so `--parity` says identical.
#   CP8        the parent read's cache, graded against git's own. A probe loads the door, installs
#              the reads, makes the instrument's git raise, and compares the answer for each kept
#              parent path, one holding a lone CR, with a `git show` the probe ran itself.
#   CP9        the door and the instrument under `GIT_DIR` naming a second git directory whose
#              HEAD holds one parent spec OPEN: both must print the same stdout and write the same
#              packet, whose parent line says specs done no, and the door must say on stderr that the
#              instrument's own git read the parents.
#   CP10       the run reads' stand-in (TOOL-dLightToll-4), in a scratch repository R of its own. A
#              probe takes each call's outcome from git with nothing installed, then hands the same
#              call to the stand-in: the outcomes must agree, and the count of processes started
#              must say the call was answered from the batch, or handed over, as its column does.
#   CP11       the asks child and the switch-off, on the real instruments: the child's answer is given
#              to one `read_asks` and the second runs the command; a check that refuses before the
#              asks are read leaves no child running; and under `GIT_DIR` no stand-in is installed.
#   CP12       the re-pin's output compare (TOOL-aUntrackedPacket-1), through the instrument's three
#              `repin-*` plants: the same output, a different one, and two equal runs that measured
#              nothing, which must never read as the same.
#   CP13       the rest of the re-pin, in one probe: the graded command table, each row's exits and
#              opening with it, against a literal one and against the instruments each command really
#              executes over $SLUG in T, recorded by an audit hook that reaches its children; the whole
#              text the `open.py` render command prints, against what `open.py` itself returns, over an
#              owed backlog with an older opening row edited; a second version of `asbuilt.py` and three
#              of `open.py`, one whose render alone differs, below a stale file's first differing line,
#              one that adds other rows to the owed backlog, and one that drops the rows filed there
#              after the opening; the driver of the plain `deviations.py` run, over a stub that shows
#              the ref it reads; each rule of the compare, a packet two
#              commands share a folder with, `cmd_repin`'s refusal and pins write over a copy of the
#              pins file, and both scratch fixtures under a foreign `GIT_DIR` and a signing config.
#
# CP3, CP4 and CP5 also assert that the door's stderr holds no `chain-packet:` line at all, so a
# run that fell back cannot pass as a fast one: that covers the shortcuts-off line, the in-process
# report's own fallback notice, and the notice of a git location variable. WHEN AN INSTRUMENT'S
# BLOB HAS MOVED AT HEAD those three arms fail and print the door's line naming the role (the
# spec's F2): read that instrument's reliance points, listed beside its constant in the door,
# against the new bytes, then set the constant.
#
# HERMETIC: both fixtures are scratch copies under mktemp -d and the real tree is only cloned,
# never written. Their content is this tree's records at HEAD.
#
# What it does not check: the full tree, speed, the door's `--fixture` route, a real `--repin` over a
# live run (CP12 and CP13 grade its compare over a stub, and its command table as a list and as run in T
# over one build), the end of a `bare-ids.py` run, which no limit reaches, or of the plain run of
# `deviations.py`, which takes longer than this leg's ceiling allows, so CP13 records both over 30
# seconds and sees no instrument they would execute later, a load CP13's one build does not cause or a
# child python started with `-E`, `-I` or `-S` makes, which its recorder never enters, and a moved
# `carries` or `packet` role on real bytes, which CP6 shows for the schedule role only. Nor
# (TOOL-aBatchedPacket-2): a git variable outside `tree_lib.GIT_ENV_LEAKS`, a graft file among
# them, under which the batch reader and the instrument's git still run under different
# environments; a leak variable that is set and harmless, on which the door declines by presence,
# so under one CP3 to CP5 red naming the door's notice, which is the true reading of that run; the
# report read under a foreign git directory, which reads working-tree files on both paths, CP9
# comparing only the two outputs; a parent spec that is not UTF-8, in CP8, which the batch answers
# None and the instrument's git reads, CP8 holding no such path; the README refusal of fixture T's
# trim, which no arm stages; whether the checker copy that the checker suite's marker-door arm runs
# is the tracked checker, since that arm makes the copy; and the class, since no gate finds another
# leg whose suite reads past its guard. Nor (TOOL-dLightToll-4): the stand-in under two threads; a
# batch process that dies, which is the reader's own to restart; and a `history_store.py` that does
# not load.
#
# RECORDS, UNDER CHANGED MODE. The leg's guard is the tool root and the instrument folder, so this
# leg is not selected under changed mode by a change that moves only records. The records fixture T
# reads are the tracked specs of $SLUG and $PARENT, the chain registry `memory/project/chain.toml`,
# the first line and front matter of the README of every build it names, the instrument pins file,
# the v2 design file the instruments name, `memory/DECISIONS.md`, and, since CP13 runs every graded
# command, what those read too, each build's deviation records and the `BACKLOG.md` files of the chain
# builds and of dClosedLoop among them. After a change to any of them the route is the bar with `GATE_FULL=1`.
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
check_suite_grant "${0##*/}" "the chain-packet self-test leg"
unset CLAUDECODE
case "${BASH_SOURCE[0]:-}" in */*) HERE=${BASH_SOURCE[0]%/*} ;; *) HERE=. ;; esac
HERE=$(cd "$HERE" && pwd) || exit 2
DOOR="$HERE/chain-packet.py"

# The shrink-only assertion floor. A suite that stops running arms must RED rather than report a
# smaller success: `check-testsuite-counts.sh` reads this pin, the printed count, and the comparison
# between them. One assertion per arm, CP1 to CP13.
# RAISED 7 -> 9 by TOOL-aBatchedPacket-2: its two arms, CP8 over the parent read's cache and CP9
# under a foreign GIT_DIR, each top-level. Counted by reading; OWED: observed at the close.
# RAISED 9 -> 11 by TOOL-dLightToll-4: CP10 over the run reads' stand-in and CP11 over the asks child
# and the switch-off, each top-level. Counted by reading; OWED: observed at the close.
# RAISED 11 -> 12 by TOOL-aUntrackedPacket-1: CP12 over the re-pin's output compare, top-level. Counted
# by reading; OWED: observed at the close.
# RAISED 12 -> 13 by TOOL-aUntrackedPacket-1's fix pass: CP13 over the graded command table, each rule of
# the compare and the re-pin's refusal, top-level. Counted by reading; OWED: observed at the close.
FLOOR_ASSERTIONS=13
# The launcher is RESOLVED by running it; `PY=` overrides. The resolver is carried INLINE, as in the
# checker's suite beside this one.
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
[ -n "${PY:-}" ] || PY=$(resolve_python) || exit 2
ROOT=$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel) || { echo "chain-packet.test: not inside a git repository"; exit 2; }
# The instruments are DERIVED by shape, as the door derives them: no unit id is spelled here.
INST=$(git -C "$ROOT" ls-files -- ':(glob)memory/builds/dClosedLoop/build/*-build-*-packet.py')
SCHED=$(git -C "$ROOT" ls-files -- ':(glob)memory/builds/dClosedLoop/build/*-build-*-schedule.py')
PINS=$(git -C "$ROOT" ls-files -- ':(glob)memory/builds/dClosedLoop/build/*-build-*-instrument-pins.md')
[ -f "$ROOT/$INST" ] && [ -f "$ROOT/$SCHED" ] && [ -f "$ROOT/$PINS" ] || { echo "chain-packet.test: this tree tracks no single packet instrument, schedule instrument and pins file, so there is nothing to run the door over"; exit 2; }
# Fixture T's pair: a chain build and one of its parents; these two are the chain's oldest.
SLUG=dGroundRules
PARENT=dTrueNorth
pass=0; fail=0
out=; err=; rc=0

print_pass() { echo "arm ok    $1"; pass=$((pass+1)); }
print_fail() { echo "arm FAIL  $1 — $2"; fail=$((fail+1)); }
run_in() {           # $1 dir · $2 script · the rest its arguments. Sets out, err and rc; CR dropped.
  local d=$1 script=$2
  shift 2
  out=$(cd "$d" && "$PY" "$script" "$@" 2>"$base/stderr"); rc=$?
  err=$(<"$base/stderr")
  out=${out//$'\r'/}; err=${err//$'\r'/}
}

base=$(mktemp -d) || { echo "chain-packet.test: mktemp failed"; exit 2; }
trap 'rm -rf "$base"' EXIT

# ---- fixture S: a stub at the packet instrument's path, as the checker suite's packet arms build it.
S=$base/s
git init -q "$S"; git -C "$S" config user.email t@t.test; git -C "$S" config user.name t
mkdir -p "$S/${INST%/*}"
printf 'import sys\nprint("packet: tChain - stub - byte compare red")\nsys.exit(1)\n' > "$S/$INST"
git -C "$S" add -A >/dev/null 2>&1; git -C "$S" commit -qm stub --no-verify

run_in "$S" "$DOOR" --check tChain
if [ "$rc" = 1 ] && [ "$out" = "packet: tChain - stub - byte compare red" ] \
   && [[ $err == "chain-packet: shortcuts off"*"carries: no file"* ]] && [[ $err != *$'\n'* ]]; then
  print_pass "CP1 a stub at the instrument's path runs as a child: its line, its exit 1, and one shortcuts-off line naming carries: no file"
else
  print_fail "CP1 a stub at the instrument's path runs as a child" "rc $rc, stdout '$out', stderr '$err'"
fi
# FOREIGN_PREFIX_PROBE: the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fail:-0}" = 0 ] && echo "PASS (${pass:-1} assertions)" || echo "FAIL (${pass:-1} assertions)"; [ "${fail:-0}" = 0 ] && exit 0; exit 1; fi

rm -f "$S/$INST"
run_in "$S" "$DOOR" --check tChain
if [ "$rc" = 2 ] && [[ $out == "chain-packet: 0 files match the packet instrument's shape"* ]]; then
  print_pass "CP2 no packet instrument is the door's own refusal on stdout, exit 2"
else
  print_fail "CP2 no packet instrument is the door's own refusal on stdout, exit 2" "rc $rc, stdout '$out', stderr '$err'"
fi

# ---- fixture T: a clone at HEAD, made as the foreign-prefix leg makes its clone. One commit leaves
# two specs in $SLUG's spec folder, every spec of $PARENT's that holds a carry line, and no other
# chain spec; the chain builds are the registry's `slug` rows. The carry pattern below is a copy of
# the head of `schedule.py#CARRY`, graded by CP4: a pattern that keeps too few specs leaves a
# clause uncarried and the parent's line reads `specs done no`. A build left with no spec gets a
# `status:` front-matter key in the same commit, because the index generator the instrument runs
# for the open asks refuses a build whose status it can derive from nothing.
T=$base/t
HEADSHA=$(git -C "$ROOT" rev-parse HEAD)
# --shared (TOOL-dQuietDisk-8 S1): the clone reads $ROOT's objects through objects/info/alternates
# rather than copying the store, and fixture T's one commit lands in its own; it sits under $base,
# which the exit trap removes. --no-checkout because the checkout -B below checks out the full tree once.
git clone -q --shared --no-checkout "$ROOT" "$T" || { echo "chain-packet.test: could not clone $ROOT"; exit 2; }
git -C "$T" checkout -q -B chain-packet "$HEADSHA" || { echo "chain-packet.test: the clone cannot check out HEAD $HEADSHA"; exit 2; }
git -C "$T" config user.email t@t.test; git -C "$T" config user.name t
declare -A kept=()
keep=()
while IFS= read -r f; do
  kept[$f]=1; keep+=("$f")
  [ "${#keep[@]}" -lt 2 ] || break
done < <(git -C "$T" ls-files -- ":(glob)memory/builds/$SLUG/spec/*.md")
slug_kept=${#keep[@]}
while IFS= read -r f; do
  kept[$f]=1; keep+=("$f")
done < <(git -C "$T" grep -lE '^\*\*(Carries|Moved|Retired|Deferred):\*\* cl-' -- ":(glob)memory/builds/$PARENT/spec/*.md")
parent_kept=$(( ${#keep[@]} - slug_kept ))
chain=()
while IFS= read -r b; do
  b=${b%$'\r'}; chain+=("$b")      # two steps: bash 5.3.15 keeps the CR inside `+=("${b%...}")`
done < <("$PY" -c 'import sys, tomllib; print("\n".join(r["slug"] for r in tomllib.load(open(sys.argv[1], "rb"))["build"]))' "$T/memory/project/chain.toml")
[ "$slug_kept" = 2 ] && [ "$parent_kept" -ge 1 ] && [ "${#chain[@]}" -ge 2 ] || { echo "chain-packet.test: fixture T found $slug_kept spec(s) of $SLUG and $parent_kept carry-holding spec(s) of $PARENT to keep and ${#chain[@]} chain build(s), so its arms would read nothing"; exit 2; }
PARENT_SPEC=${keep[2]}      # the first kept parent spec: it takes the lone CR, and CP9's OPEN status
for b in "${chain[@]}"; do
  while IFS= read -r f; do
    [ -n "${kept[$f]:-}" ] || printf '%s\n' "$f"
  done < <(git -C "$T" ls-files -- "memory/builds/$b/spec/")
done | git -C "$T" rm -q --pathspec-from-file=- >/dev/null
# The key goes in after line 1 only where that lands inside front matter holding no status yet.
for b in "${chain[@]}"; do
  [ "$b" != "$SLUG" ] && [ "$b" != "$PARENT" ] || continue
  awk 'NR == 1 { sub(/\r$/, ""); if ($0 != "---") { bad = 1; exit }; fenced = 1; next }
       /^---/ { exit }
       /^status:/ { bad = 1; exit }
       END { exit (bad || !fenced) }' "$T/memory/builds/$b/README.md" \
    || { echo "chain-packet.test: fixture T cannot place a status key in memory/builds/$b/README.md: its first line is not the front-matter fence, or its front matter already holds a status key"; exit 2; }
  sed -i '1a status: CLOSED' "$T/memory/builds/$b/README.md"
done
# One line holding a lone CR, a CR with no LF after it. It matches neither of the schedule
# instrument's two patterns, so the parent's state is unmoved, and CP8 counts it in the blob.
printf 'A line holding a lone CR,\rfor the parent read (chain-packet.test fixture T).\n' >> "$T/$PARENT_SPEC"
# Every pin set to T's own blob, so the green arms grade the door and not a re-pin still owed here.
mapfile -t pinned < <(sed -n 's/^- instrument: `\([^`]*\)` blob .*/\1/p' "$T/$PINS")
[ "${#pinned[@]}" -ge 1 ] || { echo "chain-packet.test: the pins file $PINS holds no pin, so the pin arm would read nothing"; exit 2; }
for p in "${pinned[@]}"; do
  b=$(git -C "$T" rev-parse "HEAD:$p") || { echo "chain-packet.test: fixture T tracks no $p, which $PINS pins"; exit 2; }
  sed -i "s|^- instrument: \`$p\` blob .*|- instrument: \`$p\` blob \`$b\`|" "$T/$PINS"
done
git -C "$T" commit -qam trim --no-verify || { echo "chain-packet.test: fixture T's trim commit failed"; exit 2; }

# CP9's second git directory, U: one commit past the trim holds the first kept parent spec OPEN, T's
# branch and working tree return to the trim, and a linked worktree of T with no checkout has that
# commit as its HEAD and as its index. Under GIT_DIR=$U a git run in T therefore reads T's files
# and U's history, where the parent is not done.
sed -i 's/^\*\*Status:\*\* CLOSED/**Status:** OPEN/' "$T/$PARENT_SPEC"
git -C "$T" commit -qam 'the first kept parent spec OPEN' --no-verify || { echo "chain-packet.test: fixture T's OPEN commit failed, so CP9 has no foreign HEAD"; exit 2; }
FOREIGN=$(git -C "$T" rev-parse HEAD)
git -C "$T" reset -q --hard HEAD~1
git -C "$T" worktree add -q --no-checkout --detach "$base/u" "$FOREIGN" >/dev/null 2>&1 \
  && U=$(git -C "$base/u" rev-parse --absolute-git-dir) && git -C "$base/u" read-tree HEAD \
  || { echo "chain-packet.test: fixture T could not make the second git directory at $FOREIGN"; exit 2; }

# CP3 — a red packet: the first pin moved in T's pins file, uncommitted, for these two runs only. Both
# print the same lines, the pin arm's among them, and exit 1, and the door did not fall back.
sed -i "s|^- instrument: \`${pinned[0]}\` blob .*|- instrument: \`${pinned[0]}\` blob \`0000000000000000000000000000000000000000\`|" "$T/$PINS"
run_in "$T" "$DOOR" --check "$SLUG"; d_out=$out d_rc=$rc d_err=$err
run_in "$T" "$INST" --check "$SLUG"
git -C "$T" checkout -q -- "$PINS"
if [ "$d_rc" = 1 ] && [ "$rc" = 1 ] && [ "$d_out" = "$out" ] && [[ $out == *"pin arm: instrument ${pinned[0]} moved"* ]] \
   && [[ $d_err != *"chain-packet:"* ]]; then
  print_pass "CP3 with one pin moved the door's --check and the instrument's print the same stdout and both exit 1"
else
  print_fail "CP3 with one pin moved the door's --check and the instrument's print the same stdout and both exit 1" "door rc $d_rc, instrument rc $rc, door stderr '$d_err', door stdout '${d_out:0:300}', instrument stdout '${out:0:300}'"
fi

# CP4 — the door's --write, then the green packet: the same lines and exit 0, with no fallback, and
# the packet the door wrote holds the parent's line as the kept parent specs' text gives it. Each
# --check writes its own copy where none is, and the two must hold the same bytes, so a door that read
# a parent text otherwise fails the compare.
run_both_checks() { # the door's --check and then the instrument's: sets d_out, d_rc, d_err, out, rc and same
  rm -f "$T/$written" "$base/door.md"
  run_in "$T" "$DOOR" --check "$SLUG"; d_out=$out d_rc=$rc d_err=$err
  mv "$T/$written" "$base/door.md" 2>/dev/null
  run_in "$T" "$INST" --check "$SLUG"
  same=no; cmp -s "$base/door.md" "$T/$written" && same=yes
}
run_in "$T" "$DOOR" --write "$SLUG"; w_out=$out w_rc=$rc w_err=$err
written=${w_out#packet: wrote }; written=${written%%$'\n'*}
cp "$T/$written" "$base/written.md" 2>/dev/null
run_both_checks
green_out=$d_out
if [ "$w_rc" = 0 ] && [[ $w_out == "packet: wrote "* ]] && [ "$d_rc" = 0 ] && [ "$rc" = 0 ] && [ "$d_out" = "$out" ] \
   && [ "$same" = yes ] && cmp -s "$base/written.md" "$base/door.md" && [[ $w_err$d_err != *"chain-packet:"* ]] \
   && (cd "$T" && grep -q "^- $PARENT: specs done yes, build done yes" "$written") 2>/dev/null; then
  print_pass "CP4 the door's --write prints packet: wrote, its packet holds the parent's line specs done yes, build done yes, then both --check runs write those bytes, print the same stdout and exit 0"
else
  print_fail "CP4 the door's --write prints packet: wrote, its packet holds the parent's line specs done yes, build done yes, then both --check runs write those bytes, print the same stdout and exit 0" "same bytes $same, write rc $w_rc '$w_out', door rc $d_rc, instrument rc $rc, door stderr '$w_err$d_err', parent line '$(cd "$T" && grep "^- $PARENT: " "$written" 2>/dev/null)', door stdout '${d_out:0:300}', instrument stdout '${out:0:300}'"
fi

# CP5 — parity on the real instruments: identical, with a byte count.
run_in "$T" "$DOOR" --parity "$SLUG"
if [ "$rc" = 0 ] && [[ $out =~ ^"chain-packet: parity $SLUG · identical · "[0-9]+" bytes · " ]] && [[ $err != *"chain-packet:"* ]]; then
  print_pass "CP5 --parity prints identical with a byte count and exits 0"
else
  print_fail "CP5 --parity prints identical with a byte count and exits 0" "rc $rc, stdout '${out:0:300}', stderr '$err'"
fi

# CP6 — one byte appended to the REAL schedule instrument, uncommitted: the door falls back naming
# that role, and the instrument's own run prints what CP4's green check printed.
printf '#' >> "$T/$SCHED"
run_in "$T" "$DOOR" --check "$SLUG"
git -C "$T" checkout -q -- "$SCHED"
if [ "$rc" = 0 ] && [ "$out" = "$green_out" ] && [ -n "$green_out" ] \
   && [[ $err == "chain-packet: shortcuts off"*"schedule: blob "* ]]; then
  print_pass "CP6 a moved schedule instrument turns the shortcuts off naming schedule, and stdout and exit equal CP4's"
else
  print_fail "CP6 a moved schedule instrument turns the shortcuts off naming schedule, and stdout and exit equal CP4's" "rc $rc, stderr '$err', stdout '${out:0:300}'"
fi

# CP8 — the parent read's cache against git's own. The probe takes the expected text of each parent
# spec path from a `git show` it runs itself, so it shares no state with the cache it grades. It
# then installs the door's reads, lets the instrument's `ls-tree` call fill the cache, and makes the
# schedule instrument's own git raise: from there only the cache can answer a `show`.
IFS= read -r -d '' CP8_PROBE <<'PROBE' || :
import importlib.util, re, subprocess, sys, types
sys.stdout.reconfigure(encoding="utf-8")
door_path, parent = sys.argv[1:3]
spec = importlib.util.spec_from_file_location("door", door_path)
door = importlib.util.module_from_spec(spec)
spec.loader.exec_module(door)
found = door.resolve_instruments()
moved = door.scan_moved(found)
if moved:
    sys.exit("chain-packet.test: CP8 has no shortcut to grade, a role moved: " + "; ".join(moved))
folder = f"memory/builds/{parent}/spec/"
listed = subprocess.run(["git", "ls-tree", "-r", "--name-only", "HEAD", folder],
                        capture_output=True, text=True, encoding="utf-8", check=True).stdout
paths = [p for p in listed.split("\n") if p]
want, lone = {}, 0
for p in paths:
    want[p] = subprocess.run(["git", "show", f"HEAD:{p}"], capture_output=True, text=True,
                             encoding="utf-8", check=True).stdout
    raw = subprocess.run(["git", "cat-file", "blob", f"HEAD:{p}"], capture_output=True, check=True).stdout
    lone += bool(re.search(rb"\r(?!\n)", raw))
tree_lib = door.load_module("tree_lib", door.resolve_kit_dir("memory-tree", "tree_lib.py", door.HERE) / "tree_lib.py")
packet = door.load_module("packet", found["packet"][0])
door.set_reads(packet, tree_lib)
packet.schedule.git("ls-tree", "-r", "--name-only", "HEAD", folder)


def run(*a, **k):
    raise RuntimeError("the instrument's own git ran")


packet.schedule.subprocess = types.SimpleNamespace(run=run)
for p in paths:
    try:
        got = packet.schedule.git("show", f"HEAD:{p}")
    except RuntimeError:
        sys.exit(f"chain-packet.test: the cache did not answer {p}, the instrument's own git was asked")
    if got != want[p]:
        sys.exit(f"chain-packet.test: the cache's answer for {p} differs from git's own")
if not paths or not lone:
    sys.exit(f"chain-packet.test: {len(paths)} parent path(s) and {lone} holding a lone CR, so nothing was graded")
print(f"chain-packet.test: cache answered {len(paths)} of {len(paths)} parent path(s) · {lone} holding a lone CR")
PROBE
out=$(cd "$T" && printf '%s' "$CP8_PROBE" | "$PY" - "$DOOR" "$PARENT" 2>"$base/stderr"); rc=$?
err=$(<"$base/stderr"); out=${out//$'\r'/}; err=${err//$'\r'/}
if [ "$rc" = 0 ] && [[ $out =~ ^"chain-packet.test: cache answered "[1-9][0-9]*" of "[1-9][0-9]*" parent path(s) · "[1-9][0-9]*" holding a lone CR"$ ]]; then
  print_pass "CP8 the parent read's cache answers every kept parent path as git's own show does, one holding a lone CR, with the instrument's git made to raise"
else
  print_fail "CP8 the parent read's cache answers every kept parent path as git's own show does, one holding a lone CR, with the instrument's git made to raise" "rc $rc, stdout '${out:0:300}', stderr '${err:0:400}'"
fi

# CP9 — the packet says the parent's specs are done under T's own HEAD, by CP4. Under GIT_DIR=$U, for
# these two runs only, HEAD holds a parent spec OPEN, so the instrument's packet says they are not. The
# door must write the same, having left the parent read to the instrument's own git and said so. A door
# that answered from its batch would read T's CLOSED text and write CP4's line.
GIT_DIR=$U run_both_checks
if [ "$d_rc" = 0 ] && [ "$rc" = 0 ] && [ "$d_out" = "$out" ] && [ "$same" = yes ] \
   && grep -q "^- $PARENT: specs done no, " "$base/door.md" 2>/dev/null \
   && [[ $d_err == "chain-packet: GIT_DIR set"* ]] && [[ $d_err != *$'\n'* ]]; then
  print_pass "CP9 under a foreign GIT_DIR the door's --check and the instrument's write the same packet, its parent line specs done no, and the door says the instrument's own git read the parents"
else
  print_fail "CP9 under a foreign GIT_DIR the door's --check and the instrument's write the same packet, its parent line specs done no, and the door says the instrument's own git read the parents" "same bytes $same, parent line '$(grep "^- $PARENT: " "$base/door.md" 2>/dev/null)', door rc $d_rc, instrument rc $rc, door stderr '$d_err', door stdout '${d_out:0:300}', instrument stdout '${out:0:300}'"
fi

# CP10 — the run reads' stand-in against git's own answers, one row per condition of the door's answer
# rule. The expected outcomes are taken before anything is installed, so no answer is compared with
# itself, and the process count tells an answer from a call handed over.
R=$base/r
git init -q "$R"; git -C "$R" config user.email t@t.test; git -C "$R" config user.name t
IFS= read -r -d '' CP10_PROBE <<'PROBE' || :
import importlib.util, os, pathlib, subprocess, sys, threading
sys.stdout.reconfigure(encoding="utf-8")
door_path, repo = sys.argv[1], os.path.abspath(sys.argv[2])
spec = importlib.util.spec_from_file_location("door", door_path)
door = importlib.util.module_from_spec(spec)
spec.loader.exec_module(door)
kit = door.resolve_kit_dir("memory-tree", "history_store.py", door.HERE)
history_store = door.load_module("history_store", kit / "history_store.py")
real, spawned, popen = subprocess.run, [], subprocess.Popen
threading.excepthook = lambda _args: None       # a strict decode fails in a reader thread on Windows


class CountedPopen(popen):
    def __init__(self, args, *a, **k):
        spawned.append(args)
        super().__init__(args, *a, **k)


def git(*args):
    return real(["git", "-C", repo, *args], capture_output=True, check=True).stdout.decode("utf-8").strip()


files = {"cr.md": b"one\r\ntwo\rthree\n", "bytes.md": b"not utf-8 \xff\xfe\n", "empty.md": b"",
         "bom.md": b"\xef\xbb\xbfmarked\n", "sub/\u0436\u00e9.md": b"a path that is not ASCII\n"}
for name, data in files.items():
    path = pathlib.Path(repo, name)
    path.parent.mkdir(exist_ok=True)
    path.write_bytes(data)
git("config", "core.autocrlf", "false")
git("add", "-A")
git("commit", "-qm", "records", "--no-verify")
git("tag", "-a", "-m", "annotated", "mark")
sha, tag, blob = git("rev-parse", "HEAD"), git("rev-parse", "refs/tags/mark"), git("rev-parse", "HEAD:cr.md")
raw = {"capture_output": True}
text = {**raw, "text": True, "encoding": "utf-8"}
loose = {**text, "errors": "replace"}


def show(operand, folder=repo):
    return ["git", "-C", folder, "show", operand]


def commit(oid):
    return ["git", "-C", repo, "rev-parse", "--verify", "--quiet", oid + "^{commit}"]


answered = [
    (show(f"{sha}:cr.md"), text), (show(f"{sha}:cr.md"), raw), (show(f"{sha}:bytes.md"), loose),
    (show(f"{sha}:empty.md"), text), (show(f"{sha}:bom.md"), text), (show(f"{sha}:sub/\u0436\u00e9.md"), text),
    (show(f"{tag}:cr.md"), text), (commit(sha), text), (commit(sha), raw), (commit(tag), text), (commit(tag), raw)]
handed = [
    (tuple(show(f"{sha}:cr.md")), text), (show(f"{sha}:cr.md"), {**text, "cwd": repo}),
    (show(f"{sha}:cr.md"), {**text, "env": dict(os.environ)}), (show(f"{sha}:cr.md"), {**raw, "encoding": "utf-8"}),
    (show(f"{sha}:bytes.md"), text), (show(f"{sha}:absent.md"), loose), (show(f"{sha}:sub"), loose),
    (show(f"{sha}:./cr.md"), loose), (show("HEAD:cr.md"), loose), (show(f"{sha[:12]}:cr.md"), loose),
    (show(f"{sha}:cr.md", os.path.join(repo, "sub")), loose), (show(f"{sha}:cr.md\0x"), text),
    (commit(blob), text), (commit("0" * 40), text), (commit(sha), {**raw, "encoding": "utf-8"})]


def read_outcome(call, args, keys):
    try:
        done = call(args, **keys)
    except Exception as e:
        return type(e).__name__
    return done.returncode, type(done.stdout), done.stdout, type(done.stderr), done.stderr


want = [read_outcome(real, *row) for row in answered + handed]      # git's own, with nothing installed
subprocess.Popen = CountedPopen
reader = history_store.BatchReader(repo)
subprocess.run = run = door.build_batched_run(reader, real)
read_outcome(run, *answered[0])         # starts the batch process, so no row below counts it
wrong = []
for i, (row, expected) in enumerate(zip(answered + handed, want)):
    spawned.clear()
    got = read_outcome(run, *row)
    calls = 0 if i < len(answered) else 1
    if got != expected or len(spawned) != calls:
        wrong.append(f"{row[0][3:]!a} {sorted(row[1])}: {got!a} with {len(spawned)} process(es), git gave {expected!a}")
os.chdir(os.path.dirname(repo))
spawned.clear()
if read_outcome(run, *answered[0]) != want[0] or spawned:
    wrong.append("the first read after a change of the working directory was not answered from the batch")
reader.remove()
if wrong:
    sys.exit("chain-packet.test: " + " | ".join(wrong))
print(f"chain-packet.test: {len(answered)} read(s) answered and {len(handed)} handed over, each as git gives it")
PROBE
out=$(printf '%s' "$CP10_PROBE" | "$PY" - "$DOOR" "$R" 2>"$base/stderr"); rc=$?
err=$(<"$base/stderr"); out=${out//$'\r'/}; err=${err//$'\r'/}
if [ "$rc" = 0 ] && [ "$out" = "chain-packet.test: 11 read(s) answered and 15 handed over, each as git gives it" ]; then
  print_pass "CP10 the run reads' stand-in answers 11 calls from the batch and hands 15 over, each with git's own status, streams, types or exception"
else
  print_fail "CP10 the run reads' stand-in answers 11 calls from the batch and hands 15 over, each with git's own status, streams, types or exception" "rc $rc, stdout '${out:0:300}', stderr '${err:0:600}'"
fi

# CP11 — the asks child and the switch-off, in three runs of one probe. `asks` reads the open asks
# twice through the instrument's own reader. `unread` runs the door's check of a slug outside the
# chain, which refuses before the asks are read, and prints from an exit function registered ahead of
# the door's whether the child was waited for. `leak` installs the reads under GIT_DIR.
IFS= read -r -d '' CP11_PROBE <<'PROBE' || :
import atexit, importlib.util, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
door_path, mode = sys.argv[1:3]
children, popen, real = [], subprocess.Popen, subprocess.run


class KeptPopen(popen):
    def __init__(self, args, *a, **k):
        super().__init__(args, *a, **k)
        children.append((list(args), self))


def print_ended():
    """`returncode` and never `poll()`: it is set only where somebody waited for the child."""
    asks = [child for args, child in children if "--asks" in args]
    print(f"chain-packet.test: {len(asks)} asks child(ren), "
          f"{sum(child.returncode is not None for child in asks)} ended")
    for child in asks:
        child.kill()


subprocess.Popen = KeptPopen
if mode == "unread":
    atexit.register(print_ended)        # before the door's own, so it runs after it
spec = importlib.util.spec_from_file_location("door", door_path)
door = importlib.util.module_from_spec(spec)
spec.loader.exec_module(door)
if mode == "unread":
    sys.exit(door.main(["--check", "tNone"]))
found = door.resolve_instruments()
moved = door.scan_moved(found)
if moved:
    sys.exit("chain-packet.test: CP11 has no shortcut to grade, a role moved: " + "; ".join(moved))
tree_lib = door.load_module("tree_lib", door.resolve_kit_dir("memory-tree", "tree_lib.py", door.HERE) / "tree_lib.py")
packet = door.load_module("packet", found["packet"][0])
door.set_reads(packet, tree_lib)
if mode == "leak":
    print(f"chain-packet.test: the stand-in is {'absent' if subprocess.run is real else 'installed'}")
    sys.exit(0)
results, counts, run = [], [], packet.subprocess.run


def run_kept(*a, **k):
    results.append(run(*a, **k))
    return results[-1]


packet.subprocess.run = run_kept
for _ in range(2):      # the instrument's own read, so the command is the one it makes
    before = len(children)
    packet.read_asks.cache_clear()
    packet.read_asks(("tNone",))
    counts.append(len(children) - before)
first, second = ((r.args, r.returncode, r.stdout, r.stderr) for r in results)
if counts != [0, 1] or first != second or first[1] or not first[2]:
    sys.exit(f"chain-packet.test: the two asks reads started {counts} process(es), exits {first[1]} and {second[1]}, "
             f"{'equal' if first == second else 'different'} results")
print("chain-packet.test: the asks answer was given once and the second read ran the command")
PROBE
run_cp11() { out=$(cd "$T" && printf '%s' "$CP11_PROBE" | "$PY" - "$DOOR" "$1" 2>"$base/stderr"); rc=$?; err=$(<"$base/stderr"); out=${out//$'\r'/}; err=${err//$'\r'/}; }
run_cp11 asks; a_out=$out a_rc=$rc a_err=$err
run_cp11 unread; u_out=$out u_rc=$rc u_err=$err
GIT_DIR=$T/.git run_cp11 leak
if [ "$a_rc" = 0 ] && [ "$a_out" = "chain-packet.test: the asks answer was given once and the second read ran the command" ] \
   && [ "$u_rc" = 2 ] && [[ $u_out == "packet: tNone is no build of "*$'\n'"chain-packet.test: 1 asks child(ren), 1 ended" ]] \
   && [ "$rc" = 0 ] && [ "$out" = "chain-packet.test: the stand-in is absent" ] && [[ $err == "chain-packet: GIT_DIR set"* ]]; then
  print_pass "CP11 the asks child's answer is given once, a child nobody read is ended at exit, and GIT_DIR installs no stand-in"
else
  print_fail "CP11 the asks child's answer is given once, a child nobody read is ended at exit, and GIT_DIR installs no stand-in" "asks rc $a_rc '${a_out:0:200}' '${a_err:0:300}', unread rc $u_rc '${u_out:0:300}' '${u_err:0:200}', leak rc $rc '${out:0:200}' '${err:0:200}'"
fi

# CP12 — the compare a re-pin inside a live chain run is judged by, through the instrument's own plants:
# each runs the real `run_compare` over a scratch repository of its own holding a stub in two versions.
run_in "$T" "$INST" --fixture --plant repin-same; s_out=$out s_rc=$rc
run_in "$T" "$INST" --fixture --plant repin-different; f_out=$out f_rc=$rc
run_in "$T" "$INST" --fixture --plant repin-unmeasured
if [ "$s_rc" = 0 ] && [[ $s_out == *"verdict same"* ]] && [ "$f_rc" = 1 ] && [[ $f_out == *"verdict different"*"stdout line 1"* ]] \
   && [ "$rc" = 1 ] && [[ $out == *"verdict unmeasured"* ]]; then
  print_pass "CP12 the re-pin's compare reads two like outputs as same, two unlike ones as different naming the line, and two equal runs that exit 2 as unmeasured"
else
  print_fail "CP12 the re-pin's compare reads two like outputs as same, two unlike ones as different naming the line, and two equal runs that exit 2 as unmeasured" "same rc $s_rc '${s_out:0:200}', different rc $f_rc '${f_out:0:200}', unmeasured rc $rc '${out:0:200}', stderr '${err:0:200}'"
fi

# CP13 — what CP12's three plants do not reach, in one probe over the real instruments: the graded command
# table against a literal one and against what each command executes, the whole text of the `open.py` renders, a
# render that alone differs, the driver of the plain `deviations.py` run over a stub, each rule of
# `check_outcomes`, `run_compare`'s own returns and packets over a scratch repository, both scratch
# fixtures under a foreign GIT_DIR, and `cmd_repin`'s refusal and its write to a copy of the pins file.
IFS= read -r -d '' CP13_PROBE <<'PROBE' || :
import contextlib, importlib.util, io, itertools, os, pathlib, re, subprocess, sys, tempfile
sys.stdout.reconfigure(encoding="utf-8")
LOAD = """import importlib.util, sys
spec = importlib.util.spec_from_file_location("packet", sys.argv[1])
packet = importlib.util.module_from_spec(spec)
spec.loader.exec_module(packet)
"""
exec(LOAD)
wrong, graded = [], 0


def check(name, got, want):
    global graded
    graded += 1
    if got != want:
        wrong.append(f"{name}: {got!a}, not {want!a}")


def short(path):        # an instrument's own name, with no unit id spelled here
    return re.sub(r"^.*-\d+-", "", pathlib.Path(path).name)


# The command table, literal, for two live builds: each command with the exits that measured something and its opening.
slugs, instruments = ["tOne", "tTwo"], {short(p): p for p in packet.INSTRUMENTS}
ANSWERS = {"packet.py --check tOne": ((0, 1), rb"packet: tOne "), "carries.py --report tOne": ((0,), rb"Coverage of "),
           "carries.py --build tOne --exit": ((0, 1), rb"carries: chain builds "),
           "deviations.py --report tOne": ((0, 1), rb"# Departures: "), "asbuilt.py --check": ((0, 1), rb"asbuilt: findings "),
           "asbuilt.py --write --out ../as-built.md": ((0, 1), rb"asbuilt: wrote "), "schedule.py": ((0,), rb"read at "),
           "open.py --check": ((0, 1), rb"open: check of "), "open.py --summary": ((0,), rb"open: summary of "),
           "open.py derive_opening": ((0,), rb"open: renders of "), "open.py --families": ((0,), rb"\| Build \| Stage \| "),
           "open.py --driver-builds": ((0,), rb"The predicate "), "open.py --carriers": ((0,), rb"Governance carriers at "),
           "open.py --carriers --check": ((0, 1), rb"open: carriers at HEAD "),
           "deviations.py print_population": ((0, 1), rb"deviations: baseline "), "bare-ids.py": ((0, 1), rb"memory/|\Z"),
           "bare-ids.py --opened": ((0, 1), rb"memory/|\Z")}
ANSWERS.update({c.replace("tOne", "tTwo"): (codes, head.replace(b"tOne", b"tTwo")) for c, (codes, head) in ANSWERS.items()})
WRITTEN = {"asbuilt.py --write --out ../as-built.md": "../as-built.md",
           **{f"packet.py --check {s}": f"memory/builds/{s}/prompts/{packet.PACKET_NAME}" for s in slugs}}
reports = ["deviations.py --report tOne", "deviations.py --report tTwo", "deviations.py print_population"]
view, table = ["asbuilt.py --check", "asbuilt.py --write --out ../as-built.md"], ["schedule.py"]
opened = ["open.py --check", "open.py --summary", "open.py derive_opening", "open.py --families", "open.py --driver-builds",
          "open.py --carriers", "open.py --carriers --check"]
TABLE = {"carries.py": ["carries.py --report tOne", "carries.py --build tOne --exit", "carries.py --report tTwo",
                        "carries.py --build tTwo --exit", *reports, *view, *table, *opened],
         "deviations.py": [*reports, *view, *table, *opened], "asbuilt.py": [*view, *opened], "packet.py": opened,
         "schedule.py": [*table, *opened], "open.py": opened,
         "bare-ids.py": ["bare-ids.py", "bare-ids.py --opened", *reports, *view, *table, *opened]}
check("the instruments", sorted(instruments), sorted(TABLE))
rows = {name: packet.derive_graded_commands(path, slugs) for name, path in instruments.items()}
for name, got in rows.items():
    # The label is what the argument list runs; a driver over an instrument is named by the function it prints.
    ran = [" ".join([short(r[1][3]), {"open.py": "derive_opening", "deviations.py": "print_population"}[short(r[1][3])]]
                    if r[1][1] == "-c" else [short(r[1][1]), *r[1][2:]])
           for r in got if r[1][0] == sys.executable and {r[1][1], r[1][-1]} & set(packet.INSTRUMENTS)]
    want = ["packet.py --check tOne", "packet.py --check tTwo", *TABLE.get(name, [])]
    check(f"{name}'s commands", ran, want)
    for r, c in zip(got, want):
        check(f"{name}'s row {c}", (r[0], *r[2:]), (c, WRITTEN.get(c), *ANSWERS[c]))

# What each command really executes, for one real build: a `sitecustomize.py` on PYTHONPATH adds an audit hook on `exec`,
# so a load made inside a function, through a helper module or in a child process is seen as one at the top is. Every
# instrument a command executes must hold that command in its row. `bare-ids.py` reads the whole tree past any limit, and
# the plain run of `deviations.py` reads every chain build's history, so both run over a short one. The view and one
# opened file are made stale first, and then each of `asbuilt.py` and `open.py` is run again with a render that differs
# in its last line alone, below where the stale file differs, so its `--check` prints the same bytes and only the whole
# render tells the two apart. Then `open.py` is run with an `add_owed_rows` that differs only where it adds a row, and
# with one that drops each row filed after the opening. An older opening row of the owed backlog is edited too, which
# `add_owed_rows` refuses over that file and no render reads.
RECORDER = f"""import os, sys
if "graded" in sys._xoptions:       # the graded command itself, and through its environment each child
    os.environ["GRADED_LOADS"] = sys._xoptions["graded"]
def write_load(event, args):
    name = os.path.basename(getattr(args[0], "co_filename", "")) if event == "exec" else ""
    if name in {[pathlib.Path(p).name for p in packet.INSTRUMENTS]!a}:
        with open(os.path.join(os.environ["GRADED_LOADS"], str(os.getpid())), "a", encoding="utf-8") as fh:
            fh.write(name + "\\n")
if "GRADED_LOADS" in os.environ:
    sys.addaudithook(write_load)
"""
LATER = {"asbuilt.py": "\nfirst = render\n\n\ndef render(*args):\n    body, findings = first(*args)\n    return body + 'planted\\n', findings\n",
         "open.py": "\nfirst = render_readme\n\n\ndef render_readme(b, date):\n    return first(b, date) + 'planted\\n' * (b['slug'] == "
                    f"{sys.argv[2]!r})\n",
         "open.py derive_opening": "\nfirst = add_owed_rows\n\n\ndef add_owed_rows(text, chain, date):\n    out = first(text, chain, date)"
                                   "\n    return out if out == text else out + 'planted\\n'\n",
         "open.py derive_opening, less the later rows": "\n\ndef add_owed_rows(text, chain, date):"
                                                        "\n    return render_owed_backlog(chain, date)\n"}
real, main = {n: packet.derive_graded_commands(p, [sys.argv[2]]) for n, p in instruments.items()}, "\n\nif __name__ =="
for stale, mark in ((packet.asbuilt.OUT, "# As built"), (f"memory/builds/{sys.argv[2]}/README.md", f"\n# {sys.argv[2]} ")):
    text = pathlib.Path(stale).read_bytes()
    at = text.index(b"\n", text.index(mark.encode()) + len(mark)) + 1
    pathlib.Path(stale).write_bytes(text[:at] + b"\nplanted\n" + text[at:])
opening = packet.load_instrument("opening", instruments["open.py"])
date = opening.read_opening_date(opening.derive_chain())
chain, files, contract = opening.derive_opening(date)
owed, older = opening.read_file(opening.OWED_BACKLOG), opening.render_owed_rows(chain, date)[1][0]
check("the opening's first SEV row in the owed backlog", owed.count(f"\n{older}\n"), 1)
pathlib.Path(opening.OWED_BACKLOG).write_text(owed.replace(older, f"{older} planted"), encoding="utf-8", newline="\n")
limit, clean, slow = packet.COMPARE_SECONDS, packet.SCRATCH_ENV, ("bare-ids.py", "bare-ids.py --opened", "deviations.py print_population")
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    pathlib.Path(tmp, "sitecustomize.py").write_text(RECORDER, encoding="utf-8")
    packet.SCRATCH_ENV = dict(clean, PYTHONPATH=tmp)
    each = {r[0]: r for got in real.values() for r in got}
    each = {c: (c, [r[1][0], "-X", f"graded={pathlib.Path(tmp, str(n))}", *r[1][1:]], *r[2:]) for n, (c, r) in enumerate(each.items())}
    for n in range(len(each)):
        pathlib.Path(tmp, str(n)).mkdir()
    outs = {}
    for packet.COMPARE_SECONDS, some in ((limit, [c for c in each if c not in slow]), (30, [c for c in each if c in slow])):
        outs.update(zip(some, packet.run_graded(os.getcwd(), [each[c] for c in some])))
    packet.COMPARE_SECONDS, missing = limit, {}
    for n, c in enumerate(each):
        seen = {short(ln) for f in pathlib.Path(tmp, str(n)).iterdir() for ln in f.read_text(encoding="utf-8").split()}
        check(f"{c} seen executing its own instrument", c.split()[0] in seen, True)
        for name in sorted(seen):
            if c not in [r[0] for r in real[name]]:
                missing.setdefault(name, []).append(c)
        if outs[c]["code"] is not None or c not in slow:
            check(f"{c} as it runs, against itself", packet.check_outcomes([each[c]], [outs[c]], [outs[c]]), ("same", [], []))
    check("the commands that execute an instrument and are not in its row", missing, {})
    # The render command of `open.py` prints every byte `open.py` renders, in this order, and nothing else.
    later = dict(zip([kind[-1] for kind in opening.render_owed_rows(chain, date)], ("- a later ask", "- a later SEV row")))
    held = [later.get(ln, ln) for ln in opening.render_owed_backlog(chain, date).split("\n")]
    want = "\n".join([f"open: renders of the opening of {date}", *itertools.chain(*files.items()), "owed backlog, its last rows added",
                      opening.add_owed_rows("\n".join(held), chain, date), "contract rows", *contract, ""])
    check("each later row kept, below the opening row added", [f"\n{row}\n{ln}\n" in want for row, ln in later.items()], [True] * 2)
    got = outs["open.py derive_opening"]["stdout"].decode("utf-8").replace("\r\n", "\n")
    check("the first line where the text of open.py derive_opening is not what open.py renders", next(
        (pair for pair in itertools.zip_longest(got.split("\n"), want.split("\n")) if pair[0] != pair[1]), None), None)
    for name, only in (("asbuilt.py", "asbuilt.py --write --out ../as-built.md"), ("open.py", "open.py derive_opening"),
                       ("open.py derive_opening", "open.py derive_opening"),
                       ("open.py derive_opening, less the later rows", "open.py derive_opening")):
        own, spot = [r for c, r in each.items() if c.startswith(name.split(",")[0])], pathlib.Path(instruments[name.split()[0]])
        text = spot.read_text(encoding="utf-8")
        spot.write_text(text.replace(main, LATER[name] + main), encoding="utf-8", newline="\n")
        got = packet.check_outcomes(own, packet.run_graded(os.getcwd(), own), [outs[r[0]] for r in own])
        spot.write_text(text, encoding="utf-8", newline="\n")
        check(f"two versions of {name} that differ below a stale file's first line, or in the owed rows added",
              (got[0], [c for c, _what in got[1]], got[2]), ("different", [only], []))
packet.SCRATCH_ENV = clean

# The driver of the plain `deviations.py` run, over a stub: both policies, one read, each exit printed, the higher one
# kept, and `origin/main` read at HEAD where any other ref is read as given. The three stubs are one file of one length,
# so each child gets the environment `run_graded` gives, or it could run an earlier stub's bytecode.
STUB = """reads = []
def read_population(root):
    reads.append(root)
    return len(reads)
def read_decision_rows(root, ref, conf):
    return ref
def main(argv):
    refs = [read_decision_rows(".", ref, None) for ref in ("origin/main", "v1")]
    print("deviations: baseline", argv, read_population("."), *refs)
    return %d if argv else 0
"""
driver = next((r[1] for r in rows["deviations.py"] if r[0] == "deviations.py print_population"), [sys.executable, "-c", ""])
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    for code in (0, 1, 2):
        stub = pathlib.Path(tmp, "stub.py")
        stub.write_text(STUB % code, encoding="utf-8")
        done = subprocess.run([*driver[:3], str(stub)], capture_output=True, text=True, encoding="utf-8",
                              env=dict(packet.SCRATCH_ENV, PYTHONDONTWRITEBYTECODE="1"))
        check(f"the plain run whose refusing policy exits {code}", (done.returncode, done.stdout, done.stderr), (
            code, "deviations: baseline [] 1 HEAD v1\nexit 0\n"
                  f"deviations: baseline ['--policy', 'refuse'] 1 HEAD v1\nexit {code}\n", ""))


# Each rule of the compare, over equal pairs, then over pairs that differ.
def answer(code=0, out=b"report: x", err=b"", packed=None):
    return {"code": code, "stdout": out, "stderr": err, "file": packed}


plain, packs = ("c", [], None, (0, 1), rb"report: "), ("c", [], "../spot", (0, 1), rb"report: ")
silent, table = ("c", [], None, (0, 1), rb"hit|\Z"), ("c", [], None, (0,), rb"report: ")
good, late = answer(), answer(None)
for row, new, old, verdict, why in [
        (plain, good, good, "same", ""), (plain, answer(1), answer(1), "same", ""),
        (silent, answer(0, b""), answer(0, b""), "same", ""), (packs, answer(packed=b"p"), answer(packed=b"p"), "same", ""),
        (plain, good, late, "unmeasured", "pinned: the time limit was reached"),
        *((row, bad, bad, "unmeasured", f"HEAD: {why}; pinned: {why}") for row, bad, why in [
            (plain, late, "the time limit was reached"),
            (plain, answer(1, err=b"Traceback (most recent call last):"), "a traceback"),
            (plain, answer(2), "exit 2, nothing measured"), (table, answer(1), "exit 1, nothing measured"),
            (silent, answer(1, b""), "exit 1 with an empty stdout"),
            (plain, answer(0, b""), "exit 0 without the opening of a report"),
            (plain, answer(1, b"stub: refused: x"), "exit 1 without the opening of a report"),
            (plain, answer(1, b"stub: x"), "exit 1 without the opening of a report"),
            (packs, good, "no file written")]),
        (plain, good, answer(1), "different", "HEAD exits 0, pinned exits 1"),
        (plain, good, answer(0, b"report: y"), "different", "stdout line 1: HEAD 'report: x', pinned 'report: y'"),
        (plain, good, answer(err=b"e"), "different", "stderr line 1: HEAD '', pinned 'e'"),
        (packs, answer(packed=b"p\nq"), answer(packed=b"p\nr"), "different", "file line 2: HEAD 'q', pinned 'r'")]:
    got, differs, unmeasured = packet.check_outcomes([row], [new], [old])
    check(f"a pair {new} {old}", (got, (differs + unmeasured or [("c", "")])[0][1]), (verdict, why))
check("a differing pair beside an unmeasured one", packet.check_outcomes([plain, plain], [late, good], [late, answer(1)]),
      ("different", [("c", "HEAD exits 0, pinned exits 1")],
       [("c", "HEAD: the time limit was reached; pinned: the time limit was reached")]))
check("no command at all", packet.check_outcomes([], [], [])[0], "unmeasured")
for row in {r[0]: r for got in rows.values() for r in got}.values():
    head = row[4].removesuffix(rb"|\Z").replace(b"\\", b"")        # what a real run prints first, on exit 2
    check(f"the opening of {row[0]}", bool(re.match(row[4], head)), True)
    for bad in [answer(2, head, packed=b"p"), *(answer(code, text, packed=b"p") for code in {1, *row[3]} for text in (
            b"open: refused: x", b"schedule: x", b"packet: refused: x"))]:
        check(f"two equal runs of {row[0]} that measured nothing, {bad}", packet.check_outcomes([row], [bad], [bad])[0], "unmeasured")

# `run_compare` itself, over a stub.
stub = ("stub", [sys.executable, "stub.py"], None, (0,), rb"one")
once = "print('one')\n"
check("a pinned blob the clone lacks", packet.run_stub_compare(once, once + "# later\n", [stub], pinned="0" * 40),
      ("unmeasured", [], [("stub", "the pinned blob is not in this clone")]))
check("a head that is no commit", packet.run_stub_compare(once, once + "# later\n", [stub], head="0" * 40),
      ("unmeasured", [], [("stub", "the worktree could not be added")]))
limit, packet.COMPARE_SECONDS = packet.COMPARE_SECONDS, 1
sleeper = "import time\ntime.sleep(60)\n" + once
check("a stub that sleeps past the limit", packet.run_stub_compare(sleeper, sleeper + "# later\n", [stub]),
      ("unmeasured", [], [("stub", "HEAD: the time limit was reached; pinned: the time limit was reached")]))
packet.COMPARE_SECONDS = limit
spot = "import pathlib, sys, time\nspot = pathlib.Path('memory/builds/tOne/prompts')\nspot.mkdir(parents=True, exist_ok=True)\n"
write = spot + f"(spot / {packet.PACKET_NAME!r}).write_text('%s')\n" + once
spot_file = f"memory/builds/tOne/prompts/{packet.PACKET_NAME}"
packs = ("stub", [sys.executable, "stub.py"], spot_file, (0,), rb"one")
check("two packets that differ", packet.run_stub_compare(write % "old", write % "new", [packs]),
      ("different", [("stub", "file line 1: HEAD 'new', pinned 'old'")], []))
check("a packet the pinned version does not write", packet.run_stub_compare(once, write % "new", [packs]),
      ("unmeasured", [], [("stub", "pinned: no file written")]))
race = spot + f"""if sys.argv[1] == "write":
    (spot / {packet.PACKET_NAME!r}).write_text("x")
    time.sleep(1)
else:
    end = time.monotonic() + 4
    while time.monotonic() < end:
        for path in list(spot.iterdir()):
            time.sleep(0.05)
            path.read_bytes()
            sys.exit("a packet came to the folder while it was read")
        time.sleep(0.05)
print(sys.argv[1])
"""
check("a command reading the folder another writes its packet to", packet.run_stub_compare(race, race + "# later\n", [
    ("read", [sys.executable, "stub.py", "read"], None, (0,), rb"read"),
    ("write", [sys.executable, "stub.py", "write"], spot_file, (0,), rb"write")]), ("same", [], []))

# Both scratch fixtures under a GIT_DIR naming a throwaway repository, and a git config that signs with no signer.
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    def git(*args):
        return subprocess.run(["git", "-C", tmp, *args], env=packet.SCRATCH_ENV, capture_output=True, text=True,
                              encoding="utf-8", check=True).stdout

    git("init", "-q")
    git("-c", "user.name=t", "-c", "user.email=t@t.test", "-c", "commit.gpgsign=false", "commit", "-q", "--allow-empty",
        "-m", "throwaway")
    signed = pathlib.Path(tmp, "signed")
    signed.write_text("[commit]\n\tgpgsign = true\n[gpg]\n\tprogram = no-such-signer\n", encoding="utf-8")
    before = git("rev-parse", "HEAD"), git("for-each-ref"), git("config", "--local", "--list")
    done = subprocess.run([sys.executable, "-c", LOAD + 'print(packet.run_repin_fixture("repin-same")[0], '
                           'packet.run_landing_fixture("tOne", "run-pushed"))', sys.argv[1]], capture_output=True, text=True,
                          encoding="utf-8", env=dict(os.environ, GIT_DIR=os.path.join(tmp, ".git"),
                                                     GIT_CONFIG_GLOBAL=str(signed)))
    check("the fixtures under a foreign GIT_DIR", (done.returncode, done.stdout.strip(), done.stderr[-300:]), (0, "same []", ""))
    check("the repository that GIT_DIR names", (git("rev-parse", "HEAD"), git("for-each-ref"), git("config", "--local", "--list")),
          before)

# `cmd_repin`, over a copy of the pins file with one pin stale, a compare that answers as told, and two live builds.
inst, live = instruments["schedule.py"], [f"memory/builds/{s}/RUN.md (phase HELD)" for s in slugs]
head_blob, handed = packet.read_head_blob(inst), []
stale = re.sub(rf"^(- instrument: `{re.escape(inst)}` blob `)[0-9a-f]+", rf"\g<1>{'0' * 40}",
               pathlib.Path(packet.PINS).read_text(encoding="utf-8"), flags=re.M)
packet.scan_live_run = lambda *_a: live
packet.read_tree = lambda: {"rows": {}}
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    packet.PINS = str(pathlib.Path(tmp, "pins.md"))

    def run_repin(verdict, reason):
        found = [("schedule.py", "stdout line 1: HEAD '`x`\n- instrument: `f` blob `" + "1" * 40 + "`', pinned 'y'")]
        packet.run_compare = lambda *a, **_k: handed.append(a[:4]) or (
            verdict, found if verdict == "different" else [], found if verdict == "unmeasured" else [])
        with open(packet.PINS, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(stale)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                code = packet.cmd_repin("schedule.py", reason)
        except packet.Refusal:
            code = "refused"
        return code, pathlib.Path(packet.PINS).read_text(encoding="utf-8")

    check("the pin made stale", (dict(packet.PIN.findall(stale)).get(inst), head_blob == "0" * 40), ("0" * 40, False))
    for verdict in ("different", "unmeasured"):
        check(f"{verdict} with no reason", run_repin(verdict, None), (1, stale))
        for empty in ("", " ` "):
            check(f"{verdict} with the reason {empty!a}", run_repin(verdict, empty), ("refused", stale))
    forged = "planted\n- instrument: `f` blob `" + "2" * 40 + "`"
    for verdict, reason in (("same", None), ("different", forged), ("unmeasured", forged)):
        code, text = run_repin(verdict, reason)
        moved = stale.replace("0" * 40, head_blob)
        record = text[len(moved):]
        check(f"{verdict} moves the pin and adds one line", (code, text.startswith(moved), record.count("\n")), (0, True, 1))
        check(f"the record of {verdict}", (bool(packet.REPIN.match(record)), f"; verdict {verdict}; was `{'0' * 40}`; " in record,
                                           "; reason: planted - instrument: f blob " in record), (True, True, reason is not None))
check("what the compare was handed", [(a[0], a[1], a[3]) for a in handed], [(inst, "0" * 40, rows["schedule.py"])] * 5)
if wrong:
    sys.exit("chain-packet.test: " + " | ".join(wrong))
print(f"chain-packet.test: {graded} re-pin check(s) hold")
PROBE
out=$(cd "$T" && printf '%s' "$CP13_PROBE" | "$PY" - "$INST" "$SLUG" 2>"$base/stderr"); rc=$?
git -C "$T" checkout -q -- memory
err=$(<"$base/stderr"); out=${out//$'\r'/}; err=${err//$'\r'/}
if [ "$rc" = 0 ] && [[ $out =~ ^"chain-packet.test: "[1-9][0-9]*" re-pin check(s) hold"$ ]]; then
  print_pass "CP13 a re-pin grades every instrument that executes the moved one and compares its whole render, reads an answer it does not know as unmeasured, and moves an unproven pin only with a reason it records"
else
  print_fail "CP13 a re-pin grades every instrument that executes the moved one and compares its whole render, reads an answer it does not know as unmeasured, and moves an unproven pin only with a reason it records" "rc $rc, stdout '${out:0:300}', stderr '${err:0:900}'"
fi

# CP7 — a kept spec committed with a non-UTF-8 byte and committed again restored: neither the door
# nor the instrument's `carries.py --report` child reads history (PLAY-dClosedLoop-41), so the
# revision moves neither path and parity must say identical. The arm reds if the report child
# reads history again. A plant that never reached history would read identical too, so the arm
# also asserts the revision under HEAD ends in the planted 0xFF byte.
printf '\377\n' >> "$T/${keep[0]}"
git -C "$T" add -- "${keep[0]}" >/dev/null 2>&1; git -C "$T" commit -qm 'a revision that is not UTF-8' --no-verify
git -C "$T" checkout -q HEAD~1 -- "${keep[0]}"; git -C "$T" commit -qm restored --no-verify
planted=$(git -C "$T" cat-file -p "HEAD~1:${keep[0]}" 2>/dev/null | tail -c 2 | od -An -tx1 | tr -d ' \n')
run_in "$T" "$DOOR" --parity "$SLUG"
if [ "$planted" = ff0a ] && [ "$rc" = 0 ] && [[ $out == "chain-packet: parity $SLUG · identical"* ]]; then
  print_pass "CP7 a spec revision that is not UTF-8 makes --parity print identical and exit 0"
else
  print_fail "CP7 a spec revision that is not UTF-8 makes --parity print identical and exit 0" "planted '$planted', rc $rc, stdout '${out:0:400}', stderr '${err:0:300}'"
fi

total=$((pass+fail))
if [ "$total" -lt "$FLOOR_ASSERTIONS" ]; then
  echo "chain-packet.test: $total assertion(s) executed, below the declared floor of $FLOOR_ASSERTIONS —"
  echo "  arms went missing rather than failing, which reports as success without this check."
  exit 1
fi
[ "$fail" = 0 ] && echo "PASS ($total assertions)"
[ "$fail" = 0 ] || { echo "chain-packet.test: $fail of $total assertion(s) failed"; exit 1; }
