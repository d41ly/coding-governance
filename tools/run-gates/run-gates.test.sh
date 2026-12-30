#!/usr/bin/env bash
# run-gates.test.sh — canary: gate-legs.json is well-formed AND run-gates.sh sources every leg from it
# (no inlined leg command). Exit 0 = clean. Runs as a leg of run-gates.sh itself.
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
check_suite_grant "${0##*/}" "the run-gates canary leg"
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
KIT_REL=$(derive_self_rel "$HERE") || { echo "canary: not inside a git repository"; exit 2; }
# PFX is the install prefix WITH its trailing slash, derived from where this file sits and empty
# at a root install: every fixture and host path below is spelled through it, never through a
# literal prefix (TOOL-aRepatriatedFork-28).
case "$KIT_REL" in */*) PFX="${KIT_REL%/*}/" ;; *) PFX="" ;; esac
ROOT=$(git rev-parse --show-toplevel 2>/dev/null) || { echo "canary: not a git repo"; exit 2; }
cd "$ROOT" || exit 2
# Fixture identity and line endings for every git below, through the environment and not per repo
# (TOOL-aSparedSpawn-9 S1): no spawn, and command scope outranks a node's global autocrlf=true. No
# arm runs status, diff or add on this tree, which is what makes the environment safe here (S5).
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@e GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@e
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.autocrlf GIT_CONFIG_VALUE_0=false
# The resolver, INLINED byte-identically from <prefix>/lib/resolve-python.sh -- this harness SHIPS
# with the kit and <prefix>/lib/ never travels. Enrols itself in the parity population, which is
# grep-derived from the marker below (the aPacedTurnstile build's spec set under `memory/builds/aPacedTurnstile/spec/` S2).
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
_rkd_py=$(resolve_python) || { echo "canary: no usable python, so the sibling kits cannot be resolved"; exit 2; }
LIB_DIR=$(resolve_kit_dir "$_rkd_py" lib resolve-python.sh "$HERE") || exit 2
LIB="${LIB_DIR##*/}"
PYBIN=$(resolve_python) || { echo "canary: no usable python"; exit 2; }
# The health log is the journal's `health` producer (TOOL-dWellOiledMachine-34 S8), so its lines are read
# through the runtime kit's read verb and never by TAB position (§8 F6): `read_health_lines <repo> [args]`
# prints the repo's matching health lines, `read_health_detail` each one's detail.
RT_DIR=$(resolve_kit_dir "$_rkd_py" runtime journal.py "$HERE") || exit 2
read_health_lines() { local r=$1; shift; (cd "$r" && "$PYBIN" "$ROOT/$RT_DIR/journal.py" read --producer health "$@" 2>/dev/null) | tr -d '\r'; }
read_health_detail() { awk -F'\t' '{ for (i = 1; i <= NF; i++) if (index($i, "detail=") == 1) print substr($i, 8) }'; }
fail=0
# the run-gates promotion spec's S11: an EXECUTED assertion count, incremented at each assertion rather
# than written as a literal. A hardcoded count is the recorded failure this leg exists for.
# 132, not 134: arms 1c/1d/1e SKIP on a host with no runnable `timeout -k`, so the floor is the
# skipped-host count. A floor set to the lucky-host figure reds every box without coreutils.
# 324 -> 326, TOOL-dLadderedRemote-2: the two arms of the canary's ladder-refusal pass, counted off the arm.
# 326 -> 347, TOOL-aSparedSpawn-2: the pin arm's runner-set half and section 12's 20. Not 348: arm
# 12c's other-boot half SKIPS on a host with no readable /proc/uptime, so the floor is that count.
# 347 -> 356, TOOL-aSparedSpawn-3: arm 9d's AC7 ledger-row assertion and the eight tail-release
# assertions of 9k to 9m, those behind the `timeout` gate counted on a host without one as well (30 -> 38).
# 356 -> 381, TOOL-aSparedSpawn-12: section 13's 25 held-tier selection assertions, none of them gated.
# RAISED 381 -> 388 by TOOL-aSparedSpawn-16: arm 12a2's two calibrate refusals, arm 9d2's two reuse tails,
# arm 9d3's unmeasured-key line, and arm 9f's two cache-entry assertions, those behind the `timeout` gate
# counted on a host without one as well (38 -> 40). Counted off the arms; this pass runs no suite.
# 326 -> 339, TOOL-aPairedSlots-15: section 11s's nine checks (TOOL-aPairedSlots-1), which left this
# floor where it was, and its four ceiling checks, counted off the arm.
# 388 + 339 -> 401, TOOL-aSparedSpawn-34, the merge of local main: base 326, plus 62 and 13.
# 401 -> 405, TOOL-dRedressedBar-24 S9: arm 9e2's four, outside the `HAVE_TIMEOUT` gate, counted off the arm.
# 405 -> 407, PLAY-dOrderedCharter-50: arm 1a's `enforces` control and arm 1a-owed, neither gated.
# 407 -> 410, PLAY-dOrderedCharter-70 S13: arm 13g's `filled` line and arm 13h's two, neither gated.
# 410 -> 412, TOOL-aNimbleMend-4: arm 1a's `scope_of` control, and arm 1a's `pass_leg` control, which
# TOOL-aNimbleMend-2 added and left uncounted. Neither is gated. Counted by reading; this pass runs no suite.
# 412 -> 438, TOOL-aNimbleMend-5: section 14's twenty-six pass-leg assertions, none of them gated.
# Counted off the section's own `check_pl_value` calls; this pass runs no suite.
# 438 -> 440, TOOL-aNimbleMend-13: arm 14a2's two, a pass leg's `GATE_LEGS` unset behind the shim and
# set once the wrap is taken out of the fixture's adapter. Neither is gated. Counted by reading.
# 440 -> 450, TOOL-aNimbleMend-15: arm 9f's ledger status of a failed retry, behind the `timeout` gate
# and counted on a host without one as well (40 -> 41); arm 14i's six through the freshness preflight;
# and arm 14j's three on a refused key read, counted where no policy kit resolves too. Counted by reading.
# 450 -> 456, TOOL-aMeasuredDrag-12: arm 1m's four, arm 1m2's one and arm 1m3's one, none gated.
# Counted off the arms; this pass runs no suite.
# 456 -> 457, TOOL-dWitnessedBar-12: arm 1a's `tag` control. Not gated. Counted by reading.
# 457 -> 458, TOOL-dWitnessedBar-22: arm 1a's `tests` control. Not gated. Counted by reading.
# 458 -> 459, TOOL-dWitnessedBar-19: arm 1a's `purpose` control. Not gated. Counted by reading.
# 459 -> 460, TOOL-dWitnessedBar-10: arm 1a's `precommit` control. Not gated. Counted by reading.
# 460 -> 461, TOOL-dWitnessedBar-9: arm 1a's `level` control. Not gated. Counted by reading.
# 461 -> 465, TOOL-dWitnessedBar-8: arm 9n's four, behind the `timeout` gate and counted on a host
# without one as well (41 -> 45). Counted by reading; this pass runs no suite.
# 465 -> 468, TOOL-dWitnessedBar-30: arm 3h3r's three, a quarantined leg run outside the verdict. Not
# gated. Counted by reading; this pass runs no suite.
# 468 -> 480, TOOL-dWitnessedBar-29: arm 9e3's twelve, a passing leg's size warning shown, seven through
# the bar and five through the sliced `scan_leg_warnings`. Not gated. Counted by reading; no suite ran.
# 480 -> 490, TOOL-dQuietDisk-5: arm 3h1's ten, nine `check_gm_line` calls and the trace's re-diff
# check. Not gated. Counted by reading; this pass runs no suite.
# 490 -> 497, TOOL-dQuietDisk-37: arm 8's 8f1 to 8f4 and 8g, and arm 3h1's two trace-line checks. Not
# gated. Counted off the new `n=$((n+1))` and `check_gm_line` lines; this pass runs no suite.
# 497 -> 505, TOOL-aWarnedSuite-2 S13: arm 9w's eight, none gated. Counted off the arm; that pass ran no
# suite.
# 505 -> 524, TOOL-aLoweredFloor-6 AC7: arm 15's nineteen, the scope pass over a stub pair in six states, one
# per `check_hv_line` and `check_hv_value` call. Not gated. Counted off the arm; this pass runs no suite.
# 524 -> 526, TOOL-aLoweredFloor-10 AC3: arm 15a's and 15f's reads of the verdict record's `scoped`, one
# `check_hv_value` call each. Counted off the arm; this pass runs no suite.
# 526 -> 530, TOOL-dWellOiledMachine-34 AC8: arm 16's four `check_hv_value` calls, the old health log's
# move. Not gated. Counted off the arm, which a sourced probe of the arm alone ran; this pass runs no suite.
# 526 -> 534, TOOL-dEarlyRed-1: arm 14h2's eight, the pass's shell scan through the adapter, counted
# where no scanner sits beside the kit too. Counted off its `check_pl_value` calls; this pass runs no suite.
# 534 -> 538, TOOL-dEarlyRed-5 AC5: arm 7c's four, the attributed bar reading a verdict the bar at R
# kept. Counted off its two `check_attr_line` calls and two `n=$((n+1))` lines; this pass runs no suite.
# 538 -> 541, TOOL-dEarlyRed-8 AC1: arm 7c's silent-red sub-case, two `check_attr_line` calls and one
# `n=$((n+1))` line. Counted off the sub-case; this pass runs no suite.
# 541 -> 545, TOOL-dEarlyRed-9 AC7: arm 7c's no-run-record case, one `check_attr_line` call and three
# `n=$((n+1))` lines. Counted off the case; this pass runs no suite.
# 545 -> 600, TOOL-dEarlyRed-13: arm 7c's twelve, six `check_attr_line`, five `check_cache_wt` and one
# `n=$((n+1))`; arm 7d's twenty-nine, twenty-eight `check_ad_read` runs, its two two-pass loops unrolled,
# and the prune's `n=$((n+1))`; arm 14h2's fourteen, six `check_pl_value` and four `check_pl_refused` of
# two each, its skip counting 8 + 14 = 22. None gated. Counted by reading; this pass runs no suite.
# MERGED 530 / 600 -> 604 at dWellOiledMachine's reconcile with origin/main 4ee3c0113: both sides' arms. No suite ran.
# 600 -> 619, TOOL-dLeanLanding-3: arm 1a's `exclusive` control pair, one; section 9x's eighteen, AC1's
# three, AC2's three, AC3's three, AC5's six over its two values and AC4's three, which need a live
# ceiling and are counted on a host without one as well. Counted by reading; this pass runs no suite.
# 619 -> 626, TOOL-dLeanLanding-5: block 9e4's seven, TOOL-dLeanLanding-2's top-level `check_hv_value` calls
# over the one-process warn scan, AC3's three and AC4's four. Not gated. Counted by reading at blob 1d91126b;
# this pass runs no suite.
# MERGED 604 / 626 -> 630 at dWellOiledMachine's reconcile with origin/main d840c6fe: both sides' arms over base 600.
# 630 -> 650, TOOL-aCountedHours-37: arm 14h3's nineteen, a commit checked in a copy through `--at`, and arm
# 14j's one, counted where no policy kit resolves too. None gated. The arm, cut from here, ran over a stub child.
# 650 -> 654, TOOL-aCountedHours-37's fix pass: arm 14h3's four, a late red under a newer green, the two copies
# whose owner line is another's or absent, and a copy under the run's own process id. None gated.
# 654 -> 657, TOOL-aCountedHours-37's second fix pass: arm 14h3's three, the fields of the owner line, the killed
# run's copy met under another host name, and a copy of our own whose process lives. None gated.
# 657 -> 664, TOOL-aLeashedReaper-1: arm 9e1's two, a group member no signal ends, its skip counted the same, and
# arm 14h4's five, a pass-leg run that starts no leg and two that end by themselves. None gated. Counted off
# the `check_hv_value` and `check_pl_value` calls; this pass runs no suite.
# 664 -> 668, TOOL-aLeashedReaper-2: arm 14h2's four, the scan over the bar's own files, its skip counting
# 22 + 4 = 26. None gated. Counted off its `check_pl_value` calls; this pass runs no suite.
# 668 -> 674, the build's review fold: arm 14h2's two, a touched path later in a line and inside a longer one,
# its skip counting 26 + 2 = 28, and arm 14h4's four: a bystander, a late runner and an interrupted one, two.
# 674 -> 677, the second review's H1: arm 14h4's three, a runner that has ended gets no signal. None gated.
# 677 -> 679, the third review's M1 and M2: arm 14h4's two, a git dir that is gone and an end at the limit. None gated.
# 679 -> 684, TOOL-dSteadyBar-12: 13b's bytecode assertion, one; section 17's four, its two scope-probe
# checks counted on a host whose `/proc` has no `winpid` as well. Counted by reading; this pass runs no suite.
# 684 -> 686, TOOL-dPlumbTally-2: section 7's `cmpmoved` leg, one `n=$((n+1))` line on the fixture's own
# diff and one `check_attr_line` call. Not gated. Counted by reading; this pass runs no suite.
# 686 -> 691, TOOL-aLapsedWaiver-1: arms 1t-f to 1t-j, one each. None gated. The block, cut from here, ran alone.
# 691 -> 693, TOOL-aLapsedWaiver-1's closing review, M10: arms 1t-k and 1t-l. None gated. The block ran alone.
# 693 -> 697, TOOL-aProppedDoor-1: arms 1t-m to 1t-p, one each. None gated. Counted by reading; this pass runs no suite.
# 697 -> 712, the closing review of dShippedRelease, M8: section 16b's fifteen, its measure step counted where it is skipped as well.
# None gated. The section ran alone.
FLOOR_ASSERTIONS=712
# MERGED 309 / 293 -> 324 at the reconcile with origin/main 290d0d2d5: base 278, plus this branch's 31, plus main's 15.
# NOT RAISED by TOOL-aGraftedHelix-8: its two retry-passed assertions sit inside section 9's
# `HAVE_TIMEOUT` branch, which a host with no runnable `timeout -k` skips, and this is that host's count.
# RAISED 278 -> 309 by TOOL-aGraftedHelix-7: arm 3a's `memory: ` presence check and section 11's
# thirty memory-pause assertions, the FIFO half of 11g counted on a host with no mkfifo as well.
# RAISED 289 -> 293 by TOOL-dThriftyLanding-12: 3i2's env-reader and stamp controls and the two
# component-boundary assertions.
# RAISED 288 -> 289 by TOOL-dThriftyLanding-8: section 3i2's merged-side-branch assertion.
# RAISED 278 -> 288 by TOOL-dThriftyLanding-1: arm 1a's `doc_reads` control and section 3i2's nine
# docs-mode assertions.
# RAISED 273 -> 278 by TOOL-dUnstuckLanding-16: section 7's five new assertions (AC1's attr line and
# stamp, AC2's unbounded stamp, its OWN attr line and absent stamp), while the flipped AC17
# and F1 assertions keep their count. None is host-conditional.
# COUNTED off the section's own calls; this pass runs no suite.
# RAISED 272 -> 273 by the reconcile of origin/main into aRepatriatedFork: that build's one
# `{prefix}` assertion (TOOL-aRepatriatedFork-29, bf7c4ab7, 149 -> 150 on its side) joins the
# dDerivedDocket arms counted below.
# RAISED 149 -> 188 by TOOL-dDerivedDocket-23: the `signature` key-set control and section 7's
# thirty-eight red-attribution assertions, every one counted on a host with no `timeout` as well.
# RAISED 188 -> 205 by TOOL-dDerivedDocket-25: arm 3a's `TMPDIR entries` presence check and the
# sixteen owned-scratch assertions of section 8 (8a-8e), each counted whether it passes, fails or,
# for 8e on a host with no `/proc`, announces its skip.
# RAISED 205 -> 211 by TOOL-dDerivedDocket-24: section 7's six age-and-owner assertions (AC3, AC4,
# AC17), none of them host-conditional.
# RAISED 211 -> 258 by TOOL-dDerivedDocket-26: arm 3a's acquire-line presence check, arm 4h-kill's
# no-retry assertion, and section 9's forty-five honest-verdict assertions, thirty of them behind the
# `timeout` gate and counted on a host without one as well.
# RAISED 258 -> 264 by TOOL-dDerivedDocket-27: section 10's six profile-key assertions, none of them
# host-conditional. COUNTED off the section's own calls; this pass runs no suite.
# RAISED 264 -> 269 by the dDerivedDocket closing diff review's F1: section 7's five assertions over
# three no-signature legs whose text moved inside the age window (three attr lines, one record row,
# one absent stamp), none of them host-conditional.
# RAISED 269 -> 272 by the same review's F5: section 7's two assertions over a TERM placed inside the
# attribution (exit 143 before any summary with the worktree gone; no orphan line), both counted on
# either branch of their liveness check, and the one source scan of this kit's signal traps.
n=0
# THE MANIFEST'S ONE KEY SET (TOOL-dWitnessedBar-12 S4). Arm 1a and `keyset_probe` both take it as an
# argument, so a key cannot be admitted by one and refused by the other, and owed_rows.py reads this
# line. A row key a later unit adds is added here once, with its control pair in arm 1a.
LEG_KEYS="name argv guard impure reads chunk subject ceiling signature doc_reads pack enforces pass_leg scope_of stage tag tests purpose precommit level exclusive"
# The manifest, derived exactly as run-gates.sh derives it: this kit's dir SIBLING. Hardcoding
# `<prefix>/gate-legs.json` here would be a gov spelling in a harness that now ships (S1/S3).
# Normalised through the SAME `cd ... && pwd` chain on both sides: under MSYS `git rev-parse
# --show-toplevel` answers `C:/...` and `pwd` answers `/c/...`, and a strip across the two
# flavours leaves an ABSOLUTE path that resolves to nothing.
KITDIR=$(cd "$(dirname "$0")" && pwd)
ROOTN=$(cd "$ROOT" && pwd)
KITREL=${KITDIR#"$ROOTN"/}
LEGS_FILE="${GATE_LEGS:-$(dirname "$KITREL")/gate-legs.json}"
# ...and then DROPPED, because every scratch bar below inherits this shell's environment and several
# of them clear only the knobs they vary. A bar run over a hand-picked subset of legs exports its
# GATE_LEGS to this leg, and each scratch bar then read that subset, relative to a repository that
# holds none of its scripts: every subset leg exited 127 in place of the four-leg fixture, and the
# arms reading those bars red on a runner that was fine. LEGS_FILE keeps the inherited manifest for
# the arms that grade it; no scratch bar reads it, and one that needs a manifest names its own.
unset GATE_LEGS
# THE MEMORY PAUSE IS OFF for every scratch bar here unless an arm sets it (TOOL-aGraftedHelix-7). The
# shipped table turns it on, and it reads the HOST's memory: on a box above the threshold it narrows
# the pool, and the arms that count concurrent legs through a rendezvous would red for the box rather
# than the runner. Section 11 drives it over fixture readings, setting the knob per bar.
export GATE_MEMPAUSE=0

# 1. manifest well-formed: non-empty list; every leg has a non-empty name, an argv with a launcher
#    AND a script (len >= 2), and argv[0] in the allowed set. An empty name is the runner's
#    drop-sentinel (run-gates.sh skips it), and a launcher-only argv runs `bash </dev/null` = a silent
#    no-op GATE ok — both are green-by-absence shapes this canary exists to forbid.
n=$((n+1))
"$PYBIN" -c '
import json, sys
try:
    legs = json.load(open(sys.argv[1]))
except Exception as e:
    print("canary: %s does not parse: %s" % (sys.argv[1], e)); sys.exit(1)
if not isinstance(legs, list) or not legs:
    print("canary: %s is empty or not a list" % sys.argv[1]); sys.exit(1)
ok = {"bash", "python", "python3", "node"}   # node joined with the workflow-script gates (U6)
bad = [l.get("name", "?") for l in legs
       if not str(l.get("name", "")).strip() or not l.get("argv") or len(l["argv"]) < 2 or l["argv"][0] not in ok]
if bad:
    print("canary: malformed leg(s) (empty name, argv len < 2, or argv[0] not in {bash,python,python3,node}): " + ", ".join(bad)); sys.exit(1)
' "$LEGS_FILE" || fail=1

# 1a. THE MANIFEST KEY SET. Every row carries `name` and `argv`, may carry `guard`, `reads` or the
#     legacy `impure` and the other pinned keys, and carries nothing else. A mistyped `impure` — `impur`, `Impure`, `inpure` — is otherwise
#     silent: the reuse path reads the key it knows, finds nothing, and treats a leg whose verdict
#     depends on a remote as reusable on a byte-identical tree. The typo is the whole failure
#     mode, so the pin is on the SET rather than on any one key.
#
#     A SCHEMA ARM, which is why it ships. It asserts a shape true of any manifest in any tree and
#     names no leg of this repo's corpus; the gov-only harness next door holds the arms that do.
#     It reads LEGS_FILE — the derived path — so it grades whatever manifest the tree it runs in
#     actually has, and hardcoding `<prefix>/gate-legs.json` in a harness that ships is the
#     pin-copied-from-another-corpus class this kit refuses by name.
#
#     ITS CONTROL IS A MANIFEST WITH NO `impure` ANYWHERE, WHICH MUST PASS. The key is optional
#     and, until a deployer unit teaches govkit to carry it, gov-only: an adopting tree's emitted
#     manifest cannot contain one. An arm that reds on its ABSENCE is an arm that reds in every
#     adopting tree on arrival, which is the same defect one level up from the one it guards.
n=$((n+1))
"$PYBIN" -c '
import json, sys
keys = set(sys.argv[2].split())   # LEG_KEYS, the one key set
try:
    legs = json.load(open(sys.argv[1]))
except Exception as e:
    print("canary: %s does not parse: %s" % (sys.argv[1], e)); sys.exit(1)
stray = []
for l in legs:
    if not isinstance(l, dict):
        print("canary: a leg row is not an object"); sys.exit(1)
    for k in l:
        if k not in keys:
            stray.append("%s -> %s" % (l.get("name", "?"), k))
if stray:
    print("canary: leg row(s) carry a key outside the pinned set LEG_KEYS %s: %s"
          % (sorted(keys), ", ".join(stray)))
    print("canary: a near-miss spelling of `impure` is exactly what this pin exists to catch —")
    print("canary: the reuse path would find no declaration and reuse a leg that reads a remote.")
    sys.exit(1)
' "$LEGS_FILE" "$LEG_KEYS" || fail=1

# ---- 1c. THE PER-LEG CEILING'S BOUND IS A CLOCK, NOT A MESSAGE. TOOL-aBoundedCeiling-1 AC1/AC2.
#     The message was always the correct half of memory/gotchas/bounded-through-a-pipe-is-unbounded.md,
#     so an arm asserting "timed out after Ns" is satisfied by the broken code. This one measures
#     ELAPSED TIME against a control, which is the only instrument that can see the defect.
#
#     IT GRADES THE CONSTRUCT, NOT THE BAR. A whole-bar timing assertion is a fact about the node:
#     measured on node `a` while writing this, a bar carrying ONE trivial leg exceeded 120 s under
#     ambient load, which would make any absolute bar-level bound flaky in exactly the way that
#     drives people to delete arms.
#
#     THE WINDOW IS DECIDED BY A MEASUREMENT. The CORRECT construct was measured at 12 s under heavy
#     load against a 2 s bound -- that is kill-path and scheduling overhead, and it does NOT shrink
#     when the sleeper does. So the valid window is (12, sleeper): a 30 s sleeper against a 20 s
#     allowance. An earlier revision of this arm used a 10 s sleeper and a 6 s allowance, which is an
#     EMPTY window and would have redded correct code on the node that produced the 12 s.
#
#     WHAT IT DOES NOT CHECK: that run-gates.sh USES this construct. Arm 1d does that, by source.
# HOISTED: the same probe the timing arms further down use. RUN, never `command -v`.
# THE BOUND IS 10 s AND IT IS NOT A TIMEOUT, IT IS A CAPABILITY PROBE. `true` returns instantly, so
# the only thing a bound can add here is a FALSE NEGATIVE: at the shipped `1` it was process-creation
# latency that tripped it, not a missing binary. MEASURED node `a` 2026-08-28, `timeout -k 1s 1 true`
# 0/40 failures quiet and 7/40 under eight concurrent spawn loops, while `timeout -k 1s 10 true` was
# 0/40 under that same load. That 17% is the whole of the run-gates canary's flakiness: the suite
# probes once while the box is quiet, the runner probes again under a full bar, they disagree, and an
# arm then blames `GATE_JOBS` or the clamp for a binary that was there the entire time. Raising the
# bound costs nothing -- it is only ever reached if `timeout` genuinely hangs. TOOL-aSiftedFork-7.
HAVE_TIMEOUT=0; timeout -k 1s 10 true >/dev/null 2>&1 && HAVE_TIMEOUT=1
# COUNTED EITHER WAY, hoisted above the host check for the reason arm 4h states in its own skip:
# FLOOR_ASSERTIONS grades whether this SUITE still carries its arms, not whether this BOX could run
# them, and the SKIP below is what reports the host. Left inside the else branch these six vanished
# on a host with no runnable `timeout` and the executed total fell to 128 against a floor of 132 --
# the box redding the bar, which is the exact thing that skip exists to prevent. An arm added to
# that branch owes its increment HERE, where it cannot be lost with the host.
n=$((n+1))   # 1c        the construct bounds a grandchild
n=$((n+1))   # 1d        the runner uses that construct, by source
n=$((n+1))   # 1e        the runner applies a leg's declared ceiling
n=$((n+1))   # 1e-ctl    an identical leg with NO ceiling is not reported timed out
n=$((n+1))   # 1e-report an unbounded leg is counted, never refused
n=$((n+1))   # 1e-scope  the negative search selected the population it claims to
if [ "$HAVE_TIMEOUT" != 1 ]; then
  # A SKIP THAT ANNOUNCES ITSELF. Asserting a timeout on a host that has none reds an adopter's bar
  # for a property of their box, which is what the sibling arms below already refuse to do.
  echo "canary: SKIP arms 1c/1d/1e — this host has no runnable 'timeout -k', so the bound they grade cannot be exercised here. 1e is INSIDE this gate: with CEILINGS_LIVE=0 the runner deliberately runs every leg unbounded, so its fixture leg would finish and the arm would red for a property of the box"
else
_cw=$(mktemp -d)
_t0=$(date +%s)
timeout -k 5s 2 bash -c 'sleep 30 & exit 0' </dev/null >"$_cw/grandchild.raw" 2>&1
_t1=$(date +%s)
_took=$(( _t1 - _t0 ))
# The control: the SAME command through a command substitution, which is the form that does not
# bound the clock. Without it a green here could mean "this box is fast", not "the form is right".
_t2=$(date +%s)
_ctl=$(timeout -k 5s 2 bash -c 'sleep 30 & exit 0' 2>&1)
_t3=$(date +%s)
_ctltook=$(( _t3 - _t2 ))
if [ "$_took" -gt 20 ]; then
  echo "canary: a file-captured 2s timeout over a backgrounded grandchild took ${_took}s — the bound"
  echo "canary: is on the verdict and not on the clock, which is bounded-through-a-pipe-is-unbounded."
  fail=1
elif [ "$_ctltook" -le 20 ]; then
  echo "canary: the CONTROL returned in ${_ctltook}s, so this host does not reproduce the pipe defect"
  echo "canary: and the arm above proved nothing. Not a pass: a control that cannot fail is the"
  echo "canary: vacuous-selector class, and this arm is reported UNPROVEN rather than green."
  fail=1
fi
rm -rf "$_cw"

# ---- 1d. THE RUNNER USES THAT CONSTRUCT. Scoped to CODE LINES: a whole-file grep reds on the
#     comments documenting the fix, which is absence-assertion-over-whole-file-text happening inside
#     the guard. TOOL-aBoundedCeiling-1.
if grep -nE '^[[:space:]]*[^#]*=\$\(timeout ' "$KITDIR/run-gates.sh" >/dev/null 2>&1; then
  echo "canary: run-gates.sh captures a timeout through a command substitution on a code line —"
  echo "canary: that bounds the verdict and not the clock. Redirect to a file and read the file."
  grep -nE '^[[:space:]]*[^#]*=\$\(timeout ' "$KITDIR/run-gates.sh" | sed 's/^/    /'
  fail=1
fi

# ---- 1e. THE RUNNER ACTUALLY APPLIES A LEG'S CEILING. spec-1 AC1/AC3.
#     Arms 1c and 1d grade the CONSTRUCT and the SOURCE. Neither invokes the runner, so deleting the
#     `timeout` wrapper from runleg() leaves both of them green and every leg unbounded -- 1c runs its
#     own literal in this process, and 1d is a negative search that matches nothing when there is no
#     timeout at all. This build's closing review staged exactly that deletion and watched the bar
#     stay green. So this arm drives the REAL runner over a fixture manifest.
#
#     ELAPSED IS NOT ASSERTED HERE, deliberately, and the reason is measured: on the node that wrote
#     this, a bar carrying ONE trivial leg exceeded 120 s under ambient load, so a wall-clock bound
#     around the whole runner is a fact about the box. What IS asserted is the VERDICT plus the
#     control -- an identical leg with NO ceiling is not reported as timed out -- which is what
#     distinguishes "the runner bounds legs" from "this leg happened to fail".
_cd=$(mktemp -d)
printf '#!/usr/bin/env bash\nsleep 45\n' > "$_cd/slow.sh"
"$PYBIN" - "$_cd" <<'CEILPY'
import json, sys, io
d = sys.argv[1]
bounded = [{"name": "slow bounded", "argv": ["bash", d + "/slow.sh"], "subject": "repo", "ceiling": 2},
           {"name": "quick", "argv": ["bash", "-c", "true"], "subject": "repo", "ceiling": 60}]
unbounded = [{"name": "slow bounded", "argv": ["bash", d + "/slow.sh"], "subject": "repo"},
             {"name": "quick", "argv": ["bash", "-c", "true"], "subject": "repo", "ceiling": 60}]
io.open(d + "/bounded.json", "w", encoding="utf-8", newline="\n").write(json.dumps(bounded, indent=2) + "\n")
io.open(d + "/unbounded.json", "w", encoding="utf-8", newline="\n").write(json.dumps(unbounded, indent=2) + "\n")
CEILPY
# A SCRATCH REPO, cwd and all. $KITDIR/run-gates.sh is absolute and GATE_LEGS is explicit, so
# nothing else moves; the runner's git dir and the turnstile beacon both follow cwd.
_cr=$(mktemp -d); ( cd "$_cr" && git init -q --template= . && git commit -q --allow-empty -m base ) >/dev/null 2>&1
_bout=$(cd "$_cr" && GATE_LEGS="$_cd/bounded.json" GATE_FULL=1 bash "$KITDIR/run-gates.sh" 2>&1)
case "$_bout" in
  *"GATE FAIL  slow bounded"*"timed out after 2s"*) ;;
  *) echo "canary: a leg declaring \"ceiling\": 2 over a 45s command was not reported as timed out —"
     echo "canary: the runner is not applying per-leg ceilings. Got:"
     printf '%s\n' "$_bout" | grep -E 'GATE (ok|FAIL|skip)' | sed 's/^/    /'
     fail=1 ;;
esac
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fail:-0}" = 0 ] && echo "PASS ($n assertions)" || echo "FAIL ($n assertions)"; [ "${fail:-0}" = 0 ] && exit 0; exit 1; fi

# 1e-control: the SAME leg with NO ceiling must NOT be reported as timed out. Without this, an arm
#     that reds every long leg for any reason would read as proof that ceilings work.
_uout=$(cd "$_cr" && GATE_LEGS="$_cd/unbounded.json" GATE_FULL=1 bash "$KITDIR/run-gates.sh" 2>&1)
case "$_uout" in
  *"timed out after"*) echo "canary: a leg declaring NO ceiling was reported as timed out, so the arm above"
                       echo "canary: does not discriminate and proves nothing about the ceiling."
                       fail=1 ;;
esac

# 1e-report: an unbounded leg is COUNTED and never refused. spec-1 S6 -- the runner cannot tell a
#     forgotten gov leg from an adopter leg it has no business bounding, so a mixed manifest RUNS.
case "$_uout" in
  *"declare no ceiling and run unbounded"*) ;;
  *) echo "canary: a manifest with an unbounded leg printed no unbounded count, so a manifest quietly"
     echo "canary: losing its bounds is invisible on every run"; fail=1 ;;
esac
rm -rf "$_cd" "$_cr"
fi   # ---- end the HAVE_TIMEOUT gate on arms 1c/1d/1e ----------------------------------------------

# ---- 1m. THE BAR HANDS ITS OWN RESOLUTION TO ITS LEGS, AND ONLY ITS OWN. TOOL-aMeasuredDrag-11 ----
#     A scratch bar, as 1e drives one, inherits a sentinel memo that matches this shell's GOV_PYTHON
#     and PATH and names a launcher that does not exist. Its one leg records the memo it sees and the
#     launcher the runner's own resolver block prints. The leg must see a memo naming a real launcher,
#     and resolve that launcher. Staged red by deleting the runner's `unset GATE_RESOLVED_PY`: the
#     bar then takes the sentinel as PYBIN and the leg never runs.
#     A HIT, NOT A RE-PROBE (TOOL-aMeasuredDrag-12): the bar runs with GOV_PYTHON set to a counting
#     wrapper, which appends a line to the file RG1M_COUNT names and execs this suite's interpreter, so
#     the runner's PYBIN is that wrapper. The leg resolves once with its inherited memo and RG1M_COUNT
#     naming a hit counter, which must stay empty, then once with no memo and RG1M_COUNT naming a miss
#     counter, which must fill: the control that proves the counter moves. Staged red by swapping the
#     GOV_PYTHON and PATH fields of the export, or by replacing PY_MM with an empty string: the memo
#     then misses and the hit counter fills. WHAT THIS DOES NOT CHECK: that the export follows the
#     toolchain digest, which arm 1m3 holds, or a non-absolute PYBIN, which arm 1m2 drives.
_md=$(mktemp -d)
sed -n '/^# >>> resolve_python/,/^# <<< resolve_python/p' "$KITDIR/run-gates.sh" > "$_md/block.sh"
_mexe=$("$PYBIN" -I -c 'import sys; print(sys.executable.replace(chr(92), "/"))'); _mexe=${_mexe%$'\r'}
printf -v _mq '%q' "$_mexe"
printf '%s\n' '#!/usr/bin/env bash' '[ -z "${RG1M_COUNT:-}" ] || echo spawn >> "$RG1M_COUNT"' \
  "exec $_mq \"\$@\"" > "$_md/py"
chmod +x "$_md/py"
printf '%s\n' '#!/usr/bin/env bash' 'd=$(cd "${0%/*}" && pwd); . "$d/block.sh"' \
  'printf "%s" "${GATE_RESOLVED_PY-UNSET}" > "$d/memo"' \
  'export RG1M_COUNT="$d/hits"; resolve_python > "$d/launcher" 2>&1' \
  '(unset GATE_RESOLVED_PY; export RG1M_COUNT="$d/misses"; resolve_python >/dev/null 2>&1)' > "$_md/leg.sh"
"$PYBIN" - "$_md" <<'MEMOPY'
import io, json, sys
d = sys.argv[1]
legs = [{"name": "memo leg", "argv": ["bash", d + "/leg.sh"], "subject": "repo", "ceiling": 60}]
io.open(d + "/legs.json", "w", encoding="utf-8", newline="\n").write(json.dumps(legs, indent=2) + "\n")
MEMOPY
_mr=$(mktemp -d); ( cd "$_mr" && git init -q --template= . && git commit -q --allow-empty -m base ) >/dev/null 2>&1
_msent=$'3.99\n/no/such/sentinel\n'"$_md/py"$'\n'"$PATH"
(cd "$_mr" && GOV_PYTHON="$_md/py" GATE_RESOLVED_PY="$_msent" GATE_LEGS="$_md/legs.json" GATE_FULL=1 bash "$KITDIR/run-gates.sh" >/dev/null 2>&1)
if [ -f "$_md/memo" ]; then _mmemo=$(<"$_md/memo"); else _mmemo="NO LEG RAN"; fi
if [ -f "$_md/launcher" ]; then _mlaunch=$(<"$_md/launcher"); else _mlaunch=""; fi
_mml=${_mmemo#*$'\n'}; _mml=${_mml%%$'\n'*}
n=$((n+1))
case "$_mmemo" in
  *sentinel*|UNSET|"NO LEG RAN") echo "canary: 1m the leg saw '$(head -c 80 <<<"$_mmemo")', not the bar's own memo"; fail=1 ;;
esac
n=$((n+1))
{ [ -n "$_mml" ] && [ "$_mlaunch" = "$_mml" ] && "$_mlaunch" -c 'pass' >/dev/null 2>&1; } \
  || { echo "canary: 1m the leg resolved '$_mlaunch', not the runnable launcher its memo names ('$_mml')"; fail=1; }
n=$((n+1))
[ ! -s "$_md/hits" ] || { echo "canary: 1m the leg's resolver spawned its launcher $(wc -l < "$_md/hits") time(s) with the bar's memo in hand: a re-probe, not a hit"; fail=1; }
n=$((n+1))
[ -s "$_md/misses" ] || { echo "canary: 1m the leg's resolver with no memo never spawned the counting wrapper, so an empty hit counter proves nothing"; fail=1; }
rm -rf "$_md" "$_mr"

# ---- 1m2. ONLY AN ABSOLUTE PYBIN IS EXPORTED. TOOL-aMeasuredDrag-12 ---------------------------------
#     The runner's lines from `PY_MM=""` to the next column-0 `esac`, sourced five times: an absolute,
#     two drive-letter and a relative and a bare-name PYBIN. The first three export a memo whose line 2
#     is that PYBIN, the last two leave GATE_RESOLVED_PY unset. The three absolute cases are the
#     control: an empty extraction exports nothing and fails them. Staged red by dropping the `case`,
#     so the export is unconditional. WHAT THIS DOES NOT CHECK: where the lines sit, which arm 1m3 holds.
_m2=$(mktemp -d)
sed -n '/^PY_MM=""/,/^esac/p' "$KITDIR/run-gates.sh" > "$_m2/export.sh"
printf '%s\n' '. "$1"' 'if [ "${GATE_RESOLVED_PY+set}" = set ]; then l=${GATE_RESOLVED_PY#*$'"'\\n'"'}; printf "%s" "${l%%$'"'\\n'"'*}"; else printf UNSET; fi' > "$_m2/read.sh"
_m2bad=""
for _m2p in '/abs/py' 'C:/abs/py' 'C:\abs\py' 'rel/py' 'py'; do
  _m2got=$(unset GATE_RESOLVED_PY; PY_ID='3.15.0' PYBIN="$_m2p" bash "$_m2/read.sh" "$_m2/export.sh")
  case $_m2p in /*|C:*) _m2want=$_m2p ;; *) _m2want=UNSET ;; esac
  [ "$_m2got" = "$_m2want" ] || _m2bad="$_m2bad $_m2p->$_m2got"
done
n=$((n+1))
[ -z "$_m2bad" ] || { echo "canary: 1m2 the runner's export read wrong for:$_m2bad"; fail=1; }
rm -rf "$_m2"

# ---- 1m3. THE MEMO IS EXPORTED AFTER THE TOOLCHAIN DIGEST. TOOL-aMeasuredDrag-12 --------------------
#     Four lines of the runner, in this order: the unset of an inherited memo, the PYBIN resolution,
#     the digest's close and the export. Staged red by moving the export above the digest, or by a
#     `case` that hides the export from the pattern. WHAT THIS DOES NOT CHECK: what the export holds.
_m3=""
while IFS= read -r _m3l; do
  case $_m3l in
    'unset GATE_RESOLVED_PY'*) _m3="$_m3 unset" ;;
    'PYBIN=$(resolve_python)'*) _m3="$_m3 PYBIN" ;;
    ') && REUSE_DIGEST='*) _m3="$_m3 digest" ;;
    *'export GATE_RESOLVED_PY'*) _m3="$_m3 export" ;;
  esac
done < <(grep -E '^unset GATE_RESOLVED_PY|^PYBIN=\$\(resolve_python\)|^\) && REUSE_DIGEST=|^[^#]*export GATE_RESOLVED_PY' "$KITDIR/run-gates.sh")
n=$((n+1))
[ "$_m3" = " unset PYBIN digest export" ] || { echo "canary: 1m3 the runner's memo lines read '$_m3', not the unset, PYBIN, digest and export in that order"; fail=1; }

# ---- 1r. THE REGEN VERB READS THE DECLARED OUTPUTS. TOOL-aPrimedIndex-2 ----------------------------
#     A scratch repo holding one fixture kit at THIS kit's tool root, whose tracked descriptor declares
#     one staged output; its check exits the code written in its `rc` file and its write writes 0
#     there. The verb, from inside the scratch repo: --check exits 1 with a STALE line on rc 1 and
#     writes nothing, --write makes it fresh and names the moved file, and a row carrying `write`
#     alone is refused with exit 2 naming its descriptor. The kit sits at the tool root inside the
#     scratch repo, because the verb reads the descriptors there.
#     Staged red by making `build_items` skip a partial row instead of refusing it: 1r-c fails.
_rr=$(mktemp -d)
mkdir -p "$_rr/${PFX}fake"
printf '%s\n' '#!/usr/bin/env bash' 'here=$(cd "$(dirname "$0")" && pwd)' \
  '[ "${1:-}" = --write ] && { printf 0 > "$here/rc"; exit 0; }' 'exit "$(cat "$here/rc")"' > "$_rr/${PFX}fake/gen.sh"
printf '%s\n' 'id = "fake"' '' '[[generated]]' 'path = "out.txt"' 'generator = "gen.sh"' 'why = "a fixture output"' \
  'write = ["bash", "{kit}/gen.sh", "--write"]' 'check = ["bash", "{kit}/gen.sh", "--check"]' 'stage = 1' > "$_rr/${PFX}fake/kit.toml"
printf 1 > "$_rr/${PFX}fake/rc"
( cd "$_rr" && git init -q . && git add "${PFX}fake/kit.toml" "${PFX}fake/gen.sh" "${PFX}fake/rc" && git commit -q -m base ) >/dev/null 2>&1
_rv_out=$(cd "$_rr" && "$PYBIN" "$KITDIR/regen.py" --check 2>&1); _rv_rc=$?
n=$((n+1))
case "$_rv_rc:$_rv_out" in
  1:*"regen: STALE · stage 1 · fake"*"regen: 1 declared · 0 fresh · 1 stale"*) ;;
  *) echo "canary: 1r-a a staged output whose check exits 1 did not read STALE with exit 1 (rc $_rv_rc)"; fail=1 ;;
esac
n=$((n+1))
[ -z "$(cd "$_rr" && git status --porcelain)" ] || { echo "canary: 1r-a --check wrote into the tree it checked"; fail=1; }
_rw_out=$(cd "$_rr" && "$PYBIN" "$KITDIR/regen.py" --write 2>&1); _rw_rc=$?
_rc_out=$(cd "$_rr" && "$PYBIN" "$KITDIR/regen.py" --check 2>&1); _rc_rc=$?
n=$((n+1))
case "$_rw_rc:$_rc_rc:$_rw_out" in
  0:0:*"moved: ${PFX}fake/rc"*) ;;
  *) echo "canary: 1r-b --write did not make the output fresh and name the file it moved (write rc $_rw_rc, check rc $_rc_rc)"; fail=1 ;;
esac
printf '%s\n' 'id = "fake"' '' '[[generated]]' 'path = "out.txt"' 'generator = "gen.sh"' 'why = "a fixture output"' \
  'write = ["bash", "{kit}/gen.sh", "--write"]' > "$_rr/${PFX}fake/kit.toml"
( cd "$_rr" && git commit -q -am partial ) >/dev/null 2>&1
_rl_out=$(cd "$_rr" && "$PYBIN" "$KITDIR/regen.py" --list 2>&1); _rl_rc=$?
n=$((n+1))
case "$_rl_rc:$_rl_out" in
  2:*"REFUSED"*"${PFX}fake/kit.toml"*"all three or none"*) ;;
  *) echo "canary: 1r-c a [[generated]] row carrying write alone was not refused with exit 2 naming its descriptor (rc $_rl_rc)"; fail=1 ;;
esac
rm -rf "$_rr"

# ---- 1s. EVERY BAR PROVES THE DECLARED OUTPUTS FRESH BEFORE IT QUEUES. TOOL-aPrimedIndex-3 --------
#     The REAL runner over a one-leg manifest, in a scratch repo holding 1r's fixture kit: a stale check
#     refuses with exit 2 before any queue or leg line, a fresh one prints the verb's count line and
#     runs the leg, GATE_REGEN_CHECK=0 skips with a line naming the knob, --print-profile pays for no
#     check, and a tree with no descriptor at the tool root says so and runs.
#     Staged red by deleting the preflight block from the runner: 1s-a and 1s-c fail.
_rr=$(mktemp -d)
mkdir -p "$_rr/${PFX}fake"
printf '%s\n' '[{"name": "quick", "argv": ["bash", "-c", "true"], "subject": "repo", "ceiling": 60}]' > "$_rr/legs.json"
printf '%s\n' '#!/usr/bin/env bash' 'here=$(cd "$(dirname "$0")" && pwd)' \
  '[ "${1:-}" = --write ] && { printf 0 > "$here/rc"; exit 0; }' 'exit "$(cat "$here/rc")"' > "$_rr/${PFX}fake/gen.sh"
printf '%s\n' 'id = "fake"' '' '[[generated]]' 'path = "out.txt"' 'generator = "gen.sh"' 'why = "a fixture output"' \
  'write = ["bash", "{kit}/gen.sh", "--write"]' 'check = ["bash", "{kit}/gen.sh", "--check"]' 'stage = 1' > "$_rr/${PFX}fake/kit.toml"
printf 1 > "$_rr/${PFX}fake/rc"
( cd "$_rr" && git init -q . && git add "${PFX}fake/kit.toml" "${PFX}fake/gen.sh" && git commit -q -m base ) >/dev/null 2>&1
run_regen_bar() { ( cd "$_rr" && env GATE_FULL=1 GATE_BASE= GATE_REUSE= GATE_LEGS="$_rr/legs.json" "$@" bash "$KITDIR/run-gates.sh" 2>&1 ); }
_rs_out=$(run_regen_bar); _rs_rc=$?
n=$((n+1))
case "$_rs_rc:$_rs_out" in
  2:*"regen: STALE"*"run-gates: REFUSED"*"run-gates.sh --regen"*) ;;
  *) echo "canary: 1s-a a staged output whose check exits 1 did not refuse the bar with exit 2 and the --regen remedy (rc $_rs_rc)"; fail=1 ;;
esac
n=$((n+1))
case "$_rs_out" in
  *"gate queue:"*|*"GATE ok"*|*"GATE FAIL"*) echo "canary: 1s-a the refused bar reached the queue or a leg, so the preflight is not ahead of them"; fail=1 ;;
esac
printf 0 > "$_rr/${PFX}fake/rc"
_rf_out=$(run_regen_bar); _rf_rc=$?
n=$((n+1))
case "$_rf_rc:$_rf_out" in
  0:*"regen: 1 declared · 1 fresh · 0 stale"*"GATE ok    quick"*) ;;
  *) echo "canary: 1s-b a fresh staged output did not print its count line and run the leg (rc $_rf_rc)"; fail=1 ;;
esac
printf 1 > "$_rr/${PFX}fake/rc"
_rk_out=$(run_regen_bar GATE_REGEN_CHECK=0); _rk_rc=$?
n=$((n+1))
case "$_rk_rc:$_rk_out" in
  0:*"NOT checked"*"GATE_REGEN_CHECK=0"*"GATE ok    quick"*) ;;
  *) echo "canary: 1s-c GATE_REGEN_CHECK=0 over a stale output did not skip with a line naming the knob and run the leg (rc $_rk_rc)"; fail=1 ;;
esac
_rp_out=$(cd "$_rr" && bash "$KITDIR/run-gates.sh" --print-profile 2>&1)
n=$((n+1))
case "$_rp_out" in
  *"regen:"*) echo "canary: 1s-d --print-profile ran the generated-output check, which it must not pay for"; fail=1 ;;
esac
( cd "$_rr" && git rm -q -r --cached "${PFX}fake" && rm -rf "${PFX}fake" ) >/dev/null 2>&1
_re_out=$(run_regen_bar); _re_rc=$?
n=$((n+1))
case "$_re_rc:$_re_out" in
  0:*"generated outputs — no kit descriptor under"*"GATE ok    quick"*) ;;
  *) echo "canary: 1s-e a tree with no kit descriptor did not announce the empty set and run the leg (rc $_re_rc)"; fail=1 ;;
esac
rm -rf "$_rr"

# ---- 1t. THE VERB'S REVIEW REPAIRS. TOOL-aPrimedIndex-7 --------------------------------------------
#     A scratch repo of fixture kits at THIS kit's tool root, each declaring one staged output whose
#     write and check are inline `bash -c` bodies. 1t-a: a check whose child outlives the bound returns
#     at the bound, because no pipe waits on it. 1t-b: a stage-1 write that exits 1 while its check is
#     fresh is `declined` and stage 2 runs. 1t-c: with its check failing too, `--write` stops after
#     stage 1. 1t-d: the runner hands `--regen-list`, `--regen` and `--regen-check` to the verb before
#     any bar machinery. 1t-e: a check naming a script that is not in the tree is a refused
#     declaration, and the runner says so rather than naming `--regen`.
#     Staged red one break per arm in the verb: the pipe restored, the declined branch dropped, the stop
#     dropped, the hand-over moved below the bar setup, the operand check dropped.
_rt=$(mktemp -d)
mkdir -p "$_rt/${PFX}slow" "$_rt/${PFX}one" "$_rt/${PFX}two"
printf '%s\n' '[{"name": "quick", "argv": ["bash", "-c", "true"], "subject": "repo", "ceiling": 60}]' > "$_rt/legs.json"
printf '%s\n' 'id = "slow"' '[[generated]]' 'path = "s"' 'generator = "g"' 'why = "a check that outlives its bound"' \
  'write = ["bash", "-c", "exit 0"]' 'check = ["bash", "-c", "sleep 8 & wait"]' 'stage = 1' > "$_rt/${PFX}slow/kit.toml"
( cd "$_rt" && git init -q . && git add "${PFX}slow/kit.toml" && git commit -q -m slow ) >/dev/null 2>&1
# The verdict's OWN seconds are read, not the verb's wall clock: an interpreter start costs seconds on
# a loaded Windows node, and the pipe version measured 8 s here, the length of the sleep.
_ra_out=$(cd "$_rt" && GATE_REGEN_BOUND=2 "$PYBIN" "$KITDIR/regen.py" --check 2>&1); _ra_rc=$?
_ra_sec=$(printf '%s\n' "$_ra_out" | sed -n 's/.*(timed out, \([0-9][0-9]*\)s).*/\1/p' | head -n 1)
n=$((n+1))
case "$_ra_rc:$_ra_out" in
  1:*"timed out"*) [ -n "$_ra_sec" ] && [ "$_ra_sec" -le 5 ] || { echo "canary: 1t-a a check outliving GATE_REGEN_BOUND=2 took ${_ra_sec:-an unread number of }s to time out, so the bound does not hold the wall clock"; fail=1; } ;;
  *) echo "canary: 1t-a a check outliving its bound did not read timed out (rc $_ra_rc)"; fail=1 ;;
esac
( cd "$_rt" && git rm -q -r "${PFX}slow" && git commit -q -m "no slow" ) >/dev/null 2>&1
printf '%s\n' 'id = "one"' '[[generated]]' 'path = "o"' 'generator = "g"' 'why = "a stage-1 write that declines"' \
  'write = ["bash", "-c", "exit 1"]' 'check = ["bash", "-c", "exit 0"]' 'stage = 1' > "$_rt/${PFX}one/kit.toml"
printf '%s\n' 'id = "two"' '[[generated]]' 'path = "t"' 'generator = "g"' 'why = "a stage-2 write leaving a marker"' \
  'write = ["bash", "-c", "touch marker"]' 'check = ["bash", "-c", "exit 0"]' 'stage = 2' > "$_rt/${PFX}two/kit.toml"
( cd "$_rt" && git add "${PFX}one/kit.toml" "${PFX}two/kit.toml" && git commit -q -m stages ) >/dev/null 2>&1
_rb_out=$(cd "$_rt" && "$PYBIN" "$KITDIR/regen.py" --write 2>&1); _rb_rc=$?
n=$((n+1))
case "$_rb_rc:$_rb_out" in
  0:*"regen: declined · stage 1 · one"*) [ -f "$_rt/marker" ] || { echo "canary: 1t-b a declined stage-1 write stopped stage 2"; fail=1; } ;;
  *) echo "canary: 1t-b a stage-1 write exiting 1 over a fresh check was not declined, or the verb failed (rc $_rb_rc)"; fail=1 ;;
esac
rm -f "$_rt/marker"
sed -i 's/^check = \["bash", "-c", "exit 0"\]$/check = ["bash", "-c", "exit 1"]/' "$_rt/${PFX}one/kit.toml"
( cd "$_rt" && git commit -q -am "one fails" ) >/dev/null 2>&1
_rc_out=$(cd "$_rt" && "$PYBIN" "$KITDIR/regen.py" --write 2>&1); _rc_rc=$?
n=$((n+1))
case "$_rc_rc:$_rc_out" in
  1:*"regen: FAILED · stage 1 · one"*"stopped after stage 1"*) [ ! -f "$_rt/marker" ] || { echo "canary: 1t-c a stage ran after a failed write"; fail=1; } ;;
  *) echo "canary: 1t-c a failed stage-1 write did not stop the verb with exit 1 (rc $_rc_rc)"; fail=1 ;;
esac
sed -i 's/^check = \["bash", "-c", "exit 1"\]$/check = ["bash", "-c", "exit 0"]/' "$_rt/${PFX}one/kit.toml"
( cd "$_rt" && git commit -q -am "one fresh" ) >/dev/null 2>&1
_rd_list=$(cd "$_rt" && bash "$KITDIR/run-gates.sh" --regen-list 2>&1)
_rd_want=$(cd "$_rt" && "$PYBIN" "$KITDIR/regen.py" --list 2>&1)
_rd_w=$(cd "$_rt" && bash "$KITDIR/run-gates.sh" --regen 2>&1); _rd_wrc=$?
_rd_c=$(cd "$_rt" && bash "$KITDIR/run-gates.sh" --regen-check 2>&1); _rd_crc=$?
n=$((n+1))
if [ "$_rd_list" != "$_rd_want" ] || [ "$_rd_wrc" != 0 ] || [ "$_rd_crc" != 0 ]; then
  echo "canary: 1t-d the runner's --regen-list, --regen or --regen-check did not hand over to the verb (write rc $_rd_wrc, check rc $_rd_crc)"; fail=1
fi
n=$((n+1))
case "$_rd_w$_rd_c" in
  *"gate queue:"*|*"gate profile:"*) echo "canary: 1t-d a --regen verb reached the bar's setup"; fail=1 ;;
esac
mkdir -p "$_rt/${PFX}three"
printf '%s\n' 'id = "three"' '[[generated]]' 'path = "h"' 'generator = "g"' 'why = "a check naming a missing script"' \
  'write = ["bash", "-c", "exit 0"]' 'check = ["bash", "{kit}/gone.sh"]' 'stage = 1' > "$_rt/${PFX}three/kit.toml"
( cd "$_rt" && git add "${PFX}three/kit.toml" && git commit -q -m three ) >/dev/null 2>&1
_re_out=$(cd "$_rt" && "$PYBIN" "$KITDIR/regen.py" --list 2>&1); _re_rc=$?
_re_bar=$(cd "$_rt" && env GATE_FULL=1 GATE_BASE= GATE_REUSE= GATE_LEGS="$_rt/legs.json" bash "$KITDIR/run-gates.sh" 2>&1); _re_brc=$?
n=$((n+1))
case "$_re_rc:$_re_out" in
  2:*"${PFX}three/gone.sh"*"not in this tree"*) ;;
  *) echo "canary: 1t-e a check naming a missing script was not refused with exit 2 naming it (rc $_re_rc)"; fail=1 ;;
esac
n=$((n+1))
case "$_re_brc:$_re_bar" in
  2:*"declaration refused"*) case "$_re_bar" in *"regenerate every one"*) echo "canary: 1t-e the runner named --regen for a refused declaration"; fail=1 ;; esac ;;
  *) echo "canary: 1t-e the runner did not refuse a refused declaration with its own line (rc $_re_brc)"; fail=1 ;;
esac
rm -rf "$_rt" 2>/dev/null || true

# ---- 1t-f to 1t-l. THE FRESH QUESTION. TOOL-aLapsedWaiver-1 ----------------------------------------
#     A scratch repo of three fixture kits at THIS kit's tool root: `own` declares own.txt with a check of
#     its own, `kitwide` a row that takes the kit's `[check]`, `bare` a row with neither. A fourth, `when`, has a
#     row whose `when` does not hold and two rows for one path, the second one's check failing. Its second commit
#     makes every file `fresh`; its third edits both checked files by hand and swaps `own`'s check for one that passes.
#     1t-f: over the second commit both checked files are fresh, the one with no check is counted, and one
#     checkout is made. 1t-g: an undeclared path makes none, by the same observer. 1t-h: over the third the
#     self-exempting row counts as a changed kit.toml and the other by its failed check. 1t-i: a commit with
#     no parent declares nothing. 1t-j: under an exported GIT_DIR the answer is 1t-f's and the repo is as it was.
#     1t-k: a row whose `when` does not hold covers nothing. 1t-l: of two rows for one path each check must pass.
#     Staged red by the join cut (1t-g), a check that exits 1 (1t-f), the rows read at the graded commit
#     (1t-h, 1t-i), git's variables kept (1t-j), the `when` filter dropped (1t-k) and the first check alone (1t-l).
#     The checkouts are counted by git's own trace, which sees a git that python starts.
_rq=$(mktemp -d); _rqt=$(mktemp -d)
mkdir -p "$_rq/${PFX}own" "$_rq/${PFX}kitwide" "$_rq/${PFX}bare" "$_rq/${PFX}when"
printf '%s\n' 'id = "when"' '[[generated]]' 'path = "off.txt"' 'when = "exists:gone.txt"' 'write = ["bash", "-c", "exit 0"]' \
  'check = ["bash", "-c", "exit 0"]' 'stage = 1' '[[generated]]' 'path = "two.txt"' 'write = ["bash", "-c", "exit 0"]' \
  'check = ["bash", "-c", "exit 0"]' 'stage = 1' '[[generated]]' 'path = "two.txt"' 'write = ["bash", "-c", "exit 0"]' \
  'check = ["bash", "-c", "exit 3"]' 'stage = 1' > "$_rq/${PFX}when/kit.toml"
printf '%s\n' 'id = "own"' '[[generated]]' 'path = "own.txt"' 'write = ["bash", "-c", "exit 0"]' \
  'check = ["bash", "-c", "grep -qx fresh own.txt"]' 'stage = 1' > "$_rq/${PFX}own/kit.toml"
printf '%s\n' 'id = "kitwide"' '[check]' 'argv = ["bash", "-c", "grep -qx fresh kitwide.txt"]' \
  '[[generated]]' 'path = "kitwide.txt"' > "$_rq/${PFX}kitwide/kit.toml"
printf '%s\n' 'id = "bare"' '[[generated]]' 'path = "bare.txt"' > "$_rq/${PFX}bare/kit.toml"
( cd "$_rq" && git init -q . && for f in own kitwide bare other; do echo old > "$f.txt"; done && git add -A && git commit -q -m base \
  && for f in own kitwide bare other; do echo fresh > "$f.txt"; done && git commit -q -am fresh \
  && echo hand > own.txt && echo hand > kitwide.txt && sed -i 's/grep -qx fresh own.txt/exit 0/' "${PFX}own/kit.toml" \
  && git commit -q -am hand ) >/dev/null 2>&1
_rq_all=$'own.txt\nkitwide.txt\nbare.txt\nother.txt'
_rf_out=$(cd "$_rq" && GIT_TRACE2_EVENT="$_rqt/f" "$PYBIN" "$KITDIR/regen.py" --fresh HEAD~1 <<< "$_rq_all" 2>&1); _rf_rc=$?
n=$((n+1))
case "$_rf_rc:$_rf_out" in
  0:*"regen: fresh · own.txt"*"regen: fresh · kitwide.txt"*"regen: counted · bare.txt · ${PFX}bare/kit.toml declares no check for it"*" · 4 asked · 3 declared · 2 fresh"*) ;;
  *) echo "canary: 1t-f the fresh question did not leave out two fresh outputs and count the one with no check (rc $_rf_rc): $_rf_out"; fail=1 ;;
esac
_rg_out=$(cd "$_rq" && GIT_TRACE2_EVENT="$_rqt/g" "$PYBIN" "$KITDIR/regen.py" --fresh HEAD~1 <<< other.txt 2>&1)
_rq_seen="$(grep -c '"event":"cmd_name".*"name":"checkout"' "$_rqt/f" 2>/dev/null)/$(grep -c '"event":"cmd_name".*"name":"checkout"' "$_rqt/g" 2>/dev/null)"
n=$((n+1))
case "$_rq_seen:$_rg_out" in
  1/0:*" · 1 asked · 0 declared · 0 fresh"*) ;;
  *) echo "canary: 1t-g expected one checkout for a declared path and none for an undeclared one, read $_rq_seen: $_rg_out"; fail=1 ;;
esac
_rh_out=$(cd "$_rq" && "$PYBIN" "$KITDIR/regen.py" --fresh HEAD <<< "$_rq_all" 2>&1); _rh_rc=$?
n=$((n+1))
case "$_rh_rc:$_rh_out" in
  0:*"regen: counted · own.txt · the commit changes ${PFX}own/kit.toml"*"regen: counted · kitwide.txt · check: bash -c "*"(exit 1, "*" · 0 fresh"*) ;;
  *) echo "canary: 1t-h a hand edit beside a check of its own, or one a kit's check fails, was not counted (rc $_rh_rc): $_rh_out"; fail=1 ;;
esac
_ri_out=$(cd "$_rq" && "$PYBIN" "$KITDIR/regen.py" --fresh HEAD~2 <<< "$_rq_all" 2>&1); _ri_rc=$?
n=$((n+1))
case "$_ri_rc:$_ri_out" in
  0:*" · 4 asked · 0 declared · 0 fresh"*) ;;
  *) echo "canary: 1t-i a commit with no parent declared a generated output (rc $_ri_rc): $_ri_out"; fail=1 ;;
esac
_rj_was=$(cd "$_rq" && git for-each-ref && git config core.bare && git status --porcelain)
_rj_out=$(cd "$_rq" && GIT_DIR="$_rq/.git" "$PYBIN" "$KITDIR/regen.py" --fresh HEAD~1 <<< "$_rq_all" 2>&1)
_rj_now=$(cd "$_rq" && git for-each-ref && git config core.bare && git status --porcelain)
n=$((n+1))
if [ "${_rj_out##* · }" != "2 fresh" ] || [ "$_rj_out" != "$_rf_out" ] || [ "$_rj_now" != "$_rj_was" ]; then
  echo "canary: 1t-j under an exported GIT_DIR the fresh question answered otherwise or moved the caller's repository: $_rj_out / $_rj_now"; fail=1
fi
_rk_out=$(cd "$_rq" && "$PYBIN" "$KITDIR/regen.py" --fresh HEAD~1 <<< $'off.txt\ntwo.txt' 2>&1); _rk_rc=$?
n=$((n+1))
case "$_rk_rc:$_rk_out" in
  *"off.txt"*) echo "canary: 1t-k a row whose when does not hold gave its path a verdict: $_rk_out"; fail=1 ;;
  0:*" · 2 asked · 1 declared · "*) ;;
  *) echo "canary: 1t-k the fresh question over a row whose when does not hold failed (rc $_rk_rc): $_rk_out"; fail=1 ;;
esac
n=$((n+1))
case "$_rk_out" in
  *"regen: counted · two.txt · check: bash -c "*"(exit 3, "*" · 0 fresh"*) ;;
  *) echo "canary: 1t-l of two rows for one path the second one's failing check did not count it: $_rk_out"; fail=1 ;;
esac
rm -rf "$_rq" "$_rqt" 2>/dev/null || true

# ---- 1t-m to 1t-p. THE EXPECTED QUESTION. TOOL-aProppedDoor-1 ---------------------------------------
#     A scratch repo with one fixture kit at THIS kit's tool root, whose one row writes memory/LIVE.md and,
#     beside it, the README of the build tOld, and a stand-in `settings-merge.py` that renders the command of
#     each fragment it is handed. The first commit holds no hook row. The second opens the build tNew with
#     every render honest. The third edits the index by hand and alters the hook's command, and alters the
#     generator and the fragment so that ITS OWN programs would render both.
#     1t-m: over the first commit the second one's four files are expected, the hook files among them, and so is
#     the README of tOld asked alone, where no other path selects the write that renders it. 1t-n: the third one's three edited files differ, and the file no edit touched does not.
#     1t-o: a base that is no commit, a folder holding `..` and a folder above the builds are each refused
#     with exit 2. 1t-p: under an exported GIT_DIR the answer is 1t-m's and the caller's repository is as it was.
#     Staged red by the build READMEs selecting no item (1t-m), the rows or the fragments read from the tree
#     (1t-n), the folder unread (1t-o) and git's variables kept (1t-p).
_rv=$(mktemp -d)
mkdir -p "$_rv/${PFX}toy" "$_rv/memory/builds/tOld" "$_rv/.claude"
printf '%s\n' 'id = "toy"' '[[generated]]' 'path = "{memory_root}/LIVE.md"' 'write = ["bash", "{kit}/gen.sh"]' \
  'check = ["bash", "-c", "exit 1"]' 'stage = 1' > "$_rv/${PFX}toy/kit.toml"
printf '%s\n' 'ls memory/builds > memory/LIVE.md' 'cp memory/LIVE.md memory/builds/tOld/README.md' > "$_rv/${PFX}toy/gen.sh"
printf '%s\n' '{"command": "node a.js"}' > "$_rv/${PFX}toy/a.fragment.json"
printf '%s\n' 'import json, sys' 'rows = [{"fragment": f, **json.load(open(f))} for f in sys.argv[3::2]]' \
  'for name, value in ((".claude/hook-packs.json", {"events": {"E": rows}}), (".claude/settings.json", {})):' \
  '    with open(name, "w", newline="\n") as fh:' '        fh.write(json.dumps(value) + "\n")' > "$_rv/${PFX}settings-merge.py"
write_rv_commit() { bash "${PFX}toy/gen.sh" && "$PYBIN" "${PFX}settings-merge.py" .claude/settings.json "${@:2}" && git add -A && git commit -q -m "$1"; }
( cd "$_rv" && git init -q . && : > memory/builds/tOld/README.md && write_rv_commit base \
  && mkdir memory/builds/tNew && echo new > memory/builds/tNew/README.md && write_rv_commit open --fragment "${PFX}toy/a.fragment.json" \
  && echo 'echo hand >> memory/LIVE.md; echo hand >> memory/builds/tOld/README.md' >> "${PFX}toy/gen.sh" \
  && echo '{"command": "node b.js"}' > "${PFX}toy/a.fragment.json" && write_rv_commit hand --fragment "${PFX}toy/a.fragment.json" ) >/dev/null 2>&1
_rv_all=$'memory/LIVE.md\nmemory/builds/tOld/README.md\n.claude/hook-packs.json\n.claude/settings.json'
_rm_out=$(cd "$_rv" && "$PYBIN" "$KITDIR/regen.py" --expected HEAD~2 HEAD~1 memory/builds/tNew <<< "$_rv_all" 2>&1); _rm_rc=$?
_rm_one=$(cd "$_rv" && "$PYBIN" "$KITDIR/regen.py" --expected HEAD~2 HEAD~1 memory/builds/tNew <<< memory/builds/tOld/README.md 2>&1)
n=$((n+1))
case "$_rm_rc:$_rm_out:$_rm_one" in
  0:*"regen: expected · .claude/hook-packs.json"*" · 4 asked · 4 expected · 2 item(s) written:"*" · 1 asked · 1 expected · 1 item(s) written") ;;
  *) echo "canary: 1t-m an honest opening's files were not the render over its base (rc $_rm_rc): $_rm_out / $_rm_one"; fail=1 ;;
esac
_rn_out=$(cd "$_rv" && "$PYBIN" "$KITDIR/regen.py" --expected HEAD~2 HEAD memory/builds/tNew <<< "$_rv_all" 2>&1); _rn_rc=$?
n=$((n+1))
case "$_rn_rc:$_rn_out" in
  0:*"regen: differs · memory/LIVE.md · the render gives "*"regen: differs · memory/builds/tOld/README.md · "*"regen: differs · .claude/hook-packs.json · "*"regen: expected · .claude/settings.json"*" · 4 asked · 1 expected"*) ;;
  *) echo "canary: 1t-n a hand edit whose own commit's programs render it read as the render of its base (rc $_rn_rc): $_rn_out"; fail=1 ;;
esac
_ro_all=""
for _ro_args in "nope HEAD memory/builds/tNew" "HEAD~2 HEAD memory/builds/../builds/tNew" "HEAD~2 HEAD memory"; do
  # shellcheck disable=SC2086 # the three words are the verb's three arguments
  _ro_out=$(cd "$_rv" && "$PYBIN" "$KITDIR/regen.py" --expected $_ro_args <<< memory/LIVE.md 2>&1); _ro_rc=$?
  case "$_ro_rc:$_ro_out" in "2:regen: REFUSED — "*) _ro_all="${_ro_all}r" ;; *) _ro_all="$_ro_all[$_ro_rc:$_ro_out]" ;; esac
done
n=$((n+1))
[ "$_ro_all" = rrr ] || { echo "canary: 1t-o a base that is no commit, a folder holding .. or a folder above the builds was not refused with exit 2: $_ro_all"; fail=1; }
_rp_was=$(cd "$_rv" && git for-each-ref && git config core.bare && git status --porcelain && git worktree list)
_rp_out=$(cd "$_rv" && GIT_DIR="$_rv/.git" "$PYBIN" "$KITDIR/regen.py" --expected HEAD~2 HEAD~1 memory/builds/tNew <<< "$_rv_all" 2>&1)
_rp_now=$(cd "$_rv" && git for-each-ref && git config core.bare && git status --porcelain && git worktree list)
n=$((n+1))
if [ "$_rp_out" != "$_rm_out" ] || [ "$_rp_now" != "$_rp_was" ]; then
  echo "canary: 1t-p under an exported GIT_DIR the expected question answered otherwise or moved the caller's repository: $_rp_out / $_rp_now"; fail=1
fi
rm -rf "$_rv" 2>/dev/null || true

# 1a-control: the same predicate over a manifest with NO `impure` key must PASS, and over one with
#     a near-miss spelling must FAIL. Both halves, because the arm above is a negative search and a
#     negative search passes just as happily over a population it never selected.
ctl=$(mktemp -d)
printf '%s' '[{"name":"a","argv":["bash","x.sh"]},{"name":"b","argv":["bash","y.sh"],"guard":["z/"]}]' > "$ctl/clean.json"
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"impur":"typo"}]' > "$ctl/typo.json"
keyset_probe() { "$PYBIN" -c '
import json, sys
keys = set(sys.argv[2].split())   # LEG_KEYS, the one key set
legs = json.load(open(sys.argv[1]))
sys.exit(1 if any(k not in keys for l in legs for k in l) else 0)
' "$1" "$LEG_KEYS"; }
if keyset_probe "$ctl/clean.json" && ! keyset_probe "$ctl/typo.json"; then :
else
  echo "canary: the manifest key-set predicate is unarmed — it must PASS a manifest with no impure key and FAIL a near-miss spelling; one of the two did not hold"
  fail=1
fi
# ...and `signature`, the eighth key (TOOL-dDerivedDocket-23 S4): a row carrying it passes, a near-miss
# spelling of it reds. Unwidened, the pin would red every real manifest that declares one.
n=$((n+1))
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"signature":["bash","y.sh"]}]' > "$ctl/sig.json"
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"signatur":["bash","y.sh"]}]' > "$ctl/sigtypo.json"
if keyset_probe "$ctl/sig.json" && ! keyset_probe "$ctl/sigtypo.json"; then :
else
  echo "canary: the manifest key-set predicate must PASS a row carrying \`signature\` and FAIL a near-miss of it; one of the two did not hold"
  fail=1
fi
# ...and `doc_reads`, the ninth (TOOL-dThriftyLanding-1), by the same two halves.
n=$((n+1))
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"doc_reads":[]}]' > "$ctl/dr.json"
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"doc_read":[]}]' > "$ctl/drtypo.json"
if keyset_probe "$ctl/dr.json" && ! keyset_probe "$ctl/drtypo.json"; then :
else
  echo "canary: the manifest key-set predicate must PASS a row carrying \`doc_reads\` and FAIL a near-miss of it; one of the two did not hold"
  fail=1
fi
# ...and `reads`, the tenth (TOOL-aSparedSpawn-13 S1), by the same two halves: a mistyped `reads` leaves
# a leg that reads history, a base, the clock or a remote keyed on its tree alone.
n=$((n+1))
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"reads":{"remote":"probes the remote"}}]' > "$ctl/rd.json"
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"read":{"remote":"probes the remote"}}]' > "$ctl/rdtypo.json"
if keyset_probe "$ctl/rd.json" && ! keyset_probe "$ctl/rdtypo.json"; then :
else
  echo "canary: the manifest key-set predicate must PASS a row carrying \`reads\` and FAIL a near-miss of it; one of the two did not hold"
  fail=1
fi
# ...and `enforces` (PLAY-dOrderedCharter-50 S1), by the same two halves, in `LEG_KEYS` before
# the first leg row carries it.
n=$((n+1))
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"enforces":["r"]}]' > "$ctl/enf.json"
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"enforce":["r"]}]' > "$ctl/enftypo.json"
if keyset_probe "$ctl/enf.json" && ! keyset_probe "$ctl/enftypo.json"; then :
else
  echo "canary: the manifest key-set predicate must PASS a row carrying \`enforces\` and FAIL a near-miss of it; one of the two did not hold"
  fail=1
fi
# ...and `pass_leg` (TOOL-aNimbleMend-2 S6), by the same two halves, in `LEG_KEYS`: the field
# `pass_legs.py --apply` derives onto a row, and the near-miss is the plural a hand would type.
n=$((n+1))
printf '%s' '[{"name":"a","pass_leg":true,"argv":["bash","x.sh"]}]' > "$ctl/pl.json"
printf '%s' '[{"name":"a","pass_legs":true,"argv":["bash","x.sh"]}]' > "$ctl/pltypo.json"
if keyset_probe "$ctl/pl.json" && ! keyset_probe "$ctl/pltypo.json"; then :
else
  echo "canary: the manifest key-set predicate must PASS a row carrying \`pass_leg\` and FAIL a near-miss of it; one of the two did not hold"
  fail=1
fi
# ...and `scope_of` (TOOL-aNimbleMend-4 S1), by the same two halves, in `LEG_KEYS`: the leg a
# scoped row is a cheap form of, whose reds `pass_legs.py --write` credits it. The near-miss is the
# kebab spelling.
n=$((n+1))
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"scope_of":"b"},{"name":"b","argv":["bash","y.sh"]}]' > "$ctl/so.json"
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"scope-of":"b"},{"name":"b","argv":["bash","y.sh"]}]' > "$ctl/sotypo.json"
if keyset_probe "$ctl/so.json" && ! keyset_probe "$ctl/sotypo.json"; then :
else
  echo "canary: the manifest key-set predicate must PASS a row carrying \`scope_of\` and FAIL a near-miss of it; one of the two did not hold"
  fail=1
fi
# ...and `stage` (TOOL-dDeclaredLoop-56 S24), by the same two halves, in `LEG_KEYS`: the step tags
# every leg row carries, and the near-miss is the plural a hand would type.
n=$((n+1))
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"stage":["step.test"]}]' > "$ctl/st.json"
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"stages":["step.test"]}]' > "$ctl/sttypo.json"
if keyset_probe "$ctl/st.json" && ! keyset_probe "$ctl/sttypo.json"; then :
else
  echo "canary: the manifest key-set predicate must PASS a row carrying \`stage\` and FAIL a near-miss of it; one of the two did not hold"
  fail=1
fi
# ...and `tag` (TOOL-dWitnessedBar-12 S4), by the same two halves, in `LEG_KEYS`: the leg's tag in the
# `leg` namespace beside its `name`, and the near-miss is the plural a hand would type.
n=$((n+1))
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"tag":"leg.gov.a"}]' > "$ctl/tg.json"
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"tags":"leg.gov.a"}]' > "$ctl/tgtypo.json"
if keyset_probe "$ctl/tg.json" && ! keyset_probe "$ctl/tgtypo.json"; then :
else
  echo "canary: the manifest key-set predicate must PASS a row carrying \`tag\` and FAIL a near-miss of it; one of the two did not hold"
  fail=1
fi
# ...and `tests` (TOOL-dWitnessedBar-22 S3), by the same two halves, in `LEG_KEYS`: the features a leg
# tests, beside the `enforces` a row carries with it, and the near-miss is the singular a hand would type.
n=$((n+1))
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"tests":["feature.a"],"enforces":["principle.p1"]}]' > "$ctl/ts.json"
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"test":["feature.a"],"enforces":["principle.p1"]}]' > "$ctl/tstypo.json"
if keyset_probe "$ctl/ts.json" && ! keyset_probe "$ctl/tstypo.json"; then :
else
  echo "canary: the manifest key-set predicate must PASS a row carrying \`tests\` and \`enforces\` and FAIL a near-miss of \`tests\`; one of the two did not hold"
  fail=1
fi
# ...and `purpose` (TOOL-dWitnessedBar-19 S1), by the same two halves, in `LEG_KEYS`: what the leg is
# for, one line of prose, and the near-miss is the plural a hand would type.
n=$((n+1))
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"purpose":"checks a"}]' > "$ctl/pu.json"
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"purposes":"checks a"}]' > "$ctl/putypo.json"
if keyset_probe "$ctl/pu.json" && ! keyset_probe "$ctl/putypo.json"; then :
else
  echo "canary: the manifest key-set predicate must PASS a row carrying \`purpose\` and FAIL a near-miss of it; one of the two did not hold"
  fail=1
fi
# ...and `precommit` (TOOL-dWitnessedBar-10 S1), by the same two halves, in `LEG_KEYS`: the argv the
# pre-commit hook runs for the leg, and the near-miss is the hyphenated spelling a hand would type.
n=$((n+1))
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"precommit":["bash","x.sh","--staged"]}]' > "$ctl/pc.json"
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"pre-commit":["bash","x.sh","--staged"]}]' > "$ctl/pctypo.json"
if keyset_probe "$ctl/pc.json" && ! keyset_probe "$ctl/pctypo.json"; then :
else
  echo "canary: the manifest key-set predicate must PASS a row carrying \`precommit\` and FAIL a near-miss of it; one of the two did not hold"
  fail=1
fi
# ...and `level` (TOOL-dWitnessedBar-9 S1), by the same two halves, in `LEG_KEYS`: the product-test
# level a leg runs, and the near-miss is the plural a hand would type.
n=$((n+1))
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"level":"unit"}]' > "$ctl/lv.json"
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"levels":"unit"}]' > "$ctl/lvtypo.json"
if keyset_probe "$ctl/lv.json" && ! keyset_probe "$ctl/lvtypo.json"; then :
else
  echo "canary: the manifest key-set predicate must PASS a row carrying \`level\` and FAIL a near-miss of it; one of the two did not hold"
  fail=1
fi
# ...and `exclusive` (TOOL-dLeanLanding-3 S4), by the same two halves, in `LEG_KEYS`: the leg runs alone
# after the pool drains, and the near-miss drops the last letter.
n=$((n+1))
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"exclusive":true}]' > "$ctl/ex.json"
printf '%s' '[{"name":"a","argv":["bash","x.sh"],"exclusiv":true}]' > "$ctl/extypo.json"
if keyset_probe "$ctl/ex.json" && ! keyset_probe "$ctl/extypo.json"; then :
else
  echo "canary: the manifest key-set predicate must PASS a row carrying \`exclusive\` and FAIL a near-miss of it; one of the two did not hold"
  fail=1
fi
rm -rf "$ctl"
# 1a-owed: the owed-rows probe's own fixtures (PLAY-dOrderedCharter-50 S4), each population's failing
#     case and a tree owing nothing, planted in a scratch repository the probe builds and removes.
n=$((n+1))
_or_out=$("$PYBIN" "$KITDIR/owed_rows.py" --selftest 2>&1) \
  || { echo "canary: owed_rows.py --selftest failed:"; printf '    %s\n' "${_or_out//$'\n'/$'\n'    }"; fail=1; }
# 1b. every `guard` pathspec matches at least one TRACKED path. This is the quietest hole a guard can
#     open: `git diff --quiet BASE -- does/not/exist` reports NO difference, so a leg guarded on a
#     typo, a renamed kit or a deleted file skips on EVERY scoped run, forever, printing a reassuring
#     `GATE skip`. Checked against `git ls-files` rather than the filesystem, because the guard is a
#     pathspec git resolves, and an untracked file is invisible to it.
#     RESOLVED FIRST, as the runner resolves it (closing review round 1 H2): the manifest spells its
#     guards through the `{prefix}` token since TOOL-aRepatriatedFork-29, and this arm compared the
#     raw spelling, so 114 guards read as matching nothing. The tool root is this kit's parent.
TROOT=$(dirname "$KITREL")
n=$((n+1))
"$PYBIN" -c '
import json, subprocess, sys
# >>> resolve_prefix_token -- canonical copy: resolve_prefix_token.py in the gov lib dir (byte-identical; gated)
def resolve_prefix_token(spelled, troot):
    """<spelled> with its {prefix} token resolved against the tool root <troot>.

    An empty or "." root is a root install: the token drops with its slash, and a bare token
    becomes ".". Any other root replaces the token. Text with no token passes unchanged.
    """
    spelled = str(spelled)
    if not troot or troot == ".":
        return spelled.replace("{prefix}/", "").replace("{prefix}", ".")
    return spelled.replace("{prefix}", troot)
# <<< resolve_prefix_token
tracked = subprocess.run(["git","ls-files"],capture_output=True,text=True).stdout.split()
bad = []
# `doc_reads` is graded by the same rule and for a sharper reason (TOOL-dThriftyLanding-1): an element
# naming nothing makes its leg SKIP on every doc-only push that touches the path it meant, so a typo
# there is a skip that looks like a declaration.
for l in json.load(open(sys.argv[1])):
    for key in ("guard", "doc_reads"):
        for g in (l.get(key) or []):
            g = resolve_prefix_token(g, sys.argv[2])
            # AT A PATH COMPONENT BOUNDARY, as the runner pathspecs and the deployer match: a
            # character prefix let `memory/build` pass beside a tracked `memory/builds/...`.
            b = g.rstrip("/")
            if not any(t == b or t.startswith(b + "/") for t in tracked):
                bad.append("%s -> %s %s" % (l["name"], key, g))
if bad:
    print("canary: guard or doc_reads pathspec matches no tracked path (the leg would skip forever): " + "; ".join(bad))
    sys.exit(1)
' "$LEGS_FILE" "$TROOT" || fail=1

# 2. no leg SCRIPT-PATH arg (argv[1..] that looks like a path) is hardcoded in run-gates.sh —
#    launcher tokens (bash/python/python3) and flags are excluded; the parse path is the manifest
#    filename, not a leg path, so it never matches.
#    Each arg is RESOLVED before the grep (closing review round 1 M2): an inlined leg sits in the
#    runner at its real path and never as `{prefix}/x.sh`, so grepping the raw spelling could not fire.
paths=$("$PYBIN" -c '
import json, sys
# >>> resolve_prefix_token -- canonical copy: resolve_prefix_token.py in the gov lib dir (byte-identical; gated)
def resolve_prefix_token(spelled, troot):
    """<spelled> with its {prefix} token resolved against the tool root <troot>.

    An empty or "." root is a root install: the token drops with its slash, and a bare token
    becomes ".". Any other root replaces the token. Text with no token passes unchanged.
    """
    spelled = str(spelled)
    if not troot or troot == ".":
        return spelled.replace("{prefix}/", "").replace("{prefix}", ".")
    return spelled.replace("{prefix}", troot)
# <<< resolve_prefix_token
# A git PATHSPEC MAGIC argument (`:!memory/`, `:(glob)…`) names a selection, never a script, and
# TOOL-aGraftedHelix-45 gave a leg two of them; read as paths they redded this arm on every bar
# since, with a line that does not say FAIL (TOOL-aMeteredSweep-1).
rows = [resolve_prefix_token(a, sys.argv[2]) for l in json.load(open(sys.argv[1])) for a in l["argv"][1:] if not a.startswith(":") and ("/" in a or a.endswith(".sh") or a.endswith(".py"))]
sys.stdout.buffer.write(("\n".join(rows) + ("\n" if rows else "")).encode())   # LF bytes (Windows text stdout is CRLF)
' "$LEGS_FILE" "$TROOT")
# ...and that population is REAL PATHS (closing review round 1 M2). A grep over spellings nothing
# tracks is an arm that cannot fire, and it reports ok. Every arg must name a tracked path.
n=$((n+1))
unreal=$(printf '%s\n' "$paths" | "$PYBIN" -c '
import subprocess, sys
tracked = subprocess.run(["git","ls-files"],capture_output=True,text=True).stdout.split()
print(" ".join(p for p in sys.stdin.read().split() if not any(t == p or t.startswith(p) for t in tracked)))
')
[ -z "$paths" ] && unreal="<the population is empty>"
[ -z "$unreal" ] || { echo "canary: arm 2 would grep for leg paths that name no tracked path, so it could not fire: $unreal"; fail=1; }
# ONE assertion over a population, counted once. Incrementing per iteration made the reported count
# track the MANIFEST SIZE rather than the assertion set, so the floor would red the day a leg was
# removed — a count that moves for reasons unrelated to the arms is not a count of the arms.
n=$((n+1))
while IFS= read -r p; do
  [ -z "$p" ] && continue
  if grep -qF -- "$p" "$KITREL/run-gates.sh"; then
    echo "canary: leg script path '$p' is hardcoded in $KITREL/run-gates.sh — source it from $LEGS_FILE"; fail=1
  fi
done <<<"$paths"

# 3. the bounded pool: concurrency must not change WHAT the bar reports, only how fast. Every arm
#    below runs against a SCRATCH repo carrying its own four-leg manifest — never the real 47-leg
#    bar, which would cost minutes and couple this canary to every other kit's health.
SCRATCH=$(mktemp -d) || { echo "canary: cannot create a scratch dir"; exit 2; }
trap 'rm -rf "$SCRATCH"' EXIT
mkdir -p "$SCRATCH/${PFX}${KIT}" "$SCRATCH/fx"
# The runner is copied from THIS harness's own kit dir, not from gov's prefix. This file
# SHIPS, and a hardcoded `<prefix>/run-gates/` here made it red on arrival at any other prefix.
cp "$KITDIR/run-gates.sh" "$SCRATCH/${PFX}${KIT}/run-gates.sh"
# EVERY leg sleeps, and that is load-bearing. With only one slow leg a serial run and a concurrent
# run both cost about that leg, so arm 3c could not tell them apart — measured: forcing width 1 left
# the canary green. Four sleeping legs make serial (6.5s) and concurrent (2s) genuinely diverge.
# Leg 1 sleeps LONGEST so it finishes last, which is what gives arm 3b something to catch.
# THE RENDEZVOUS PREAMBLE, shared by both timed fixtures. A fixture ANNOUNCES itself and then WAITS
# for peers, recording the PEAK number it ever saw announced at once. That is what makes this arm
# measure the RUNNER: dispatch skew is absorbed by the wait instead of deciding the verdict. The
# retired form timed two runs and compared elapsed time, which is a fact about the NODE -- it red
# three consecutive pushes on a machine running a second bar, over a tree it had already passed.
#
# IDENTITY ARRIVES AS ARGV. Three of the four legs run this same `mid.sh`, and run-gates.sh execs a
# leg's argv verbatim with no per-leg variable, so a fixture cannot key on its own script name: all
# three would write one path and the survivor would be the LAST leg to start, which HIDES a real
# overlap rather than faking one. `mid.sh` stays ONE file because arm 3d copies bad.sh over it.
#
# The peak is written BEFORE the sleep and before any exit, so a fixture that exits non-zero still
# leaves its record -- an end-of-fixture write would never run for one that exits 3.
RVWAIT_TICKS=30        # 30 x 100ms = 3s. The one bound left: the batch must dispatch inside it.
                       # Lengthening it costs only the width-1 run, where every leg waits it out.
rendezvous='leg="${1:-$(basename "$0" .sh)}"
d="$(dirname "$0")/ts"; mkdir -p "$d"; : > "$d/$leg.up"
trap "rm -f \"$d\"/\"$leg\".up" EXIT
peak=0
for _ in $(seq 1 RVTICKS); do
  n=$(ls "$d"/*.up 2>/dev/null | grep -c .)
  [ "$n" -gt "$peak" ] && peak=$n
  [ "$peak" -ge 4 ] && break
  sleep 0.1
done
printf "%s\\n" "$peak" > "$d/$leg.peak"'
rendezvous=${rendezvous//RVTICKS/$RVWAIT_TICKS}
printf '#!/usr/bin/env bash\n%s\nsleep 2\nexit 0\n'   "$rendezvous" > "$SCRATCH/fx/slow.sh"
printf '#!/usr/bin/env bash\n%s\nsleep 1.5\nexit 0\n' "$rendezvous" > "$SCRATCH/fx/mid.sh"
printf '#!/usr/bin/env bash\necho "boom detail"\nexit 3\n' > "$SCRATCH/fx/bad.sh"
printf '#!/usr/bin/env bash\nexit 0\n'                     > "$SCRATCH/fx/instant.sh"
cat > "$SCRATCH/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "alpha slow", "argv": ["bash", "fx/slow.sh", "alpha"]},
  {"name": "beta fast",  "argv": ["bash", "fx/mid.sh", "beta"]},
  {"name": "gamma fast", "argv": ["bash", "fx/mid.sh", "gamma"]},
  {"name": "delta fast", "argv": ["bash", "fx/mid.sh", "delta"]}
]
JSON
( cd "$SCRATCH" && git init -q --template= . ) >/dev/null 2>&1

# CLEARS fx/ts FIRST. Without it the width-1 run reads the width-4 run's records and the negative
# control passes on stale evidence -- this repo's fixture-passes-by-finding-nothing class exactly.
run_scratch() { rm -rf "$SCRATCH/fx/ts"; ( cd "$SCRATCH" && GATE_FULL= GATE_BASE= GATE_JOBS=$1 bash $KIT_REL/run-gates.sh 2>&1 ); }
# Read IMMEDIATELY after a run: the next run_scratch deletes these.
peaks_now()  { cat "$SCRATCH/fx/ts"/*.peak 2>/dev/null | sort -rn | tr "\n" " "; }
npeaks_now() { ls "$SCRATCH/fx/ts"/*.peak 2>/dev/null | grep -c . || true; }

# 3a. width 1 and width 4 agree line for line. This is the equivalence the pool rests on: one code
#     path, so the serial reading is not a second implementation that can drift.
s1=$(run_scratch 1); peaks1=$(peaks_now); n1=$(npeaks_now)
s4=$(run_scratch 4); peaks4=$(peaks_now); n4=$(npeaks_now)
# THE PROFILE LINE IS FILTERED BY NAME, because it legitimately differs between the two runs: it
# reports the EFFECTIVE width, which is the one thing these runs are supposed to disagree about. The
# companion arms below are what stop that filter from hiding the line's disappearance — a filter with
# no presence check is a way to make any regression in the filtered line invisible.
# THE AMBIENT COUNT IS FILTERED TOO (TOOL-dDerivedDocket-25): `TMPDIR entries <n>` counts a
# directory other legs of an outer bar write into concurrently, so two runs legitimately disagree
# about it. The presence check right below is what keeps this filter from hiding its disappearance.
# THE ACQUIRE LINE IS FILTERED TOO (TOOL-dDerivedDocket-26): it names the instant the bar acquired,
# which two runs never share. The second presence check below keeps the filter from hiding it.
# THE MEMORY LINE IS FILTERED TOO (TOOL-aGraftedHelix-7): `memory: ` names the peak used memory the
# dispatch decisions read, a property of the host at that instant. The third presence check below
# keeps the filter from hiding its absence.
f1=$(printf '%s\n' "$s1" | grep -v '^gate profile: ' | grep -v '^TMPDIR entries ' | grep -v '^gate queue: acquired ' | grep -v '^memory: ')
f4=$(printf '%s\n' "$s4" | grep -v '^gate profile: ' | grep -v '^TMPDIR entries ' | grep -v '^gate queue: acquired ' | grep -v '^memory: ')
n=$((n+1))
{ [ "$(printf '%s\n' "$s1" | grep -c '^memory: ')" = 1 ] && [ "$(printf '%s\n' "$s4" | grep -c '^memory: ')" = 1 ]; } \
  || { echo "canary: a bar did not print exactly one 'memory: ' line, so arm 3a's filter is hiding its absence rather than its peak"; fail=1; }
n=$((n+1))
{ [ "$(printf '%s\n' "$s1" | grep -c '^TMPDIR entries [0-9][0-9]*$')" = 1 ] \
  && [ "$(printf '%s\n' "$s4" | grep -c '^TMPDIR entries [0-9][0-9]*$')" = 1 ]; } \
  || { echo "canary: a bar did not print exactly one 'TMPDIR entries <n>' line, so arm 3a's filter is hiding its absence rather than its count"; fail=1; }
n=$((n+1))
{ [ "$(printf '%s\n' "$s1" | grep -c '^gate queue: acquired [0-9TZ:-]* from [a-z]*$')" = 1 ] \
  && [ "$(printf '%s\n' "$s4" | grep -c '^gate queue: acquired [0-9TZ:-]* from [a-z]*$')" = 1 ]; } \
  || { echo "canary: a bar did not print exactly one 'gate queue: acquired <instant> from <state>' line, so arm 3a's filter is hiding its absence rather than its instant"; fail=1; }
n=$((n+1))
if [ "$f1" != "$f4" ]; then
  echo "canary: GATE_JOBS=1 and GATE_JOBS=4 disagree — concurrency changed the report"
  diff <(printf '%s\n' "$f1") <(printf '%s\n' "$f4") | sed 's/^/    /'; fail=1
fi
# The profile line exists AND precedes the first leg verdict — an operator who cannot see the knobs
# before the run starts cannot tell a thrashing box from a slow one.
first_marker() { printf '%s\n' "$1" | grep -E '^(gate profile: |GATE )' | head -1; }
for _w in 1 4; do
n=$((n+1))
  eval "_s=\$s$_w"
  case "$(first_marker "$_s")" in
    'gate profile: '*) ;;
    '') echo "canary: the width-$_w run printed no 'gate profile: ' line, so arm 3a's filter is hiding its absence rather than its width"; fail=1 ;;
    *)  echo "canary: the width-$_w run printed a leg verdict BEFORE its 'gate profile: ' line: $(first_marker "$_s")"; fail=1 ;;
  esac
done

# 3b. reporting is in MANIFEST order even though leg 1 finishes last.
got=$(printf '%s\n' "$s4" | grep -c '^GATE ')
ordered=$(printf '%s\n' "$s4" | grep '^GATE ' | sed 's/^GATE [a-z]*  *//')
want=$'alpha slow\nbeta fast\ngamma fast\ndelta fast'
n=$((n+1))
if [ "$ordered" != "$want" ]; then
  echo "canary: legs did not report in manifest order under concurrency; got:"
  printf '%s\n' "$ordered" | sed 's/^/    /'; fail=1
fi
n=$((n+1))
[ "$got" = 4 ] || { echo "canary: expected 4 GATE lines from the scratch bar, got $got"; fail=1; }

# 3c. concurrency actually OVERLAPS, asserted as a RENDEZVOUS rather than as elapsed time.
#     WHAT THIS CLAIMS: run-gates.sh DISPATCHED four legs at once. What it deliberately does NOT
#     claim: anything about how fast the node ran them. That distinction is the whole fix. Both
#     retired forms graded this leg against load it does not control -- first an absolute
#     five-second deadline, then twice-the-concurrent-under-the-serial, whose stated premise was that
#     uniform load
#     cancels in a ratio. It does not: the serial run has no overlap to lose, so contention costs it
#     only slowdown, while the concurrent run's entire advantage IS overlap. Measured nine times on
#     node c -- red under contention, green when quiet, red-then-GREEN on a byte-identical tree --
#     and it blocked three consecutive pushes of a records-only commit. The build that replaced it
#     is recorded in the memory tree; its id is deliberately NOT cited here, because the drift signal
#     for non-terminal specs cited by product source sits at its pin and naming one reds the bar.
#
#     Each fixture announces itself and WAITS for peers, recording the peak it saw. Dispatch skew is
#     absorbed by that wait instead of deciding the verdict, so the only bound left is that the batch
#     dispatches within RVWAIT_TICKS -- and lengthening that costs only the width-1 run.
#
#     EQUALITY, not "at least one pair overlapped": a pool clamped to width 2 satisfies any
#     at-least-one form while being exactly the regression this arm exists to catch.
n=$((n+1))
[ "$n4" = 4 ] || { echo "canary: width-4 produced $n4 rendezvous record(s), not 4 - the arm would compare a smaller set than it claims"; fail=1; }
n=$((n+1))
[ "$n1" = 4 ] || { echo "canary: width-1 produced $n1 rendezvous record(s), not 4 - the arm would compare a smaller set than it claims"; fail=1; }
# The peak is the FIRST field of the reverse-sorted list: the most legs any one leg ever saw at once.
peak4=${peaks4%% *}; peak1=${peaks1%% *}
n=$((n+1))
[ "$peak4" = 4 ] || { echo "canary: width-4 peaked at $peak4 legs in flight, not 4 - the pool did not dispatch the batch together (peaks: $peaks4, wait ${RVWAIT_TICKS}x100ms)"; fail=1; }
# THE NEGATIVE CONTROL, and it is what gives the line above its meaning: the same fixtures at width 1
# must NEVER see a peer. Without it the arm passes on any implementation that writes a 4.
n=$((n+1))
[ "$peak1" = 1 ] || { echo "canary: width-1 peaked at $peak1 legs in flight, not 1 - the serial path overlapped, so the width-4 reading proves nothing (peaks: $peaks1)"; fail=1; }

# 3d. a failing leg keeps its exit code, its indented output, and its row in the durable summary.
cp "$SCRATCH/fx/bad.sh" "$SCRATCH/fx/mid.sh"
red=$(run_scratch 4)
n=$((n+1))
printf '%s\n' "$red" | grep -q '^GATE FAIL  beta fast  (exit 3)$' \
  || { echo "canary: a failing leg lost its GATE FAIL line or exit code"; fail=1; }
n=$((n+1))
printf '%s\n' "$red" | grep -q '^    boom detail$' \
  || { echo "canary: a failing leg's output was not indented under its GATE FAIL line"; fail=1; }
n=$((n+1))
printf '%s\n' "$red" | grep -q '^gates RED — 3/4 legs failed$' \
  || { echo "canary: the RED verdict line did not tally the failing legs"; fail=1; }
n=$((n+1))
grep -q 'beta fast' "$SCRATCH/.git/gate-last-summary.txt" 2>/dev/null \
  || { echo "canary: the failing leg never reached gate-last-summary.txt"; fail=1; }
printf '#!/usr/bin/env bash\n%s\nsleep 1.5\nexit 0\n' "$rendezvous" > "$SCRATCH/fx/mid.sh"   # restored WITH the rendezvous, or 3d leaves a fixture the later arms cannot use

# 3e. the timing cache is ADVISORY. A corrupt one must cost wall clock and nothing else, because it
#     is written by every run and a half-written file after a kill is the expected state, not a bug.
printf 'not\ta\tnumber\n\x00garbage\n' > "$SCRATCH/.git/gate-ledger.tsv"
corrupt=$(run_scratch 4)
n=$((n+1))
printf '%s\n' "$corrupt" | grep -q '^gates GREEN — 4/4 legs passed$' \
  || { echo "canary: a corrupt gate-ledger.tsv changed the verdict"; printf '%s\n' "$corrupt" | sed 's/^/    /'; fail=1; }

# 3f. GATE_JOBS only schedules. A garbage, zero, negative or absurd width still reports EVERY leg —
#     this knob must never be a way to make the bar check less than it checks. The sleeps are dropped
#     first: these runs are serial by construction and paying 6.5s each proves nothing extra.
#     Every value here REACHES the clamp. An empty string does not and was removed: `${GATE_JOBS:-…}`
#     substitutes the default for null as well as unset, so `GATE_JOBS=""` measured width 8 while its
#     comment claimed it proved clamping — which is how the overflow below shipped.
#     The `timeout` is the point, not defensive noise: before the length bound, the 20-digit value
#     made the runner spin forever having executed ZERO legs, so without a timeout this arm would
#     HANG the bar rather than red it — converting a production hang into a hang on the gate.
# TOOL-aPromptedMandate-13 - the budget is a VARIABLE so the two branches below are reachable by the
# harness. Both fire only when `timeout` expires, and on a healthy host it never does, so with a
# hardcoded 60 the outcomes this arm distinguishes could not be exercised at all - a deliverable
# whose own acceptance is unobservable, which is the unfailable-check class one level up.
# An EXPORTED CLAMP_BUDGET is kept as given; unset, it is CALIBRATED below once the fixture exists
# (TOOL-aMeteredSweep-1), because a typed 60 s expired a width-64 subject while its identical control
# finished on a host where one spawn cost a quarter of a second, and the arm then blamed the clamp.
CLAMP_BUDGET_GIVEN=${CLAMP_BUDGET:-}
CLAMP_BUDGET=${CLAMP_BUDGET:-60}
# The width the clamp is SUPPOSED to yield, mirroring run-gates.sh:81-82 INCLUDING ITS CASE ORDER:
# `*[!0-9]*` is tested FIRST there, so `nonsense` (8 chars) clamps to 1 and not to 64 despite also
# matching `?????*`. Getting that order wrong would send the control to the wrong width and quietly
# restore the very mis-inference this unit removes.
clamp_target() {
  case "$1" in
    *[!0-9]*) echo 1 ;;
    ?????*)   echo 64 ;;
    *)        [ "$1" -lt 1 ] 2>/dev/null && echo 1 || echo "$1" ;;
  esac
}
# ...and it is a COPY of run-gates' clamp, so it is JOINED to the source rather than trusted. Two
# copies of one computation agree until they do not, and nothing here could observe a divergence:
# the arms below read the source's own case arms and assert this function reproduces them, so a
# clamp edit that this copy does not follow reds instead of silently sending the control to the
# wrong width. The ORDER matters as much as the mapping - `nonsense` matches `?????*` too, and only
# run-gates testing `*[!0-9]*` first makes it 1.
_ct_src=$(sed -n 's/.*case "\$JOBS" in \(.*\) esac.*/\1/p' "$ROOT/${PFX}${KIT}/run-gates.sh" | head -1)
case "$_ct_src" in
  *'*[!0-9]*) JOBS=1'*'?????*) JOBS=64'*) ;;
  *) echo "canary: run-gates' clamp no longer reads as the two ordered arms clamp_target mirrors, so the control width this suite computes is no longer joined to the source it copies: $_ct_src"; fail=1 ;;
esac
# THE LIVE CONTROL, as a function so the suite can drive BOTH its outcomes rather than wait for an
# unlucky host. Exit 124 says the budget expired and NOTHING about why; the message this replaces
# asserted a spinning clamp from it. The control runs the SAME fixture at the width the clamp should
# have produced, so the clamp path is the only difference between subject and control.
#
# MEASURED 2026-08-18: under four concurrent full bars this arm accused the clamp for 0, -3 and
# nonsense, and the same canary exits 0 in isolation. Three malformed widths do not all start
# spinning and then all stop.
#
# It PRINTS the verdict and returns non-zero for either outcome - undecidable FAILS too, because an
# arm that could not look has not looked, and scoring that green is fixture-passes-by-finding-nothing
# with the machine blamed for the fixture. The caller owns `fail`, so the self-test below can call
# this in a subshell and read the message without reddening the suite.
clamp_expired_verdict() { # width-input -> prints the verdict; 1 = blame the clamp, 2 = undecidable
  local w="$1" ctw ctl crc
  ctw=$(clamp_target "$w")
  ctl=$(GATE_FULL= GATE_BASE= GATE_JOBS="$ctw" timeout "$CLAMP_BUDGET" bash -c "cd '$SCRATCH' && bash $KIT_REL/run-gates.sh" 2>&1); crc=$?
  if [ "$crc" = 124 ]; then
    echo "canary: GATE_JOBS='$w' and its width-$ctw control BOTH expired - this host could not finish the fixture at any width, so the clamp is unproven either way"
    # 2, NOT 1. This branch already DECLINES to blame the clamp, and the caller red anyway - so
    # the canary reported "the clamp is broken" on the strength of a sentence saying it is
    # unproven. Naming a cause it never checked, which is the defect this unit exists to remove,
    # arriving through the arm that asserts it. The caller skips loudly on 2 and reds on 1.
    return 2
  else
    echo "canary: GATE_JOBS='$w' never terminated while its width-$ctw control finished - the clamp let it spin"
  fi
  return 1
}
cp "$SCRATCH/fx/instant.sh" "$SCRATCH/fx/slow.sh"; cp "$SCRATCH/fx/instant.sh" "$SCRATCH/fx/mid.sh"
# THE BUDGET IS THE HOST'S, MEASURED: one width-1 run of this same fixture, bounded only by a hang guard,
# and three times its seconds plus 30, never under 60. A subject that outlives THAT is three controls
# slow, which a host's noise does not explain.
if [ -z "$CLAMP_BUDGET_GIVEN" ]; then
  _cb0=$(date +%s)
  GATE_FULL= GATE_BASE= GATE_JOBS=1 timeout 1800 bash -c "cd '$SCRATCH' && bash $KIT_REL/run-gates.sh" >/dev/null 2>&1
  _cbt=$(( $(date +%s) - _cb0 ))
  CLAMP_BUDGET=$(( 3 * _cbt + 30 )); [ "$CLAMP_BUDGET" -ge 60 ] || CLAMP_BUDGET=60
  echo "canary: clamp — calibrated: a width-1 run of the fixture took ${_cbt}s, so each clamp run is bounded at ${CLAMP_BUDGET}s"
fi
for w in 0 -3 nonsense 99999999999999999999 999999999999999999999999999999; do
n=$((n+1))
n=$((n+1))
  # THE WIDTH ITSELF, with no clock at all: the resolved profile names the width the clamp produced.
  n=$((n+1))
  _cw=$(cd "$SCRATCH" && GATE_FULL= GATE_BASE= GATE_JOBS="$w" bash $KIT_REL/run-gates.sh --print-profile 2>/dev/null | awk -F'\t' '$1 == "width" { print $2 }')
  [ "$_cw" = "$(clamp_target "$w")" ] \
    || { echo "canary: GATE_JOBS='$w' resolved width [$_cw], wanted the clamp's [$(clamp_target "$w")]"; fail=1; }
  out=$(GATE_FULL= GATE_BASE= GATE_JOBS="$w" timeout "$CLAMP_BUDGET" bash -c "cd '$SCRATCH' && bash $KIT_REL/run-gates.sh" 2>&1); trc=$?
  if [ "$trc" = 124 ]; then
    clamp_expired_verdict "$w"; cv=$?
    if [ "$cv" = 2 ]; then
      echo "canary: SKIP the GATE_JOBS='$w' clamp arm - UNEXERCISED on this host, not passed"
    else
      fail=1
    fi
    continue
  fi
  printf '%s\n' "$out" | grep -q '^gates GREEN — 4/4 legs passed$' \
    || { echo "canary: GATE_JOBS='$w' did not clamp to a working width"; printf '%s\n' "$out" | tail -3 | sed 's/^/    /'; fail=1; }
done

# 3f-bis. TOOL-aPromptedMandate-13: BOTH outcomes of the expiry verdict, driven by the budget knob
#        rather than by an unlucky host. Without this the two branches ship unreachable, which is the
#        unfailable-check class the unit exists to remove, one level up. Each runs in a SUBSHELL so
#        the `return 1` it is supposed to emit is OBSERVED here instead of reddening this suite.
#
#        UNDECIDABLE: a budget nothing can finish inside makes the control expire too, and the
#        verdict must decline to blame the clamp.
#
#        `0.05`, NOT `0`. MEASURED on this node: `timeout 0 sleep 2` exits 0 - a zero duration means
#        NO LIMIT in coreutils, not an instant one. Written as 0 this arm ran the control with the
#        timeout disabled, the control finished, the spun branch fired, and the arm reported the
#        defect it was written to catch. It caught it in MY code, which is the arm working.
v=$( CLAMP_BUDGET=0.05 clamp_expired_verdict 0 2>&1 )
case "$v" in
  *"BOTH expired"*|*"unproven either way"*) ;;
  *) echo "canary: the expiry verdict did not report an undecidable host when its own control expired: $v"; fail=1 ;;
esac
#        SPUN: a budget the control comfortably finishes inside leaves the clamp as the difference.
#        It asserts the message ONLY when the control actually finished - on a loaded host it may
#        not, and an arm that reds there would be naming a cause it never checked, which is the
#        defect this whole unit removes. Reported as a loud skip instead of a silent pass.
v=$( clamp_expired_verdict 0 2>&1 )
case "$v" in
  *"the clamp let it spin"*)  ;;
  *"BOTH expired"*) echo "canary: SKIP the spun-outcome arm - this host could not finish the control inside its ${CLAMP_BUDGET}s budget, so the outcome it asserts was not produced" ;;
  *) echo "canary: the expiry verdict emitted neither outcome when its control was run: $v"; fail=1 ;;
esac
#        ...and the two outcomes are DISTINGUISHABLE, which is the whole point of the unit.
#        GUARDED THE WAY ITS NEIGHBOUR ALREADY IS, and for that neighbour's reason. When this host
#        cannot finish the control inside 60s BOTH runs legitimately report `BOTH expired`, the two
#        strings are equal, and an unguarded comparison then reds claiming the verdict is unreadable
#        - when what actually happened is that the second outcome was never produced. The arm
#        directly above already classifies such a host as a SKIP; this one used to red on it.
v_undec=$( CLAMP_BUDGET=0.05 clamp_expired_verdict 0 2>&1 )
v_spun=$(  clamp_expired_verdict 0 2>&1 )
case "$v_spun" in
  *"BOTH expired"*)
    echo "canary: SKIP the distinguishability arm - this host never produced the spun outcome, so the two messages were never both generated" ;;
  *)
    if [ "$v_undec" = "$v_spun" ]; then
      echo "canary: the two expiry outcomes emit the same message, so the verdict cannot be read"; fail=1
    fi ;;
esac

# 3g. a healthy leg is NEVER reported "(no result)" — the reader must not conclude a still-pending
#     leg is dead just because no job is RUNNING at the instant it looks.
#     This is a RACE, and the fixture is tuned to the condition that actually reproduces it rather
#     than to a plausible-looking one. MEASURED against the pre-fix reader: 30 instant legs at
#     WIDTH 1 fires 6 runs in 8, while widths 2, 4 and 8 fire 0 in 8 — at width 1 the reader
#     dispatches a worker and looks for its result immediately, which is the whole window. An earlier
#     version of this arm used the 4-leg manifest at mixed widths, reproduced at 1-in-40, and let the
#     pre-fix reader pass. Do not "simplify" this back to the shared fixture.
mkdir -p "$SCRATCH/many/${PFX}${KIT}" "$SCRATCH/many/fx"
cp "$SCRATCH/${PFX}${KIT}/run-gates.sh" "$SCRATCH/many/${PFX}${KIT}/run-gates.sh"
cp "$SCRATCH/fx/instant.sh" "$SCRATCH/many/fx/a.sh"
"$PYBIN" -c '
import json, sys
json.dump([{"name": "l%02d" % i, "argv": ["bash", "fx/a.sh"]} for i in range(30)],
          open(sys.argv[1], "w", newline="\n"), indent=1)
' "$SCRATCH/many/${PFX}gate-legs.json"
( cd "$SCRATCH/many" && git init -q --template= . ) >/dev/null 2>&1
#     The ABSENCE of "(no result)" is not on its own an assertion: a fixture that never ran has none
#     either. Two breakages were reproduced passing this arm silently — a missing manifest, and an
#     omitted `git init`, which is worse, because `git rev-parse --show-toplevel` then walks UP to the
#     parent scratch repo and the arm runs the 4-leg manifest at width 1: exactly the configuration
#     the comment above forbids, reported green. So assert the run HAPPENED first.
for rep in 1 2 3 4; do
  o=$( cd "$SCRATCH/many" && GATE_FULL= GATE_BASE= GATE_JOBS=1 bash $KIT_REL/run-gates.sh 2>&1 )
  printf '%s\n' "$o" | grep -q '^gates GREEN — 30/30 legs passed$' \
    || { echo "canary: the 30-leg width-1 fixture did not run — arm 3g proves nothing"
    n=$((n+1))
         printf '%s\n' "$o" | tail -3 | sed 's/^/    /'; fail=1; break; }
  case "$o" in
    *"(no result)"*) echo "canary: a healthy leg was reported (no result) — the reader gave up before its worker landed"
    n=$((n+1))
                     printf '%s\n' "$o" | grep -E "no result|RED" | sed 's/^/    /'; fail=1; break ;;
  esac
done

# 3h. the GUARD / SKIP path, and the advisory cache's survival across a scoped run.
#     This diff moved the run-or-skip decision into a serial pre-pass that materialises the literal
#     string `skip` into <i>.rc. That one file has THREE consumers: dispatch suppression, the
#     `GATE skip` branch, and the skips tally. Until this arm existed NO fixture declared a `guard`,
#     so none of the three ever executed and an unconditional-skip regression — every guarded leg
#     skipped regardless of the diff, the canonical green-while-checking-less shape this file exists
#     to forbid — kept the whole suite green BY CONSTRUCTION rather than by luck.
G="$SCRATCH/guarded"
mkdir -p "$G/${PFX}${KIT}" "$G/fx"
cp "$SCRATCH/${PFX}${KIT}/run-gates.sh" "$G/${PFX}${KIT}/run-gates.sh"
cp "$SCRATCH/fx/instant.sh" "$G/fx/a.sh"
cat > "$G/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "plain one", "argv": ["bash", "fx/a.sh"]},
  {"name": "guarded",   "argv": ["bash", "fx/a.sh"], "guard": ["never/touched.txt"]},
  {"name": "plain two", "argv": ["bash", "fx/a.sh"]}
]
JSON
( cd "$G" && git init -q --template= -b main . \
  && git add -A && git commit -qm fx ) >/dev/null 2>&1
# Pass 1 with no origin ref: BASE is unresolvable, changed() fails SAFE to "run", so all three legs
# execute and all three land a timing row. This is also the arm for that fail-safe.
o=$( cd "$G" && GATE_FULL= GATE_BASE= GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
n=$((n+1))
printf '%s\n' "$o" | grep -q '^gates GREEN — 3/3 legs passed$' \
  || { echo "canary: with no resolvable BASE a guarded leg did not fail safe to RUN"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
# Pass 2 with the remote's HEAD pinned: the guard path resolves and the unchanged leg must SKIP. The
# remote is named upstream, not origin, and it is CONFIGURED: the ladder reads configuration, and a node
# that names its remote after the project scopes like any other (TOOL-dLadderedRemote-2 AC4).
( cd "$G" && git remote add upstream ../upstream.git && git update-ref refs/remotes/upstream/main HEAD \
  && git symbolic-ref refs/remotes/upstream/HEAD refs/remotes/upstream/main ) >/dev/null 2>&1
for w in 1 4; do
n=$((n+1))
n=$((n+1))
n=$((n+1))
  o=$( cd "$G" && GATE_FULL= GATE_BASE= GATE_JOBS=$w bash $KIT_REL/run-gates.sh 2>&1 )
  printf '%s\n' "$o" | grep -q '^GATE skip  guarded  (unchanged vs main)$' \
    || { echo "canary: width $w printed no GATE skip line for a guarded, unchanged leg"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
  printf '%s\n' "$o" | grep -q '^gates GREEN — 2/2 legs passed (1 skipped)$' \
    || { echo "canary: width $w did not tally the skip (expected 2/2 passed, 1 skipped)"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
  [ "$(printf '%s\n' "$o" | grep '^GATE ' | sed -n 2p)" = "GATE skip  guarded  (unchanged vs main)" ] \
    || { echo "canary: width $w reported the skipped leg away from its manifest position"; fail=1; }
done
# C1: the skipped leg produced no timing this run. Its CACHED row from pass 1 must survive, or every
# diff-scoped run blanks the dispatch hint the next full run needs.
n=$((n+1))
grep -q '^guarded	' "$G/.git/gate-ledger.tsv" 2>/dev/null \
  || { echo "canary: the skipped leg's cached row was dropped by the ledger rewrite"; fail=1; }
# TOOL-dLadderedRemote-2 AC2: a second remote and none chosen is a REFUSAL the runner announces, naming
# GOV_REMOTE, and then the fail-safe: every guarded leg runs, and none is skipped against a guess.
( cd "$G" && git remote add origin ../origin.git && git update-ref refs/remotes/origin/main HEAD ) >/dev/null 2>&1
o=$( cd "$G" && GATE_FULL= GATE_BASE= GOV_REMOTE= GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
n=$((n+1))
printf '%s\n' "$o" | grep -q '^run-gates: no scope base — cannot choose a remote: .*export GOV_REMOTE=<remote>' \
  || { echo "canary: two remotes and none chosen did not announce the ladder's refusal"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
n=$((n+1))
printf '%s\n' "$o" | grep -q '^gates GREEN — 3/3 legs passed$' \
  || { echo "canary: with the ladder refusing, a guarded leg did not fail safe to RUN"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
( cd "$G" && git remote remove origin ) >/dev/null 2>&1

# 3h1. ONE MOVED LIST DECIDES EVERY PLAIN GUARD. TOOL-dQuietDisk-5 AC2 AC4 AC7. The guarded fixture
#     again, beside 3h's own because 3i reads that one's three legs: a plain directory guard against a
#     near-miss path, a glob guard, a planted failing diff, and a held record whose sha is the base.
#     Each case reds a different break: a guard matched as a substring skips nothing it should, a
#     failed diff read as clean skips every guarded leg, a recorded sha diffed again shows in the trace.
GM="$SCRATCH/guarded-moved"
mkdir -p "$GM/${PFX}${KIT}" "$GM/fx" "$GM/ga" "$GM/xga" "$GM/gax" "$GM/hk"
cp "$SCRATCH/${PFX}${KIT}/run-gates.sh" "$GM/${PFX}${KIT}/run-gates.sh"
cp "$KITDIR/gate-fingerprint.sh" "$GM/${PFX}${KIT}/" 2>/dev/null || true
cp "$SCRATCH/fx/instant.sh" "$GM/fx/a.sh"; cp "$SCRATCH/fx/instant.sh" "$GM/hk/h.test.sh"
printf 'f\n' > "$GM/ga/f"; printf 'f\n' > "$GM/xga/f"; printf 'f\n' > "$GM/gax/f"
cat > "$GM/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "plain one",  "argv": ["bash", "fx/a.sh"]},
  {"name": "dir guard",  "argv": ["bash", "fx/a.sh"], "guard": ["ga/"]},
  {"name": "glob guard", "argv": ["bash", "fx/a.sh"], "guard": ["fx/*.sh"]},
  {"name": "held kit",   "argv": ["bash", "hk/h.test.sh"], "subject": "kit", "guard": ["hk/"]}
]
JSON
( cd "$GM" && git init -q --template= -b main . && git add -A && git commit -qm fx ) >/dev/null 2>&1
check_gm_line() { # label · ERE one whole line of o must match
  n=$((n+1))
  printf '%s\n' "$o" | grep -qE -- "$2" || { echo "canary: one moved list — $1: no line matched /$2/ in:"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
}
# gax/f is the slice's BOUNDARY (TOOL-dQuietDisk-37 S8): a slice comparing only the guard's own bytes
# would match it under `ga/`, where xga/f grades the substring case.
printf 'x\n' >> "$GM/xga/f"; printf 'x\n' >> "$GM/gax/f"
o=$( cd "$GM" && GATE_FULL= GATE_BASE=HEAD GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
check_gm_line "near-miss paths xga/f and gax/f do not move guard ga/" '^GATE skip  dir guard  \(unchanged vs [^)]*\)$'
check_gm_line "control: an unmoved glob guard skips" '^GATE skip  glob guard  \(unchanged vs [^)]*\)$'
printf 'x\n' >> "$GM/ga/f"; printf '# moved\n' >> "$GM/fx/a.sh"
o=$( cd "$GM" && GATE_FULL= GATE_BASE=HEAD GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
check_gm_line "ga/f moves guard ga/" '^GATE ok    dir guard$'
check_gm_line "a moved fx/a.sh moves glob guard fx/*.sh, decided by its own diff" '^GATE ok    glob guard$'
( cd "$GM" && git checkout -q -- . ) >/dev/null 2>&1
o=$( cd "$GM" && GATE_FULL= GATE_BASE="$(cd "$GM" && git rev-parse HEAD:ga/f)" GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
check_gm_line "a failed diff (the base a blob) runs the plain-guarded leg" '^GATE ok    dir guard$'
check_gm_line "...and the glob-guarded one" '^GATE ok    glob guard$'
o=$( cd "$GM" && GATE_FULL=1 GATE_BASE= GATE_SELFTESTS=1 GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
check_gm_line "setup: the seed run executes the held leg" '^GATE ok    held kit$'
: > "$SCRATCH/gm.trace"
o=$( cd "$GM" && GATE_FULL= GATE_BASE=HEAD GATE_SELFTESTS=changed GIT_TRACE="$SCRATCH/gm.trace" GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
check_gm_line "a record at the base holds its leg" '^GATE held  held kit  \(kit, unchanged since [0-9a-f]{8}\)$'
o=$(<"$SCRATCH/gm.trace")
check_gm_line "control: the bar read its moved list once" ' diff --name-only --no-renames [0-9a-f]{40} --$'
n=$((n+1))
printf '%s\n' "$o" | grep -qE ' diff --name-only --no-renames [0-9a-f]{40}$' \
  && { echo "canary: one moved list — the held selection diffed a recorded sha equal to the base again"; fail=1; }
# THE ONE-DIFF RULE, read in the trace (TOOL-dQuietDisk-37 S8): a plain guard is answered from the moved
# list and never diffed alone, and a glob guard still falls back to its own diff. GIT_TRACE prints the
# plain guard bare and the glob in single quotes (measured with git 2.54.0, 2026-11-22). Red when
# check_plain_guard returns 1, and `ga/` is diffed by itself.
n=$((n+1))
printf '%s\n' "$o" | grep -qE ' diff --quiet [0-9a-f]{40} -- ga/$' \
  && { echo "canary: one moved list — the plain guard ga/ was diffed alone rather than answered from the moved list"; fail=1; }
check_gm_line "the glob guard fx/*.sh was decided by its own diff" " diff --quiet [0-9a-f]{40} -- 'fx/\*\.sh'$"

# 3h2. SUBJECT: a kit-subject leg is HELD unless asked, and GATE_FULL does not ask.
#     TOOL-dUnstalledConvoy-26. A kit self-test stages a break into a copy of a checker and asserts
#     the checker still catches it — a job that exists when the kit's source changes and not at all
#     in a repo that copy-installs the kit and never edits it. The `guard = ["{kit}/"]` those legs
#     used to lean on does NOT do that job: `changed()` returns 0 the instant GATE_FULL is set, and
#     .githooks/pre-push sets it whenever it decides a full run is owed, which is the one boundary an
#     adopter actually feels. So the decision is a declared subject, not a guard.
S="$SCRATCH/subject"
mkdir -p "$S/${PFX}${KIT}" "$S/fx"
cp "$SCRATCH/${PFX}${KIT}/run-gates.sh" "$S/${PFX}${KIT}/run-gates.sh"
# The FINGERPRINT script too: `gate-full-green` is written only when FPRINT_START is non-empty, and
# without this file the fingerprint is the empty string, so the stamp arm below would assert against
# a stamp no fixture can produce — passing for the wrong reason or failing for one.
cp "$KITDIR/gate-fingerprint.sh" "$S/${PFX}${KIT}/" 2>/dev/null || true
cp "$SCRATCH/fx/instant.sh" "$S/fx/a.sh"
cat > "$S/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "a repo leg",        "argv": ["bash", "fx/a.sh"], "subject": "repo"},
  {"name": "a kit self-test",   "argv": ["bash", "fx/a.sh"], "subject": "kit"},
  {"name": "an undeclared leg", "argv": ["bash", "fx/a.sh"]}
]
JSON
( cd "$S" && git init -q --template= -b main . \
  && git add -A && git commit -qm fx ) >/dev/null 2>&1

# OFF: the kit leg is held, and it is held with its OWN verb. Not `skip`, whose tail says
# `unchanged vs <branch>` — false here, since the leg is not unchanged, it is out of subject.
o=$( cd "$S" && GATE_FULL= GATE_SELFTESTS= GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
n=$((n+1))
printf '%s\n' "$o" | grep -q '^GATE held  a kit self-test  ' \
  || { echo "canary: a kit-subject leg was not HELD with the switch off"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
n=$((n+1))
printf '%s\n' "$o" | grep -q '^GATE held  a kit self-test  (unchanged vs' \
  && { echo "canary: the held leg reused the guard verb's tail, which claims it was unchanged"; fail=1; }
n=$((n+1))
printf '%s\n' "$o" | grep -q '^GATE ok    a repo leg$' \
  || { echo "canary: a repo-subject leg did not run with the switch off"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
# An UNDECLARED leg defaults to `repo` and RUNS. The other default would silently remove from every
# bar a leg whose descriptor never spoke about subjects at all.
n=$((n+1))
printf '%s\n' "$o" | grep -q '^GATE ok    an undeclared leg$' \
  || { echo "canary: an undeclared leg did not default to repo and run"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }

# GATE_FULL DOES NOT ASK. This is the arm the whole unit rests on: GATE_FULL means "ignore every
# guard", and a kit's own self-tests are not a guard. If this ever passes, every adopter is back to
# running them at the push boundary.
o=$( cd "$S" && GATE_FULL=1 GATE_SELFTESTS= GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
n=$((n+1))
printf '%s\n' "$o" | grep -q '^GATE held  a kit self-test  ' \
  || { echo "canary: GATE_FULL unlocked the kit-subject legs, which is the bypass this replaced"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }

# ON: the switch is the only thing that asks, and it asks for all of them.
o=$( cd "$S" && GATE_FULL= GATE_SELFTESTS=1 GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
n=$((n+1))
printf '%s\n' "$o" | grep -q '^GATE ok    a kit self-test$' \
  || { echo "canary: GATE_SELFTESTS=1 did not run the kit-subject leg"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
n=$((n+1))
printf '%s\n' "$o" | grep -q '^GATE held' \
  && { echo "canary: something was still held with the switch on"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
# ...and the switch state reaches the stamp, or a green cannot say what it covered and the push
# boundary has nothing to read. TOOL-dUnstalledConvoy-27 is the reader.
n=$((n+1))
grep -q '^selftests	1$' "$S/.git/gate-full-green" 2>/dev/null \
  || { echo "canary: a switch-ON green did not record the switch in its stamp"; fail=1; }
# ITS NEGATIVE CONTROL, and without it the field is unfalsifiable: an implementation that wrote an
# unconditional `1` passes every other arm in this file, and the push boundary's coverage predicate
# then reads every partial bar as a complete one. The row must be present and EMPTY, never absent —
# absent and empty read the same to a grep, and TOOL-dUnstalledConvoy-27 defaults a missing key to
# HELD, so the two agree; what must not happen is a `1`.
o=$( cd "$S" && GATE_FULL= GATE_SELFTESTS= GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
n=$((n+1))
grep -q '^selftests	1$' "$S/.git/gate-full-green" 2>/dev/null \
  && { echo "canary: a switch-OFF green recorded selftests=1 — the stamp claims a coverage the run did not have"; printf '%s\n' "$o" | grep '^gates' | sed 's/^/    /'; fail=1; }

# 3h3. THE HELD LEGS REACH THE ARITHMETIC: the run total, the recorded figure, and the chunk close.
#     TOOL-dUnstalledConvoy-31 and -32. Its parent gave the on-demand hold its own counter so it
#     would stay out of `skips`, which the full-green stamp conjoins. Kept out of `skips`, it was
#     also kept out of every figure `skips` feeds — so a bar that ran 43 of 85 legs printed
#     `85/85 legs passed`, and the chunk holding nothing but kit self-tests closed GREEN. Both
#     numbers are what a reader quotes, which is what makes this arithmetic worth an arm.
S2="$SCRATCH/heldmath"
mkdir -p "$S2/${PFX}${KIT}" "$S2/fx"
cp "$SCRATCH/${PFX}${KIT}/run-gates.sh" "$S2/${PFX}${KIT}/run-gates.sh"
cp "$KITDIR/gate-fingerprint.sh" "$S2/${PFX}${KIT}/" 2>/dev/null || true
cp "$SCRATCH/fx/instant.sh" "$S2/fx/a.sh"
# TWO CHUNKS, ONE OF EACH SHAPE. `mixed` proves the tally is per-chunk and does not swallow the
# chunk it appears in; `held` proves the all-held chunk changes verdict. A fixture with only the
# second would pass on a runner that called every chunk skipped.
cat > "$S2/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "m repo one", "argv": ["bash", "fx/a.sh"], "subject": "repo", "chunk": "mixed"},
  {"name": "m repo two", "argv": ["bash", "fx/a.sh"], "subject": "repo", "chunk": "mixed"},
  {"name": "m kit one",  "argv": ["bash", "fx/a.sh"], "subject": "kit",  "chunk": "mixed"},
  {"name": "h kit one",  "argv": ["bash", "fx/a.sh"], "subject": "kit",  "chunk": "held"},
  {"name": "h kit two",  "argv": ["bash", "fx/a.sh"], "subject": "kit",  "chunk": "held"}
]
JSON
( cd "$S2" && git init -q --template= -b main . \
  && git add -A && git commit -qm fx ) >/dev/null 2>&1

o=$( cd "$S2" && GATE_FULL= GATE_SELFTESTS= GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
# -31 AC1: the total is the count that RAN. Two repo legs ran, so the total is 2 and not 5.
n=$((n+1))
printf '%s\n' "$o" | grep -q '^gates GREEN — 2/2 legs passed' \
  || { echo "canary: the run total counted legs that were held rather than run"; printf '%s\n' "$o" | grep '^gates' | sed 's/^/    /'; fail=1; }
# -31 AC2: and it NAMES the held population, or the smaller number is a smaller lie — a bar that
# shrank with no explanation reads as a bar that shrank for reasons nobody recorded.
n=$((n+1))
printf '%s\n' "$o" | grep -q '^gates GREEN — 2/2 legs passed (3 held: 3 kit; GATE_SELFTESTS=1 runs the kit ones)$' \
  || { echo "canary: the summary did not name the held population beside the reduced total"; printf '%s\n' "$o" | grep '^gates' | sed 's/^/    /'; fail=1; }
# -31 AC3: the RECORDED figure is the printed one. Two call sites computing one number is how they
# come to disagree, and the record is what a later run and the push boundary read instead of stdout.
n=$((n+1))
vf="$S2/.git/gate-run/$(cat "$S2/.git/gate-run/current" 2>/dev/null)/verdict"
if [ -f "$vf" ]; then
  awk -F'\t' '$1=="ran" && $2==2 {ok=1} END{exit !ok}' "$vf" \
    || { echo "canary: the recorded run figure disagrees with the printed total"; awk -F'\t' '$1=="ran"||$1=="held"||$1=="skipped"' "$vf" | sed 's/^/    /'; fail=1; }
  n=$((n+1))
  awk -F'\t' '$1=="held" && $2==3 {ok=1} END{exit !ok}' "$vf" \
    || { echo "canary: the held count is not on the run record at all"; fail=1; }
else
  echo "canary: no verdict record was written, so the recorded-figure arms prove nothing"; fail=1
fi
# -32 AC1: an all-held chunk closes SKIPPED. The runner already had this rule for guard-skips and
# already asserted it in a comment; what it lacked was reachability from the newer skip kind.
n=$((n+1))
printf '%s\n' "$o" | grep -qE '^---- chunk held: skipped  \(0 ran, 0 failed, 0 skipped, 0 reused, 2 held\)$' \
  || { echo "canary: a chunk whose every leg was held closed green-by-absence"; printf '%s\n' "$o" | grep -- '---- chunk' | sed 's/^/    /'; fail=1; }
# -32 AC2: its control — a chunk that DID run stays green, and carries its own held tally. Without
# this a runner that called every chunk skipped would pass the arm above.
n=$((n+1))
printf '%s\n' "$o" | grep -qE '^---- chunk mixed: green  \(2 ran, 0 failed, 0 skipped, 0 reused, 1 held\)$' \
  || { echo "canary: a mixed chunk lost its held tally or changed verdict"; printf '%s\n' "$o" | grep -- '---- chunk' | sed 's/^/    /'; fail=1; }

# -31 AC4: with the switch ON nothing is held, so the total is the whole manifest and the note is
# gone. A note that survives a run with nothing to report is the same defect pointing the other way.
o=$( cd "$S2" && GATE_FULL= GATE_SELFTESTS=1 GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
n=$((n+1))
printf '%s\n' "$o" | grep -q '^gates GREEN — 5/5 legs passed$' \
  || { echo "canary: with the switch on the total was not the whole manifest, or a stale held note survived"; printf '%s\n' "$o" | grep '^gates' | sed 's/^/    /'; fail=1; }

# HELD BY POLICY (TOOL-dWitnessedBar-5 AC2, AC3). A selection record holding a quarantine row, a row
# naming a leg the manifest lacks, and a `kit` row naming a repo leg. The quarantined leg is held under
# GATE_SELFTESTS=1 too, writes no `.leg` row, and is named with its source; the unknown row prints one
# refusal; the kit row is ignored, so its repo leg RUNS, since a selection honoured as `kit` could hold
# any leg as a kit self-test; and the run record holds the file byte-equal as `selection`, with one
# `held.<n>` key per held leg.
cat > "$S2/sel.tsv" <<'SEL'
# planted
held	m repo one	quarantine	flaked 2 of 10
held	ghost leg	quarantine	no such leg
held	m repo two	kit	a selection naming the kit class
SEL
o=$( cd "$S2" && GATE_SELECTION="$S2/sel.tsv" GATE_FULL= GATE_SELFTESTS=1 GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
vd="$S2/.git/gate-run/$(cat "$S2/.git/gate-run/current" 2>/dev/null)"
n=$((n+1))
printf '%s\n' "$o" | grep -qx 'GATE held  m repo one  (quarantine, flaked 2 of 10)' \
  || { echo "canary: a quarantined leg under GATE_SELFTESTS=1 was not held with its source"; printf '%s\n' "$o" | grep 'm repo one' | sed 's/^/    /'; fail=1; }
n=$((n+1))
[ "$(printf '%s\n' "$o" | grep -c 'ghost leg, which the manifest lacks, ignored')" = 1 ] \
  || { echo "canary: a selection row naming no manifest leg did not print exactly one refusal"; fail=1; }
n=$((n+1))
printf '%s\n' "$o" | grep -q '^GATE ok    m repo two' \
  || { echo "canary: a selection's kit row held a repo leg"; printf '%s\n' "$o" | grep 'm repo two' | sed 's/^/    /'; fail=1; }
n=$((n+1))
cmp -s "$vd/selection" "$S2/sel.tsv" \
  || { echo "canary: the run record does not hold the selection byte-equal"; fail=1; }
# `m repo one` is manifest index 0, and its sibling `m repo two`, index 1, ran: the control that the
# record holds `.leg` rows at all, so the absence below is an absence and not an unwritten directory.
n=$((n+1))
{ [ ! -e "$vd/0.leg" ] && [ -f "$vd/1.leg" ]; } \
  || { echo "canary: a held leg wrote a .leg row, or the leg that ran wrote none"; fail=1; }
n=$((n+1))
awk -F'\t' '$1=="held" && $2==1 {c=1} $1=="held.1" && $2=="m repo one · quarantine · unrun" {k=1} END{exit !(c && k)}' "$vd/verdict" 2>/dev/null \
  || { echo "canary: the verdict record lacks the held leg's held.<n> key"; awk -F'\t' '$1 ~ /^held/' "$vd/verdict" 2>/dev/null | sed 's/^/    /'; fail=1; }
rm -f "$S2/sel.tsv"

# 3h3r. A QUARANTINED LEG IN `run` MODE RUNS OUTSIDE THE VERDICT. TOOL-dWitnessedBar-30 AC1. A selection
#      row's fifth field `run` executes the leg in its ordinary slot, past the guard that would skip it
#      on this unmoved tree, so it writes its `.leg` row for the flake record; its red is its `held.1`
#      result, `fail`, and never a failed leg, so the bar beside one green leg is GREEN.
S2R="$SCRATCH/heldrun"
mkdir -p "$S2R/${PFX}${KIT}" "$S2R/fx"
cp "$SCRATCH/${PFX}${KIT}/run-gates.sh" "$S2R/${PFX}${KIT}/run-gates.sh"
cp "$KITDIR/gate-fingerprint.sh" "$S2R/${PFX}${KIT}/" 2>/dev/null || true
cp "$SCRATCH/fx/instant.sh" "$S2R/fx/a.sh"
cp "$SCRATCH/fx/bad.sh" "$S2R/fx/red.sh"
cat > "$S2R/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "r steady", "argv": ["bash", "fx/a.sh"], "subject": "repo"},
  {"name": "r flaky",  "argv": ["bash", "fx/red.sh"], "subject": "repo", "guard": ["fx/red.sh"]}
]
JSON
( cd "$S2R" && git init -q --template= -b main . \
  && git add -A && git commit -qm fx ) >/dev/null 2>&1
printf '# planted\nheld\tr flaky\tquarantine\t2/10, ask ARCH-tFx-1\trun\n' > "$SCRATCH/heldrun.sel"
o=$( cd "$S2R" && GATE_SELECTION="$SCRATCH/heldrun.sel" GATE_FULL= GATE_SELFTESTS= GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 ); rc=$?
vd="$S2R/.git/gate-run/$(cat "$S2R/.git/gate-run/current" 2>/dev/null)"
n=$((n+1))
{ [ "$rc" = 0 ] && printf '%s\n' "$o" | grep -q '^gates GREEN'; } \
  || { echo "canary: a failing quarantined leg in run mode moved the verdict (exit $rc), so a quarantined flake still blocks"; printf '%s\n' "$o" | grep -E '^(gates|GATE)' | sed 's/^/    /'; fail=1; }
n=$((n+1))
[ -f "$vd/1.leg" ] \
  || { echo "canary: a quarantined leg in run mode wrote no .leg row, so no flake record can hold its result"; printf '%s\n' "$o" | grep 'r flaky' | sed 's/^/    /'; fail=1; }
n=$((n+1))
awk -F'\t' '$1=="held" && $2==1 {c=1} $1=="held.1" && $2=="r flaky · quarantine · fail" {k=1} END{exit !(c && k)}' "$vd/verdict" 2>/dev/null \
  || { echo "canary: the verdict record does not read held.1 ending quarantine · fail for the run-mode leg"; awk -F'\t' '$1 ~ /^(held|failed|verdict)/' "$vd/verdict" 2>/dev/null | sed 's/^/    /'; fail=1; }
rm -f "$SCRATCH/heldrun.sel"

# 3h4. AN ALL-HELD RUN REFUSES. TOOL-dUnstalledConvoy-26 AC10. A repository whose whole manifest is
#      kit-subject would otherwise print `gates GREEN — 0/0 legs passed` on every run forever while
#      executing not one leg, and stamp a record saying so. Measured before the fix: exit 0 and
#      exactly that line.
S3="$SCRATCH/allheld"
mkdir -p "$S3/${PFX}${KIT}" "$S3/fx"
cp "$SCRATCH/${PFX}${KIT}/run-gates.sh" "$S3/${PFX}${KIT}/run-gates.sh"
cp "$KITDIR/gate-fingerprint.sh" "$S3/${PFX}${KIT}/" 2>/dev/null || true
cp "$SCRATCH/fx/instant.sh" "$S3/fx/a.sh"
cat > "$S3/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "k one", "argv": ["bash", "fx/a.sh"], "subject": "kit"},
  {"name": "k two", "argv": ["bash", "fx/a.sh"], "subject": "kit"}
]
JSON
( cd "$S3" && git init -q --template= -b main . \
  && git add -A && git commit -qm fx ) >/dev/null 2>&1

o=$( cd "$S3" && GATE_FULL= GATE_SELFTESTS= GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 ); rc=$?
n=$((n+1))
[ "$rc" = 2 ] \
  || { echo "canary: an all-held run exited $rc, not the configuration-refusal code 2"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
n=$((n+1))
[[ $o == *'executed NOTHING'* ]] \
  || { echo "canary: an all-held run did not say it executed nothing"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
n=$((n+1))
[[ $o == *'GATE_SELFTESTS=1'* ]] \
  || { echo "canary: the refusal did not name the switch that would fix it"; fail=1; }
n=$((n+1))
printf '%s\n' "$o" | grep -q '^gates GREEN' \
  && { echo "canary: an all-held run reported a GREEN over an empty population"; fail=1; }

# ITS CONTROL, and it is what keeps the refusal narrow. The SAME manifest with one repo-subject leg
# added is an ordinary partial bar and must stay green — a refusal that fired here would red every
# adopter whose kits are all held, which is every adopter.
cat > "$S3/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "k one", "argv": ["bash", "fx/a.sh"], "subject": "kit"},
  {"name": "k two", "argv": ["bash", "fx/a.sh"], "subject": "kit"},
  {"name": "r one", "argv": ["bash", "fx/a.sh"], "subject": "repo"}
]
JSON
( cd "$S3" && git add -A && git commit -qm two ) >/dev/null 2>&1
o=$( cd "$S3" && GATE_FULL= GATE_SELFTESTS= GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 ); rc=$?
n=$((n+1))
{ [ "$rc" = 0 ] && printf '%s\n' "$o" | grep -q '^gates GREEN — 1/1 legs passed'; } \
  || { echo "canary: CONTROL — one repo-subject leg beside two held ones must still be a green partial bar, got rc=$rc"; printf '%s\n' "$o" | grep '^gates' | sed 's/^/    /'; fail=1; }
# ...and with the switch ON the all-held manifest is an ordinary full bar, not a refusal. The
# refusal is about a run that executed nothing, never about the subject values themselves.
o=$( cd "$S3" && GATE_FULL= GATE_SELFTESTS=1 GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 ); rc=$?
n=$((n+1))
{ [ "$rc" = 0 ] && printf '%s\n' "$o" | grep -q '^gates GREEN — 3/3 legs passed$'; } \
  || { echo "canary: CONTROL — with the switch on, the same manifest must run every leg, got rc=$rc"; printf '%s\n' "$o" | grep '^gates' | sed 's/^/    /'; fail=1; }

# M4 — THE REFUSAL LEAVES A RECORD. This runner's crash signal is a run directory with a header and
# NO verdict, so exiting between the two manufactures that signature for a deliberate refusal; and
# the durable summary would otherwise still carry the PREVIOUS run's `gates GREEN` for anyone who
# reads the file instead of the terminal.
cat > "$S3/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "k one", "argv": ["bash", "fx/a.sh"], "subject": "kit"},
  {"name": "k two", "argv": ["bash", "fx/a.sh"], "subject": "kit"}
]
JSON
( cd "$S3" && git add -A && git commit -qm allheld ) >/dev/null 2>&1
( cd "$S3" && GATE_FULL= GATE_SELFTESTS= GATE_JOBS=4 bash $KIT_REL/run-gates.sh >/dev/null 2>&1 )
n=$((n+1))
vf3="$S3/.git/gate-run/$(cat "$S3/.git/gate-run/current" 2>/dev/null)/verdict"
awk -F'\t' '$1=="verdict" && $2=="REFUSED"{ok=1} END{exit !ok}' "$vf3" 2>/dev/null \
  || { echo "canary: the all-held refusal left NO verdict record, which is this runner's crash signature"; fail=1; }
n=$((n+1))
grep -q 'gates REFUSED' "$S3/.git/gate-last-summary.txt" 2>/dev/null \
  || { echo "canary: the durable summary does not say the run was refused"; sed -n '$p' "$S3/.git/gate-last-summary.txt" 2>/dev/null | sed 's/^/    /'; fail=1; }
n=$((n+1))
grep -q 'gates GREEN' "$S3/.git/gate-last-summary.txt" 2>/dev/null \
  && { echo "canary: a refused run left a GREEN standing in the durable summary"; fail=1; }

# H5 — THE RED LINE'S DENOMINATOR IS WHAT RAN, the same figure the green line uses. `$n` is the whole
# manifest, so a red bar that held 42 legs reported `1/85 legs failed` — a ratio against a
# population it never ran, in the one line a reader looks at when something is broken.
mkdir -p "$S3/fx"
printf '#!/usr/bin/env bash\nexit 1\n' > "$S3/fx/red.sh"
cat > "$S3/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "k one", "argv": ["bash", "fx/a.sh"], "subject": "kit"},
  {"name": "k two", "argv": ["bash", "fx/a.sh"], "subject": "kit"},
  {"name": "r ok",  "argv": ["bash", "fx/a.sh"], "subject": "repo"},
  {"name": "r bad", "argv": ["bash", "fx/red.sh"], "subject": "repo"}
]
JSON
( cd "$S3" && git add -A && git commit -qm redbar ) >/dev/null 2>&1
o=$( cd "$S3" && GATE_FULL= GATE_SELFTESTS= GATE_JOBS=4 bash $KIT_REL/run-gates.sh 2>&1 )
n=$((n+1))
printf '%s\n' "$o" | grep -q '^gates RED — 1/2 legs failed' \
  || { echo "canary: the RED line's denominator is not the count that ran"; printf '%s\n' "$o" | grep '^gates' | sed 's/^/    /'; fail=1; }
n=$((n+1))
grep -q 'gates RED — 1/2 legs failed' "$S3/.git/gate-last-summary.txt" 2>/dev/null \
  || { echo "canary: the durable RED summary disagrees with stdout about the denominator"; fail=1; }

# 3i. GATE_FULL bypasses every guard. This is the invariant the whole diff-scoping scheme rests on:
#     `.githooks/pre-push` no longer sets it unconditionally: it DECIDES, and forces a total run
#     when no recorded full green covers the pushed tip. So a guard can now scope the
#     authoritative run too, and what bounds the damage is that obligation rather than a
#     too-narrow guard costs an early signal rather than a wrong merge verdict. Asserted against the
#     SAME fixture that skips without it, so the two readings differ only by the variable.
for w in 1 4; do
n=$((n+1))
n=$((n+1))
  o=$( cd "$G" && GATE_FULL=1 GATE_BASE= GATE_JOBS=$w bash $KIT_REL/run-gates.sh 2>&1 )
  printf '%s\n' "$o" | grep -q '^gates GREEN — 3/3 legs passed$' \
    || { echo "canary: GATE_FULL=1 at width $w did not run every leg past its guard"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
  printf '%s\n' "$o" | grep -q '^GATE skip' \
    && { echo "canary: GATE_FULL=1 at width $w still skipped a guarded leg"; fail=1; }
done

# 3i2. THE DOCS MODE. TOOL-dThriftyLanding-1. Under `GATE_DOCS_BASE` a leg that DECLARES `doc_reads`
#     runs only when a declared path moved since that base, in the net diff OR in any commit of the
#     range; a declared EMPTY list skips; a leg that declares nothing is untouched; GATE_FULL wins;
#     and a docs run never stamps a full green, because each docs skip counts as a skip. Every one of
#     those five is a different way to be wrong, so each has its own assertion, and the undeclared
#     and GATE_FULL rows are the controls proving the fixture can still RUN a leg.
D="$SCRATCH/docsmode"
mkdir -p "$D/${PFX}${KIT}" "$D/fx" "$D/notes"
cp "$SCRATCH/${PFX}${KIT}/run-gates.sh" "$D/${PFX}${KIT}/run-gates.sh"
cp "$KITDIR/gate-fingerprint.sh" "$D/${PFX}${KIT}/" 2>/dev/null || true
cp "$SCRATCH/fx/instant.sh" "$D/fx/a.sh"
# A leg that RECORDS what it inherited (closing review L3): the runner must withhold GATE_DOCS_BASE.
printf '#!/usr/bin/env bash\nprintf "%%s\\n" "${GATE_DOCS_BASE-unset}" > "$(git rev-parse --git-dir)/docs-env"\n' > "$D/fx/env.sh"
printf 'a\n' > "$D/notes/a.md"; printf 'b\n' > "$D/notes/b.md"
cat > "$D/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "env reader",   "argv": ["bash", "fx/env.sh"], "doc_reads": ["notes/"]},
  {"name": "reads b only", "argv": ["bash", "fx/a.sh"], "doc_reads": ["notes/b.md"]},
  {"name": "reads notes",  "argv": ["bash", "fx/a.sh"], "doc_reads": ["notes/"]},
  {"name": "reads none",   "argv": ["bash", "fx/a.sh"], "doc_reads": []},
  {"name": "undeclared",   "argv": ["bash", "fx/a.sh"]}
]
JSON
( cd "$D" && git init -q --template= -b main . \
  && git add -A && git commit -qm fx && printf 'a2\n' > notes/a.md && git commit -qam a ) >/dev/null 2>&1
_db=$( cd "$D" && git rev-parse HEAD~1 )
o=$( cd "$D" && GATE_FULL= GATE_BASE= GATE_SELFTESTS= GATE_DOCS_BASE=$_db GATE_JOBS=2 bash $KIT_REL/run-gates.sh 2>&1 )
n=$((n+1))
printf '%s\n' "$o" | grep -q '^GATE skip  reads b only  (docs-only: no path it reads moved)$' \
  || { echo "canary: a leg whose declared doc path did not move was not skipped in the docs mode"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
n=$((n+1))
printf '%s\n' "$o" | grep -q '^GATE ok    reads notes$' \
  || { echo "canary: a leg whose declared doc path moved did not run in the docs mode"; fail=1; }
n=$((n+1))
printf '%s\n' "$o" | grep -q '^GATE skip  reads none  (docs-only' \
  || { echo "canary: a declared EMPTY doc_reads list did not skip, so it reads the same as no declaration"; fail=1; }
n=$((n+1))
printf '%s\n' "$o" | grep -q '^GATE ok    undeclared$' \
  || { echo "canary: a leg declaring no doc_reads was narrowed by the docs mode"; fail=1; }
n=$((n+1))
printf '%s\n' "$o" | grep -q '^gates GREEN — 3/3 legs passed (2 skipped)$' \
  || { echo "canary: the docs-mode skips were not tallied"; fail=1; }
n=$((n+1))
[ "$(cat "$D/.git/docs-env" 2>/dev/null)" = unset ] \
  || { echo "canary: a leg inherited GATE_DOCS_BASE, which the runner must withhold: [$(cat "$D/.git/docs-env" 2>/dev/null)]"; fail=1; }
n=$((n+1))
[ -f "$D/.git/gate-full-green" ] \
  && { echo "canary: a docs-mode run stamped a full green it did not earn"; fail=1; }
o=$( cd "$D" && GATE_FULL=1 GATE_BASE= GATE_SELFTESTS= GATE_DOCS_BASE=$_db GATE_JOBS=2 bash $KIT_REL/run-gates.sh 2>&1 )
n=$((n+1))
printf '%s\n' "$o" | grep -q '^gates GREEN — 5/5 legs passed$' \
  || { echo "canary: GATE_FULL beside GATE_DOCS_BASE did not run every leg"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
# L3 (21): the POSITIVE control for the stamp-absence arm above — the same fixture, run whole, stamps.
n=$((n+1))
[ -f "$D/.git/gate-full-green" ] \
  || { echo "canary: the full run over the docs fixture stamped nothing, so the docs run's absence of a stamp proves nothing"; fail=1; }
# The reverted touch: b changes in one commit and is restored in the next, so its NET diff is empty.
( cd "$D" && printf 'b2\n' > notes/b.md && git commit -qam b2 && printf 'b\n' > notes/b.md && git commit -qam b ) >/dev/null 2>&1
o=$( cd "$D" && GATE_FULL= GATE_BASE= GATE_SELFTESTS= GATE_DOCS_BASE=$_db GATE_JOBS=2 bash $KIT_REL/run-gates.sh 2>&1 )
n=$((n+1))
printf '%s\n' "$o" | grep -q '^GATE ok    reads b only$' \
  || { echo "canary: a doc path touched and restored inside the range read as unmoved"; fail=1; }
# ...and the same touch on a SIDE branch merged with --no-ff (TOOL-dThriftyLanding-8). Git's default
# history simplification drops a side branch that nets to nothing on the path, and every landing here
# is a --no-ff merge, so the linear arm above cannot see this one.
_db2=$( cd "$D" && git rev-parse HEAD )
( cd "$D" && git checkout -q -b side && printf 'b3\n' > notes/b.md && git commit -qam b3 \
  && printf 'b\n' > notes/b.md && git commit -qam b && git checkout -q main \
  && printf 'a3\n' > notes/a.md && git commit -qam a3 && git merge -q --no-ff -m land side ) >/dev/null 2>&1
o=$( cd "$D" && GATE_FULL= GATE_BASE= GATE_SELFTESTS= GATE_DOCS_BASE=$_db2 GATE_JOBS=2 bash $KIT_REL/run-gates.sh 2>&1 )
n=$((n+1))
printf '%s\n' "$o" | grep -q '^GATE ok    reads b only$' \
  || { echo "canary: a doc path touched and restored on a merged side branch read as unmoved"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
o=$( cd "$D" && GATE_FULL= GATE_BASE= GATE_SELFTESTS= GATE_DOCS_BASE=no-such-rev GATE_JOBS=2 bash $KIT_REL/run-gates.sh 2>&1 )
n=$((n+1))
[[ $o == *'docs mode is OFF'* ]] \
  && printf '%s\n' "$o" | grep -q '^gates GREEN — 5/5 legs passed$' \
  || { echo "canary: an unresolvable GATE_DOCS_BASE did not turn the mode off ALOUD"; fail=1; }
# M4 (closing review): arm 1b's tracked-path rule at a PATH COMPONENT BOUNDARY, over a fixture. A
# string prefix of a tracked file (notes/a against notes/a.md) must fail; the directory must pass.
_tp=$( cd "$D" && "$PYBIN" -c '
import subprocess, sys
tracked = subprocess.run(["git", "ls-files"], capture_output=True, text=True).stdout.split()
for g in sys.argv[1:]:
    b = g.rstrip("/")
    print(g, "ok" if any(t == b or t.startswith(b + "/") for t in tracked) else "bad")
' notes/a notes/ notes/a.md | tr -d '\r' )
n=$((n+1))
[ "$_tp" = "notes/a bad
notes/ ok
notes/a.md ok" ] || { echo "canary: the component-boundary rule misgraded a fixture: $_tp"; fail=1; }
_rule=$(grep -c 't.startswith(b + "/") for t in tracked' "$0")
n=$((n+1))
[ "${_rule:-0}" -ge 2 ] || { echo "canary: arm 1b no longer uses the component-boundary rule this fixture grades"; fail=1; }

# 3j MOVED to run-gates.gov.test.sh (G3). It asserted that GOV's `.githooks/pre-push` forces the
#    full bar — a fact about gov's tree, sitting in the half whose whole contract is that every
#    assertion holds in ANY tree. An adopter has no such hook unless they also took push-main, which
#    is not in the default selection, so this arm was red on arrival in every default install.

# 4. THE HARDWARE PROFILE TABLE. The runner's knobs are DECLARED rather than computed from core
#    count alone, and the governing invariant is that no knob may ever turn a leg into a PASS or a
#    SKIP. Every arm below runs against a SCRATCH repo, never the real bar.
#
#    THE SELECTION ARMS DRIVE A FIXTURE TABLE, NOT THE SHIPPED ONE, and that is the whole design of
#    this section. The shipped table is DATA an adopter is expected to tune, so an arm keyed on its
#    figures is memory/gotchas/pin-copied-from-another-corpus.md — it would red on their tree while
#    saying nothing about it. A fixture whose thresholds this file writes is true everywhere, needs
#    no skip when the shipped table is edited or removed, and lets the arms name exact readings.
#    Exactly ONE arm reads the shipped table (4e), because its subject IS that file's own content.
P="$SCRATCH/prof"
# EVERY WRITE BELOW LANDS IN $P, INCLUDING A `<prefix>/gate-legs.json` and a `git init`.
# Assert first that $P is not inside the repo under test — by GIT IDENTITY, never by comparing path
# strings, because under MSYS one directory has two spellings and mount points are not symlinks. A
# scratch resolving into the real tree would overwrite the bar's own leg manifest with a two-leg
# fixture and re-initialise this repo's git dir.
#
# IT EXITS, and it runs BEFORE the mkdir. The first spelling printed REFUSING, set `fail=1`, and then
# performed every write it had just refused — there is no `set -e` here, so a message is not a stop.
# A guard that detects the corruption and then commits it is worse than none, because it also files a
# report saying it held.
if [ "$( cd "$P" 2>/dev/null && git rev-parse --show-toplevel 2>/dev/null )" = "$(unset GIT_DIR GIT_WORK_TREE;  cd "$ROOT" && git rev-parse --show-toplevel 2>/dev/null )" ]; then
  echo "canary: REFUSING — the section-4 scratch $P resolves to the repo under test, so its fixture writes would clobber the real gate-legs.json and rewrite this repo's commit identity. Nothing was written."
  exit 2
fi
n=$((n+1))
mkdir -p "$P/${PFX}${KIT}" "$P/fx" "$P/shim"
cp "$SCRATCH/${PFX}${KIT}/run-gates.sh" "$P/${PFX}${KIT}/run-gates.sh"
printf '#!/usr/bin/env bash\nexit 0\n'          > "$P/fx/a.sh"
# An ORPHAN plus a foreground sleep, because that pair is what the blocker was made of: the
# grandchild holds the leg's inherited write end open, and a pipe-captured leg then blocks for the
# whole hang no matter what `timeout` reports.
printf '#!/usr/bin/env bash\nbash -c "sleep 20" &\nsleep 20\nexit 0\n' > "$P/fx/sleeper.sh"
# A leg that IGNORES SIGTERM is the only thing that exercises the kill-after at all: `timeout` sends
# TERM at the bound and escalates to KILL only after `-k`, and that path exits 137 rather than 124.
# The first spelling mapped 124 alone, so the very case `-k` exists for reported as a bare exit code
# that reads like an OOM.
printf '#!/usr/bin/env bash\ntrap "" TERM\nsleep 25\nexit 0\n' > "$P/fx/stubborn.sh"
# A leg SIGKILLED BY SOMETHING THAT IS NOT THE CEILING. `timeout` returns 128+9 for a command killed
# by a signal, so the runner sees rc=137 from a kill it never ordered — an operator, an OOM killer or
# a CI cancel, staged without any of them and in about two seconds. Nothing else in this file
# produces a 137 whose ceiling did NOT fire, which is the whole class arm 4h-kill grades.
printf '#!/usr/bin/env bash\nsleep 2\nkill -9 $$\n' > "$P/fx/selfkill.sh"
cat > "$P/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "one", "argv": ["bash", "fx/a.sh"]},
  {"name": "two", "argv": ["bash", "fx/a.sh"]}
]
JSON
( cd "$P" && git init -q --template= . ) >/dev/null 2>&1
runp() { ( cd "$P" && env GATE_FULL= GATE_BASE= "$@" bash $KIT_REL/run-gates.sh 2>&1 ); }
profline() { printf '%s\n' "$1" | grep '^gate profile: ' | head -1; }
# A LEG's own measured seconds, from the timing cache the runner writes for the next run's dispatch
# hint. Truncated to an integer: the arm compares magnitudes and `[` cannot read a decimal.
leg_secs() { awk -F'\t' -v n="$1" '$1==n { printf "%d", $2 + 0 }' "$P/.git/gate-ledger.tsv" 2>/dev/null; }
profname() { profline "$1" | sed 's/^gate profile: //; s/  (.*//'; }

# THE FIXTURE TABLE the selection arms drive. Three rows, most-capable-first, zero-threshold
# catch-all last — the shape the grammar declares — with thresholds this file chose so the arms can
# name exact readings. It is INSTALLED as the scratch runner's own table, so no seam points at it and
# the ordinary derivation is what finds it: an arm driving GATE_PROFILES would be grading the seam
# rather than the path every real run takes.
printf 'big\t16\t24000\twidth=8,timeout=0\nsmall\t4\t0\twidth=4,timeout=0\nany\t0\t0\twidth=2,timeout=0\n' \
  > "$P/${PFX}${KIT}/gate-profiles.txt"

# 4a. the most-capable row is selected when BOTH its thresholds are met. Seams, not real hardware:
#     the node running this suite is whatever it is, and an arm that depends on that grades the box.
n=$((n+1))
got=$(profname "$(runp GATE_CORES=16 GATE_RAM_MB=32000)")
[ "$got" = big ] || { echo "canary: 16 cores and 32000 MB selected '$got', not the fixture's most-capable row 'big'"; fail=1; }

# 4b. THE RAM GUARD, which is the whole reason this table exists: cores alone are the wrong question
#     and the built-in formula cannot express this at all. SAME core count, a RAM reading below the
#     top row's threshold, and the selection must land on the middle row instead.
n=$((n+1))
got=$(profname "$(runp GATE_CORES=16 GATE_RAM_MB=8000)")
[ "$got" = small ] || { echo "canary: 16 cores and 8000 MB selected '$got', not the middle row 'small' — the RAM guard is not armed, and a high-core low-RAM box would take the widest profile"; fail=1; }

# 4c. unknown hardware lands on the LAST row by ordinary threshold matching, and says so. A detection
#     failure must cost SPEED, never COVERAGE, and the tag is how an operator tells the two apart
#     afterwards.
n=$((n+1))
n=$((n+1))
o=$(runp GATE_CORES=0 GATE_RAM_MB=0)
got=$(profname "$o")
[ "$got" = any ] || { echo "canary: unknown hardware selected '$got', not the table's last (catch-all) row 'any'"; fail=1; }
case "$(profline "$o")" in *'detection failed'*) ;; *) echo "canary: an unresolvable hardware reading was not tagged as a detection failure: $(profline "$o")"; fail=1 ;; esac
n=$((n+1))
printf '%s\n' "$o" | grep -q '^gates GREEN — 2/2 legs passed$' \
  || { echo "canary: a detection failure changed the VERDICT — a knob must only ever cost speed"; fail=1; }

# 4d. a profile name that resolves to nothing REFUSES, and lists the names that do exist. An
#     operator who mistyped a row name gets the roster, not a silent fall-through to some other row.
n=$((n+1))
n=$((n+1))
o=$(runp GATE_PROFILE=no-such-row-4f2a); rc=$?
[ "$rc" = 2 ] || { echo "canary: an unknown GATE_PROFILE exited $rc, not 2"; fail=1; }
printf '%s\n' "$o" | grep -q 'big' \
  || { echo "canary: the unknown-GATE_PROFILE refusal did not list the row names that do exist"; fail=1; }

# 4e. THE PINNED KNOB SET, and the ONE arm whose subject is the SHIPPED table rather than a fixture:
#     what it grades is that file's own content. It is the left-shift of the governing invariant. The
#     runner declares what it IMPLEMENTS; this pin declares what has been REVIEWED, and they are
#     deliberately two separate statements — a knob added to the table reds here until an author
#     edits this line, which is the moment they read the invariant. Collapsing the two would remove
#     the only forcing function a coverage knob would ever meet.
# `mempause` joined at TOOL-aGraftedHelix-7: it holds a dispatch while used memory is high and every
# hold ends, so it costs speed and never a leg — read against the invariant before it was pinned.
# `spawnpause` joined at TOOL-aSparedSpawn-2: the same holds on a second reading, the same release
# rules, so the same verdict against the invariant. `slots` joined at TOOL-aPairedSlots-1: it
# schedules bars and never legs.
PINNED_KNOBS="mempause slots spawnpause timeout wall width"
# THE RUNNER'S OWN SET IS GRADED TOO, not only the table's: a knob added to KNOWN_KNOBS that no row
# declares yet would otherwise pass this arm, which is the case TOOL-aSparedSpawn-2 AC7 names.
n=$((n+1))
_rkn=$(sed -n 's/^KNOWN_KNOBS="\([^"]*\)".*/\1/p' "$KITDIR/run-gates.sh" | head -1)
[ -n "${_rkn// /}" ] || { echo "canary: no KNOWN_KNOBS=\"…\" line read from $KITDIR/run-gates.sh, so the runner's set is compared against nothing"; fail=1; }
for k in $_rkn; do
  case " $PINNED_KNOBS " in *" $k "*) ;; *) echo "canary: run-gates.sh implements knob key '$k', which is not in this suite's pinned set ($PINNED_KNOBS). Read the governing invariant in the table's header before adding it: no knob may ever turn a leg into a PASS or a SKIP."; fail=1 ;; esac
done
PTBL="$KITREL/gate-profiles.txt"
n=$((n+1))
if [ ! -f "$PTBL" ]; then
  # ANNOUNCED, and counted, so the executed total does not move with the table's presence. A skip
  # that silently shrinks the count reds the floor with a message about arithmetic instead of a
  # message about what went ungraded.
  echo "canary: SKIP the pinned-knob arm — $PTBL is absent, so this tree declares no knobs to grade (the runner falls back to its built-in formula, which arm 4f drives on purpose)"
else
  tblknobs=$(grep -vE '^[[:space:]]*(#|$)' "$PTBL" | cut -f4 | tr ',' '\n' | sed 's/=.*//' | sort -u | tr '\n' ' ')
  # An EMPTY read makes the loop below unreachable, and an unreachable loop certifies the pin by
  # never comparing it — a table whose rows carry no fourth field reads empty here and would pass.
  [ -n "${tblknobs// /}" ] \
    || { echo "canary: $PTBL yielded NO knob keys, so the pinned-set comparison below would pass by finding nothing"; fail=1; }
  for k in $tblknobs; do
    case " $PINNED_KNOBS " in *" $k "*) ;; *) echo "canary: $PTBL declares knob key '$k', which is not in this suite's pinned set ($PINNED_KNOBS). Read the governing invariant in the table's header before adding it: no knob may ever turn a leg into a PASS or a SKIP."; fail=1 ;; esac
  done
fi

# 4f. THE ROLLBACK. An ABSENT table is a fallback, never a refusal: this kit deploys, and an adopter
#     may take it without the table. Deleting it restores the built-in formula, and this arm is what
#     proves that rather than hoping for it.
n=$((n+1))
n=$((n+1))
o=$(runp GATE_PROFILES=definitely/absent/gate-profiles.txt)
printf '%s\n' "$o" | grep -q '^gates GREEN — 2/2 legs passed$' \
  || { echo "canary: with no profile table the runner did not fall back and run every leg"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
case "$(profline "$o")" in *'built-in default'*) ;; *) echo "canary: the no-table run was not tagged as the built-in default: $(profline "$o")"; fail=1 ;; esac

# THE HOST PROBE that gates 4g and 4h. The runner DELIBERATELY degrades where `timeout` does not run,
# announcing the knob INERT and taking the width alone — a supported state, on a BSD base install or a
# minimal image. Asserting a timeout there reds an adopter's bar and blames the runner's override
# logic for a missing binary. `timeout` is RUN, never probed for on PATH, which is this tree's rule.
# (probed once, near the top, so arms 1c and 4g/4h can all gate on it)

# 4g. GATE_JOBS overrides the WIDTH ONLY. The row is still selected and still supplies every other
#     knob — an override that silently disabled the rest of the profile would make the table a lie
#     the moment anyone set a width.
printf 'solo\t0\t0\twidth=8,timeout=9\n' > "$P/fx/tbl-timeout.txt"
n=$((n+1))
n=$((n+1))
if [ "$HAVE_TIMEOUT" = 1 ]; then
  pl=$(profline "$(runp GATE_PROFILES=fx/tbl-timeout.txt GATE_JOBS=3)")
  case "$pl" in *'width 3,'*) ;; *) echo "canary: GATE_JOBS=3 did not reach the reported width: $pl"; fail=1 ;; esac
  case "$pl" in *'timeout 9s'*) ;; *) echo "canary: GATE_JOBS suppressed the row's OTHER knob — the override is not width-only: $pl"; fail=1 ;; esac
else
  echo "canary: SKIP arm 4g's timeout half — no working \`timeout\` on this host, so the runner's INERT branch is what runs (arm 4m grades that branch instead)"
  pl=$(profline "$(runp GATE_PROFILES=fx/tbl-timeout.txt GATE_JOBS=3)")
  case "$pl" in *'width 3,'*) ;; *) echo "canary: GATE_JOBS=3 did not reach the reported width: $pl"; fail=1 ;; esac
fi

# 4h. A LEG THAT OUTLIVES THE TIMEOUT IS RED, NAMED, AND THE RUN IS RED. Never a skip and never a
#     green: this knob converts an unbounded hang into a verdict, which is the one way a knob may
#     change coverage at all — upward. Recorded motivating failure: a leg that hung with zero output
#     and wedged a whole bar at 46 of 65.
#
#     WHAT THIS ARM MUST NOT ASSERT IS A COUNT. It first shipped pinning `1/2 legs failed`, and the
#     full bar duly red it: under an 8-wide bar the INSTANT fixture leg also outlived a one-second
#     budget, because spawning bash on a saturated box can take longer than that. The runner was
#     correct and the arm was grading the NODE — the same defect this file's arm 3c retired twice, one
#     level up. So the budget is generous enough that only the sleeper can plausibly exceed it, and
#     what is asserted is the SLEEPER's own row plus a RED verdict, whatever else the machine did.
printf 'tight\t0\t0\twidth=2,timeout=3\n' > "$P/fx/tbl-tight.txt"
cat > "$P/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "one", "argv": ["bash", "fx/a.sh"]},
  {"name": "sleeper", "argv": ["bash", "fx/sleeper.sh"]}
]
JSON
#
#     AND IT GRADES THE CLOCK, NOT ONLY THE MESSAGE. The first landing of this knob captured the timed
#     leg through a command substitution: `$( )` reads until EOF and EOF waits on the last inherited
#     write end, so an orphaned grandchild held the pipe and the worker blocked for the entire hang
#     while `timeout` reported 124. Measured 51.4 s against a 1 s bound — the verdict bounded, the
#     clock untouched, which is the one property the knob exists for. THIS ARM ASSERTED THE MESSAGE
#     AND PASSED, the fixture-passes-by-finding-nothing class this build names.
#
#     Graded against a CONTROL rather than a deadline: the same fixture, same runner, timeout OFF. An
#     absolute wall-clock budget would grade the NODE — the defect arm 3c retired twice and the defect
#     that red this very arm on the full bar. Load inflates both runs, so the DIFFERENCE survives it.
n=$((n+1))
n=$((n+1))
n=$((n+1))
n=$((n+1))
# arm 4h-kill's three, counted HERE for arm 4h's own reason: the floor is a count of EXECUTED
# assertions, so counting inside the guard drops the executed total by three on a host with no
# runnable `timeout` and reds a correct suite there.
n=$((n+1))
n=$((n+1))
n=$((n+1))
n=$((n+1))   # AC9's no-retry assertion beside them (TOOL-dDerivedDocket-26)
# THE SERIAL RETRY'S TAILS (TOOL-dDerivedDocket-26). A leg whose ceiling fired is now deferred and
# run once more alone, so arms 4h and stubborn pin the tail of that SECOND timeout. Each bar points
# `GATE_SPAWN_FLOOR` at a path that does not exist, so the floor as read is absent and the tail names
# the missing calibration on every host: with a floor this clone recorded, a loaded outer bar could
# read HOST and exit 4, and the arm would grade the node instead of the runner.
_nf4=$(mktemp -d) || { echo "canary: cannot create a scratch dir for arm 4h's floor"; exit 2; }
# tbl-loose is written OUTSIDE the guard for the same reason: the no-ceiling arm below the `fi`
# names this profile on every host, and a file written only inside the guard leaves that arm running
# under the runner's silent built-in fallback on a timeout-less box while claiming the profile. 4h
# still reads it from inside the guard, byte-identical. TOOL-aRatifiedRulings-4.
printf 'loose\t0\t0\twidth=2,timeout=0\n' > "$P/fx/tbl-loose.txt"
if [ "$HAVE_TIMEOUT" = 1 ]; then
  rm -f "$_nf4/floor"; o=$(runp GATE_PROFILES=fx/tbl-tight.txt GATE_SPAWN_FLOOR="$_nf4/floor")
  # THE LEG'S CLOCK, NOT THE PROCESS TREE'S. The first spelling subtracted two WHOLE-RUN wall clocks,
  # so the runner's fixed startup — measured at 19 s on node `a`, against a 17 s signal — sat inside
  # both terms along with its jitter. Three sequential pairs of this very fixture gave differences of
  # 12, 11 and 20 s against a threshold of 10, and under bar-shaped load the same arm measured 6, 8
  # and -3: actual REDs, accusing the runner of the blocker this commit fixed. Only the overhead MEAN
  # cancels between two runs; its jitter never does.
  #
  # The runner already writes each leg's own duration to the timing cache, so read THAT, between the
  # two runs — the control overwrites the row. Signal against measured constant is now ~20 s to ~0 s
  # rather than 17 s to 19 s; that ratio is the number to re-check before shortening the fixture.
  t_timed=$(leg_secs sleeper)
  printf '%s\n' "$o" | grep -q '^GATE FAIL  sleeper  (timed out after 3s, again on its serial retry; no spawn floor is recorded for this clone, so HOST was not measured)$' \
    || { echo "canary: a leg that outlived the per-leg timeout was not reported FAILED with a timeout tail"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
  printf '%s\n' "$o" | grep -q '^gates RED' \
    || { echo "canary: a timed-out leg did not make the run RED — a timeout must never read as a skip or a pass"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
  printf '%s\n' "$o" | grep -q '^GATE skip' \
    && { echo "canary: a timed-out leg was reported as a SKIP — the one thing a knob may never turn a leg into"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
  runp GATE_PROFILES=fx/tbl-loose.txt >/dev/null 2>&1
  t_ctl=$(leg_secs sleeper)
  { [ -n "$t_timed" ] && [ -n "$t_ctl" ]; } \
    || { echo "canary: the ledger carried no 'sleeper' row for one of the two runs, so the elapsed assertion could not look — an arm that could not measure has not measured (timed '${t_timed}', control '${t_ctl}')"; fail=1; }
  { [ -n "$t_timed" ] && [ -n "$t_ctl" ] && [ "$(( t_ctl - t_timed ))" -ge 10 ]; } \
    || { echo "canary: the per-leg timeout bounded the VERDICT and not the CLOCK — the sleeper leg itself took ${t_timed}s under a 3s bound against ${t_ctl}s untimed over the same 20s fixture. A knob that reports 124 while the worker blocks for the whole hang leaves the bar wedged exactly as it was before the knob existed."; fail=1; }
  # THE KILL-AFTER, driven by a leg that ignores TERM. Nothing else reaches it, and the tail is
  # accepted either way: which signal wins is the host's business, that the leg is NAMED is ours.
  cat > "$P/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "one", "argv": ["bash", "fx/a.sh"]},
  {"name": "stubborn", "argv": ["bash", "fx/stubborn.sh"]}
]
JSON
n=$((n+1))
  rm -f "$_nf4/floor"; o=$(runp GATE_PROFILES=fx/tbl-tight.txt GATE_SPAWN_FLOOR="$_nf4/floor")
  # THE TAIL MOVED WITH TOOL-aLeakedHandle-3 and this assertion accepts either signal winning, as it
  # always has — which one wins is the host's business. TERM winning still says `timed out after 3s`;
  # KILL winning now says `killed after <n>s, ceiling 3s`, and that is more honest about this very
  # path, because the leg ran the bound PLUS the five-second kill-after and the old line's `3s` was
  # already wrong by 5 s.
  printf '%s\n' "$o" | grep -qE '^GATE FAIL  stubborn  [(](timed out after 3s|killed after [0-9][0-9.]*s, ceiling 3s), again on its serial retry; no spawn floor is recorded for this clone, so HOST was not measured[)]$' \
    || { echo "canary: a leg that IGNORES SIGTERM was not reported with a timeout tail — the kill-after escalates to SIGKILL and that path exits 137, not 124, so it is the one case -k exists for"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }

  # 4h-kill. A KILLED LEG REPORTS THE SECONDS IT RAN, NOT THE CEILING IT NEVER REACHED. The class is
  #     a failure tail whose number disagrees with the ledger row for the same leg, and the arm grades
  #     that class rather than the rc=137 instance: it extracts whatever seconds the tail states and
  #     compares them against field 2 of the ledger, so any future branch that invents a number reds
  #     it too. Observed RED against the source before TOOL-aLeakedHandle-3, where the tail said the
  #     declared 600 and the ledger said 2.0xx — a factor of three hundred on one run.
  cat > "$P/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "one", "argv": ["bash", "fx/a.sh"]},
  {"name": "selfkilled", "argv": ["bash", "fx/selfkill.sh"], "ceiling": 600}
]
JSON
  # tbl-loose, so PROF_TIMEOUT is 0 and the leg's DECLARED 600 is the only bound in play: a tail
  # naming 600 can then only have come from the ceiling, never from the profile's fallback.
  o=$(runp GATE_PROFILES=fx/tbl-loose.txt)
  kt=$(printf '%s\n' "$o" | grep -m1 '^GATE FAIL  selfkilled  ')
  [ -n "$kt" ] \
    || { echo "canary: a leg SIGKILLed by its own command was not reported as a named FAIL — rc=137 is a RED naming its leg, whoever sent the signal"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
  # THE LIVENESS HALF IS INSIDE THE ASSERTION. An absent ledger row, or a tail this extraction did
  # not match, fails saying the arm could not measure — never quietly passes on two empty strings.
  ks=$(printf '%s\n' "$kt" | sed -n 's/.*after \([0-9][0-9.]*\)s.*/\1/p')
  kl=$(awk -F'\t' '$1=="selfkilled" { print $2; exit }' "$P/.git/gate-ledger.tsv" 2>/dev/null)
  { [ -n "$ks" ] && [ -n "$kl" ] && [ "$ks" = "$kl" ]; } \
    || { echo "canary: the failure tail for a killed leg states '${ks:-<no number found>}'s where gate-ledger.tsv records '${kl:-<no row>}'s for the same leg on the same run. The summary and the ledger must read ONE value from one file, or a diagnosis starts by picking which number to believe."; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
  case "$kt" in
    *"timed out"*) echo "canary: a leg killed at ${ks:-?}s under a declared ceiling of 600 was reported as having TIMED OUT. The ceiling never fired; rc=137 is what an operator, an OOM killer or a CI cancel produces too, and the verb may not claim a bound it cannot know about. Got: $kt"; fail=1 ;;
  esac
  # AC9 (TOOL-dDerivedDocket-26). The same kill is never DEFERRED: a 137 short of its bound did not have
  # its ceiling fire, so it is not retried, not printed as timed out, and never counted green on a retry.
  printf '%s\n' "$o" | grep -q '^GATE retry  selfkilled  ' \
    && { echo "canary: a leg SIGKILLed about 2 s into a 600 s ceiling was deferred for a serial retry — only a fired ceiling is retried: $(printf '%s\n' "$o" | grep '^GATE retry')"; fail=1; }

  cat > "$P/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "one", "argv": ["bash", "fx/a.sh"]},
  {"name": "sleeper", "argv": ["bash", "fx/sleeper.sh"]}
]
JSON
else
  echo "canary: SKIP arms 4h and 4h-kill — no working \`timeout\` on this host, so no leg can be bounded and the runner takes its INERT branch instead; arm 4m grades that branch. 4h-kill's fixture kills itself rather than waiting for a ceiling, but it still reads a tail the runner only builds under a live bound, so it skips with its sibling. The assertions are counted either way, so the executed total does not move with host capability."
fi
# 4h-nobound. A LEG KILLED WITH NO BOUND IN PLAY STILL NAMES THE SECONDS IT RAN. Same fixture as
#     4h-kill with the `ceiling` key DROPPED, so `runleg` execs it directly with `bound` at 0 and no
#     `timeout` is involved — which is why this arm sits OUTSIDE the guard: it is the one path that
#     needs no `timeout`, and on a timeout-less host EVERY leg runs unbounded, so that host is where
#     the branch is most reachable. The value is asserted byte for byte against the ledger row, the
#     liveness half inside the same assertion, and the third assertion pins the SHAPE: no ceiling
#     clause, because none was in play. Observed RED against the runner before TOOL-aLeakedHandle-9,
#     where the tail said `(exit 137)` and the ledger said 2.424. The red case is fixture-only by
#     class — every shipped leg declares a ceiling — which the ruling accepted with the class named:
#     memory/gotchas/staged-break-substitutes-a-synthetic-value.md.
cat > "$P/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "one", "argv": ["bash", "fx/a.sh"]},
  {"name": "selfkilled", "argv": ["bash", "fx/selfkill.sh"]}
]
JSON
n=$((n+1))
n=$((n+1))
n=$((n+1))
o=$(runp GATE_PROFILES=fx/tbl-loose.txt)
kt=$(printf '%s\n' "$o" | grep -m1 '^GATE FAIL  selfkilled  ')
[ -n "$kt" ] \
  || { echo "canary: a leg SIGKILLed with no bound in play was not reported as a named FAIL — rc=137 is a RED naming its leg, bound or no bound"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
ks=$(printf '%s\n' "$kt" | sed -n 's/.*after \([0-9][0-9.]*\)s.*/\1/p')
kl=$(awk -F'\t' '$1=="selfkilled" { print $2; exit }' "$P/.git/gate-ledger.tsv" 2>/dev/null)
{ [ -n "$ks" ] && [ -n "$kl" ] && [ "$ks" = "$kl" ]; } \
  || { echo "canary: the failure tail for a leg killed with NO ceiling states '${ks:-<no number found>}'s where gate-ledger.tsv records '${kl:-<no row>}'s for the same leg on the same run. The runner already read that value on this path and printed a bare exit code instead of it."; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
printf '%s\n' "$kt" | grep -qE '^GATE FAIL  selfkilled  [(]killed after [0-9][0-9.]*s[)]$' \
  || { echo "canary: a leg killed with no bound in play must read exactly (killed after Ns) — no ceiling clause for a ceiling that was never in play, no bare exit 137, no timeout it cannot have observed. Got: $kt"; fail=1; }
# The reset below is the restore: the arms after it read the row set they expect.
cat > "$P/${PFX}gate-legs.json" <<'JSON'
[
  {"name": "one", "argv": ["bash", "fx/a.sh"]},
  {"name": "two", "argv": ["bash", "fx/a.sh"]}
]
JSON

# 4i. THE REFUSALS. A silently ignored knob is a knob the operator believes they set, so a table the
#     runner cannot honour REFUSES rather than guessing. Each fixture below is load-bearing: against
#     the shipped table every one of these is unreachable, so an arm driving the real file would pass
#     by finding nothing — memory/gotchas/fixture-passes-by-finding-nothing.md.
printf '# c\ngood\t0\t0\twidth=2,timeout=0\nthis row has no tabs at all\n' > "$P/fx/tbl-malformed.txt"
printf 'good\t8\t0\twidth=8,turbo=1\nfallback\t0\t0\twidth=2,timeout=0\n'  > "$P/fx/tbl-badknob.txt"
printf 'toobig\t99\t0\twidth=8,timeout=0\n'                                > "$P/fx/tbl-nocatchall.txt"
n=$((n+1))
n=$((n+1))
o=$(runp GATE_PROFILES=fx/tbl-malformed.txt); rc=$?
[ "$rc" = 2 ] || { echo "canary: a malformed profile row exited $rc, not 2"; fail=1; }
printf '%s\n' "$o" | grep -q 'fx/tbl-malformed.txt:3:' \
  || { echo "canary: the malformed-row refusal did not name the file AND the line number: $o"; fail=1; }
n=$((n+1))
n=$((n+1))
o=$(runp GATE_PROFILES=fx/tbl-badknob.txt); rc=$?
[ "$rc" = 2 ] || { echo "canary: an unknown knob key exited $rc, not 2 — a knob the runner ignores is a knob the operator believes they set"; fail=1; }
printf '%s\n' "$o" | grep -q "turbo" \
  || { echo "canary: the unknown-knob refusal did not name the offending key: $o"; fail=1; }
n=$((n+1))
n=$((n+1))
o=$(runp GATE_CORES=1 GATE_RAM_MB=1 GATE_PROFILES=fx/tbl-nocatchall.txt); rc=$?
[ "$rc" = 2 ] || { echo "canary: a table matching NOTHING exited $rc, not 2 — unmatchable and absent are different states and only one is an operator error"; fail=1; }
printf '%s\n' "$o" | grep -q 'fx/tbl-nocatchall.txt' \
  || { echo "canary: the no-matching-row refusal did not name the table: $o"; fail=1; }

# 4j. THE LENGTH BOUND on every hardware reading, and nothing else observes it. Both `[ "$v" -gt 0 ]`
#     and `$(( ))` ERROR on an int64 overflow instead of comparing, which is how a 20-digit width
#     value once span the dispatch loop forever having executed ZERO legs. A rejected reading is
#     UNKNOWN, so the run still completes and every leg still runs.
for bad in 99999999999999999999 not-a-number; do
n=$((n+1))
n=$((n+1))
  o=$(runp GATE_CORES="$bad" GATE_RAM_MB="$bad")
  printf '%s\n' "$o" | grep -q '^gates GREEN — 2/2 legs passed$' \
    || { echo "canary: hardware seam '$bad' did not complete with every leg run"; printf '%s\n' "$o" | tail -3 | sed 's/^/    /'; fail=1; }
  case "$(profline "$o")" in *'detection failed'*) ;; *) echo "canary: hardware seam '$bad' was not rejected by the length bound: $(profline "$o")"; fail=1 ;; esac
done

# 4k. THE DETECTION CHAIN ITSELF. The GATE_CORES/GATE_RAM_MB seams BYPASS detection, so no arm above
#     this one exercises a single real source. A PATH shim fails the first core source and the first
#     RAM source; the runner must still resolve a profile, and its line must name the chain it walked
#     rather than reading like a first-source hit.
printf '#!/usr/bin/env bash\nexit 7\n' > "$P/shim/nproc"
printf '#!/usr/bin/env bash\nexit 7\n' > "$P/shim/getconf"
chmod +x "$P/shim/nproc" "$P/shim/getconf"
n=$((n+1))
n=$((n+1))
o=$( cd "$P" && env GATE_FULL= GATE_BASE= PATH="$P/shim:$PATH" bash $KIT_REL/run-gates.sh 2>&1 )
printf '%s\n' "$o" | grep -q '^gates GREEN — 2/2 legs passed$' \
  || { echo "canary: with its first core and RAM sources failing, the runner did not complete"; printf '%s\n' "$o" | tail -3 | sed 's/^/    /'; fail=1; }
case "$(profline "$o")" in
  *'via nproc,getconf'*) ;;
  *) echo "canary: the detection chain fell through but the line does not name the sources it tried: $(profline "$o")"; fail=1 ;;
esac
rm -f "$P/shim/nproc" "$P/shim/getconf"

# 4l. THE DECLARED SOURCE OF THE WIDTH IS NAMED WHERE A READER LOOKS. The unit repaired the charter's
#     stale `min(8, nproc)` and armed it there — and left the same formula in the two files closest to
#     the change, both of which SHIP. That is the two-answers-to-one-question class relocated rather
#     than removed, so the arm is here, in the half that travels, and grades the CLASS: both halves,
#     so a DELETED sentence cannot satisfy the negative alone.
for f in "$KITREL/run-gates.sh" "$KITREL/README.md"; do
n=$((n+1))
n=$((n+1))
  [ -f "$f" ] || { echo "canary: $f is absent, so the width-source arm would pass by finding nothing"; fail=1; continue; }
  grep -qF 'min(8, nproc)' "$f" \
    && { echo "canary: $f still states the built-in width formula, which describes only the absent-table fallback now — the width is declared in gate-profiles.txt and read from there"; fail=1; }
  grep -qF 'gate-profiles.txt' "$f" \
    || { echo "canary: $f never names gate-profiles.txt, so a reader of the kit is told where the width comes from by a file that no longer decides it"; fail=1; }
done

# 4m. THE INERT BRANCH. The runner supports a host with no working `timeout` by announcing the knob
#     dead and taking the width alone. Nothing drove that branch, so the announcement could have been
#     wrong or absent and every arm would still be green — and arms 4g/4h would have blamed the
#     runner's own logic for the missing binary. Driven with the PATH shim arm 4k already uses.
printf '#!/usr/bin/env bash\nexit 127\n' > "$P/shim/timeout"
chmod +x "$P/shim/timeout"
n=$((n+1))
n=$((n+1))
n=$((n+1))
o=$( cd "$P" && env GATE_FULL= GATE_BASE= PATH="$P/shim:$PATH" GATE_PROFILES=fx/tbl-timeout.txt bash $KIT_REL/run-gates.sh 2>&1 )
[[ $o == *'INERT'* ]] \
  || { echo "canary: with no working timeout the runner did not announce the knob INERT — a knob the operator set and the host cannot honour is worse than no knob"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
case "$(profline "$o")" in *'timeout off'*) ;; *) echo "canary: the INERT run still reported a live timeout on its visibility line: $(profline "$o")"; fail=1 ;; esac
printf '%s\n' "$o" | grep -q '^gates GREEN — 2/2 legs passed$' \
  || { echo "canary: an unusable timeout changed the VERDICT — a missing host binary must cost the knob, never a leg"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
rm -f "$P/shim/timeout"

# 4n. A DROPPED GATE_PROFILE ANNOUNCES ITSELF. The fallback branch cannot honour a row name, and used
#     to drop it in silence — while the SAME typo against a present table exits 2 listing the rows
#     that exist. One state fatal, the other invisible, for one operator error. Warned rather than
#     refused, because refusing would block the documented table-deletion rollback for anyone carrying
#     GATE_PROFILE in their environment.
n=$((n+1))
n=$((n+1))
o=$(runp GATE_PROFILE=whatever GATE_PROFILES=definitely/absent/gate-profiles.txt)
printf '%s\n' "$o" | grep -q '^gates GREEN — 2/2 legs passed$' \
  || { echo "canary: a dropped GATE_PROFILE stopped the fallback from running every leg"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
case "$(profline "$o")" in
  *'GATE_PROFILE ignored'*) ;;
  *) echo "canary: GATE_PROFILE was dropped without saying so on the durable visibility line: $(profline "$o")"; fail=1 ;;
esac

# 4o. THE DECLARED HALF OF EVERY COMPARISON IS LENGTH-BOUNDED TOO. `num_ok` bounds the DETECTED
#     readings and AC12 arms that; the row validator was digits-only, so a twenty-digit threshold
#     ERRORED instead of comparing and dropped the run to the catch-all with no refusal, and a
#     twenty-digit `timeout=` silently became `off` while disabling the very warning that would have
#     said so. Both fixtures are load-bearing: against the shipped table neither case is reachable.
printf 'huge\t99999999999999999999\t0\twidth=2,timeout=0\n' > "$P/fx/tbl-longthr.txt"
printf 'huge\t0\t0\twidth=2,timeout=99999999999999999999\n'  > "$P/fx/tbl-longknob.txt"
for f in tbl-longthr tbl-longknob; do
n=$((n+1))
n=$((n+1))
  o=$(runp GATE_PROFILES=fx/$f.txt); rc=$?
  [ "$rc" = 2 ] || { echo "canary: an over-long declared value in fx/$f.txt exited $rc, not 2 — a value the runner cannot compare must refuse, not be silently dropped"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
  printf '%s\n' "$o" | grep -q "fx/$f.txt:1:" \
    || { echo "canary: the over-long-value refusal for fx/$f.txt did not name the file AND the line: $o"; fail=1; }
done

# 4p. AN INDENTED COMMENT IS A COMMENT. The runner skipped `#` at column 0 only, while this file's own
#     comment filter strips leading blanks — so the two readers of one file disagreed about which
#     lines are even rows, and an indented note (which the shipped table's header explicitly invites)
#     killed the whole bar with a message about field counts.
printf '  # an indented note\n   \nfine\t0\t0\twidth=2,timeout=0\n' > "$P/fx/tbl-indent.txt"
n=$((n+1))
n=$((n+1))
o=$(runp GATE_PROFILES=fx/tbl-indent.txt); rc=$?
[ "$rc" = 0 ] || { echo "canary: an indented comment or a whitespace-only line was refused as a malformed row (exit $rc)"; printf '%s\n' "$o" | sed 's/^/    /'; fail=1; }
[ "$(profname "$o")" = fine ] \
  || { echo "canary: the row after an indented comment was not selected; got '$(profname "$o")'"; fail=1; }

# 4q. THE RAM GUARD SEES THE LIMIT THAT IS ENFORCED, not the host's. Every detection source reports
#     HOST physical memory, which inside a memory-capped container is not the number deciding whether
#     eight scratch repos fit — a 4 GB runner on a 512 GB host read 512 GB and selected the widest
#     row, the exact thrash this table exists to stop, in the environment the bar is scheduled to move
#     to. MIN rather than replace, so a bogus limit can only make the bar slower.
mkdir -p "$P/cg"
n=$((n+1))
n=$((n+1))
n=$((n+1))
printf '2147483648\n' > "$P/cg/memory.max"        # 2 GB, well under any real host reading
o=$( cd "$P" && env GATE_FULL= GATE_BASE= GATE_CGROUP_ROOT="$P/cg" bash $KIT_REL/run-gates.sh 2>&1 )
case "$(profline "$o")" in
  *'via '*'cgroup'*) ;;
  *) echo "canary: an enforced cgroup memory limit was not read, so the RAM guard cannot fire in a container: $(profline "$o")"; fail=1 ;;
esac
[ "$(profname "$o")" != "$(profname "$(runp)")" ] || echo "canary: SKIP the cgroup-selection half — this host already selects the same row at 2 GB, so the fixture cannot show the limit changing the choice"
printf 'max\n' > "$P/cg/memory.max"               # v2's no-limit spelling is UNKNOWN, never a reading
o=$( cd "$P" && env GATE_FULL= GATE_BASE= GATE_CGROUP_ROOT="$P/cg" bash $KIT_REL/run-gates.sh 2>&1 )
case "$(profline "$o")" in
  *cgroup*) echo "canary: the literal 'max' was taken as a memory READING rather than as no limit: $(profline "$o")"; fail=1 ;;
esac
#     BOTH SOURCES, in the loop shape the function walks. Every fixture first wrote only the v2
#     filename — including the one labelled "v1's sentinel" — so the v1 element was reached solely by
#     its readability guard failing, and a typo in that path would have been invisible. That is
#     fixture-passes-by-finding-nothing one arm over from where this fold closed it, and v1 is the
#     branch that matters on the older images this source was added for.
rm -f "$P/cg/memory.max"; mkdir -p "$P/cg/memory"
printf '2147483648\n' > "$P/cg/memory/memory.limit_in_bytes"     # v1, and the ONLY source present
n=$((n+1))
o=$( cd "$P" && env GATE_FULL= GATE_BASE= GATE_CGROUP_ROOT="$P/cg" bash $KIT_REL/run-gates.sh 2>&1 )
case "$(profline "$o")" in
  *'via '*'cgroup'*) ;;
  *) echo "canary: the cgroup v1 limit file was never opened, so the older images this source exists for are ungraded: $(profline "$o")"; fail=1 ;;
esac
n=$((n+1))
printf '9223372036854771712\n' > "$P/cg/memory/memory.limit_in_bytes"   # v1's sentinel, in v1's file
o=$( cd "$P" && env GATE_FULL= GATE_BASE= GATE_CGROUP_ROOT="$P/cg" bash $KIT_REL/run-gates.sh 2>&1 )
case "$(profline "$o")" in
  *cgroup*) echo "canary: the cgroup v1 no-limit sentinel was taken as a memory reading: $(profline "$o")"; fail=1 ;;
esac

#     AND THE SEAM OUTRANKS THE CAP. An operator who sets GATE_RAM_MB has bypassed detection by
#     definition, so capping it with ambient container state hands the box back the deciding vote in
#     the very arms written so the box could not decide — and disables the only escape hatch when the
#     cgroup reading is wrong. Measured: the threshold arms above are byte-for-byte an invocation that
#     selected a different row once a 2 GB limit existed, so the SHIPPED canary red inside any
#     memory-capped container. The deliberate UNKNOWN of GATE_RAM_MB=0 must survive it too.
rm -rf "$P/cg"; mkdir -p "$P/cg"
printf '2147483648\n' > "$P/cg/memory.max"
n=$((n+1))
n=$((n+1))
pl=$(profline "$( cd "$P" && env GATE_FULL= GATE_BASE= GATE_CGROUP_ROOT="$P/cg" GATE_CORES=16 GATE_RAM_MB=32000 bash $KIT_REL/run-gates.sh 2>&1 )")
case "$pl" in
  *cgroup*) echo "canary: an explicit GATE_RAM_MB was capped by the cgroup source — the seam bypasses detection by definition, and the shipped threshold arms would red inside any memory-capped container: $pl"; fail=1 ;;
esac
pl=$(profline "$( cd "$P" && env GATE_FULL= GATE_BASE= GATE_CGROUP_ROOT="$P/cg" GATE_CORES=0 GATE_RAM_MB=0 bash $KIT_REL/run-gates.sh 2>&1 )")
case "$pl" in
  *'detection failed'*) ;;
  *) echo "canary: GATE_RAM_MB=0 is a deliberate UNKNOWN and the cgroup source replaced it with a reading: $pl"; fail=1 ;;
esac
rm -rf "$P/cg"

# 5. THE BASE IS THE BRANCH POINT. A branch is graded on what IT changed, not on everything that
#    landed while it was open, so the baseline is the merge-base with the default branch — used
#    ONLY where it is a proper ancestor of HEAD, with the origin tip standing otherwise.
#
#    THE DIVERGED CASE IS THE ONLY ONE THAT SEPARATES THE TWO SEMANTICS, which is why it is built
#    here rather than asserted against the fixture above: that one points its remote ref at HEAD,
#    so merge-base == HEAD and both rules give the same answer. An arm that only used it would
#    grade a distinction it cannot see.
n=$((n+1))
BB=$(mktemp -d)
mkdir -p "$BB/${PFX}${KIT}" "$BB/${PFX}${LIB}" "$BB/fx" "$BB/ga" "$BB/gb"
cp "$KITDIR/run-gates.sh" "$KITDIR/gate-profiles.txt" "$BB/${PFX}${KIT}/" 2>/dev/null
cp "$KITDIR/gate-fingerprint.sh" "$BB/${PFX}${KIT}/" 2>/dev/null || true
cp "$ROOT/${LIB_DIR}/resolve-python.sh" "$BB/${PFX}${LIB}/" 2>/dev/null || true
printf '#!/usr/bin/env bash\nexit 0\n' > "$BB/fx/a.sh"
echo x > "$BB/ga/f"; echo y > "$BB/gb/f"
printf '%s\n' '[' \
  '  {"name": "ga leg", "argv": ["bash", "fx/a.sh"], "guard": ["ga/"]},' \
  '  {"name": "gb leg", "argv": ["bash", "fx/a.sh"], "guard": ["gb/"]}' \
  ']' > "$BB/${PFX}gate-legs.json"
( cd "$BB" && git init -q --template= -b main . \
   && git add -A && git commit -qm seed \
   && git remote add origin ../origin.git \
   && git update-ref refs/remotes/origin/main HEAD \
   && git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main ) >/dev/null 2>&1
# diverge: the branch touches ga/, then the default branch advances on gb/ only
( cd "$BB" && git checkout -q -b feature && echo edited > ga/f && git add -A && git commit -qm branch \
   && git checkout -q main && echo advanced > gb/f && git add -A && git commit -qm advance \
   && git update-ref refs/remotes/origin/main HEAD && git checkout -q feature ) >/dev/null 2>&1
bout=$( cd "$BB" && env GATE_FULL= GATE_BASE= bash $KIT_REL/run-gates.sh 2>&1 )
if printf '%s' "$bout" | grep -q '^GATE skip  gb leg'; then
  : # the branch never touched gb/, and against the BRANCH POINT it is unchanged
else
  echo "canary: on a diverged branch, a leg whose guard the BRANCH did not touch did not skip — the baseline is still the remote TIP, so every branch is graded on other people's commits"
  printf '%s\n' "$bout" | grep '^GATE ' | sed 's/^/    /'; fail=1
fi
n=$((n+1))
# THE CONTROL, and without it the arm above passes on a runner that skips everything: the leg the
# branch DID touch must still run.
printf '%s' "$bout" | grep -q '^GATE ok    ga leg' \
  || { echo "canary: the leg whose guard the branch DID touch was skipped too — the baseline is scoping away real changes"; fail=1; }
n=$((n+1))
# An unresolvable baseline runs EVERYTHING. Fail-safe, and it is the property that makes every
# scoping rule above safe to get wrong.
( cd "$BB" && git update-ref -d refs/remotes/origin/main; git symbolic-ref -d refs/remotes/origin/HEAD ) >/dev/null 2>&1
bout2=$( cd "$BB" && env GATE_FULL= GATE_BASE= bash $KIT_REL/run-gates.sh 2>&1 )
printf '%s' "$bout2" | grep -q '^GATE skip' \
  && { echo "canary: a leg skipped with NO resolvable baseline — the scoping rule does not fail safe"; fail=1; } || :
rm -rf "$BB"
# 6. CHUNKED REPORTING. Fixture-driven and true in any tree, so it ships; the assertion about
#    which chunk names THIS repo declares is the gov harness's, next door.
n=$((n+1))
CK=$(mktemp -d)
mkdir -p "$CK/${PFX}${KIT}" "$CK/${PFX}${LIB}" "$CK/fx" "$CK/g"
cp "$KITDIR/run-gates.sh" "$KITDIR/gate-profiles.txt" "$CK/${PFX}${KIT}/" 2>/dev/null
cp "$KITDIR/gate-fingerprint.sh" "$CK/${PFX}${KIT}/" 2>/dev/null || true
cp "$ROOT/${LIB_DIR}/resolve-python.sh" "$CK/${PFX}${LIB}/" 2>/dev/null || true
printf '#!/usr/bin/env bash\nexit 0\n' > "$CK/fx/a.sh"
echo g > "$CK/g/f"
# INTERLEAVED ON PURPOSE. The manifest is not grouped, so the reader's walk is a real permutation
# rather than an identity — an arm over an already-grouped fixture would pass on a runner that
# never grouped anything.
printf '%s\n' '[' \
  '  {"name": "alpha", "argv": ["bash", "fx/a.sh"], "chunk": "one"},' \
  '  {"name": "beta",  "argv": ["bash", "fx/a.sh"], "chunk": "two"},' \
  '  {"name": "gamma", "argv": ["bash", "fx/a.sh"], "chunk": "one"},' \
  '  {"name": "delta", "argv": ["bash", "fx/a.sh"]}' \
  ']' > "$CK/${PFX}gate-legs.json"
( cd "$CK" && git init -q --template= -b main . \
   && git add -A && git commit -qm seed ) >/dev/null 2>&1
cout=$( cd "$CK" && env GATE_FULL=1 bash $KIT_REL/run-gates.sh 2>&1 )
# SNAPSHOT THE SUMMARY NOW. Every run overwrites it, and the all-skipped fixture below runs a
# DIFFERENT manifest with different chunk names — so an assertion deferred to the end looks for
# this run's chunks in that run's file and reports a missing roll-up that is really a missing run.
csum=$(cat "$CK/.git/gate-last-summary.txt" 2>/dev/null)
order=$(printf '%s' "$cout" | grep -E '^GATE ok    ' | sed 's/^GATE ok    //' | tr '\n' ' ')
case "$order" in
  "alpha gamma beta delta "*) ;;
  *) echo "canary: chunked reporting did not group an interleaved manifest — legs reported as: $order"; fail=1 ;;
esac
n=$((n+1))
printf '%s' "$cout" | grep -qE '^---- chunk one: green  \(2 ran, 0 failed, 0 skipped, 0 reused, 0 held\)$' \
  || { echo "canary: the per-chunk verdict line is missing or off-grammar"; printf '%s\n' "$cout" | grep 'chunk' | sed 's/^/    /'; fail=1; }
n=$((n+1))
# A LEG WITH NO KEY falls into `default` rather than being dropped — a leg that vanishes from the
# report because nobody classified it is the quietest possible green-by-absence.
printf '%s' "$cout" | grep -q '^---- chunk default: green' \
  || { echo "canary: a leg carrying no chunk key did not report under a default chunk"; fail=1; }
n=$((n+1))
# AN ALL-SKIPPED CHUNK REPORTS AS SKIPPED, NEVER GREEN. One altitude above the same rule for a
# single leg, and the louder of the two: a green chunk line is what a reader scans for.
printf '%s\n' '[' \
  '  {"name": "guarded", "argv": ["bash", "fx/a.sh"], "guard": ["g/"], "chunk": "gone"},' \
  '  {"name": "free", "argv": ["bash", "fx/a.sh"], "chunk": "here"}' \
  ']' > "$CK/${PFX}gate-legs.json"
( cd "$CK" && git add -A && git commit -qm two \
   && { git remote add origin ../origin.git 2>/dev/null || :; } \
   && git update-ref refs/remotes/origin/main HEAD \
   && git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main ) >/dev/null 2>&1
sout=$( cd "$CK" && env GATE_FULL= GATE_BASE= bash $KIT_REL/run-gates.sh 2>&1 )
if printf '%s' "$sout" | grep -q '^GATE skip  guarded'; then
  printf '%s' "$sout" | grep -qE '^---- chunk gone: skipped' \
    || { echo "canary: a chunk whose every leg was skipped did not report as skipped"; printf '%s\n' "$sout" | grep 'chunk' | sed 's/^/    /'; fail=1; }
else
  echo "canary: the all-skipped chunk fixture did not skip anything, so that arm proves nothing"; fail=1
fi
n=$((n+1))
# ITS CONTROL: the chunk that did run must still be green, or a runner that called every chunk
# skipped would pass the arm above.
printf '%s' "$sout" | grep -qE '^---- chunk here: green' \
  || { echo "canary: the chunk that DID run was not reported green — the skipped verdict above is not discriminating"; fail=1; }
n=$((n+1))
# THE ROLL-UP IS DURABLE AND NOT ON STDOUT: per-chunk wall time belongs in a file, because a
# duration on a terminal line invites comparison between runs that are not comparable.
printf '%s' "$cout" | awk -F'\t' '$1=="chunk"{found=1} END{exit !found}' \
  && { echo "canary: the chunk roll-up leaked onto stdout"; fail=1; } || :
printf '%s\n' "$csum" | awk -F'\t' '$1=="chunk" && $2=="one"{found=1} END{exit !found}' \
  || { echo "canary: the durable summary carries no chunk roll-up row"; fail=1; }
rm -rf "$CK"
# ================================================================================================
# 4g. THE WHOLE-RUN WALL. TOOL-aQuenchedHarness-1. Five assertions over ONE scratch bar plus ONE
#     control, because the property is a RELATION between them: "the walled run ended sooner than
#     the unwalled one" is the only form that cannot pass on a fast box, and `TOOL-aProvenReuse-6`
#     records this suite's wall-clock arms flaking under fleet load when they assert a literal.
#
#     THE LEG SPAWNS A GRANDCHILD that outlives its parent's own sleep, because reaching the
#     descendant is the property MSYS is recorded failing
#     (`memory/builds/aPacedTurnstile/reviews/2026-08-20-review-TOOL-aPacedTurnstile-2.md` B1) and a
#     leg without one would grade a mechanism simpler than the shipped case.
_wd=$(mktemp -d) || { echo "canary: cannot create a scratch dir for the wall arms"; exit 2; }
mkdir -p "$_wd/${PFX}${KIT}" "$_wd/${PFX}${LIB}"
cp "$ROOT/$KITREL/run-gates.sh" "$ROOT/$KITREL/gate-profiles.txt" "$_wd/${PFX}${KIT}/" 2>/dev/null
cp "$ROOT/$KITREL/gate-fingerprint.sh" "$_wd/${PFX}${KIT}/" 2>/dev/null || true
cp "$ROOT/${LIB_DIR}/resolve-python.sh" "$_wd/${PFX}${LIB}/" 2>/dev/null || true
( cd "$_wd" && git init -q --template= -b main . ) >/dev/null 2>&1
printf 'x\n' > "$_wd/file.txt"
printf '#!/bin/sh\n( sleep 120 ) &\nsleep 120\n' > "$_wd/slow.sh"
printf '[\n { "name": "slow leg", "argv": ["bash", "slow.sh"], "chunk": "product", "subject": "repo", "ceiling": 600 }\n]\n' > "$_wd/legs.json"
( cd "$_wd" && git add -A && git commit -qm base ) >/dev/null 2>&1

# BOTH RUNS ARE BOUNDED FROM OUTSIDE, and both bounds sit far above anything either should reach:
# a runner whose wall is broken must RED this arm, never hang the suite that grades it.
#
# THE LEG SLEEPS 120s AND THE WALL IS 8s, so the two runs differ by about 112 seconds of LEG time
# while paying the SAME startup and teardown. That matters on this box: an earlier revision bounded
# the control at 45s and compared raw wall clock, and it failed 3/3 runs because a loaded bar spends
# 90-100s in startup and teardown alone -- the arm was grading the MACHINE, which is the class both
# TOOL-aProvenReuse-6 and TOOL-aScannedThrottle-7 record. Overhead is additive to both arms, so the
# DIFFERENCE survives any load this box can produce.
_ws=$(date +%s)
( cd "$_wd" && GATE_LEGS="$_wd/legs.json" GATE_FULL=1 GATE_JOBS=2 GATE_WALL=8 \
    timeout -k 5s 300 bash ${PFX}${KIT}/run-gates.sh ) > "$_wd/walled.out" 2>&1
_wrc=$?
_wel=$(( $(date +%s) - _ws ))
# THE WALLED RUN'S RECORD IS CAPTURED HERE, while it is the only one there is. Captured after
# the control below instead, `tail -1` selects the CONTROL's record -- later timestamp, and
# GREEN by design -- so the arm asserted RED against a run that was never walled and could not
# pass. It did not report as a broken arm either: the ticker fd-hold was eating this leg's whole
# 13200s ceiling, so execution never reached it. TOOL-aReapedSpinner-21.
_wrec=$(ls -1d "$_wd"/.git/gate-run/*/ 2>/dev/null | tail -1)

_cs=$(date +%s)
( cd "$_wd" && GATE_LEGS="$_wd/legs.json" GATE_FULL=1 GATE_JOBS=2 GATE_WALL=0 \
    timeout -k 5s 300 bash ${PFX}${KIT}/run-gates.sh ) > "$_wd/unwalled.out" 2>&1
_cel=$(( $(date +%s) - _cs ))

n=$((n+1))
[ "$_wrc" = 1 ] || { echo "canary: a bar whose leg outlived the 8s wall exited $_wrc — a breach must exit 1 as a VERDICT, never 0 (a green over legs it killed) and never 2 (a configuration refusal, which is how an early revision misreported a hang)"; fail=1; }
n=$((n+1))
grep -q 'gates RED — the 8s wall fired' "$_wd/walled.out" \
  || { echo "canary: the walled run printed no wall verdict; a breach that reports nothing is indistinguishable from a leg failure"; fail=1; }
n=$((n+1))
grep -q 'still running at the wall: slow leg' "$_wd/walled.out" \
  || { echo "canary: the wall verdict did not NAME the leg that had not returned"; fail=1; }
n=$((n+1))
# THE RELATION, not a literal. If the control did not outlast the walled run this arm proves
# nothing about the wall, and says so rather than passing.
# GRADED AS A MARGIN, not as an ordering: where startup dwarfs both runs, a bare `-lt` can pass on
# noise. The leg/wall gap is 112s; requiring 30 sits well inside it and well outside the jitter.
if [ "$(( _cel - _wel ))" -lt 30 ]; then
  echo "canary: the UNWALLED control finished in ${_cel}s against the walled run's ${_wel}s — a margin of"
  echo "canary: $(( _cel - _wel ))s where the leg/wall gap is 112s. Either the wall did not shorten the run,"
  echo "canary: or this box did not reproduce the unbounded case; either way the wall arms graded nothing."
  fail=1
fi
n=$((n+1))
grep -q 'wall 8s' "$_wd/walled.out" \
  || { echo "canary: the profile line does not report the wall, so an operator cannot see the bound the run is under"; fail=1; }
n=$((n+1))
# THE DURABLE RECORD MUST SAY RED TOO. The run record is written from `gate_verdict`, and a killed
# leg writes no .rc, so before this was fixed a breach could leave `verdict GREEN / ran 0 / failed 0`
# on disk while stdout said RED. That file's ABSENCE is this runner's documented crash signal, so a
# plausible green one is strictly worse than none.
{ [ -n "$_wrec" ] && [ -f "$_wrec/verdict" ] && grep -q "RED" "$_wrec/verdict"; } \
  || { echo "canary: the run record does not say RED after a wall breach (record: ${_wrec:-none}) — a breach that leaves a green durable verdict is the reassuring-zero class at the altitude of the whole bar"; fail=1; }
n=$((n+1))
# A BREACH MUST NOT STAMP A FULL GREEN. A killed leg writes no .rc, so `fails` stays 0 — the exact
# state that would let a wedged bar record a green the push boundary later trusts.
[ -f "$_wd/.git/gate-full-green" ] \
  && { echo "canary: a wall breach stamped gate-full-green — the stamp reads a variable the breach leaves untouched"; fail=1; } \
  || true
rm -rf "$_wd" 2>/dev/null || true

# ---- TOOL-aReapedSpinner-7: the TEARDOWN REAP -------------------------------------------------
# WHAT WAS BROKEN. The WALL path has walked and killed leg descendants since TOOL-aQuenchedHarness-1.
# The SIGNAL path never had: `cleanup` at the INT/TERM/HUP traps removed the scratch dir and released
# the turnstile and killed NOTHING, so a bar stopped by a signal -- a harness TaskStop, a Ctrl-C --
# deleted the directory its legs were writing into and left the whole tree running.
#
# EXERCISED DIRECTLY, not through a whole bar. `run_outstanding_reap` reads `$WORK/*.pid` and reaps
# each unfinished leg's tree; that is the unit of behaviour, and staging it needs a scratch dir with
# a pid file rather than a 26-minute gate run. Observed RED against the pre-change runner: the leg
# and its grandchild both survived.
_tdm="procmon-teardown-$$"
_tdw=$(mktemp -d)

# Two STRUCTURAL arms, and they say so: reading an order out of source is not observing it, but the
# order is the correctness here -- removing the scratch dir first is what turns a live leg into a
# process writing to a deleted path.
_tdc=$(grep -E '^cleanup\(\) \{' "$KITDIR/run-gates.sh")
case "$_tdc" in
  *run_outstanding_reap*rm\ -rf*) ;;
  *) echo "canary: test_signal_path_reaps_the_tree — cleanup does not reap BEFORE removing the scratch dir (structural): $_tdc"; fail=1 ;;
esac
n=$((n+1))
case "$_tdc" in
  *run_outstanding_reap*ts_release*ts_drop_ticket*) ;;
  *) echo "canary: test_teardown_reap_cannot_strand_the_turnstile — the release does not follow the reap (structural); a hung reap would strand a ticket and queue every later bar on this host"; fail=1 ;;
esac
n=$((n+1))
grep -q 'GATE_REAP_BOUND' "$KITDIR/run-gates.sh" \
  || { echo "canary: test_walked_and_killed_are_reported_apart — the teardown reap declares no bound (structural)"; fail=1; }
n=$((n+1))

# The FUNCTIONAL arm. Source only the reaping functions; the runner is not run.
(
  ROOT=$(cd "$KITDIR/../.." && pwd)
  # The suite already resolved one at :42. Re-deriving it here as a bare `python` is the
  # retired launcher idiom the resolver leg bans, and it bans it because the MS-Store
  # stub answers `command -v` and exits 9009 without running anything.
  CEILINGS_LIVE=0
  PROCMON_OK=0
  # PYBIN is inherited from the enclosing suite scope.
  WORK="$_tdw"
  # shellcheck disable=SC1090
  eval "$(sed -n '/^read_ps_table() {/,/^}/p;/^print_process_rows() {/,/^}/p;/^read_process_rows() {/,/^}/p;/^scan_descendants() {/,/^}/p;/^remove_descendants() {/,/^}/p;/^run_leg_reap() {/,/^}/p;/^GATE_REAP_BOUND=/p;/^run_outstanding_reap() {/,/^}/p' "$KITDIR/run-gates.sh")"
  bash -c "bash -c 'sleep 300 # $_tdm-gc' & sleep 300 # $_tdm-leg" &
  _tdleg=$!
  sleep 2
  echo "$_tdleg" > "$WORK/1.pid"
  _tdgc=$(ps -ef | grep -F "$_tdm-gc" | grep -vc grep)
  [ "$_tdgc" -ge 1 ] || { echo "canary: the teardown fixture staged no grandchild, so this arm proves nothing"; exit 2; }
  run_outstanding_reap
  sleep 2
  _tdgc2=$(ps -ef | grep -F "$_tdm-gc" | grep -vc grep)
  _tdlg2=$(ps -ef | grep -F "$_tdm-leg" | grep -vc grep)
  [ "$_tdgc2" -eq 0 ] && [ "$_tdlg2" -eq 0 ] && exit 0
  echo "canary: the teardown reap left $_tdgc2 grandchild(ren) and $_tdlg2 leg(s) running"
  exit 1
) || fail=1
n=$((n+1))
for _p in $(ps -ef | grep -F "$_tdm" | grep -v grep | awk '{print $2}'); do kill -9 "$_p" 2>/dev/null; done
rm -rf "$_tdw" 2>/dev/null || true

# ================================================================================================
# 7. RED ATTRIBUTION, REPORT-ONLY. TOOL-dDerivedDocket-23. `GATE_ATTRIBUTE=<R>` re-runs each red leg
#    at R and classifies it by five rules, first match wins. Every arm below drives the REAL runner
#    over a TWO-COMMIT fixture — commit one is R, the working tree is L — and asserts the verdict a
#    rule must produce, so deleting any one rule lets its leg fall through to a later one and reds
#    here. The runner's exit is asserted too, because the attribution is report-only.
#
#    One fixture carries a leg per rule branch; the KF3 touch, the unresolvable R, the one-red-leg
#    summary, the wall cut and the two replayed records each need a state of their own.
AT=$(mktemp -d) || { echo "canary: cannot create a scratch dir for the attribution arms"; exit 2; }
ATL="$(dirname "$KIT_REL")/gate-legs.json"   # the manifest beside the runner's kit dir, derived
build_attr_fixture() { # dir — R committed, L in the working tree
  local d=$1 k
  mkdir -p "$d/$KIT_REL" "$d/alt" "$d/chk2" "$d/data" "$d/other"
  for k in off c f; do mkdir -p "$d/sig-$k"; done
  for k in 2 3 5 6 8 9 10 11 12 13 14 15 16 17; do mkdir -p "$d/fx$k"; done
  cp "$KITDIR/run-gates.sh" "$KITDIR/lib-attribute.sh" "$KITDIR/lib-verdict.sh" "$KITDIR/gate-profiles.txt" "$d/$KIT_REL/" 2>/dev/null
  cp "$KITDIR/gate-fingerprint.sh" "$d/$KIT_REL/" 2>/dev/null || true
  ( cd "$d" && git init -q --template= -b main . ) >/dev/null 2>&1
  # Rename detection ON whatever the host's config says: off, `cmpmoved` would pass on any read.
  git -C "$d" config diff.renames true
  # THREE SIGNATURE LEGS, each in a directory of its own with its data OUTSIDE it: a checker's
  # directory is its comparator, so a data file beside it would read every change to it as OWN.
  for k in off c f; do
    printf '#!/usr/bin/env bash\nn=$(grep -c . data/%s.txt)\necho "offenders $n"\n[ "$n" = 0 ]\n' "$k" > "$d/sig-$k/count.sh"
    printf '#!/usr/bin/env bash\ncat data/%s.txt\n' "$k" > "$d/sig-$k/list.sh"
    printf 'a\n' > "$d/data/$k.txt"
  done
  # The rewrites L's manifest points its signatures at. Never run, which is what the arms assert.
  printf '#!/usr/bin/env bash\necho a\n' > "$d/alt/const.sh"
  printf '#!/usr/bin/env bash\ngrep -v "^b$" data/f.txt\n' > "$d/alt/filter.sh"
  # A signature whose keys carry no position: offenders are `OFF ` lines, wherever they sit.
  printf '#!/usr/bin/env bash\n! grep -q "^OFF " data/i.txt\n' > "$d/chk2/count.sh"
  printf '#!/usr/bin/env bash\ngrep "^OFF " data/i.txt\n' > "$d/chk2/keys.sh"
  printf 'OFF k1\n' > "$d/data/i.txt"
  printf '#!/usr/bin/env bash\necho "FAIL constant"\nexit 1\n' > "$d/fx2/same.sh"
  printf '#!/usr/bin/env bash\ncat data/g.txt\nexit 1\n' > "$d/fx3/g.sh"; printf 'FAIL x\n' > "$d/data/g.txt"
  printf '#!/usr/bin/env bash\ncase "$(cat data/five.txt)" in pass) exit 0;; esac\necho "FAIL five"\nexit 1\n' > "$d/fx5/g.sh"
  printf 'pass\n' > "$d/data/five.txt"
  printf '#!/usr/bin/env bash\necho "FAIL six $1"\nexit 1\n' > "$d/fx6/a.sh"
  printf '#!/usr/bin/env bash\necho "FAIL eight $(cat fx8/helper.txt)"\nexit 1\n' > "$d/fx8/c.sh"; printf 'one\n' > "$d/fx8/helper.txt"
  printf '#!/usr/bin/env bash\ncat data/nine.txt\nexit 1\n' > "$d/fx9/e.sh"; printf 'FAIL r\n' > "$d/data/nine.txt"
  printf '#!/usr/bin/env bash\nsleep 30\n' > "$d/fx10/t.sh"
  printf '#!/usr/bin/env bash\ncase "$(cat data/eleven.txt)" in slow) sleep 30;; esac\necho "FAIL eleven"\nexit 1\n' > "$d/fx11/s.sh"
  printf 'slow\n' > "$d/data/eleven.txt"
  printf '#!/usr/bin/env bash\necho "FAIL k"\nkill -9 $$\n' > "$d/fx12/k.sh"
  printf '#!/usr/bin/env bash\ntrap "" TERM\nsleep 30\n' > "$d/fx13/st.sh"
  printf '#!/usr/bin/env bash\necho "FAIL self"\nexit 1\n' > "$d/fx14/c.sh"
  printf '#!/usr/bin/env bash\necho "FAIL $(cat rootconf.txt)"\nexit 1\n' > "$d/fx15/r.sh"; printf 'one\n' > "$d/rootconf.txt"
  # TWO lines, so the byte rule (offenders 2) and a wrongly-run L signature (offenders 1) differ.
  printf '#!/usr/bin/env bash\necho "FAIL lonely"\necho "second line"\nexit 1\n' > "$d/fx16/l.sh"
  # A constant red whose helper L moves out of its directory (TOOL-dPlumbTally-2 S2). The helper's text
  # is in no other file, so git pairs the move and porcelain names its new path alone.
  printf '#!/usr/bin/env bash\necho "FAIL seventeen"\nexit 1\n' > "$d/fx17/c.sh"
  printf 'the helper only the moved-comparator leg has\n' > "$d/fx17/helper.txt"
  # THE HOST DECIDES WHICH CEILING LEGS EXIST. Without a runnable `timeout` no ceiling fires, and
  # the three legs whose verdict IS a fired ceiling would grade the box rather than the rule.
  {
    printf '[\n'
    for k in off c f; do
      printf '  {"name": "sig %s", "argv": ["bash", "sig-%s/count.sh"], "signature": ["bash", "sig-%s/list.sh"]},\n' "$k" "$k" "$k"
    done
    printf '%s\n' '  {"name": "siginh", "argv": ["bash", "chk2/count.sh"], "signature": ["bash", "chk2/keys.sh"]},'
    printf '%s\n' '  {"name": "lonelysig", "argv": ["bash", "fx16/l.sh"]},'
    printf '%s\n' '  {"name": "same", "argv": ["bash", "fx2/same.sh"]},'
    printf '%s\n' '  {"name": "gained", "argv": ["bash", "fx3/g.sh"]},'
    printf '%s\n' '  {"name": "absent", "argv": ["bash", "fx4/new.sh"]},'
    printf '%s\n' '  {"name": "greenr", "argv": ["bash", "fx5/g.sh"]},'
    printf '%s\n' '  {"name": "argvd", "argv": ["bash", "fx6/a.sh", "one"]},'
    printf '%s\n' '  {"name": "cmp", "argv": ["bash", "fx8/c.sh"]},'
    printf '%s\n' '  {"name": "cmpself", "argv": ["bash", "fx14/c.sh"]},'
    printf '%s\n' '  {"name": "rootconf", "argv": ["bash", "fx15/r.sh"]},'
    printf '%s\n' '  {"name": "cmpmoved", "argv": ["bash", "fx17/c.sh"]},'
    printf '%s\n' '  {"name": "empty", "argv": ["bash", "fx9/e.sh"]},'
    if [ "$HAVE_TIMEOUT" = 1 ]; then
      printf '%s\n' '  {"name": "timed", "argv": ["bash", "fx10/t.sh"], "ceiling": 2},'
      printf '%s\n' '  {"name": "rslow", "argv": ["bash", "fx11/s.sh"], "ceiling": 3},'
      printf '%s\n' '  {"name": "stubborn", "argv": ["bash", "fx13/st.sh"], "ceiling": 1},'
    fi
    printf '%s\n' '  {"name": "kill0", "argv": ["bash", "fx12/k.sh"]}'
    printf ']\n'
  } > "$d/$ATL"
  ( cd "$d" && git add -A && git commit -qm R ) >/dev/null 2>&1
  # ---- L
  for k in off c f; do printf 'a\nb\n' > "$d/data/$k.txt"; done
  printf 'unrelated, above the inherited offender\n\nOFF k1\n' > "$d/data/i.txt"
  printf 'an unrelated tracked file\n' > "$d/other/new.txt"
  printf 'FAIL x\nextra\n' > "$d/data/g.txt"
  mkdir -p "$d/fx4"; printf '#!/usr/bin/env bash\necho "FAIL new"\nexit 1\n' > "$d/fx4/new.sh"   # untracked at L, absent at R
  printf 'fail\n' > "$d/data/five.txt"
  printf 'two\n' > "$d/fx8/helper.txt"
  printf '#!/usr/bin/env bash\necho "FAIL self"\necho "edited"\nexit 1\n' > "$d/fx14/c.sh"
  printf 'two\n' > "$d/rootconf.txt"
  mv "$d/fx17/helper.txt" "$d/other/moved.txt"
  : > "$d/data/nine.txt"
  printf 'fail\n' > "$d/data/eleven.txt"
  # L's manifest: a changed argv, a row R never had, and three signature REWRITES that must not run.
  "$PYBIN" -c '
import json, sys
p = sys.argv[1]
legs = json.load(open(p))
for l in legs:
    if l["name"] == "argvd":
        l["argv"] = ["bash", "fx6/a.sh", "two"]
    if l["name"] == "sig c":
        l["signature"] = ["bash", "alt/const.sh"]
    if l["name"] == "sig f":
        l["signature"] = ["bash", "alt/filter.sh"]
    if l["name"] == "lonelysig":
        l["signature"] = ["bash", "alt/const.sh"]
legs.insert(1, {"name": "newrow", "argv": ["bash", "fx2/same.sh"]})
open(p, "w", newline="\n").write(json.dumps(legs, indent=1) + "\n")
' "$d/$ATL"
  ( cd "$d" && git add -A ) >/dev/null 2>&1
  # `fx4/new.sh` stays UNTRACKED: tracked, it would be a comparator file the diff adds, and read OWN.
  ( cd "$d" && git rm -q --cached fx4/new.sh ) >/dev/null 2>&1
}
run_attr_bar() { # dir · VAR=value… — the runner's merged output
  local d=$1; shift
  # AMBIENT KNOBS CLEARED, because this suite runs as a leg of a bar that may have set them: another
  # manifest, a reuse pass or a short wall would grade the outer bar's settings instead of the rule.
  ( cd "$d" && env GATE_FULL= GATE_BASE= GATE_LEGS= GATE_REUSE= GATE_WALL= GATE_JOBS=6 "$@" bash $KIT_REL/run-gates.sh 2>&1 )
}
check_attr_line() { # output · leg · expected fragment of its line · label
  n=$((n+1))
  local got; got=$(printf '%s\n' "$1" | grep -F "GATE attr  $2  " | head -1)
  case "$got" in
    *"$3"*) : ;;
    *) echo "canary: attribution — $4: wanted \`GATE attr  $2  …$3…\`, got: ${got:-<no attr line>}"; fail=1 ;;
  esac
}

A1="$AT/a1"; build_attr_fixture "$A1"
a1out=$(run_attr_bar "$A1" GATE_ATTRIBUTE=HEAD); a1rc=$?
n=$((n+1))
[ "$a1rc" = 1 ] || { echo "canary: attribution is REPORT-ONLY, and a red bar with GATE_ATTRIBUTE set exited $a1rc rather than 1"; fail=1; }
# AC1 — sets, never counts: one offender inherited plus one own is MIXED 1/1; a fixed offender plus
# two new ones is MIXED 0/2, which a count comparison would read as one inherited and one own.
check_attr_line "$a1out" "sig off" "MIXED · inherited 1 · own 1" "AC1 one inherited offender and one own"
# AC10 — the grader is R's: L's constant-line and filtering rewrites are never run, so both still read
# MIXED; a signature only L declares grades nothing; a changed argv is OWN naming argv.
check_attr_line "$a1out" "sig c" "MIXED · inherited 1 · own 1" "AC10 an L-only constant-line signature is ignored"
check_attr_line "$a1out" "sig f" "MIXED · inherited 1 · own 1" "AC10 an L-only filtering wrapper is ignored"
check_attr_line "$a1out" "lonelysig" "INHERITED · offenders 2" "AC10 a signature only L declares is never run: the byte rule counts both lines"
check_attr_line "$a1out" "argvd" "OWN · its argv differs" "AC10/AC14 a changed argv"
# AC13's runner half — an unrelated line above an inherited offender and an unrelated tracked file
# leave a position-free signature INHERITED; AC14's last leg is the same shape.
check_attr_line "$a1out" "siginh" "INHERITED · offenders 1" "AC13 an unrelated insertion above an inherited offender"
# AC4 — without a signature, byte-identical normalised output is INHERITED and one gained line MIXED.
check_attr_line "$a1out" "same" "INHERITED · offenders 1" "AC4 byte-identical output"
check_attr_line "$a1out" "gained" "MIXED" "AC4 one gained line with its FAIL line unchanged"
# AC2 / AC11 — a checker the branch edited, a helper beside it, a root conf its bytes name.
check_attr_line "$a1out" "cmpself" "OWN · the diff against R touches its comparator: fx14/c.sh" "AC2 the checker itself edited"
check_attr_line "$a1out" "cmp" "OWN · the diff against R touches its comparator: fx8/helper.txt" "AC11 a helper beside the checker"
check_attr_line "$a1out" "rootconf" "OWN · the diff against R touches its comparator: rootconf.txt" "AC11 a root conf the checker names"
# TOOL-dPlumbTally-2 — a helper moved OUT of the checker's directory. The first check is the fixture's
# own: git must pair the move, or the second would pass on a read that follows renames.
n=$((n+1))
_a1chg=$'\n'$(git -C "$A1" diff --name-only HEAD --)$'\n'
[[ $_a1chg == *$'\nother/moved.txt\n'* && $_a1chg != *$'\nfx17/helper.txt\n'* ]] \
  || { echo "canary: attribution — the cmpmoved fixture staged no move git reads as a rename, so its arm proves nothing"; fail=1; }
check_attr_line "$a1out" "cmpmoved" "OWN · the diff against R touches its comparator: fx17/helper.txt" "TOOL-dPlumbTally-2 a helper moved out of the checker's directory"
# AC3 — an argv file absent at R and an L output that normalises to nothing are both DEAD PROBE.
check_attr_line "$a1out" "absent" "DEAD PROBE · R's argv file" "AC3 an argv file absent at R"
check_attr_line "$a1out" "empty" "DEAD PROBE" "AC3 an empty L output with a non-zero exit"
# AC14 — every classifier branch.
check_attr_line "$a1out" "newrow" "OWN · no row in R's manifest" "AC14 a leg absent from R's manifest"
check_attr_line "$a1out" "greenr" "OWN · green at R; the tracked tree differs from HEAD" \
  "AC14 a leg green at R, from a tree whose staged edits no commit holds (TOOL-cFencedWalk-1 AC1)"
check_attr_line "$a1out" "kill0" "INHERITED" "AC14 a bound-0 rc-137 kill falls through to rule 5"
if [ "$HAVE_TIMEOUT" = 1 ]; then
  check_attr_line "$a1out" "timed" "CONTENDED · timed out after 2s; not re-run at R" "AC14 rc 124 under a positive bound"
  check_attr_line "$a1out" "stubborn" "CONTENDED · killed after" "AC14 rc 137 under a positive bound, its seconds at or past it"
  check_attr_line "$a1out" "rslow" "DEAD PROBE · R's run hit its 3s ceiling" "AC14 an R copy past its ceiling"
else
  n=$((n+3))
  echo "canary: SKIP the three ceiling arms of section 7 — this host has no runnable 'timeout -k', so no ceiling can fire and a CONTENDED verdict cannot be staged here"
fi
# AC3's record — one TAB row per red leg, in the declared column order, the full R sha, reason LAST.
# Nine columns since TOOL-dDerivedDocket-24 inserted age, owner sha8 and owner id before the reason;
# ten since TOOL-dWitnessedBar-3 inserted `blocks` ninth, which no handed value reads `block` on every row.
n=$((n+1))
_a1rec=$(ls -1d "$A1"/.git/gate-run/*/ 2>/dev/null | tail -1)
_a1sha=$(git -C "$A1" rev-parse HEAD)
_a1red=$(printf '%s\n' "$a1out" | grep -c '^GATE FAIL  ')
if [ -f "${_a1rec}attribution" ]; then
  awk -F'\t' -v sha="$_a1sha" -v m="$_a1red" '
    NF != 10 || $5 != sha || $2 !~ /^(OWN|INHERITED|ENVIRONMENT|MIXED|CONTENDED|DEAD PROBE)$/ || $9 != "block" { bad = 1 }
    END { exit (bad || NR != m) }' "${_a1rec}attribution" \
    || { echo "canary: attribution — AC3 the run record's attribution file is not one leg·verdict·inherited·own·R-sha·age·owner·owner-id·blocks·reason row per red leg, blocks reading block"; head -3 "${_a1rec}attribution" | sed 's/^/    /'; fail=1; }
else
  echo "canary: attribution — AC3 the runner printed its GATE attr lines and wrote no attribution record"; fail=1
fi
n=$((n+1))
printf '%s\n' "$a1out" | grep -qE "^attributed [0-9]+ of $_a1red red legs against ${_a1sha:0:8} · DEAD PROBE [0-9]+ · verdict.blocks every-red, none handed · $_a1red blocking$" \
  || { echo "canary: attribution — the summary line is missing or does not count every red leg"; fail=1; }
# The R worktree is gone after the run: a trap that forgot it leaves a registered worktree per bar.
n=$((n+1))
[ "$(git -C "$A1" worktree list | grep -c .)" = 1 ] \
  || { echo "canary: attribution — the R worktree outlived the run"; git -C "$A1" worktree list | sed 's/^/    /'; fail=1; }
# AC1's second half — the same leg after L fixed R's offender and added two others.
printf 'b\nc\n' > "$A1/data/off.txt"
a1b=$(run_attr_bar "$A1" GATE_ATTRIBUTE=HEAD)
check_attr_line "$a1b" "sig off" "MIXED · inherited 0 · own 2" "AC1 a fixed offender plus two new ones"
# AC14's last clause — an R that does not resolve makes every red a DEAD PROBE and says why.
a1c=$(run_attr_bar "$A1" GATE_ATTRIBUTE=no-such-rev)
check_attr_line "$a1c" "same" "DEAD PROBE · R 'no-such-rev' does not resolve" "AC14 an unresolvable R"
n=$((n+1))
printf '%s\n' "$a1c" | grep -qE "^attributed 0 of [0-9]+ red legs against no-such-rev, which does not resolve" \
  || { echo "canary: attribution — the summary does not name the unresolvable R"; fail=1; }
# AC5 — KF3: once the diff against R touches the runner, a red identical at both ends is OWN.
printf '# a KF3 touch\n' >> "$A1/$KIT_REL/run-gates.sh"
a1d=$(run_attr_bar "$A1" GATE_ATTRIBUTE=HEAD)
check_attr_line "$a1d" "same" "OWN · KF3" "AC5 the diff touches the runner"
git -C "$A1" checkout -q -- "$KIT_REL/run-gates.sh" 2>/dev/null
# AC3's summary over ONE red leg, driven through a second TRACKED manifest.
A3="$AT/a3"; mkdir -p "$A3/$KIT_REL"
cp "$KITDIR/run-gates.sh" "$KITDIR/lib-attribute.sh" "$KITDIR/lib-verdict.sh" "$KITDIR/gate-profiles.txt" "$A3/$KIT_REL/" 2>/dev/null
( cd "$A3" && git init -q --template= -b main . ) >/dev/null 2>&1
printf '[\n  {"name": "absent", "argv": ["bash", "fx4/new.sh"]}\n]\n' > "$A3/$ATL"
( cd "$A3" && git add -A && git commit -qm R ) >/dev/null 2>&1
mkdir -p "$A3/fx4"; printf '#!/usr/bin/env bash\necho "FAIL new"\nexit 1\n' > "$A3/fx4/new.sh"
a3out=$(run_attr_bar "$A3" GATE_ATTRIBUTE=HEAD)
n=$((n+1))
printf '%s\n' "$a3out" | grep -qE '^attributed 0 of 1 red legs against [0-9a-f]{8} · DEAD PROBE 1 · verdict.blocks every-red, none handed · 1 blocking$' \
  || { echo "canary: attribution — AC3 a leg that cannot run at R did not read \`attributed 0 of 1 red legs\`"; printf '%s\n' "$a3out" | grep -E '^(GATE attr|attributed)' | sed 's/^/    /'; fail=1; }

# TOOL-cFencedWalk-1 — THE CONTROL AT L'S OWN COMMIT. A leg green at R used to read OWN, which is
# wrong where only content the commit does not hold reds it: R and the control both run in a clean
# checkout. `env leg` reds while an ignored, untracked `junk/x` exists; `own leg` reds once `own/z`
# is committed at L, so its control is red. The second leg also proves the worktree went back to R
# after the first one's control: graded at L's commit instead of R, it would read INHERITED.
build_env_fixture() { # dir -> sets ENV_R; L is one commit past R, with junk/x on disk
  local d=$1
  mkdir -p "$d/$KIT_REL" "$d/fe" "$d/fo"
  cp "$KITDIR/run-gates.sh" "$KITDIR/lib-attribute.sh" "$KITDIR/lib-verdict.sh" "$KITDIR/gate-profiles.txt" "$d/$KIT_REL/" 2>/dev/null
  cp "$KITDIR/gate-fingerprint.sh" "$d/$KIT_REL/" 2>/dev/null || true
  ( cd "$d" && git init -q --template= -b main . && git config user.email a@t.invalid && git config user.name a \
      && git config core.autocrlf false ) >/dev/null 2>&1
  printf '#!/usr/bin/env bash\nif [ -e junk/x ]; then echo "FAIL junk"; exit 1; fi\nexit 0\n' > "$d/fe/u.sh"
  printf '#!/usr/bin/env bash\nif [ -e own/z ]; then echo "FAIL own"; exit 1; fi\nexit 0\n' > "$d/fo/o.sh"
  printf '[\n  {"name": "env leg", "argv": ["bash", "fe/u.sh"]},\n  {"name": "own leg", "argv": ["bash", "fo/o.sh"]}\n]\n' > "$d/$ATL"
  printf 'junk/\n' > "$d/.gitignore"
  ( cd "$d" && git add -A && git commit -qm R ) >/dev/null 2>&1
  ENV_R=$(git -C "$d" rev-parse HEAD)
  mkdir -p "$d/own" "$d/junk"; printf 'z\n' > "$d/own/z"
  ( cd "$d" && git add -A && git commit -qm "L, past R" ) >/dev/null 2>&1
  printf 'x\n' > "$d/junk/x"
}
AE="$AT/ae"; build_env_fixture "$AE"
_ae_l=$(git -C "$AE" rev-parse HEAD)
aeout=$(run_attr_bar "$AE" GATE_ATTRIBUTE="$ENV_R")
check_attr_line "$aeout" "env leg" "ENVIRONMENT · green at R and at its own commit ${_ae_l:0:8} in a clean checkout" \
  "TOOL-cFencedWalk-1 AC1 a red only an untracked file causes reads ENVIRONMENT"
check_attr_line "$aeout" "own leg" "OWN · green at R and red at its own commit ${_ae_l:0:8}" \
  "TOOL-cFencedWalk-1 AC1/AC2 a red the commit holds reads OWN, graded at R after the first leg's control"
n=$((n+1))
[[ $aeout == *'run-gates: a red leg green at R runs once more at its own commit, under its R ceiling'* ]] \
  || { echo "canary: attribution — TOOL-cFencedWalk-8 AC4 the prologue does not print the control's cost"; fail=1; }
n=$((n+1))
[ "$(git -C "$AE" worktree list | grep -c .)" = 1 ] \
  || { echo "canary: attribution — TOOL-cFencedWalk-1 AC2 the R worktree outlived a run whose control moved it"; fail=1; }
aehout=$(run_attr_bar "$AE" GATE_ATTRIBUTE=HEAD)
check_attr_line "$aehout" "env leg" "ENVIRONMENT · green at R and at its own commit" \
  "TOOL-cFencedWalk-1 AC1 with R at HEAD the control still runs, on the branch"
# TOOL-cFencedWalk-10 AC5 — THE OUTRUN WARNING COUNTS THE CONTROL. One red leg of a 1000 s ceiling under
# a 1600 s wall: once it fits with 600 s to spare, twice it does not, so only the doubled sum warns.
AO="$AT/ao"; build_env_fixture "$AO"
printf '[\n  {"name": "env leg", "argv": ["bash", "fe/u.sh"], "ceiling": 1000}\n]\n' > "$AO/$ATL"
( cd "$AO" && git add -A && git commit -qm "a ceiling" ) >/dev/null 2>&1
aoout=$(run_attr_bar "$AO" GATE_ATTRIBUTE=HEAD GATE_WALL=1600)
n=$((n+1))
[[ $aoout == *'bound 1000s, the sum of their R ceilings — it can outrun the '* ]] \
  || { echo "canary: attribution — TOOL-cFencedWalk-10 AC5 a wall between one and two times the bound printed no outrun warning"; grep -F 'attributing red legs' <<<"$aoout" | sed 's/^/    /'; fail=1; }
# AC3 — only the ENVIRONMENT leg red, on a tree whose porcelain is empty (junk/ is ignored): under
# own-only the inherited-green stamp is written and names it.
( cd "$AE" && git rm -q own/z && git commit -qm "L drops own/z" ) >/dev/null 2>&1
aesout=$(run_attr_bar "$AE" GATE_ATTRIBUTE=HEAD~1 GATE_VERDICT_BLOCKS=own-only)
check_attr_line "$aesout" "env leg" "ENVIRONMENT" "TOOL-cFencedWalk-1 AC3 the lone red leg"
n=$((n+1))
{ [ -f "$AE/.git/gate-inherited-green" ] \
    && [ "$(awk -F'\t' '$1=="legs"{print $2}' "$AE/.git/gate-inherited-green")" = "env leg" ]; } \
  || { echo "canary: attribution — TOOL-cFencedWalk-1 AC3 an ENVIRONMENT-only red under own-only wrote no gate-inherited-green naming the leg"; printf '%s\n' "$aesout" | grep -E '^(GATE attr|run-gates: inherited)' | sed 's/^/    /'; fail=1; }

# AC9 — THE TWO REDS THIS UNIT EXISTS TO CLOSE, replayed from the pairs their records MEASURED rather
# than from the sentences that claimed them away. The leg reads `<offenders> <graded> <pin>` and reds
# over its pin, which is the shape of the lexicon overrun both records describe.
build_replay_fixture() { # dir · R's line · L's line
  local d=$1
  mkdir -p "$d/$KIT_REL" "$d/fx" "$d/data"
  cp "$KITDIR/run-gates.sh" "$KITDIR/lib-attribute.sh" "$KITDIR/lib-verdict.sh" "$KITDIR/gate-profiles.txt" "$d/$KIT_REL/" 2>/dev/null
  ( cd "$d" && git init -q --template= -b main . ) >/dev/null 2>&1
  printf '#!/usr/bin/env bash\nread c g p < data/lane.txt\necho "verb offenders $c over pin $p ($g graded)"\n[ "$c" -le "$p" ]\n' > "$d/fx/pin.sh"
  printf '[\n  {"name": "lexicon naming predicates", "argv": ["bash", "fx/pin.sh"]}\n]\n' > "$d/$ATL"
  printf '%s\n' "$2" > "$d/data/lane.txt"
  ( cd "$d" && git add -A && git commit -qm R ) >/dev/null 2>&1
  printf '%s\n' "$3" > "$d/data/lane.txt"
}
# aStagedLane at its LANDING (TOOL-aStagedLane-6): R 461/1045 green, L 467/1059 red.
build_replay_fixture "$AT/ll" '461 1045 461' '467 1059 461'
check_attr_line "$(run_attr_bar "$AT/ll" GATE_ATTRIBUTE=HEAD)" "lexicon naming predicates" "OWN · green at R" \
  "AC9 the aStagedLane overrun measured at its landing base"
# ...and at the BRANCH POINT its run measured, 463 at both ends: the INHERITED reading that run
# recorded. If this does not reproduce, the fixture no longer shows the defect and grades nothing.
build_replay_fixture "$AT/lb" '463 1045 461' '463 1045 461'
check_attr_line "$(run_attr_bar "$AT/lb" GATE_ATTRIBUTE=HEAD)" "lexicon naming predicates" "INHERITED" \
  "AC9 the same leg against the branch point reproduces the recorded INHERITED"
# dCarriedReceipt's own corrective measurement: R pristine at 382 under a pin of 384, L at 429.
build_replay_fixture "$AT/rc" '382 1000 384' '429 1000 384'
check_attr_line "$(run_attr_bar "$AT/rc" GATE_ATTRIBUTE=HEAD)" "lexicon naming predicates" "OWN · green at R" \
  "AC9 the dCarriedReceipt red measured against pristine R"

# 7c. THE ATTRIBUTION CACHE. TOOL-dEarlyRed-5 AC5. The leg reds on a branch checkout and passes on a
#     detached HEAD, the shape of the false ratchet red a re-run at R met in its detached worktree. A
#     plain bar at A keeps the leg's verdict under the common dir; the bar at B, attributed against A,
#     reads it there and labels the red INHERITED with no R worktree. With the reader's call removed
#     from `derive_attribution` the leg re-runs detached at A, reads green, and is OWN.
# build_cache_fixture — 7c's shape, the factory of its three cases: the kit with its cache module, one
#     leg named $2 running the script $3 (printf %b escapes), committed as A, and the plain bar at A
#     that keeps the leg's verdict; CF_A is A's sha. add_cache_b commits B, an unrelated file.
#     TOOL-dEarlyRed-13: a fourth argument is `data/v.txt` at A, tracked, which a leg reads so it can
#     answer otherwise at B with its script, and so its key, unchanged; a fifth, `dirty`, edits that
#     file uncommitted for the bar at A and restores it after.
build_cache_fixture() { # dir · leg name · leg script · [data/v.txt at A] · [dirty]
  local d=$1
  mkdir -p "$d/$KIT_REL" "$d/fx" "$d/doc" "$d/data"
  cp "$KITDIR/run-gates.sh" "$KITDIR/lib-attribute.sh" "$KITDIR/lib-verdict.sh" "$KITDIR/gate-profiles.txt" \
    "$KITDIR/attr_cache.py" "$d/$KIT_REL/" 2>/dev/null
  ( cd "$d" && git init -q --template= -b main . ) >/dev/null 2>&1
  printf '%b' "$3" > "$d/fx/leg.sh"
  [ -z "${4:-}" ] || printf '%b' "$4" > "$d/data/v.txt"
  printf '[\n  {"name": "%s", "argv": ["bash", "fx/leg.sh"]}\n]\n' "$2" > "$d/$ATL"
  ( cd "$d" && git add -A && git commit -qm A ) >/dev/null 2>&1
  CF_A=$(git -C "$d" rev-parse HEAD)
  [ -z "${5:-}" ] || printf 'dirt\n' >> "$d/data/v.txt"
  run_attr_bar "$d" >/dev/null
  [ -z "${5:-}" ] || git -C "$d" checkout -q -- data/v.txt
}
add_cache_b() { # dir
  printf 'an unrelated file\n' > "$1/doc/b.txt"
  ( cd "$1" && git add -A && git commit -qm B ) >/dev/null 2>&1
}
CF_BRANCH='#!/usr/bin/env bash\ngit symbolic-ref -q HEAD >/dev/null || exit 0\necho bad\nexit 1\n'
AC="$AT/ac"; build_cache_fixture "$AC" "branch only" "$CF_BRANCH"; _aca=$CF_A
add_cache_b "$AC"
acout=$(run_attr_bar "$AC" GATE_ATTRIBUTE="$_aca")
check_attr_line "$acout" "branch only" "INHERITED" "TOOL-dEarlyRed-5 AC5 a red the bar at R kept reads INHERITED"
check_attr_line "$acout" "branch only" "from R's cached run" "TOOL-dEarlyRed-5 AC5 the line names the cached run"
n=$((n+1))
printf '%s\n' "$acout" | grep -qE "^attributed 1 of 1 red legs against ${_aca:0:8} · .* · 1 from the cache$" \
  || { echo "canary: attribution — TOOL-dEarlyRed-5 AC5 the summary does not end \` · 1 from the cache\`"; printf '%s\n' "$acout" | grep -E '^(GATE attr|attributed)' | sed 's/^/    /'; fail=1; }
n=$((n+1))
case "$acout" in
  *"R worktree"*) echo "canary: attribution — TOOL-dEarlyRed-5 AC5 a cached verdict still made an R worktree"; fail=1 ;;
esac
# 7c, A SILENT RED. TOOL-dEarlyRed-8 AC1. The same shape, with a leg that reds printing nothing. Both
#     run-record copies open with their header line, so a cached comparison that kept it matched two
#     header-only copies and read INHERITED · offenders 0, where the R run reads DEAD PROBE (KF14). The
#     cache now drops the header and refuses an empty body, R's first, with no R worktree.
AS="$AT/as"
build_cache_fixture "$AS" "silent" '#!/usr/bin/env bash\ngit symbolic-ref -q HEAD >/dev/null || exit 0\nexit 1\n'
add_cache_b "$AS"
asout=$(run_attr_bar "$AS" GATE_ATTRIBUTE="$CF_A")
check_attr_line "$asout" "silent" "DEAD PROBE · R's output normalises to nothing" "TOOL-dEarlyRed-8 AC1 a silent red the bar at R kept is a DEAD PROBE"
check_attr_line "$asout" "silent" "cached from run" "TOOL-dEarlyRed-8 AC1 the line names the cached run"
n=$((n+1))
case "$asout" in
  *"R worktree"*) echo "canary: attribution — TOOL-dEarlyRed-8 AC1 a cached silent red still made an R worktree"; fail=1 ;;
esac
# 7c, AN ENTRY NO RUN RECORD VOUCHES FOR. TOOL-dEarlyRed-9 AC7. The first case's shape, with the
#     fixture's run records removed after the bar at A: its entry stays in the store, the shape a
#     planted entry has, and `attr_cache.py read` now admits an entry only while the run record that
#     earned it agrees with it. So the cache misses and the leg re-runs at R in an R worktree, green on
#     the detached HEAD, and is OWN. Before the binding the entry alone answered, INHERITED from the cache.
#     The first case above, records retained, is this one's control: there a bound entry still hits.
AP="$AT/ap"; build_cache_fixture "$AP" "branch only" "$CF_BRANCH"
n=$((n+1))
[ -n "$(ls -A "$AP/.git/gate-attr-cache/${CF_A:0:2}/$CF_A" 2>/dev/null)" ] \
  || { echo "canary: attribution — TOOL-dEarlyRed-9 AC7 the bar at A kept no entry, so the arm grades nothing"; fail=1; }
rm -rf "$AP"/.git/gate-run/*/
add_cache_b "$AP"
apout=$(run_attr_bar "$AP" GATE_ATTRIBUTE="$CF_A")
check_attr_line "$apout" "branch only" "OWN · green at R and red at its own commit" "TOOL-dEarlyRed-9 AC7 an entry whose run record is gone misses and the leg runs at R; TOOL-cFencedWalk-1 its control runs on L's branch, so a leg green on any detached HEAD stays OWN"
n=$((n+1))
case "$apout" in
  *"R worktree"*) : ;;
  *) echo "canary: attribution — TOOL-dEarlyRed-9 AC7 an entry with no run record still answered: no R worktree was made"; fail=1 ;;
esac
n=$((n+1))
case "$apout" in
  *" from the cache"*) echo "canary: attribution — TOOL-dEarlyRed-9 AC7 the summary still counts a leg from the cache"; fail=1 ;;
esac
# 7c, EACH CACHED BRANCH. TOOL-dEarlyRed-13 AC8. One leg reading `data/v.txt`, its first line the exit
#     and the rest its output, so it answers otherwise at A and at B through a tracked file B's commit
#     changes, never through its script, and the key stays the same. Each case asserts the leg's attr
#     line and whether an R worktree was made: a hit answers from A's run record and makes none.
#     Two exits with one output is INHERITED, since the header naming the exit is dropped from both
#     copies; a cached `ok` is OWN; a cached MIXED counts the header-free bodies; a silent L against
#     a loud cached R is the L-side KF14 guard; and a bar at A on a dirty tree keeps nothing, so the
#     leg re-runs at R. The cached age probe is the age fixture's, below build_age_fixture.
CF_DATA='#!/usr/bin/env bash\n{ read -r rc; cat; } < data/v.txt\nexit "$rc"\n'
run_cache_case() { # dir · leg name · data/v.txt at A · at B -> CC_OUT, the bar at B attributed against A
  build_cache_fixture "$1" "$2" "$CF_DATA" "$3"
  printf '%b' "$4" > "$1/data/v.txt"
  add_cache_b "$1"
  CC_OUT=$(run_attr_bar "$1" GATE_ATTRIBUTE="$CF_A")
}
check_cache_wt() { # output · none or one, the R worktree lines wanted · label -> one counted assertion
  n=$((n+1))
  local got=none
  case "$1" in
    *"run-gates: R worktree "*"run-gates: R worktree "*) got=more ;;
    *"run-gates: R worktree "*) got=one ;;
  esac
  [ "$got" = "$2" ] || { echo "canary: attribution — $3: wanted $2 R worktree line(s), got $got"; fail=1; }
}
run_cache_case "$AT/ce" "two exits" '2\nbad\n' '1\nbad\n'
check_attr_line "$CC_OUT" "two exits" "INHERITED" "TOOL-dEarlyRed-13 AC8 one output under exit 2 at R and exit 1 at L reads INHERITED"
check_cache_wt "$CC_OUT" none "TOOL-dEarlyRed-13 AC8 ...answered from the cache"
run_cache_case "$AT/ck" "cached ok" '0\n' '1\nbad\n'
check_attr_line "$CC_OUT" "cached ok" "OWN · green at R, cached from run" "TOOL-dEarlyRed-13 AC8 a leg the bar at R kept green reads OWN from the cache"
check_cache_wt "$CC_OUT" one "TOOL-cFencedWalk-1 ...and one worktree, the control's at its own commit"
check_attr_line "$CC_OUT" "cached ok" "and red at its own commit" "TOOL-cFencedWalk-1 a cached green at R still takes the control"
run_cache_case "$AT/cm" "cached mixed" '1\nx\ny\n' '1\nx\nz\n'
check_attr_line "$CC_OUT" "cached mixed" "MIXED · inherited 1 · own 1" "TOOL-dEarlyRed-13 AC8 a cached MIXED counts the header-free bodies"
check_attr_line "$CC_OUT" "cached mixed" "from R's cached run" "TOOL-dEarlyRed-13 AC8 ...and names the cached run"
run_cache_case "$AT/cl" "l silent" '1\nbad\n' '1\n'
check_attr_line "$CC_OUT" "l silent" "DEAD PROBE · L's output normalises to nothing" "TOOL-dEarlyRed-13 AC8 a silent L against a cached R is KF14"
check_cache_wt "$CC_OUT" none "TOOL-dEarlyRed-13 AC8 ...with no R worktree"
build_cache_fixture "$AT/cd" "dirty at a" "$CF_BRANCH" 'd\n' dirty
add_cache_b "$AT/cd"
CC_OUT=$(run_attr_bar "$AT/cd" GATE_ATTRIBUTE="$CF_A")
n=$((n+1))
case "$CC_OUT" in
  *" from the cache"*) echo "canary: attribution — TOOL-dEarlyRed-13 AC8 a bar at A on a dirty tree kept a verdict the cache answered"; fail=1 ;;
esac
check_cache_wt "$CC_OUT" one "TOOL-dEarlyRed-13 AC8 a bar at A on a dirty tree keeps nothing, so the leg re-runs at R"

# 7d. THE CACHE MODULE ALONE. TOOL-dEarlyRed-13 AC6 AC7. `attr_cache.py` driven with no bar, over a
#     scratch repository tracking `fx/x.sh` and a fake common dir laid out as the runner lays its own:
#     a run record `gate-run/r1` with its header, leg row `0.leg` and output copy `0.out`. One `write`
#     keeps one failed entry, and `read --row --argv` hits: the control. Each refusal of
#     `check_entry_bound` and `parse_entry`, and each input of the key, is staged ALONE, must exit 1
#     printing nothing, and is restored, after which the control must hit again: a probe staged for
#     one refusal that still hit would make the arm built on it unable to fail. Then the record moved
#     under a linked worktree's git dir still hits, and the 30-day prune removes an aged sha directory.
AD="$AT/ad"; mkdir -p "$AD/repo/fx" "$AD/c/gate-run/r1"
printf '#!/usr/bin/env bash\necho bad\nexit 1\n' > "$AD/repo/fx/x.sh"
( cd "$AD/repo" && git init -q --template= -b main . && git add -A && git commit -qm x ) >/dev/null 2>&1
AD_SHA=$(git -C "$AD/repo" rev-parse HEAD); AD_ROW=rowhash-a;
# The root as git spells it, the runner's own spelling, so the header and the entry agree on Windows too.
AD_ROOT=$(unset GIT_DIR GIT_WORK_TREE; git -C "$AD/repo" rev-parse --show-toplevel); AD_ARGV=$'bash\037fx/x.sh'
AD_REC="$AD/c/gate-run/r1"; AD_DIR="$AD/c/gate-attr-cache/${AD_SHA:0:2}/$AD_SHA"
write_ad_header() { # head · tree_clean · [worktree, the root by default] -> the run record's header
  printf 'head\t%s\ntree_clean\t%s\nworktree\t%s\n' "$1" "$2" "${3:-$AD_ROOT}" > "$AD_REC/header"
}
write_ad_row() { # status · rc -> the run record's leg row 0
  printf 'x\t%s\t%s\t0\n' "$1" "$2" > "$AD_REC/0.leg"
}
check_ad_read() { # label · 0 or 1, the exit wanted · [row hash] -> one counted assertion
  n=$((n+1))
  local out rc
  out=$( cd "$AD/repo" && "$PYBIN" -I "$KITDIR/attr_cache.py" read --common "$AD/c" --sha "$AD_SHA" \
    --row "${3:-$AD_ROW}" --argv "$AD_ARGV" 2>&1 ); rc=$?
  case "$2:$rc" in
    0:0) [[ $out == *"status"$'\t'"fail"* ]] && return 0 ;;
    1:1) [ -z "$out" ] && return 0 ;;
  esac
  echo "canary: attribution cache — $1: wanted exit $2, got exit $rc printing [$out]"; fail=1
}
set_ad_field() { # file · key · value -> that `key TAB value` line rewritten, the file kept as <file>.bak
  cp "$1" "$1.bak" && awk -F'\t' -v OFS='\t' -v k="$2" -v v="$3" '$1 == k { $2 = v } 1' "$1.bak" > "$1"
}
write_ad_header "$AD_SHA" yes; write_ad_row fail 1
printf '# run-gates | leg x | exit 1\nbad\n' > "$AD_REC/0.out"
printf '0\t%s\t%s\n' "$AD_ROW" "$AD_ARGV" > "$AD/legs"
( cd "$AD/repo" && "$PYBIN" -I "$KITDIR/attr_cache.py" write --common "$AD/c" --sha "$AD_SHA" --run "$AD_REC" \
    --root "$AD_ROOT" --legs "$AD/legs" ) >/dev/null 2>&1
AD_ENTRY=""
for _ad in "$AD_DIR"/*; do case "$_ad" in *.out) ;; *) AD_ENTRY=$_ad ;; esac; done
check_ad_read "AC6 control: one write keeps an entry the read hits" 0
for _ad in "run ../gate-run/r1" "index x"; do
  set_ad_field "$AD_ENTRY" "${_ad%% *}" "${_ad#* }"
  check_ad_read "AC6 the entry's ${_ad%% *} set to ${_ad#* } misses" 1
  mv -f "$AD_ENTRY.bak" "$AD_ENTRY"; check_ad_read "AC6 control: restored after the entry's ${_ad%% *}" 0
done
write_ad_header bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb yes
check_ad_read "AC6 a header naming another head misses" 1
write_ad_header "$AD_SHA" yes; check_ad_read "AC6 control: restored after the header's head" 0
write_ad_header "$AD_SHA" no
check_ad_read "AC6 a header naming a dirty tree misses" 1
write_ad_header "$AD_SHA" yes; check_ad_read "AC6 control: restored after the header's tree_clean" 0
write_ad_header "$AD_SHA" yes "$AD/elsewhere"
check_ad_read "AC6 a header naming another root misses" 1
write_ad_header "$AD_SHA" yes; check_ad_read "AC6 control: restored after the header's worktree" 0
write_ad_row ok 1
check_ad_read "AC6 a leg row of another status misses" 1
write_ad_row fail 1; check_ad_read "AC6 control: restored after the leg row's status" 0
write_ad_row fail 2
check_ad_read "AC6 a leg row of another rc misses" 1
write_ad_row fail 1; check_ad_read "AC6 control: restored after the leg row's rc" 0
for _ad in "$AD_REC/0.out" "$AD_ENTRY.out"; do
  cp "$_ad" "$_ad.bak"; printf 'x' >> "$_ad"
  check_ad_read "AC6 a byte appended to ${_ad##*/} misses on its digest" 1
  mv -f "$_ad.bak" "$_ad"; check_ad_read "AC6 control: restored after ${_ad##*/}" 0
done
cp "$AD_ENTRY" "$AD_ENTRY.bak"; awk -F'\t' '$1 != "index" && $1 != "digest"' "$AD_ENTRY.bak" > "$AD_ENTRY"
check_ad_read "AC6 a version-1 entry, no index and no digest, misses" 1
mv -f "$AD_ENTRY.bak" "$AD_ENTRY"; check_ad_read "AC6 control: restored after the version-1 shape" 0
cp "$AD_ENTRY" "$AD_ENTRY.bak"; head -1 "$AD_ENTRY.bak" > "$AD_ENTRY"
check_ad_read "AC6 an entry cut to its first line misses" 1
mv -f "$AD_ENTRY.bak" "$AD_ENTRY"; check_ad_read "AC6 control: restored after the truncated entry" 0
check_ad_read "AC7 another row hash misses" 1 rowhash-b
check_ad_read "AC7 control: the entry's own row hash hits" 0
printf ': one more line\n' >> "$AD/repo/fx/x.sh"
check_ad_read "AC7 an entry script with one more line misses" 1
git -C "$AD/repo" checkout -q -- fx/x.sh; check_ad_read "AC7 control: restored after the entry script" 0
mkdir -p "$AD/c/worktrees/w/gate-run"; mv "$AD_REC" "$AD/c/worktrees/w/gate-run/r1"
AD_REC="$AD/c/worktrees/w/gate-run/r1"
check_ad_read "AC6 a run record under a linked worktree's git dir still hits" 0
rm -f "$AD/c/gate-attr-cache/pruned"
"$PYBIN" -c 'import os, sys, time; t = time.time() - 31 * 86400; os.utime(sys.argv[1], (t, t))' "$AD_DIR"
( cd "$AD/repo" && "$PYBIN" -I "$KITDIR/attr_cache.py" write --common "$AD/c" --sha cccccccccccccccccccccccccccccccccccccccc \
    --run "$AD_REC" --root "$AD_ROOT" --legs "$AD/legs" ) >/dev/null 2>&1
n=$((n+1))
{ [ ! -d "$AD_DIR" ] && [ -d "$AD/c/gate-attr-cache/cc/cccccccccccccccccccccccccccccccccccccccc" ]; } \
  || { echo "canary: attribution cache — AC7 a sha directory aged 31 days outlived a write for another sha, or that write kept nothing"; fail=1; }

# AC15 — THE WALL BOUNDS THE ATTRIBUTION TOO. The R copy sleeps 120 s under an 8 s wall; the pass
# must read it DEAD PROBE `cut by the wall`, count it, and the runner must return near the wall
# rather than after the sleep. Graded as a margin against the sleep, not as a literal, for the
# load reasons the wall arms above record.
# THE WALL IS CALIBRATED, NOT TYPED (TOOL-aMeteredSweep-1). A fixed 8 s wall broke before the
# attribution pass began on a host where one spawn cost a quarter of a second, so no attr line
# existed to grade. The same bar is first timed with no attribution; the wall is twice that reading
# plus 8 s, and R sleeps three walls and a minute, read from a file OUTSIDE the repository so it is
# set after the measurement without moving R's tree.
AW="$AT/aw"; mkdir -p "$AW/$KIT_REL" "$AW/fx" "$AW/data"
cp "$KITDIR/run-gates.sh" "$KITDIR/lib-attribute.sh" "$KITDIR/lib-verdict.sh" "$KITDIR/gate-profiles.txt" "$AW/$KIT_REL/" 2>/dev/null
( cd "$AW" && git init -q --template= -b main . ) >/dev/null 2>&1
printf '#!/usr/bin/env bash\ncase "$(cat data/m.txt)" in slow) sleep "$(cat '"'%s'"')";; esac\necho "FAIL w"\nexit 1\n' "$AT/aw.sleep" > "$AW/fx/w.sh"
printf 'slow\n' > "$AW/data/m.txt"
printf '[\n  {"name": "walled", "argv": ["bash", "fx/w.sh"]}\n]\n' > "$AW/$ATL"
( cd "$AW" && git add -A && git commit -qm R ) >/dev/null 2>&1
printf 'fail\n' > "$AW/data/m.txt"
_aws=$(date +%s); run_attr_bar "$AW" >/dev/null; _awcal=$(( $(date +%s) - _aws ))
_awwall=$(( 2 * _awcal + 8 )); _awsl=$(( 3 * _awwall + 60 )); printf '%s\n' "$_awsl" > "$AT/aw.sleep"
echo "canary: attribution — AC15 calibrated: the bar without attribution took ${_awcal}s, so the wall is ${_awwall}s and R sleeps ${_awsl}s"
_aws=$(date +%s)
awout=$(run_attr_bar "$AW" GATE_ATTRIBUTE=HEAD GATE_WALL="$_awwall"); awrc=$?
_awel=$(( $(date +%s) - _aws ))
check_attr_line "$awout" "walled" "DEAD PROBE · cut by the wall" "AC15 an R run the wall cuts"
n=$((n+1))
printf '%s\n' "$awout" | grep -qE '^attributed 0 of 1 red legs against [0-9a-f]{8} · DEAD PROBE 1 · verdict.blocks every-red, none handed · 1 blocking$' \
  || { echo "canary: attribution — AC15 the summary did not count the wall-cut leg"; fail=1; }
n=$((n+1))
{ [ "$awrc" = 1 ] && [ "$_awel" -lt $(( _awsl - 20 )) ]; } \
  || { echo "canary: attribution — AC15 the runner outlived its own wall: exit $awrc after ${_awel}s against a ${_awwall}s wall and a ${_awsl}s R run"; fail=1; }
# AC3 and AC17 of TOOL-dDerivedDocket-24 — AGE AND OWNER. A twelve-landing first-parent line whose one
# leg goes red at a chosen landing and stays red; L is one unrelated commit past R. Under
# `GATE_INHERITED_RED_MAX_AGE=10` a red that arrived inside the window reads INHERITED with its age and
# the landing that introduced it, the record's row carries the three age columns before the reason,
# and under `land` the inherited-green stamp names R, the bound and the leg while no full green is
# written. The same leg red already at R~10 reads `aged`, and since TOOL-dUnstuckLanding-16 it is
# STAMPED too: the age escalates the ask and no longer decides the landing (ruling
# TOOL-dUnstuckLanding-22). A third argument adds a second leg, green at R and red at L — OWN.
# A fourth argument, `cache` (TOOL-dEarlyRed-13), copies the cache module in and runs the plain bar
# at R before L's commit, so the bar at L reads R's verdict from the cache and makes no R worktree.
build_age_fixture() { # dir · the landing (1..12) the red arrives in · [own] · [cache] -> sets AGE_R
  local d=$1 at=$2 own=${3:-} i
  mkdir -p "$d/$KIT_REL" "$d/fx" "$d/data"
  cp "$KITDIR/run-gates.sh" "$KITDIR/lib-attribute.sh" "$KITDIR/lib-verdict.sh" "$KITDIR/gate-profiles.txt" "$d/$KIT_REL/" 2>/dev/null
  cp "$KITDIR/gate-fingerprint.sh" "$d/$KIT_REL/" 2>/dev/null || true
  [ -z "${4:-}" ] || cp "$KITDIR/attr_cache.py" "$d/$KIT_REL/" 2>/dev/null
  ( cd "$d" && git init -q --template= -b main . ) >/dev/null 2>&1
  printf '#!/usr/bin/env bash\nif [ -s data/red.txt ]; then cat data/red.txt; exit 1; fi\nexit 0\n' > "$d/fx/r.sh"
  if [ -n "$own" ]; then
    printf '#!/usr/bin/env bash\nif [ -s data/own.txt ]; then cat data/own.txt; exit 1; fi\nexit 0\n' > "$d/fx/o.sh"
    printf '[\n  {"name": "aged leg", "argv": ["bash", "fx/r.sh"]},\n  {"name": "own leg", "argv": ["bash", "fx/o.sh"]}\n]\n' > "$d/$ATL"
  else
    printf '[\n  {"name": "aged leg", "argv": ["bash", "fx/r.sh"]}\n]\n' > "$d/$ATL"
  fi
  : > "$d/data/red.txt"
  ( cd "$d" && git add -A && git commit -qm "landing 0" ) >/dev/null 2>&1
  for i in 1 2 3 4 5 6 7 8 9 10 11 12; do
    [ "$i" = "$at" ] && printf 'FAIL offender\n' > "$d/data/red.txt"
    printf '%s\n' "$i" > "$d/data/n.txt"
    ( cd "$d" && git add -A && git commit -qm "merge: AGE-tFix-$i lands" ) >/dev/null 2>&1
  done
  AGE_R=$(git -C "$d" rev-parse HEAD)
  [ -z "${4:-}" ] || run_attr_bar "$d" >/dev/null
  printf 'L\n' > "$d/data/l.txt"
  [ -n "$own" ] && printf 'FAIL mine\n' > "$d/data/own.txt"
  ( cd "$d" && git add -A && git commit -qm "L, past R" ) >/dev/null 2>&1
}
AG="$AT/ag"; build_age_fixture "$AG" 4
_ag_own=$(git -C "$AG" log --format='%H %s' | awk '/AGE-tFix-4 lands/ { print substr($1, 1, 8); exit }')
agout=$(run_attr_bar "$AG" GATE_ATTRIBUTE="$AGE_R" GATE_VERDICT_BLOCKS=own-mixed-contended GATE_INHERITED_RED_MAX_AGE=10)
check_attr_line "$agout" "aged leg" "INHERITED · offenders 1 · at ${AGE_R:0:8} · age 8 · owner $_ag_own AGE-tFix-4" \
  "AC3 a red that arrived inside the window names the landing that introduced it"
n=$((n+1))
_agrec=$(ls -1d "$AG"/.git/gate-run/*/ 2>/dev/null | tail -1)
awk -F'\t' -v sha="$AGE_R" -v own="$_ag_own" '
    NF != 10 || $2 != "INHERITED" || $5 != sha || $6 != "8" || $7 != own || $8 != "AGE-tFix-4" || $9 != "pass" { bad = 1 }
    END { exit (bad || NR != 1) }' "${_agrec}attribution" 2>/dev/null \
  || { echo "canary: attribution — AC3 the row does not carry age 8, the owner, its id and blocks pass before the reason"; head -2 "${_agrec}attribution" 2>/dev/null | sed 's/^/    /'; fail=1; }
n=$((n+1))
{ [ -f "$AG/.git/gate-inherited-green" ] \
    && [ "$(awk -F'\t' '$1=="base"{print $2}' "$AG/.git/gate-inherited-green")" = "$AGE_R" ] \
    && [ "$(awk -F'\t' '$1=="max_age"{print $2}' "$AG/.git/gate-inherited-green")" = 10 ] \
    && [ "$(awk -F'\t' '$1=="legs"{print $2}' "$AG/.git/gate-inherited-green")" = "aged leg" ]; } \
  || { echo "canary: attribution — AC4 an inherited-only bar under land wrote no gate-inherited-green naming R, the bound and the leg"; fail=1; }
n=$((n+1))
[ ! -f "$AG/.git/gate-full-green" ] \
  || { echo "canary: attribution — AC4 an inherited-only red bar wrote gate-full-green, which a later push would read as green"; fail=1; }
AH="$AT/ah"; build_age_fixture "$AH" 1
ahout=$(run_attr_bar "$AH" GATE_ATTRIBUTE="$AGE_R" GATE_VERDICT_BLOCKS=own-mixed-contended GATE_INHERITED_RED_MAX_AGE=10)
check_attr_line "$ahout" "aged leg" "INHERITED · offenders 1 · at ${AGE_R:0:8} · aged at R~10" \
  "AC3 a red already present at R~10 reads aged"
# FLIPPED by TOOL-dUnstuckLanding-16 from TOOL-dDerivedDocket-24's AC17, which asserted NO stamp: an
# aged INHERITED leg now lands, so the stamp is written and names the leg and the bound.
n=$((n+1))
{ [ -f "$AH/.git/gate-inherited-green" ] \
    && [ "$(awk -F'\t' '$1=="max_age"{print $2}' "$AH/.git/gate-inherited-green")" = 10 ] \
    && [ "$(awk -F'\t' '$1=="legs"{print $2}' "$AH/.git/gate-inherited-green")" = "aged leg" ]; } \
  || { echo "canary: attribution — TOOL-dUnstuckLanding-16 an aged INHERITED leg under land wrote no gate-inherited-green naming the leg and the bound"; fail=1; }
# TOOL-dUnstuckLanding-16 AC1 — red at R and at R~2 with the same offender, under a bound of 2: the
# row reads `aged`, and the stamp is written naming that leg with `max_age` 2.
rm -f "$AH/.git/gate-inherited-green"
ah2out=$(run_attr_bar "$AH" GATE_ATTRIBUTE="$AGE_R" GATE_VERDICT_BLOCKS=own-mixed-contended GATE_INHERITED_RED_MAX_AGE=2)
check_attr_line "$ah2out" "aged leg" "INHERITED · offenders 1 · at ${AGE_R:0:8} · aged at R~2" \
  "TOOL-dUnstuckLanding-16 AC1 a red already present at R~2 reads aged"
n=$((n+1))
{ [ -f "$AH/.git/gate-inherited-green" ] \
    && [ "$(awk -F'\t' '$1=="base"{print $2}' "$AH/.git/gate-inherited-green")" = "$AGE_R" ] \
    && [ "$(awk -F'\t' '$1=="max_age"{print $2}' "$AH/.git/gate-inherited-green")" = 2 ] \
    && [ "$(awk -F'\t' '$1=="legs"{print $2}' "$AH/.git/gate-inherited-green")" = "aged leg" ]; } \
  || { echo "canary: attribution — TOOL-dUnstuckLanding-16 AC1 an aged leg under a bound of 2 wrote no gate-inherited-green naming R, max_age 2 and the leg"; fail=1; }
# AC2's first clause — no bound handed: the stamp is still written, with an EMPTY `max_age`.
rm -f "$AH/.git/gate-inherited-green"
ah3out=$(run_attr_bar "$AH" GATE_ATTRIBUTE="$AGE_R" GATE_VERDICT_BLOCKS=own-mixed-contended)
n=$((n+1))
{ [ -f "$AH/.git/gate-inherited-green" ] \
    && [ "$(awk -F'\t' '$1=="max_age"{print "<" $2 ">"}' "$AH/.git/gate-inherited-green")" = "<>" ] \
    && [ "$(awk -F'\t' '$1=="legs"{print $2}' "$AH/.git/gate-inherited-green")" = "aged leg" ]; } \
  || { echo "canary: attribution — TOOL-dUnstuckLanding-16 AC2 an INHERITED red with no age bound wrote no gate-inherited-green with an empty max_age"; printf '%s\n' "$ah3out" | grep -E '^(GATE attr|run-gates: inherited)' | sed 's/^/    /'; fail=1; }
# TOOL-dWitnessedBar-3 AC2 — WHICH RED BLOCKS. The same one-INHERITED-leg bar under `every-red`: its
# row reads `block`, the attr line ends `· blocks`, and no stamp is written. Under `own-only` the row
# reads `pass` and the stamp records `blocks own-only`. Then a staged edit of `lib-verdict.sh` against
# R reads the red OWN by KF3, so a branch editing the table cannot grade itself.
rm -f "$AH/.git/gate-inherited-green"
ah4out=$(run_attr_bar "$AH" GATE_ATTRIBUTE="$AGE_R" GATE_VERDICT_BLOCKS=every-red)
check_attr_line "$ah4out" "aged leg" "INHERITED · offenders 1 · at ${AGE_R:0:8} · blocks" \
  "TOOL-dWitnessedBar-3 AC2 an INHERITED red under every-red blocks"
n=$((n+1))
_ah4rec=$(ls -1td "$AH"/.git/gate-run/*/ 2>/dev/null | head -1)
{ [ "$(awk -F'\t' 'NF == 10 { print $9 }' "${_ah4rec}attribution" 2>/dev/null)" = block ] \
    && [ ! -f "$AH/.git/gate-inherited-green" ] \
    && printf '%s\n' "$ah4out" | grep -qE '· verdict.blocks every-red · 1 blocking$'; } \
  || { echo "canary: attribution — TOOL-dWitnessedBar-3 AC2 an INHERITED red under every-red did not read block, wrote a stamp, or the summary did not count it"; head -2 "${_ah4rec}attribution" 2>/dev/null | sed 's/^/    /'; fail=1; }
ah5out=$(run_attr_bar "$AH" GATE_ATTRIBUTE="$AGE_R" GATE_VERDICT_BLOCKS=own-only)
check_attr_line "$ah5out" "aged leg" "INHERITED · offenders 1 · at ${AGE_R:0:8} · passes" \
  "TOOL-dWitnessedBar-3 AC2 an INHERITED red under own-only passes"
n=$((n+1))
[ "$(awk -F'\t' '$1=="blocks"{print $2}' "$AH/.git/gate-inherited-green" 2>/dev/null)" = own-only ] \
  || { echo "canary: attribution — TOOL-dWitnessedBar-3 AC2 a bar every red of which passes under own-only wrote no stamp whose blocks reads own-only"; fail=1; }
rm -f "$AH/.git/gate-inherited-green"
printf '# an edit of the block table\n' >> "$AH/$KIT_REL/lib-verdict.sh"
ah6out=$(run_attr_bar "$AH" GATE_ATTRIBUTE="$AGE_R" GATE_VERDICT_BLOCKS=own-only)
check_attr_line "$ah6out" "aged leg" "OWN · KF3" \
  "TOOL-dWitnessedBar-3 AC2 an edit of lib-verdict.sh against R reads the red OWN"
check_attr_line "$ah6out" "aged leg" "lib-verdict.sh, so this run edited its own grader" \
  "TOOL-dWitnessedBar-3 AC2 the KF3 reason names lib-verdict.sh"
n=$((n+1))
[ ! -f "$AH/.git/gate-inherited-green" ] \
  || { echo "canary: attribution — TOOL-dWitnessedBar-3 AC2 a bar that edited lib-verdict.sh wrote the inherited-green stamp"; fail=1; }
git -C "$AH" checkout -q -- "$KIT_REL/lib-verdict.sh"
# AC2's last clause — a second leg reads OWN: nothing is stamped, at any age.
AO="$AT/ao"; build_age_fixture "$AO" 1 own
aoout=$(run_attr_bar "$AO" GATE_ATTRIBUTE="$AGE_R" GATE_VERDICT_BLOCKS=own-mixed-contended GATE_INHERITED_RED_MAX_AGE=2)
check_attr_line "$aoout" "own leg" "OWN" "TOOL-dUnstuckLanding-16 AC2 a leg green at R and red at L reads OWN"
n=$((n+1))
[ ! -f "$AO/.git/gate-inherited-green" ] \
  || { echo "canary: attribution — TOOL-dUnstuckLanding-16 AC2 a bar with an OWN leg wrote gate-inherited-green, so a red of the run's own would land"; fail=1; }
# 7c, A CACHE-ANSWERED AGE PROBE. TOOL-dEarlyRed-13 AC8. The plain bar at R kept the aged leg's red, so
#     the bar at L reads it INHERITED from the cache and makes no R worktree for it; the age probe then
#     makes the one it needs on demand, `derive_age`'s own `add_attr_worktree` call, and names the age.
AK="$AT/ak"; build_age_fixture "$AK" 4 "" cache
akout=$(run_attr_bar "$AK" GATE_ATTRIBUTE="$AGE_R" GATE_INHERITED_RED_MAX_AGE=10)
check_attr_line "$akout" "aged leg" "INHERITED · offenders 1 · at ${AGE_R:0:8} · age 8 · owner" \
  "TOOL-dEarlyRed-13 AC8 a cache-answered INHERITED leg is still aged"
check_cache_wt "$akout" one "TOOL-dEarlyRed-13 AC8 ...through the one R worktree the age probe made on demand"
# THE CLOSING DIFF REVIEW'S F1 — NO-SIGNATURE LEGS WHOSE TEXT MOVED INSIDE THE WINDOW. The age probe
# used to answer rc 1, the green code, for any probe red with output not byte-identical to L's, so
# the bisection walked toward R and named the landing that CHANGED the text as the owner: an old red
# read young, and landed under `land`. One line, three legs, one bar: (1) `moved superset`, red since
# landing 1 and shrunk at 6, so R~10 prints a superset of L — aged, every line of L's already there;
# (2) `moved count`, red since 1 with its count line moved at 6 — text cannot tell that from a missing
# offender, so the age is unproven, never a number; (3) `moved inside`, red since 4 and shrunk at 8 —
# owned by the landing it arrived in, not the one that shrank it. Before the fix all three read a
# number and the bar wrote the inherited-green stamp.
build_moved_age_fixture() { # dir -> sets AGE_R
  local d=$1 i k
  mkdir -p "$d/$KIT_REL" "$d/fx" "$d/data"
  cp "$KITDIR/run-gates.sh" "$KITDIR/lib-attribute.sh" "$KITDIR/lib-verdict.sh" "$KITDIR/gate-profiles.txt" "$d/$KIT_REL/" 2>/dev/null
  cp "$KITDIR/gate-fingerprint.sh" "$d/$KIT_REL/" 2>/dev/null || true
  ( cd "$d" && git init -q --template= -b main . ) >/dev/null 2>&1
  for k in sup cnt ins; do
    printf '#!/usr/bin/env bash\nif [ -s data/%s.txt ]; then cat data/%s.txt; exit 1; fi\nexit 0\n' "$k" "$k" > "$d/fx/$k.sh"
    : > "$d/data/$k.txt"
  done
  printf '[\n  {"name": "moved superset", "argv": ["bash", "fx/sup.sh"]},\n  {"name": "moved count", "argv": ["bash", "fx/cnt.sh"]},\n  {"name": "moved inside", "argv": ["bash", "fx/ins.sh"]}\n]\n' > "$d/$ATL"
  ( cd "$d" && git add -A && git commit -qm "landing 0" ) >/dev/null 2>&1
  for i in 1 2 3 4 5 6 7 8 9 10 11 12; do
    case "$i" in
      1) printf 'FAIL a\nFAIL b\nFAIL c\n' > "$d/data/sup.txt"; printf 'FAIL a\n3 offenders\n' > "$d/data/cnt.txt" ;;
      4) printf 'FAIL a\nFAIL b\nFAIL c\n' > "$d/data/ins.txt" ;;
      6) printf 'FAIL a\nFAIL b\n' > "$d/data/sup.txt"; printf 'FAIL a\n2 offenders\n' > "$d/data/cnt.txt" ;;
      8) printf 'FAIL a\nFAIL b\n' > "$d/data/ins.txt" ;;
    esac
    printf '%s\n' "$i" > "$d/data/n.txt"
    ( cd "$d" && git add -A && git commit -qm "merge: AGE-tFix-$i lands" ) >/dev/null 2>&1
  done
  AGE_R=$(git -C "$d" rev-parse HEAD)
  printf 'L\n' > "$d/data/l.txt"
  ( cd "$d" && git add -A && git commit -qm "L, past R" ) >/dev/null 2>&1
}
AM="$AT/am"; build_moved_age_fixture "$AM"
_am_own=$(git -C "$AM" log --format='%H %s' | awk '/AGE-tFix-4 lands/ { print substr($1, 1, 8); exit }')
amout=$(run_attr_bar "$AM" GATE_ATTRIBUTE="$AGE_R" GATE_VERDICT_BLOCKS=own-mixed-contended GATE_INHERITED_RED_MAX_AGE=10)
check_attr_line "$amout" "moved superset" "INHERITED · offenders 2 · at ${AGE_R:0:8} · aged at R~10" \
  "F1 an old red a later landing shrank reads aged, not owned by the landing that shrank it"
check_attr_line "$amout" "moved count" "INHERITED · offenders 2 · at ${AGE_R:0:8} · age unproven" \
  "F1 an old red whose count line moved reads age unproven, never a number"
check_attr_line "$amout" "moved inside" "INHERITED · offenders 2 · at ${AGE_R:0:8} · age 8 · owner $_am_own AGE-tFix-4" \
  "F1 a red that arrived inside the window and shrank later is owned by the landing it arrived in"
n=$((n+1))
_amrec=$(ls -1d "$AM"/.git/gate-run/*/ 2>/dev/null | tail -1)
awk -F'\t' '$1 == "moved count" { seen = 1; if ($6 != "-" || $10 !~ /declares no signature/) bad = 1 }
    END { exit (bad || !seen) }' "${_amrec}attribution" 2>/dev/null \
  || { echo "canary: attribution — F1 the row for a moved count line carries an age, or a reason not naming the missing signature"; grep '^moved count' "${_amrec}attribution" 2>/dev/null | sed 's/^/    /'; fail=1; }
# FLIPPED by TOOL-dUnstuckLanding-16 (AC2's middle clause): every leg here reads INHERITED — one
# aged, one unproven, one numeric — so the stamp is written and names all three. Before ruling
# TOOL-dUnstuckLanding-22 an aged or unproven leg blocked it.
n=$((n+1))
[ "$(awk -F'\t' '$1=="legs"{print $2}' "$AM/.git/gate-inherited-green" 2>/dev/null)" = "moved superset,moved count,moved inside" ] \
  || { echo "canary: attribution — TOOL-dUnstuckLanding-16 AC2 a bar whose legs all read INHERITED, an unproven one among them, wrote no gate-inherited-green naming the three"; fail=1; }
# THE SAME REVIEW'S F5, THIS RUNNER'S INSTANCE OF ITS CLASS. A signal arm runs `cleanup` and exits,
# and that exit runs `cleanup` again from the EXIT trap: the worktree the first entry removed failed
# to remove on the second, and the bar printed an orphan line naming a path already gone. The leg's
# R copy ANNOUNCES itself and HOLDS until released, so the TERM lands inside the attribution by
# construction rather than by a sleep (`fixed-sleep-does-not-place-a-signal`); at L it just fails.
AX="$AT/ax"; mkdir -p "$AX/$KIT_REL" "$AX/fx" "$AX/data"
cp "$KITDIR/run-gates.sh" "$KITDIR/lib-attribute.sh" "$KITDIR/lib-verdict.sh" "$KITDIR/gate-profiles.txt" "$AX/$KIT_REL/" 2>/dev/null
cp "$KITDIR/gate-fingerprint.sh" "$AX/$KIT_REL/" 2>/dev/null || true
( cd "$AX" && git init -q --template= -b main . ) >/dev/null 2>&1
{ printf '#!/usr/bin/env bash\n'
  printf 'if [ -n "${ATTR_TERM_READY:-}" ] && [ "$(cat data/side.txt)" = r ]; then\n'
  printf '  printf "%%s\\n" "$$" > "$ATTR_TERM_READY"\n'
  printf '  i=0; while [ ! -e "$ATTR_TERM_READY.go" ] && [ "$i" -lt 300 ]; do sleep 0.1; i=$((i + 1)); done\n'
  printf 'fi\necho "FAIL held"\nexit 1\n'
} > "$AX/fx/h.sh"
printf '[\n  {"name": "held", "argv": ["bash", "fx/h.sh"]}\n]\n' > "$AX/$ATL"
printf 'r\n' > "$AX/data/side.txt"
( cd "$AX" && git add -A && git commit -qm R ) >/dev/null 2>&1
printf 'l\n' > "$AX/data/side.txt"
_axr="$AT/ax.ready"; _axo="$AT/ax.out"
( cd "$AX" && exec env GATE_FULL= GATE_BASE= GATE_LEGS= GATE_REUSE= GATE_WALL= GATE_JOBS=2 GATE_ATTRIBUTE=HEAD \
    ATTR_TERM_READY="$_axr" bash $KIT_REL/run-gates.sh > "$_axo" 2>&1 ) &
_axp=$!; _axi=0
while [ ! -s "$_axr" ] && [ "$_axi" -lt 600 ]; do sleep 0.1; _axi=$((_axi + 1)); done
n=$((n+1)); n=$((n+1))
if [ -s "$_axr" ] && kill -0 "$(cat "$_axr")" 2>/dev/null; then
  kill -TERM "$_axp"; : > "$_axr.go"; wait "$_axp"; _axrc=$?
  { [ "$_axrc" = 143 ] && ! grep -q '^attributed ' "$_axo" && [ "$(git -C "$AX" worktree list | grep -c .)" = 1 ]; } \
    || { echo "canary: attribution — F5 a TERM mid-attribution did not end the bar at 143, before its summary, with the R worktree removed (exit $_axrc)"; sed 's/^/    /' "$_axo"; fail=1; }
  ! grep -q 'could not be removed' "$_axo" \
    || { echo "canary: attribution — F5 a TERM mid-attribution ran cleanup twice and named the removed R worktree an orphan"; grep 'could not be removed' "$_axo" | sed 's/^/    /'; fail=1; }
else
  : > "$_axr.go"; wait "$_axp"
  echo "canary: attribution — F5 the R run never announced itself alive, so no TERM could be placed inside the attribution"; fail=1
fi
# F5'S CLASS, BY SOURCE. A `trap` naming INT, TERM or HUP whose handler does not `exit` RESUMES the
# script once the handler has run, which is the defect F5 found; the arm above and the signalled
# `--attribute` arm of the self-test runner's suite catch the two instances this kit had, and this
# catches the next one before it ships. Every shell file of this kit is read: a signal handler is a
# quoted string that exits, or the empty string that ignores the signal. A bare function name reds
# too, because whether it exits cannot be read off the trap line.
# WHAT IT DOES NOT CHECK: a trap assembled at run time, a handler that exits only inside a function it
# calls, or a double-quoted handler carrying escaped quotes, which it may mis-split. It reads this
# kit's files and no others. LIVENESS: it must see at least one signal trap, or it says so.
n=$((n+1))
_traps=$(awk '
  /^[[:space:]]*#/ { next }
  {
    s = $0
    while (match(s, /(^|[;&|(){}]|then|do|else)[[:space:]]*trap[[:space:]]+/)) {
      s = substr(s, RSTART + RLENGTH); q = substr(s, 1, 1)
      if (q == "\047" || q == "\"") {
        r = substr(s, 2); k = index(r, q); if (!k) break
        h = substr(r, 1, k - 1); t = substr(r, k + 1)
      } else {
        match(s, /^[^[:space:];]+/); h = substr(s, 1, RLENGTH); t = substr(s, RLENGTH + 1); q = ""
      }
      u = t; sub(/[;)].*/, "", u); s = t
      if (u !~ /(^|[[:space:]])(SIG)?(INT|TERM|HUP)([[:space:]]|$)/) continue
      if (q != "" && (h == "" || h ~ /(^|[;[:space:]])exit([[:space:]]|;|$)/)) print "ok\t" FILENAME ":" FNR
      else print "HIT\t" FILENAME ":" FNR "\t" $0
    }
  }' "$KITDIR"/*.sh 2>/dev/null)
if ! printf '%s\n' "$_traps" | grep -q '^ok'; then
  echo "canary: signal traps — DEAD PROBE: the scan read no INT, TERM or HUP trap under $KITDIR, so a clean result would mean nothing"; fail=1
elif printf '%s\n' "$_traps" | grep -q '^HIT'; then
  echo "canary: signal traps — a trap naming INT, TERM or HUP whose handler does not exit, so the signal RESUMES the script:"
  printf '%s\n' "$_traps" | grep '^HIT' | cut -f2- | sed 's/^/    /'; fail=1
fi
rm -rf "$AT" 2>/dev/null || true

# AC12 — EVERY DECLARED SIGNATURE, RUN ON THE TREE THIS CANARY GRADES, PRINTS KEYS AND NOTHING ELSE:
# one TAB-separated key per line, no `:<digits>:` locator, no summary shape (a bare count, a
# colon-terminated header, a line opening `… and`). A signature that prints a count or a locator
# puts a line in S(L) that S(R) lacks on every branch, and the leg then reads MIXED forever.
check_signature_shape() { # a signature's stdout -> the first offending line, or nothing
  printf '%s\n' "$1" | awk '
    NF == 0 { next }
    index($0, "\t") == 0 || /:[0-9]+:/ || /^[[:space:]]*[0-9]+[[:space:]]*$/ || /:[[:space:]]*$/ \
      || /^[[:space:]]*(…|\.\.\.) *and / { print; exit }'
}
_sigrows=$("$PYBIN" -c '
import json, sys
for l in json.load(open(sys.argv[1])):
    if isinstance(l.get("signature"), list) and l["signature"]:
        sys.stdout.buffer.write(("\x1f".join(l["signature"]) + "\n").encode())
' "$LEGS_FILE")
# BOTH LOOPS BELOW READ A FILE, never a here-string over `_sigrows`: a loop fed by a value that took
# its bytes from a command substitution is the shell-hygiene leg's class one hop away. `SCRATCH` is
# the run's own and lives until EXIT.
printf '%s\n' "$_sigrows" > "$SCRATCH/sigrows"
n=$((n+1))
if [ -z "$_sigrows" ]; then
  echo "canary: SKIP AC12 — this manifest declares no \`signature\`, so there is no signature to grade (reported, not a pass)"
else
  while IFS= read -r _sr; do
    [ -n "$_sr" ] || continue
    IFS=$'\x1f' read -ra _sv <<<"$_sr"
    case "${_sv[0]}" in python|python3) _sv[0]=$PYBIN ;; esac
    _bad=$(check_signature_shape "$("${_sv[@]}" 2>/dev/null </dev/null)")
    [ -z "$_bad" ] || { echo "canary: signature \`${_sr//$'\x1f'/ }\` printed a line that is not a bare key: $_bad"; fail=1; }
  done < "$SCRATCH/sigrows"
fi
# ...and its STAGED BREAK: a `--list`-shaped output, with its `path:line:` locators, its colon-ended
# header and its `… and N more` cut, must red the same predicate. Without this the loop above is a
# negative search that passes over a manifest whose signatures it never ran.
n=$((n+1))
_listish=$(printf 'lexicon: verb offenders 3 over pin 0:\n  core/a.py:1: P1 verb: frobnicate_a\n  … and 2 more\n')
[ -n "$(check_signature_shape "$_listish")" ] \
  || { echo "canary: the signature-shape predicate passed a --list-shaped output, so AC12 grades nothing"; fail=1; }
n=$((n+1))
[ -z "$(check_signature_shape "$(printf 'core/a.py\tverb\tfrobnicate_a\ncore/a.py\tverb\tfrobnicate_a#2\n')")" ] \
  || { echo "canary: the signature-shape predicate refused a well-formed key set, so it cannot tell the two apart"; fail=1; }
# ...and the SAME break over a SHIPPED value, because a synthetic one proves the predicate only for
# the lines somebody thought to type: the first declared signature ending in `--offenders` whose
# `--list` sibling prints anything here is run with that swap, and its real output must red.
n=$((n+1))
_listrun=""
while IFS= read -r _sr; do
  case "$_sr" in *$'\x1f'--offenders) ;; *) continue ;; esac
  IFS=$'\x1f' read -ra _sv <<<"${_sr%--offenders}--list"
  case "${_sv[0]}" in python|python3) _sv[0]=$PYBIN ;; esac
  _listrun=$("${_sv[@]}" 2>/dev/null </dev/null)
  [ -n "$_listrun" ] && break
done < "$SCRATCH/sigrows"
if [ -z "$_listrun" ]; then
  echo "canary: SKIP AC12's shipped staged break — no declared signature has a --list sibling that prints anything here (reported, not a pass)"
elif [ -z "$(check_signature_shape "$_listrun")" ]; then
  echo "canary: a declared signature's own --list output passed the shape predicate, so AC12 cannot tell a list mode from a key set"; fail=1
fi

# ================================================================================================
# 8. THE RUNNER OWNS ITS SCRATCH, CARRIES AN ABSOLUTE ARGV, AND EXITS 3 OVER A MOVED TREE.
#    TOOL-dDerivedDocket-25, AC1, AC2, AC4, AC5 and AC7. Fixture-driven and true in any tree, so it
#    ships. Every bar below runs in a COMMITTED scratch repo built here, against a manifest held
#    OUTSIDE its tree through GATE_LEGS so no run starts dirty, and every ambient `TMPDIR` is a
#    private directory of this arm's, so another session's scratch cannot move a count. Each bar is
#    started RELATIVELY, the way an operator types it, so the re-exec is on the path of every arm.
OS=$(mktemp -d) || { echo "canary: cannot create a scratch dir for the owned-scratch arms"; exit 2; }
build_owned_fixture() { # dir -> a committed repo carrying the runner, its table, the fingerprint and four legs
  local d=$1
  mkdir -p "$d/$KIT_REL" "$d/fx" || return 1
  cp "$KITDIR/run-gates.sh" "$KITDIR/gate-profiles.txt" "$KITDIR/gate-fingerprint.sh" "$d/$KIT_REL/" 2>/dev/null || return 1
  printf '#!/usr/bin/env bash\nexit 0\n' > "$d/fx/ok.sh"
  printf '#!/usr/bin/env bash\necho "FAIL on purpose"\nexit 1\n' > "$d/fx/bad.sh"
  # THE MOVER edits a TRACKED file mid-bar: after the start fingerprint, which is taken before the
  # first leg dispatches, and before the end one. Idle unless asked, so one fixture is its own control.
  printf '#!/usr/bin/env bash\n[ -z "${RG_MOVE:-}" ] || echo moved >> fx/target.txt\nexit 0\n' > "$d/fx/move.sh"
  printf 'seed\n' > "$d/fx/target.txt"
  # THE HOLDER makes `mktemp -d` scratch, records where it landed OUTSIDE the tree, reports ready with
  # its pid and holds until told to go. Its stdio goes nowhere once ready, so nothing it holds open
  # pins a file inside the runner's scratch dir when a sweep comes for it.
  cat > "$d/fx/hold.sh" <<'HOLD'
#!/usr/bin/env bash
s=$(mktemp -d) || exit 1
: > "$s/held"
[ -z "${RG_PATHS:-}" ] || printf '%s\n' "$s" >> "$RG_PATHS"
if [ -n "${RG_READY:-}" ]; then
  exec >/dev/null 2>&1
  printf '%s\n' "$$" > "$RG_READY.tmp" && mv "$RG_READY.tmp" "$RG_READY"
  i=0; while [ ! -e "$RG_READY.go" ] && [ "$i" -lt 900 ]; do sleep 0.1; i=$((i + 1)); done
fi
exit 0
HOLD
  # THE READER records the temp names and the outer root as a leg sees them, OUTSIDE the tree, so 8f
  # and 8g can tell the runner's export from an inherited value (TOOL-dQuietDisk-37 S2).
  cat > "$d/fx/env.sh" <<'ENV'
#!/usr/bin/env bash
[ -z "${RG_PATHS:-}" ] || printf '%s\n' "${TEMP-}" "${TMP-}" "${GATE_OUTER_AMBIENT_TMP-unset}" >> "$RG_PATHS"
exit 0
ENV
  ( cd "$d" && git init -q --template= -b main . \
      && git add -A && git commit -qm seed ) >/dev/null 2>&1
}
# One bar, in the foreground, its merged output to a file OUTSIDE the repo (a file inside would make
# the tree untracked-dirty before the runner starts). The ambient scoping environment is cleared for
# the reason the evidence harness gives: a nested runner must not answer a question about an outer run.
run_owned_bar() { # repo · ambient TMPDIR · output file · NAME=VALUE... -> the bar's exit status
  local d=$1 amb=$2 of=$3; shift 3
  ( cd "$d" && env -u GATE_RUN_ID -u GATE_BASE -u GATE_REUSE -u GATE_JOBS -u GATE_PROFILES -u GATE_SELFTESTS \
      TMPDIR="$amb" GATE_FULL=1 GATE_PROFILE=minimal GATE_TURNSTILE=0 GATE_WALL=0 "$@" \
      bash $KIT_REL/run-gates.sh ) >"$of" 2>&1
}
read_owned_entries() { sed -n 's/^TMPDIR entries \([0-9][0-9]*\)$/\1/p' "$1" 2>/dev/null | head -1; }
OM="$OS/repo"; build_owned_fixture "$OM" || { echo "canary: cannot build the owned-scratch fixture"; exit 2; }
printf '[\n  {"name": "ok", "argv": ["bash", "fx/ok.sh"]},\n  {"name": "mover", "argv": ["bash", "fx/move.sh"]}\n]\n' > "$OS/moved.json"
printf '[\n  {"name": "bad", "argv": ["bash", "fx/bad.sh"]},\n  {"name": "mover", "argv": ["bash", "fx/move.sh"]}\n]\n' > "$OS/redmoved.json"
printf '[\n  {"name": "holder", "argv": ["bash", "fx/hold.sh"]}\n]\n' > "$OS/hold.json"
mkdir -p "$OS/amb-moved" "$OS/amb-owned" "$OS/amb-killed" "$OS/amb-argv"

# 8a. AC1 — A MOVED TREE EXITS 3, SAYS SO, RECORDS IT, AND STAMPS NOTHING. The CONTROL runs first: the
#     same bar with the mover idle is GREEN and DOES stamp, so the stamp assertion below cannot pass
#     on a fixture that could never have earned one.
run_owned_bar "$OM" "$OS/amb-moved" "$OS/moved.ctl" GATE_LEGS="$OS/moved.json"; omrc=$?
n=$((n+1))
{ [ "$omrc" = 0 ] && [ -f "$OM/.git/gate-full-green" ]; } \
  || { echo "canary: tree moved — control: the idle-mover bar exited $omrc or stamped nothing, so the moved arm below grades nothing"; sed 's/^/    /' "$OS/moved.ctl"; fail=1; }
rm -f "$OM/.git/gate-full-green"
run_owned_bar "$OM" "$OS/amb-moved" "$OS/moved.out" GATE_LEGS="$OS/moved.json" RG_MOVE=1; omrc=$?
omrec="$OM/.git/gate-run/$(cat "$OM/.git/gate-run/current" 2>/dev/null)/verdict"
n=$((n+1))
[ "$omrc" = 3 ] \
  || { echo "canary: tree moved — a bar whose leg edited a tracked file mid-run exited $omrc, not 3"; sed 's/^/    /' "$OS/moved.out"; fail=1; }
n=$((n+1))
grep -q '^gates TREE MOVED — ' "$OS/moved.out" \
  || { echo "canary: tree moved — the bar printed no 'gates TREE MOVED — ' line"; fail=1; }
n=$((n+1))
grep -q "^verdict	TREE MOVED$" "$omrec" 2>/dev/null \
  || { echo "canary: tree moved — the run record's verdict is not TREE MOVED"; sed 's/^/    /' "$omrec" 2>/dev/null; fail=1; }
n=$((n+1))
[ ! -f "$OM/.git/gate-full-green" ] \
  || { echo "canary: tree moved — a bar over a moved tree wrote the full-green stamp"; fail=1; }
( cd "$OM" && git checkout -q -- fx/target.txt ) >/dev/null 2>&1

# 8b. AC7 — A FAILED LEG OUTRANKS THE MOVE. Exit 1, not 3, so the re-run a caller makes on exit 3 can
#     never end naming the move instead of the leg; the RED line still says the tree moved.
run_owned_bar "$OM" "$OS/amb-moved" "$OS/redmoved.out" GATE_LEGS="$OS/redmoved.json" RG_MOVE=1; omrc=$?
omrec="$OM/.git/gate-run/$(cat "$OM/.git/gate-run/current" 2>/dev/null)/verdict"
n=$((n+1))
[ "$omrc" = 1 ] || { echo "canary: failed and moved — the bar exited $omrc, not 1: a moved tree outranked a failed leg"; fail=1; }
n=$((n+1))
grep -q '^gates RED — 1/2 legs failed.*tree moved' "$OS/redmoved.out" \
  || { echo "canary: failed and moved — the RED line does not name the moved tree"; grep '^gates ' "$OS/redmoved.out" | sed 's/^/    /'; fail=1; }
n=$((n+1))
{ grep -q "^verdict	RED$" "$omrec" && grep -q "^tree_moved	yes$" "$omrec"; } 2>/dev/null \
  || { echo "canary: failed and moved — the run record does not say RED over a moved tree"; sed 's/^/    /' "$omrec" 2>/dev/null; fail=1; }
( cd "$OM" && git checkout -q -- fx/target.txt ) >/dev/null 2>&1

# 8c. AC4 — A LEG'S `mktemp -d` LANDS IN THE RUN'S OWN SCRATCH AND GOES WITH IT. Red when `TMPDIR` is
#     exported after dispatch or not at all, and the leg's scratch lands in the ambient instead.
: > "$OS/paths"
run_owned_bar "$OM" "$OS/amb-owned" "$OS/owned.out" GATE_LEGS="$OS/hold.json" RG_PATHS="$OS/paths"; oarc=$?
op=$(head -1 "$OS/paths" 2>/dev/null)
n=$((n+1))
case "$oarc:$op" in
  0:"$OS/amb-owned"/gate-work.*/tmp/*) ;;
  *) echo "canary: owned scratch — the bar exited $oarc and its leg's mktemp -d landed at '$op', not under the run's own gate-work.*/tmp"; fail=1 ;;
esac
n=$((n+1))
{ [ -n "$op" ] && [ ! -e "$op" ]; } || { echo "canary: owned scratch — the leg's scratch '$op' outlived the bar"; fail=1; }
n=$((n+1))
oleft=""
for _of in "$OS/amb-owned"/* "$OS/amb-owned"/.[!.]*; do [ -e "$_of" ] && oleft="$oleft ${_of##*/}"; done
[ -z "$oleft" ] || { echo "canary: owned scratch — the ambient TMPDIR still holds$oleft after a clean exit"; fail=1; }

# 8d. AC2 — TWO BARS KILLED BY SIGNAL 9 LEAK NOTHING THE NEXT BAR KEEPS. Each is killed while its leg
#     holds `mktemp -d` scratch; no trap runs, so each leaves its whole scratch dir. A third bar's
#     `TMPDIR entries <n>` must equal the first bar's: the second swept the first, the third swept the
#     second. Red when the sweep is skipped, and n grows by the two leaked gate-work dirs.
#     The runner's pid is the tail of its default run id, which `gate-run/current` names; `exec` keeps
#     it across the subshell, `env` and the runner's own re-exec, so `wait` reaps the very process
#     killed and a zombie cannot answer `kill -0` for it.
for _k in 1 2; do
  rm -f "$OS/ready.$_k" "$OS/ready.$_k.go"
  ( cd "$OM" && exec env -u GATE_RUN_ID -u GATE_BASE -u GATE_REUSE -u GATE_JOBS -u GATE_PROFILES -u GATE_SELFTESTS \
      TMPDIR="$OS/amb-killed" GATE_FULL=1 GATE_PROFILE=minimal GATE_TURNSTILE=0 GATE_WALL=0 \
      GATE_LEGS="$OS/hold.json" RG_READY="$OS/ready.$_k" bash $KIT_REL/run-gates.sh ) >"$OS/killed.$_k" 2>&1 &
  _kbg=$!
  _i=0; while [ ! -s "$OS/ready.$_k" ] && [ "$_i" -lt 1200 ]; do sleep 0.1; _i=$((_i + 1)); done
  _kpid=$(cat "$OM/.git/gate-run/current" 2>/dev/null); _kpid=${_kpid##*-}  # census: kept slug-grammar not a unit id: a process id
  n=$((n+1))
  if [ -s "$OS/ready.$_k" ] && [ -n "$_kpid" ]; then
    kill -9 "$_kpid" 2>/dev/null
    wait "$_kbg" 2>/dev/null
    # The orphaned holder leaves at once, and its orphaned writer's LAST write is the leg's `.rc`:
    # waiting for it keeps the next bar's sweep from racing a file still being created.
    : > "$OS/ready.$_k.go"
    _i=0
    while [ "$_i" -lt 100 ]; do
      _kdone=""; for _kf in "$OS/amb-killed"/gate-work.*/0.rc; do [ -e "$_kf" ] && _kdone=1; done
      [ -n "$_kdone" ] && break
      sleep 0.1; _i=$((_i + 1))
    done
  else
    echo "canary: owned scratch — held bar $_k never reported its leg ready, so the kill arm has nothing to kill"; fail=1
    : > "$OS/ready.$_k.go"; wait "$_kbg" 2>/dev/null
  fi
done
run_owned_bar "$OM" "$OS/amb-killed" "$OS/killed.3" GATE_LEGS="$OS/hold.json"
_e1=$(read_owned_entries "$OS/killed.1"); _e3=$(read_owned_entries "$OS/killed.3")
n=$((n+1))
{ [ -n "$_e1" ] && [ "$_e1" = "$_e3" ]; } \
  || { echo "canary: owned scratch — two SIGKILLed bars leaked: the first bar counted ${_e1:-no} ambient entries and the third ${_e3:-no}"; fail=1; }
n=$((n+1))
grep -q '^run-gates: sweeping the scratch of a dead bar (pid [0-9][0-9]*)$' "$OS/killed.3" \
  || { echo "canary: owned scratch — the third bar did not announce sweeping the second bar's scratch"; fail=1; }

# 8e. AC5 — THE RUNNER'S ARGV IS ABSOLUTE, read the way the process-monitor fence reads it: the pid
#     from the turnstile beacon, the argv from `/proc/<pid>/cmdline`. Started relatively, as every arm
#     above is. Red when the re-exec is removed and the argv stays relative (TOOL-aReapedSpinner-14).
#     A host with no `/proc` says so rather than passing. The bar's `GATE_TURNSTILE_DIR` is this repo's
#     git dir, so its beacon is read there and never in the host dir (TOOL-aFrugalTurnstile-5).
rm -f "$OS/ready.a" "$OS/ready.a.go"
( cd "$OM" && exec env -u GATE_RUN_ID -u GATE_BASE -u GATE_REUSE -u GATE_JOBS -u GATE_PROFILES -u GATE_SELFTESTS \
    TMPDIR="$OS/amb-argv" GATE_FULL=1 GATE_PROFILE=minimal GATE_WALL=0 GATE_TURNSTILE_TICK=1 GATE_TURNSTILE_DIR="$OM/.git" \
    GATE_LEGS="$OS/hold.json" RG_READY="$OS/ready.a" bash $KIT_REL/run-gates.sh ) >"$OS/argv.out" 2>&1 &
_abg=$!
_i=0; while [ ! -s "$OS/ready.a" ] && [ "$_i" -lt 1200 ]; do sleep 0.1; _i=$((_i + 1)); done
_apid=$(cat "$OM/.git/gate-bar-beacon/pid" 2>/dev/null)
_acmd=""
[ -n "$_apid" ] && [ -r "/proc/$_apid/cmdline" ] && _acmd=$(tr '\0' '\n' < "/proc/$_apid/cmdline" 2>/dev/null)
: > "$OS/ready.a.go"; wait "$_abg" 2>/dev/null
n=$((n+1))
if [ -z "$_apid" ]; then
  echo "canary: absolute argv — the bar never wrote a beacon pid, so there was no runner to read"; fail=1
elif [ -z "$_acmd" ]; then
  echo "canary: SKIP absolute argv — this host exposes no /proc/$_apid/cmdline, so the runner's argv went UNREAD (reported, not a pass)"
else
  printf '%s\n' "$_acmd" | grep -qE "^(/|[A-Za-z]:[/\\\\]).*/$KIT_REL/run-gates\.sh\$" \
    || { echo "canary: absolute argv — the runner's argv carries no absolute path to its own script, so the fence cannot attribute it:"; printf '%s\n' "$_acmd" | sed 's/^/    /'; fail=1; }
fi

# 8f. THE OUTER ROOT IS COUNTED AND SWEPT, AND NO LEG INHERITS IT (TOOL-dQuietDisk-37 S2, the review's
#     M2). The first bar runs under GATE_OUTER_AMBIENT_TMP naming A, which holds three plain files and
#     one dead ORPHAN owner, a dead pid whose absolute common dir under $OS is never made, so the case
#     does not lean on how the runner spells this repository's common dir. Each case reds one break:
#     8f1 a count of the inner ambient prints 1, 8f2 a sweep of it leaves the orphan, 8f3 a dropped
#     `unset` lets the leg read A, 8f4 a dropped NOTE branch prints nothing for a missing root.
# 8g. TEMP AND TMP ARE THE BAR'S OWN, never the decoy the bar was started with: a leg's bash reads
#     them exactly as the runner exported them, so they match the ambient's gate-work.*/tmp.
printf '[\n  {"name": "env", "argv": ["bash", "fx/env.sh"]}\n]\n' > "$OS/env.json"
OA="$OS/outer"; mkdir -p "$OA/gate-work.orphan" "$OS/amb-outer" "$OS/decoy"
: > "$OA/one"; : > "$OA/two"; : > "$OA/three"
printf '999993\t%s\t0\n' "$OS/gone/.git" > "$OA/gate-work.orphan/owner"; : > "$OA/gate-work.orphan/left"
: > "$OS/envpaths"
run_owned_bar "$OM" "$OS/amb-outer" "$OS/outer.out" GATE_LEGS="$OS/env.json" RG_PATHS="$OS/envpaths" \
  GATE_OUTER_AMBIENT_TMP="$OA" TEMP="$OS/decoy" TMP="$OS/decoy"; oarc=$?
mapfile -t _ev < "$OS/envpaths"
n=$((n+1))
grep -q '^TMPDIR entries 3$' "$OS/outer.out" \
  || { echo "canary: outer root — 8f1 the bar (exit $oarc) did not count the outer root's 3 entries after its sweep"; sed 's/^/    /' "$OS/outer.out"; fail=1; }
n=$((n+1))
{ [ ! -e "$OA/gate-work.orphan" ] && grep -q '^run-gates: sweeping the scratch of a dead bar (pid 999993)$' "$OS/outer.out"; } \
  || { echo "canary: outer root — 8f2 the dead orphan owner in the outer root was not swept and announced"; fail=1; }
n=$((n+1))
[ "${_ev[2]:-}" = unset ] \
  || { echo "canary: outer root — 8f3 the leg read GATE_OUTER_AMBIENT_TMP as '${_ev[2]:-<no line>}', not unset"; fail=1; }
n=$((n+1))
case "${_ev[0]:-}|${_ev[1]:-}" in
  "$OS/amb-outer"/gate-work.*/tmp\|"$OS/amb-outer"/gate-work.*/tmp) ;;
  *) echo "canary: outer root — 8g the leg's TEMP and TMP were '${_ev[0]:-}' and '${_ev[1]:-}', not the bar's own gate-work.*/tmp"; fail=1 ;;
esac
run_owned_bar "$OM" "$OS/amb-outer" "$OS/outer2.out" GATE_LEGS="$OS/env.json" GATE_OUTER_AMBIENT_TMP="$OS/nowhere"
n=$((n+1))
grep -q '^run-gates: NOTE - GATE_OUTER_AMBIENT_TMP names no directory' "$OS/outer2.out" \
  || { echo "canary: outer root — 8f4 a GATE_OUTER_AMBIENT_TMP naming no directory printed no NOTE line"; sed 's/^/    /' "$OS/outer2.out"; fail=1; }
rm -rf "$OS" 2>/dev/null || true
rm -rf "$_nf4" 2>/dev/null || true

# ================================================================================================
# 9. HONEST VERDICTS UNDER CONTENTION. TOOL-dDerivedDocket-26. A leg whose OWN ceiling fired is
#    deferred and run once more alone after the pool drains; a pass counts green, a second timeout is
#    a failure, and HOST when a spawn then costs more than GATE_HOST_RATIO times this clone's floor.
#    The runner never exits 0 without a leg line and a written verdict file. Every arm drives the REAL
#    runner over a scratch repository of its own, cwd and all, with the ambient knobs cleared.
#
#    THE FLOOR IS STAGED THROUGH `GATE_SPAWN_FLOOR` AND A DIRECTORY, never through `chmod`: on these
#    Git-Bash trees a `chmod 000` on a file the caller owns is frequently a no-op, and an arm staged
#    that way runs the ordinary path and passes over a branch nothing entered.
#
#    COUNTED EITHER WAY. The arms that need a live ceiling run only where `timeout -k` does, and their
#    increments sit outside that gate for the reason arm 4h states in its own skip.
HV=$(mktemp -d) || { echo "canary: cannot create a scratch dir for the honest-verdict arms"; exit 2; }
build_hv_repo() { # dir — a scratch repository carrying this runner and its siblings, one commit
  local d=$1
  mkdir -p "$d/$KIT_REL" "$d/fx"
  cp "$KITDIR/run-gates.sh" "$KITDIR/gate-profiles.txt" "$KITDIR/gate-fingerprint.sh" "$d/$KIT_REL/" 2>/dev/null
  printf '#!/usr/bin/env bash\nexit 0\n' > "$d/fx/ok.sh"
  printf '#!/usr/bin/env bash\necho "FAIL an assertion"\nexit 1\n' > "$d/fx/red.sh"
  printf '#!/usr/bin/env bash\nsleep 60\n' > "$d/fx/hang.sh"
  printf 'seed\n' > "$d/fx/target.txt"
  printf '#!/usr/bin/env bash\necho moved >> fx/target.txt\nexit 0\n' > "$d/fx/move.sh"
  ( cd "$d" && git init -q --template= -b main . \
      && git add -A && git commit -qm base ) >/dev/null 2>&1
}
run_hv_bar() { # dir · manifest · VAR=value… -> HV_OUT (stdout and stderr) and HV_RC
  local d=$1 m=$2; shift 2
  HV_OUT=$( cd "$d" && env GATE_FULL= GATE_BASE= GATE_REUSE= GATE_WALL= GATE_SELFTESTS= GATE_ATTRIBUTE= \
      GATE_VERDICT_BLOCKS= GATE_INHERITED_RED_MAX_AGE= GATE_RUN_ID= GATE_PROFILES= GATE_JOBS=4 GATE_PROFILE=minimal \
      GATE_TURNSTILE=0 GATE_REUSE_SAMPLE=0 GATE_REUSE_PUSH= GATE_LEGS="$m" "$@" bash $KIT_REL/run-gates.sh 2>&1 ); HV_RC=$?
}
check_hv_line() { # label · pattern -> one counted assertion that some line of HV_OUT matches the ERE
  n=$((n+1))
  printf '%s\n' "$HV_OUT" | grep -qE -- "$2" \
    || { echo "canary: honest verdicts — $1: no line matched /$2/ in:"; printf '%s\n' "$HV_OUT" | sed 's/^/    /'; fail=1; }
}
check_hv_value() { # label · got · want -> one counted assertion
  n=$((n+1))
  [ "$2" = "$3" ] || { echo "canary: honest verdicts — $1: got [$2], wanted [$3]"; fail=1; }
}
read_hv_record() { # dir · key -> that key of the newest run record's verdict file
  local r; r=$(ls -1td "$1"/.git/gate-run/*/ 2>/dev/null | head -1)
  awk -F'\t' -v k="$2" '$1 == k { print $2 }' "${r}verdict" 2>/dev/null
}
printf '#!/usr/bin/env bash\nsleep 0.05\n' > "$HV/slow50.sh"
printf '#!/usr/bin/env bash\nsleep 0.2\n' > "$HV/dear.sh"
printf '1.000\t2026-01-01T00:00:00Z\n' > "$HV/one-ms"

# 9a. AC12 — NO LEG LINE, NO VERDICT FILE, NO EXIT 0. Neither needs a ceiling.
H12="$HV/r12"; build_hv_repo "$H12"
printf '[]\n' > "$HV/empty.json"
run_hv_bar "$H12" "$HV/empty.json"
check_hv_value "AC12 an empty manifest exits 2" "$HV_RC" 2
check_hv_line "AC12 an empty manifest is REFUSED naming the missing leg lines" '^gates REFUSED — no leg line was reported'
printf '[{"name": "fine", "argv": ["bash", "fx/ok.sh"]}]\n' > "$HV/fine.json"
run_hv_bar "$H12" "$HV/fine.json" GATE_VERDICT_FAULT=1
check_hv_value "AC12 a green whose verdict file was not written exits 2" "$HV_RC" 2
check_hv_line "AC12 and the refusal names the verdict file" '^gates REFUSED — .*the verdict file .*/verdict was not written'
run_hv_bar "$H12" "$HV/fine.json"
check_hv_value "AC12 control: the same bar with its record written exits 0" "$HV_RC" 0

# 9b. AC3 — THE ACQUIRE LINE, after a queue behind a planted LIVE holder. The holder is released only
#     once the bar has ANNOUNCED its position through the queue-status file, and a second later, so the
#     bar is known to have queued: a fixed sleep would guess at the bar's startup time, which load
#     stretches past any guess (the fixed-sleep-does-not-place-a-signal class).
H3="$HV/r3"; build_hv_repo "$H3"
mkdir -p "$H3/.git/gate-bar-beacon"
sleep 300 & _hvholder=$!
printf '%s' "$(date +%s)" > "$H3/.git/gate-bar-beacon/heartbeat"
printf '%s' "$_hvholder" > "$H3/.git/gate-bar-beacon/pid"
printf 'planted' > "$H3/.git/gate-bar-beacon/nonce"
( _i=0; while [ ! -f "$H3/.git/gate-queue-status" ] && [ "$_i" -lt 1200 ]; do sleep 0.1; _i=$((_i + 1)); done
  sleep 1; rm -rf "$H3/.git/gate-bar-beacon" ) &
_hvrel=$!
# The turnstile's host dir is pointed at this repo's own git dir (TOOL-aFrugalTurnstile-5), so the
# beacon planted above is the one the bar reads, and no real bar on the host is queued behind.
run_hv_bar "$H3" "$HV/fine.json" GATE_TURNSTILE=1 GATE_TURNSTILE_TICK=1 GATE_TURNSTILE_DIR="$H3/.git"
wait "$_hvrel" 2>/dev/null; kill "$_hvholder" 2>/dev/null; wait "$_hvholder" 2>/dev/null
_hvw=$(printf '%s\n' "$HV_OUT" | grep -n '^gate queue: waited ' | head -1)
_hva=$(printf '%s\n' "$HV_OUT" | grep -n '^gate queue: acquired ' | head -1)
check_hv_value "AC3 the bar actually queued" "$(printf '%s' "$_hvw" | sed -n 's/^[0-9]*:gate queue: waited \([0-9]*\)s$/\1/p' | awk '{ print ($1 > 0) ? "queued" : "did not queue" }')" queued
_hvwn=${_hvw%%:*}; _hvan=${_hva%%:*}; _hvd=none
case "$_hvwn$_hvan" in ''|*[!0-9]*) ;; *) _hvd=$(( _hvan - _hvwn )) ;; esac
check_hv_value "AC3 the acquire line follows the wait line directly" "$_hvd" 1
_hvts=$(printf '%s' "$_hva" | sed -n 's/^[0-9]*:gate queue: acquired \([0-9TZ:-]*\) from held$/\1/p')
check_hv_value "AC3 it names an instant and the held state" "$([ -n "$_hvts" ] && echo named)" named
_hvhdr=$(ls -1td "$H3"/.git/gate-run/*/ 2>/dev/null | head -1)
check_hv_value "AC3 the run record's header carries the same instant" "$(awk -F'\t' '$1 == "acquired" { print $2 }' "${_hvhdr}header" 2>/dev/null)" "$_hvts"

# 9c. AC5 — A BEACON NAMING A DEAD PID is reaped, and the bar still gives a verdict and writes it.
H5="$HV/r5"; build_hv_repo "$H5"
mkdir -p "$H5/.git/gate-bar-beacon"
printf '%s' "$(date +%s)" > "$H5/.git/gate-bar-beacon/heartbeat"
printf '999999' > "$H5/.git/gate-bar-beacon/pid"
printf 'dead' > "$H5/.git/gate-bar-beacon/nonce"
run_hv_bar "$H5" "$HV/fine.json" GATE_TURNSTILE=1 GATE_TURNSTILE_TICK=1 GATE_TURNSTILE_DIR="$H5/.git"
check_hv_line "AC5 a dead holder's bar still prints its verdict line" '^gates GREEN — '
check_hv_value "AC5 and writes its verdict file" "$(read_hv_record "$H5" verdict)" GREEN

# 9d. AC6 — A LEDGER ROW IS NO REUSE STORE, `retried` or `ok`. The control first: the cache entry the
#     earning bar wrote IS reused. Since TOOL-aSparedSpawn-13 S4 reuse reads the common dir's cache and
#     never the ledger, and a retried pass writes no entry because its first attempt was no `ok`; so
#     with the cache gone, a ledger row reading `ok` still runs its leg.
H6="$HV/r6"; build_hv_repo "$H6"
printf '[{"name": "cached", "argv": ["bash", "fx/ok.sh"]}]\n' > "$HV/cached.json"
run_hv_bar "$H6" "$HV/cached.json"
run_hv_bar "$H6" "$HV/cached.json" GATE_REUSE=1
check_hv_line "AC6 control: an ok row with a matching key is reused" '^GATE reuse cached  '
# TOOL-aSparedSpawn-3 AC7: that bar measured NO leg, so its own ledger rows are empty, and the merge
# still carries the reused leg's row forward. Keyed on `NR == FNR` it swallowed every row as "seen".
check_hv_value "aSS3 AC7 a bar that reused its only leg keeps that leg's ledger row" \
  "$(awk -F'\t' '$1 == "cached" { print "kept" }' "$H6/.git/gate-ledger.tsv" 2>/dev/null)" kept
rm -rf "$H6/.git/gate-cache"
run_hv_bar "$H6" "$HV/cached.json" GATE_REUSE=1
check_hv_line "AC6 with the cache gone, a ledger row reading ok runs its leg" '^GATE ok    cached$'
# 9d2. TOOL-aSparedSpawn-16 S17 (AC18) — THE TWO REUSE FACTS ON THE LEG'S OWN LINE. The bar above executed
#      on a clean tree, so its entry stands at count 0: at rate 1 the sample draws it, and with the
#      entry's count, its sixth field, set to 10 the age bound forces it. Each tail is pinned whole.
run_hv_bar "$H6" "$HV/cached.json" GATE_REUSE=1 GATE_REUSE_SAMPLE=1
check_hv_line "S17 a leg the sample drew says so on its ok line" '^GATE ok    cached  \(sampled against a cached ok\)$'
for _hvf in "$H6"/.git/gate-cache/??/*; do awk -F'\t' -v OFS='\t' '{ $6 = 10; print }' "$_hvf" > "$_hvf.n" && mv -f "$_hvf.n" "$_hvf"; done
run_hv_bar "$H6" "$HV/cached.json" GATE_REUSE=1
check_hv_line "S17 a leg the age bound forced says so on its ok line" '^GATE ok    cached  \(executed: reused on 10 runs in a row\)$'
# 9d3. TOOL-aSparedSpawn-16 S18 (AC19) — KEYS THAT CANNOT BE MEASURED SAY SO. A `git` first on PATH that
#      fails every `hash-object` empties the toolchain digest, so every key is a dash; a reusing bar
#      names that once, in the whole text the digest's two exit sites carry as their signature.
mkdir -p "$HV/nohash"
printf '#!/usr/bin/env bash\ncase " $* " in *" hash-object "*) exit 1 ;; esac\nexec "%s" "$@"\n' "$(type -P git)" > "$HV/nohash/git"
chmod +x "$HV/nohash/git"
run_hv_bar "$H6" "$HV/cached.json" GATE_REUSE=1 PATH="$HV/nohash:$PATH"
check_hv_value "S18 an unmeasurable key is named once on a reusing bar" \
  "$(grep -cF 'run-gates: reuse — the input keys could not be measured (the toolchain digest), so nothing is reused or cached this run' <<<"$HV_OUT")" 1

# 9e. AC11's second arm — THE WALK DIES ON A DEAD ROOT. `run_leg_reap`, sliced out of the runner, run
#     against a root that has ALREADY exited leaves its orphan ALIVE; the same reap against a LIVE root
#     reaches it. This is the measurement that rules out placing the reap after the pool drains.
awk '/^(read_ps_table|print_process_rows|read_process_rows|scan_descendants|remove_descendants|run_leg_reap)\(\) \{/,/^}/' \
  "$KITDIR/run-gates.sh" > "$HV/reap.sh"
bash -c '( trap "" TERM; while :; do sleep 1; done ) & echo $! > "$1"; exit 0' _ "$HV/gc.dead" &
_hvroot=$!; wait "$_hvroot" 2>/dev/null
_i=0; while [ ! -s "$HV/gc.dead" ] && [ "$_i" -lt 100 ]; do sleep 0.1; _i=$((_i + 1)); done
_hvgc=$(cat "$HV/gc.dead" 2>/dev/null)
( PROCMON_OK=0; . "$HV/reap.sh"; run_leg_reap "$_hvroot" ) >/dev/null 2>&1
check_hv_value "AC11 a reap rooted at an EXITED pid leaves its orphan alive" "$(kill -0 "$_hvgc" 2>/dev/null && echo alive || echo dead)" alive
[ -n "$_hvgc" ] && kill -9 "$_hvgc" 2>/dev/null
bash -c '( trap "" TERM; while :; do sleep 1; done ) & echo $! > "$1"; sleep 60' _ "$HV/gc.live" &
_hvroot=$!
_i=0; while [ ! -s "$HV/gc.live" ] && [ "$_i" -lt 100 ]; do sleep 0.1; _i=$((_i + 1)); done
_hvgc=$(cat "$HV/gc.live" 2>/dev/null)
( PROCMON_OK=0; . "$HV/reap.sh"; run_leg_reap "$_hvroot" ) >/dev/null 2>&1
wait "$_hvroot" 2>/dev/null
check_hv_value "AC11 the same reap rooted at a LIVE pid reaches it" "$(kill -0 "$_hvgc" 2>/dev/null && echo alive || echo dead)" dead
[ -n "$_hvgc" ] && kill -9 "$_hvgc" 2>/dev/null

# 9e1. TOOL-aLeashedReaper-1 AC3 — A GROUP MEMBER THAT OUTLIVES `kill -9` IS NAMED, LOGGED AND HANDED TO THE VERB.
#      `remove_group_residue` and runleg's own lines after it, sliced out, with each `kill -9` made a no-op and
#      the record and the verb's call as stubs that say so. The runner itself ends nothing by a Windows pid: the
#      process-monitor kit's self-test covers the end. Red when the second call is cut. With no runnable timeout
#      no leg leads a group: a counted skip.
if [ "$HAVE_TIMEOUT" = 1 ]; then
  awk '/^(read_ps_table|print_process_rows|read_process_rows|scan_group|remove_group_residue|add_health_event)\(\) \{/,/^}/; /^HEALTH_LOG_CAP_LINES=/' "$KITDIR/run-gates.sh" \
    | sed 's/kill -9 /: /' > "$HV/residue.sh"
  sed -n '/^    \[ "\$RESIDUE_ENDED" = 0 \]/,/run_own_residue/p' "$KITDIR/run-gates.sh" > "$HV/residue-log.sh"
  timeout 120 bash -c 'trap "" TERM; echo $$ > "$1"; while :; do sleep 1; done' _ "$HV/residue.pid" & _hvroot=$!
  _i=0; while [ ! -s "$HV/residue.pid" ] && [ "$_i" -lt 100 ]; do sleep 0.1; _i=$((_i + 1)); done
  read -r _hvgc < "$HV/residue.pid"
  ( . "$HV/residue.sh"; i=0; sfx=""; s=1; bound=2; tpid=$_hvroot; RG_HEALTH_LOG="$HV/residue-log/health.log"
    write_start_record() { echo "record $*"; }; run_own_residue() { [[ " $RESIDUE_LEFT " != *" $_hvgc "* ]] || echo "verb over it"; }
    remove_group_residue "$tpid"; . "$HV/residue-log.sh" ) > "$HV/residue.out" 2>&1
  check_hv_value "aLR1 AC3 a member no signal ends is named and handed to the verb once, after its record is written again" \
    "$(<"$HV/residue.out")" "record 0 $_hvroot 1 2"$'\n'"verb over it"
  check_hv_value "aLR1 AC3 ...and is one tree-killed line of run-gates that says it is left" \
    "$(grep -c "class=tree-killed.source=run-gates.*detail=leg 0 group $_hvroot ended .* left .*$_hvgc" "$HV/residue-log/health.log" 2>/dev/null)" 1
  [ -n "$_hvgc" ] && kill -9 "$_hvgc" "$_hvroot" 2>/dev/null; wait "$_hvroot" 2>/dev/null
else
  echo "canary: 9e1 SKIPPED — no runnable timeout here, so no group member that outlives a kill was handed on"
  n=$((n+2))
fi

# 9e2. TOOL-dRedressedBar-24 S9 — A LINK PLANTED IN THE SCRATCH DIR IS NEVER WRITTEN THROUGH. The bar's
#      scratch dir sits in the shared temp dir, and its leg derives it from the TMPDIR the runner hands
#      it. The leg hard-links the two names a runner that staged its writes at fixed names there would
#      write through, leg 0's rc temp and the ledger's merge, to a secret outside the repository, and
#      writes a marker naming both. A runner that stages at an unpredictable name leaves the secret's
#      bytes alone, exits 0, and the ledger carries the leg's row. The marker says the plants were made.
H9e2="$HV/r9e2"; build_hv_repo "$H9e2"
printf 'SECRET-TOKEN=abc123\n' > "$HV/secret9e2"; cp "$HV/secret9e2" "$HV/secret9e2.keep"
printf '#!/usr/bin/env bash\nw=${TMPDIR%%/tmp}\nln "$HV_SECRET" "$w/0.rc.tmp" && ln "$HV_SECRET" "$w/ledger.merged" && printf "%%s\\n" "$w/0.rc.tmp" "$w/ledger.merged" > "$HV_MARK"\nexit 0\n' > "$H9e2/fx/plant.sh"
printf '[{"name": "plant", "argv": ["bash", "fx/plant.sh"]}]\n' > "$HV/plant.json"
( cd "$H9e2" && git add -A && git commit -qm plant ) >/dev/null 2>&1
rm -f "$HV/mark9e2"
run_hv_bar "$H9e2" "$HV/plant.json" HV_SECRET="$HV/secret9e2" HV_MARK="$HV/mark9e2"
check_hv_value "S9 the leg planted both links and named them" "$(grep -c . "$HV/mark9e2" 2>/dev/null)" 2
check_hv_value "S9 the secret the links share still holds its bytes" "$(cmp -s "$HV/secret9e2" "$HV/secret9e2.keep" && echo same)" same
check_hv_value "S9 the bar over the planted links exits 0" "$HV_RC" 0
check_hv_value "S9 the ledger carries the leg's row" \
  "$(awk -F'\t' '$1 == "plant" { c++ } END { print c + 0 }' "$H9e2/.git/gate-ledger.tsv" 2>/dev/null)" 1

# 9e3. TOOL-dWitnessedBar-29 AC3 AC4 AC6 — A SIZE WARNING A PASSING LEG PRINTS IS SHOWN. The leg prints a
#      human warning and the `gate-warn` marker after it and exits 0; the bar prints one `GATE warn` line
#      naming the leg, the subject and the detail, counts it on the closing line and in the summary file,
#      and writes `warned 1` and a `warn.1` row whose fourth TAB field is the subject, its verdict still
#      GREEN. The scratch repository carries no memory-tree kit, so the unit reads `-` and names why.
#      Then the runner's own `scan_leg_warnings`, sliced out, over planted work dirs: a red leg's marker,
#      a red leg's re-run and a held leg's retry copy are never read; a held leg's passing first attempt is.
#      Red when the `scan_leg_warnings` call is dropped: no line, no key.
H9e3="$HV/r9e3"; build_hv_repo "$H9e3"
printf '%s\n' '#!/usr/bin/env bash' 'echo "TEMPLATE-SIZE WARN — big.md grew past its recorded high-water"' \
  "printf 'gate-warn\\tsize\\tfx/big.md\\t1 -> 2 (+1) over high-water\\n'" 'exit 0' > "$H9e3/fx/warn.sh"
printf '[{"name": "sizer", "argv": ["bash", "fx/warn.sh"]}]\n' > "$HV/warn.json"
( cd "$H9e3" && git add -A && git commit -qm warn ) >/dev/null 2>&1
run_hv_bar "$H9e3" "$HV/warn.json"
check_hv_line "dWB29 AC3 AC6 the passing leg's warning is shown, its unit '-' naming the absent kit" \
  '^GATE warn  sizer  \(fx/big\.md: 1 -> 2 \(\+1\) over high-water; no memory-tree kit to attribute it: .*; grown by -\)$'
check_hv_line "dWB29 S6 the closing line counts it" '^gates GREEN — 1/1 legs passed \(1 warned\)$'
check_hv_value "dWB29 S6 the summary file carries it" \
  "$(grep -c '^GATE warn  sizer  (fx/big.md: ' "$H9e3/.git/gate-last-summary.txt" 2>/dev/null)" 1
check_hv_value "dWB29 AC4 the bar still exits 0" "$HV_RC" 0
check_hv_value "dWB29 AC4 its verdict still reads GREEN" "$(read_hv_record "$H9e3" verdict)" GREEN
check_hv_value "dWB29 AC4 the verdict counts one warning" "$(read_hv_record "$H9e3" warned)" 1
_hvrec=$(ls -1td "$H9e3"/.git/gate-run/*/ 2>/dev/null | head -1)
check_hv_value "dWB29 AC4 its warn.1 row names the subject fourth" \
  "$(awk -F'\t' '$1 == "warn.1" { print $4 }' "${_hvrec}verdict" 2>/dev/null)" fx/big.md
awk '/^scan_leg_warnings\(\) \{/,/^}/' "$KITDIR/run-gates.sh" > "$HV/scan9e3.sh"
sed -n '/^RKD_PROGRAM=""/,/^RKD$/p' "$KITDIR/run-gates.sh" > "$HV/rkd9e3.sh"
mkdir -p "$HV/w9e3" "$HV/nokit9e3"
run_warn_slice() { # plant, eval'd with W the work dir -> how many `GATE warn` lines the slice prints
  rm -f "$HV/w9e3"/* 2>/dev/null
  ( W=$HV/w9e3; eval "$1"
    WORK=$W; names=(sizer); total=1; KITDIR=$HV/nokit9e3
    . "$HV/rkd9e3.sh"; . "$HV/scan9e3.sh"; scan_leg_warnings ) 2>/dev/null | grep -c '^GATE warn  sizer  '
}
_mk9e3='printf "gate-warn\tsize\tfx/big.md\td\n"'
check_hv_value "dWB29 AC3 the slice shows a passing leg's marker" "$(run_warn_slice "$_mk9e3 > \$W/0.out; printf 0 > \$W/0.rc")" 1
check_hv_value "dWB29 AC3 a failed leg's marker is not shown" "$(run_warn_slice "$_mk9e3 > \$W/0.out; printf 1 > \$W/0.rc")" 0
check_hv_value "dWB29 AC3 a red leg's re-run is not read" "$(run_warn_slice "$_mk9e3 > \$W/0.rerun.out; printf 1 > \$W/0.rc; printf 0 > \$W/0.rerun.rc")" 0
check_hv_value "dWB29 AC3 a held leg run outside the verdict is read from its passing first attempt" \
  "$(run_warn_slice "$_mk9e3 > \$W/0.out; printf 0 > \$W/0.rc; : > \$W/0.heldrun")" 1
check_hv_value "dWB29 AC3 a held leg's retry copy is never read" \
  "$(run_warn_slice "$_mk9e3 > \$W/0.retry.out; printf 1 > \$W/0.rc; printf 0 > \$W/0.retry.rc; : > \$W/0.heldrun")" 0

# 9e4. TOOL-dLeanLanding-2 AC3 AC4 — ONE PYTHON PROCESS ANSWERS EVERY WARNED SUBJECT. The sliced
#      `scan_leg_warnings` of 9e3 over three markers naming two subjects, `fx/big.md` twice and
#      `fx/bad.md`, its PYBIN a shim that counts its starts: first beside a stub memory-tree kit whose
#      module has `read_newest_units`, answering a planted unit for every path and a planted Refusal for
#      `fx/bad.md` alone; then beside an older stub without it, whose `main` answers `--newest-unit` the
#      same way. Each starts python once, names the planted unit on the good subject and the refusal on
#      the bad one only, and the two print the same lines.
#      Red when the scan's one call is replaced by today's call per subject: the start count reads 2.
#      The stub kits' directory and module names are held in variables and joined at run time, the form
#      the install-prefix gate's first DOES-NOT-CHECK row names: a kit's name typed before a file is
#      what its rule 3 counts.
k9e4d=memory-tree; k9e4f=routed_commits.py; mkdir -p "$HV/w9e4" "$HV/k9e4new/$k9e4d" "$HV/k9e4new/run-gates" "$HV/k9e4old/$k9e4d" "$HV/k9e4old/run-gates"
printf '%s\n' 'SAY = "routed-commits"' 'class Refusal(Exception):' '    pass' 'def run_git(repo, *args):' \
  '    return b"stub\n"' 'def read_newest_units(repo, rev_range, paths):' \
  '    return [Refusal("planted") if p == "fx/bad.md" else "TOOL-tStub-1" for p in paths]' \
  > "$HV/k9e4new/$k9e4d/$k9e4f"
printf '%s\n' 'def main(argv):' '    if argv[-1] == "fx/bad.md":' '        print("routed-commits REFUSED \u2014 planted")' \
  '        return 2' '    print("TOOL-tStub-1")' '    return 0' > "$HV/k9e4old/$k9e4d/$k9e4f"
printf '%s\n' '#!/usr/bin/env bash' 'printf "start\n" >> "$HV9E4_LOG"' 'exec "$HV9E4_PY" "$@"' > "$HV/count9e4.sh"
chmod +x "$HV/count9e4.sh" 2>/dev/null
run_warn_once() { # kit dir -> the slice's `GATE warn` lines, then `starts <n>`, the python starts it made
  rm -f "$HV/w9e4"/* "$HV/starts9e4" 2>/dev/null
  ( W=$HV/w9e4
    printf 'gate-warn\tsize\tfx/big.md\td\ngate-warn\tsize\tfx/bad.md\td\ngate-warn\tsize\tfx/big.md\td\n' > "$W/0.out"
    printf 0 > "$W/0.rc"
    export HV9E4_LOG=$HV/starts9e4 HV9E4_PY=$PYBIN
    WORK=$W; names=(sizer); total=1; KITDIR=$1/run-gates; ROOT=$W; PYBIN=$HV/count9e4.sh
    . "$HV/rkd9e3.sh"; . "$HV/scan9e3.sh"; scan_leg_warnings ) 2>/dev/null
  printf 'starts %s\n' "$(grep -c . "$HV/starts9e4" 2>/dev/null)"
}
_ok9e4='GATE warn  sizer  (fx/big.md: d; grown by TOOL-tStub-1)'
_bad9e4='GATE warn  sizer  (fx/bad.md: d; the attribution failed: routed-commits REFUSED — planted; grown by -)'
_new9e4=$(run_warn_once "$HV/k9e4new")
_old9e4=$(run_warn_once "$HV/k9e4old")
check_hv_value "dLL2 AC3 the many-path kit's subjects start python once" "$(printf '%s\n' "$_new9e4" | grep -cxF 'starts 1')" 1
check_hv_value "dLL2 AC3 the many-path kit's planted unit names the good subject twice" "$(printf '%s\n' "$_new9e4" | grep -cxF -- "$_ok9e4")" 2
check_hv_value "dLL2 AC3 its planted refusal names the bad subject alone" "$(printf '%s\n' "$_new9e4" | grep -cxF -- "$_bad9e4")" 1
check_hv_value "dLL2 AC4 the older kit's subjects start python once" "$(printf '%s\n' "$_old9e4" | grep -cxF 'starts 1')" 1
check_hv_value "dLL2 AC4 the older kit's single-path verb names the good subject twice" "$(printf '%s\n' "$_old9e4" | grep -cxF -- "$_ok9e4")" 2
check_hv_value "dLL2 AC4 its refusal names the bad subject alone" "$(printf '%s\n' "$_old9e4" | grep -cxF -- "$_bad9e4")" 1
check_hv_value "dLL2 AC4 the older kit prints the many-path kit's lines" "$([ "$_old9e4" = "$_new9e4" ] && echo same)" same

if [ "$HAVE_TIMEOUT" = 1 ]; then
  # 9f. AC1 and AC2 — A LEG THAT TIMES OUT ONLY BESIDE A SPINNER. The contended leg waits for the
  #     spinner to start, hangs while its flag stands, and passes once the spinner has finished, so
  #     its first attempt times out beside one neighbour and its serial retry, alone, is green. The
  #     spinner holds its flag until the contended leg ANNOUNCES it hung and then three seconds more,
  #     past that leg's two-second ceiling, so the kill lands while the spinner runs whatever the load.
  H1="$HV/r1"; build_hv_repo "$H1"
  export HV_FLAG="$HV/spinner"
  printf '#!/usr/bin/env bash\n: > "$HV_FLAG"\ni=0; while [ ! -f "$HV_FLAG.hung" ] && [ "$i" -lt 600 ]; do sleep 0.1; i=$((i + 1)); done\nsleep 3\nrm -f "$HV_FLAG"\n: > "$HV_FLAG.done"\n' > "$H1/fx/spin.sh"
  printf '#!/usr/bin/env bash\nwhile [ ! -f "$HV_FLAG" ] && [ ! -f "$HV_FLAG.done" ]; do sleep 0.1; done\nif [ -f "$HV_FLAG" ]; then : > "$HV_FLAG.hung"; sleep 60; fi\nexit 0\n' > "$H1/fx/contended.sh"
  printf '[{"name": "spinner", "argv": ["bash", "fx/spin.sh"]},\n {"name": "contended", "argv": ["bash", "fx/contended.sh"], "ceiling": 2}]\n' > "$HV/contended.json"
  ( cd "$H1" && git add -A && git commit -qm legs ) >/dev/null 2>&1
  rm -f "$HV_FLAG" "$HV_FLAG.done" "$HV_FLAG.hung"
  run_hv_bar "$H1" "$HV/contended.json"
  check_hv_value "AC1 the contended bar exits 0" "$HV_RC" 0
  check_hv_line "AC1 its first timeout is deferred beside ONE neighbour" "^GATE retry  contended  \(timed out after 2s beside 1 neighbours; retried in the pool's tail, and alone after it drains unless that passes\)$"
  check_hv_line "AC1 its serial retry passes" '^GATE ok    contended  \(retried after timeout\)$'
  check_hv_value "AC1 the run record counts it" "$(read_hv_record "$H1" retried)" 1
  check_hv_line "AC2 its chunk closes pending, never green" '^---- chunk default: pending  '
  check_hv_line "AC2 the retry line carries the final verdict" '^---- retry: green  \(1 retried, 0 failed\)$'
  check_hv_value "S2 its ledger row reads retried, which reuse never accepts" \
    "$(awk -F'\t' '$1 == "contended" { print $3 }' "$H1/.git/gate-ledger.tsv" 2>/dev/null)" retried
  # TOOL-aGraftedHelix-8: a serial retry that PASSES healed a contended timeout, so it appends ONE I3
  # line naming the leg and its first attempt's ceiling; the lone hang below FAILS its retry and adds none.
  check_hv_value "AGH8 the passing retry appends one retry-passed line naming the leg and its first timeout" \
    "$(read_health_lines "$H1" --key source=run-gates --class retry-passed | read_health_detail)" "contended after a 2s timeout"
  # TOOL-aSparedSpawn-16 S13: the cache takes only a FIRST attempt's ok, so the contended leg, green only
  # on its retry, has no entry under its key; the spinner, green on its first attempt on the same clean
  # tree, has one, so the absence is the retry's and not a cache this bar never wrote. Read before the
  # flag goes, from this bar's own record; the fixture is not run again.
  _hvrec=$(ls -1td "$H1"/.git/gate-run/*/ 2>/dev/null | head -1)
  _hvk=$(cut -f7 "${_hvrec}1.leg" 2>/dev/null); _hvsk=$(cut -f7 "${_hvrec}0.leg" 2>/dev/null)
  check_hv_value "S13 the contended leg's retried pass writes no cache entry under its key" \
    "$(case "$_hvk" in ???*) [ -e "$H1/.git/gate-cache/${_hvk:0:2}/$_hvk" ] && echo written || echo absent ;; *) echo unread ;; esac)" absent
  check_hv_value "S13 control: the spinner's first-attempt ok has its entry" \
    "$(case "$_hvsk" in ???*) [ -e "$H1/.git/gate-cache/${_hvsk:0:2}/$_hvsk" ] && echo written || echo absent ;; *) echo unread ;; esac)" written
  unset HV_FLAG
  # ...and a leg that hangs ALONE, with no floor for this clone: zero neighbours, FAIL on its retry.
  printf '[{"name": "lone", "argv": ["bash", "fx/hang.sh"], "ceiling": 1}]\n' > "$HV/lone.json"
  rm -f "$HV/nofloor"
  hv_rp0=$(read_health_lines "$H1" --class retry-passed | wc -l | tr -d ' ')
  run_hv_bar "$H1" "$HV/lone.json" GATE_SPAWN_FLOOR="$HV/nofloor"
  check_hv_value "AC1 the lone hang exits 1" "$HV_RC" 1
  check_hv_line "AC1 its first timeout names ZERO neighbours" '^GATE retry  lone  \(timed out after 1s beside 0 neighbours; '
  check_hv_line "AC4 its second timeout is FAIL naming the missing calibration" '^GATE FAIL  lone  \(timed out after 1s, again on its serial retry; no spawn floor is recorded for this clone, so HOST was not measured\)$'
  check_hv_value "AGH8 a retry that FAILS appends no retry-passed line" \
    "$(read_health_lines "$H1" --class retry-passed | wc -l | tr -d ' ')" "$hv_rp0"
  # TOOL-aNimbleMend-15 S4: the ledger holds the leg's FINAL verdict. A ceiling that fired and a retry
  # that did not exit 0 is the retry's own status, never `retried`, which a reader of open reds skips.
  check_hv_value "S4 a leg whose ceiling fired and whose retry failed reads fail or timeout in the ledger, never retried" \
    "$(awk -F'\t' '$1 == "lone" { print ($3 == "fail" || $3 == "timeout") ? "red" : $3 }' "$H1/.git/gate-ledger.tsv" 2>/dev/null)" red

  # 9g. AC4 — HOST. A planted 1 ms floor and a spawn seamed to cost 50 ms: a leg that times out twice
  #     is HOST and the bar exits 4.
  H4="$HV/r4"; build_hv_repo "$H4"
  run_hv_bar "$H4" "$HV/lone.json" GATE_SPAWN_FLOOR="$HV/one-ms" GATE_SPAWN_CMD="bash $HV/slow50.sh"
  check_hv_value "AC4 a double timeout over a 1 ms floor exits 4" "$HV_RC" 4
  check_hv_line "AC4 its tail reads HOST with the ratio it measured" '^GATE FAIL  lone  \(timed out after 1s, again on its serial retry; HOST: a spawn cost [0-9]+\.[0-9]x this clone.s floor\)$'
  check_hv_line "AC4 the bar says the verdict is about the host" '^gates HOST — 1 leg\(s\) timed out twice while a spawn cost [0-9]+\.[0-9]x this clone.s floor; the verdict is about the host, not the subject$'
  check_hv_value "AC4 its record reads HOST" "$(read_hv_record "$H4" verdict)" HOST
  check_hv_value "AC4 a HOST bar stamps no full green" "$([ -f "$H4/.git/gate-full-green" ] && echo stamped || echo none)" none

  # 9h. AC4's WRITER, read directly: a bar in a clone with NO floor file writes one line; a CHEAPER
  #     seamed spawn lowers it; a DEARER one does not raise it. Each bar carries a bounded leg, because
  #     a bar with none measures nothing.
  H4W="$HV/r4w"; build_hv_repo "$H4W"
  printf '[{"name": "bounded", "argv": ["bash", "fx/ok.sh"], "ceiling": 60}]\n' > "$HV/bounded.json"
  _hvf="$H4W/.git/gate-spawn-floor"
  run_hv_bar "$H4W" "$HV/bounded.json" GATE_SPAWN_CMD="bash $HV/dear.sh"
  check_hv_value "AC4 a clone's first bar writes its floor file" "$([ -f "$_hvf" ] && echo written)" written
  _hvtab=$(printf '\t')
  check_hv_value "AC4 holding exactly one <per-spawn-ms><TAB><iso-utc> line" \
    "$(grep -c . "$_hvf" 2>/dev/null)|$(grep -cE "^[0-9]+\.[0-9]{3}${_hvtab}[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z\$" "$_hvf" 2>/dev/null)" "1|1"
  _hvf1=$(cut -f1 "$_hvf" 2>/dev/null)
  run_hv_bar "$H4W" "$HV/bounded.json" GATE_SPAWN_CMD="$(type -P true)"
  _hvf2=$(cut -f1 "$_hvf" 2>/dev/null)
  check_hv_value "AC4 a cheaper spawn lowers the floor" \
    "$(awk -v a="${_hvf1:-0}" -v b="${_hvf2:-0}" 'BEGIN { print (b + 0 < a + 0) ? "lower" : "not lower" }')" lower
  cp "$_hvf" "$HV/floor.before"
  run_hv_bar "$H4W" "$HV/bounded.json" GATE_SPAWN_CMD="bash $HV/dear.sh"
  check_hv_value "AC4 a dearer spawn leaves the line byte-identical" "$(cmp -s "$_hvf" "$HV/floor.before" && echo same)" same
  # ...a floor path staged as a DIRECTORY is announced unreadable and read as absent...
  mkdir -p "$HV/floor-dir"
  run_hv_bar "$H4W" "$HV/lone.json" GATE_SPAWN_FLOOR="$HV/floor-dir" GATE_SPAWN_CMD="bash $HV/slow50.sh"
  check_hv_line "AC4 a directory at the floor path is announced unreadable" '^run-gates: the spawn floor at .*floor-dir cannot be read, so it is treated as absent'
  check_hv_line "AC4 and a double timeout under it reads no HOST" '^GATE FAIL  lone  \(timed out after 1s, again on its serial retry; the spawn floor could not be read, so HOST was not measured\)$'
  # ...and a floor whose NAME is 250 characters fails the write, announced, the held line untouched.
  #    The file exists, and every temp the runner names beside it is at least 257 characters, past
  #    the 255 a name component may hold; the temp's name is unpredictable, so no plant can stage
  #    the failure at it (TOOL-dRedressedBar-24).
  printf -v _hvlong '%*s' 246 ''; _hvlong="$HV/${_hvlong// /h}held"
  printf '9999.000\t2026-01-01T00:00:00Z\n' > "$_hvlong"; cp "$_hvlong" "$HV/held.keep"
  run_hv_bar "$H4W" "$HV/bounded.json" GATE_SPAWN_FLOOR="$_hvlong"
  check_hv_line "AC4 an unwritable floor is announced" '^run-gates: the spawn floor at .*held could not be written, so the floor it held stays in force$'
  check_hv_value "AC4 and the line it held survives byte-identical" "$(cmp -s "$_hvlong" "$HV/held.keep" && echo same)" same

  # 9i. AC10 — THE EXIT PRECEDENCE. The only failed leg is HOST while another leg moves a tracked
  #     file: exit 4, the HOST line naming the move. With a third leg failing an assertion: exit 1,
  #     the RED line naming the move and the HOST leg.
  H10="$HV/r10"; build_hv_repo "$H10"
  printf '[{"name": "lone", "argv": ["bash", "fx/hang.sh"], "ceiling": 1},\n {"name": "mover", "argv": ["bash", "fx/move.sh"]}]\n' > "$HV/moved.json"
  run_hv_bar "$H10" "$HV/moved.json" GATE_SPAWN_FLOOR="$HV/one-ms" GATE_SPAWN_CMD="bash $HV/slow50.sh"
  git -C "$H10" checkout -q -- fx/target.txt
  check_hv_value "AC10 a HOST-only bar over a moved tree exits 4" "$HV_RC" 4
  check_hv_line "AC10 and its HOST line names the move" '^gates HOST — .*\(the tree moved while the bar ran\)$'
  printf '[{"name": "lone", "argv": ["bash", "fx/hang.sh"], "ceiling": 1},\n {"name": "mover", "argv": ["bash", "fx/move.sh"]},\n {"name": "asserts", "argv": ["bash", "fx/red.sh"]}]\n' > "$HV/moved-red.json"
  run_hv_bar "$H10" "$HV/moved-red.json" GATE_SPAWN_FLOOR="$HV/one-ms" GATE_SPAWN_CMD="bash $HV/slow50.sh"
  git -C "$H10" checkout -q -- fx/target.txt
  check_hv_value "AC10 one assertion failure beside it makes the bar exit 1" "$HV_RC" 1
  # `lone` reaches HOST only through its serial retry, so this total always carries the retried
  # clause TOOL-dDerivedDocket-26 S2 names in every summary line, ahead of the move and HOST clauses
  # S5 adds. Pinned whole: the arm first shipped without that clause and could never match.
  check_hv_line "AC10 the RED line names the move and the HOST leg" '^gates RED — 2/3 legs failed \(1 retried after timeout\) \(the tree moved while the bar ran\) \(1 HOST: lone\)$'

  # 9j. AC11's first and third arms — THE ATTEMPT'S RESIDUE IS GONE BEFORE ITS RETRY, AND THE WORKER
  #     SURVIVED THE REAP. The leg's first attempt leaves a TERM-ignoring grandchild that keeps
  #     spawning and has written its pid; its retry reads that pid's liveness as its own first act.
  H11="$HV/r11"; build_hv_repo "$H11"
  export HV_GC="$HV/gc.pid"
  printf '#!/usr/bin/env bash\nif [ -f "$HV_GC" ]; then\n  if kill -0 "$(cat "$HV_GC")" 2>/dev/null; then echo alive > "$HV_GC.at-retry"; else echo dead > "$HV_GC.at-retry"; fi\n  exit 0\nfi\n( trap "" TERM; while :; do sleep 1; done ) &\necho $! > "$HV_GC"\nsleep 60\n' > "$H11/fx/gc.sh"
  ( cd "$H11" && git add -A && git commit -qm legs ) >/dev/null 2>&1
  printf '[{"name": "residue", "argv": ["bash", "fx/gc.sh"], "ceiling": 2}]\n' > "$HV/gc.json"
  rm -f "$HV_GC" "$HV_GC.at-retry"
  run_hv_bar "$H11" "$HV/gc.json"
  check_hv_value "AC11 the grandchild is dead when the serial retry starts" "$(cat "$HV_GC.at-retry" 2>/dev/null)" dead
  _hvgc=$(cat "$HV_GC" 2>/dev/null); [ -n "$_hvgc" ] && kill -9 "$_hvgc" 2>/dev/null
  check_hv_line "AC11 the pool reported the timed-out leg rather than leaving it outstanding" '^GATE retry  residue  '
  _hvrec=$(ls -1td "$H11"/.git/gate-run/*/ 2>/dev/null | head -1)
  check_hv_value "AC11 the worker survived to write the first attempt's row, seconds and all" \
    "$(awk -F'\t' '$2 == "timeout" && $4 ~ /^[0-9]+\.[0-9]+$/ { print "written" }' "${_hvrec}0.leg" 2>/dev/null)" written
  unset HV_GC

  # 9k. TOOL-aSparedSpawn-3 AC1 and AC2 — THE TAIL RELEASE. At width 2, a leg that hangs on its first
  #     attempt and passes on any later one, beside a sleeper. Its retry starts while the sleeper still
  #     runs, ordered by the two run-record rows and never by a clock, and the sleeper, as it ends,
  #     lists the work dir and finds the worker's marker. The report is the serial bar's, line for line.
  H13="$HV/r13"; build_hv_repo "$H13"
  export HV_ONCE="$HV/once.flag" HV_PEEK="$HV/tail.peek"; rm -f "$HV_ONCE" "$HV_PEEK"
  printf '#!/usr/bin/env bash\n[ -f "$HV_ONCE" ] && exit 0\n: > "$HV_ONCE"\nsleep 60\n' > "$H13/fx/once.sh"
  # The sleeper ends on a SIGNAL, never a clock (TOOL-aSparedSpawn-16 S12): it polls until the tail
  # retry's pid file exists, up to a 120 s hang bound, so a retry that never starts in the tail reads
  # after-drain rather than passing on a lucky load.
  printf '#!/usr/bin/env bash\ni=0; while [ ! -f "$TMPDIR/../1.retry.pid" ] && [ "$i" -lt 1200 ]; do sleep 0.1; i=$((i + 1)); done\nls "$TMPDIR/.." > "$HV_PEEK" 2>/dev/null\nexit 0\n' > "$H13/fx/sleeper.sh"
  ( cd "$H13" && git add -A && git commit -qm legs ) >/dev/null 2>&1
  printf '[{"name": "sleeper", "argv": ["bash", "fx/sleeper.sh"]},\n {"name": "once", "argv": ["bash", "fx/once.sh"], "ceiling": 2}]\n' > "$HV/tail.json"
  run_hv_bar "$H13" "$HV/tail.json" GATE_JOBS=2
  _hvrec=$(ls -1td "$H13"/.git/gate-run/*/ 2>/dev/null | head -1)
  _hvrs=$(awk -F'\t' '{ print $5 }' "${_hvrec}1.retry.leg" 2>/dev/null); _hvse=$(awk -F'\t' '{ print $6 }' "${_hvrec}0.leg" 2>/dev/null)
  check_hv_value "aSS3 AC1 the tail retry's row starts before the sleeper's row ends ($_hvrs, $_hvse)" \
    "$(case "$_hvrs$_hvse" in ''|*[!0-9]*) echo unread ;; *) [ "$_hvrs" -lt "$_hvse" ] && echo in-tail || echo after-drain ;; esac)" in-tail
  check_hv_value "aSS3 AC1 the work dir held the worker's marker for the leg" "$(grep -cx '1.defer' "$HV_PEEK" 2>/dev/null)" 1
  check_hv_value "aSS3 AC2 the report is the serial bar's: the deferral, one pass, then the retry line" \
    "$(grep -E '^(GATE|----)' <<<"$HV_OUT" | tr '\n' '|')" \
    "GATE ok    sleeper|GATE retry  once  (timed out after 2s beside 1 neighbours; retried in the pool's tail, and alone after it drains unless that passes)|---- chunk default: pending  (2 ran, 0 failed, 0 skipped, 0 reused, 0 held)|GATE ok    once  (retried after timeout)|---- retry: green  (1 retried, 0 failed)|----|"
  unset HV_ONCE HV_PEEK

  # 9l. TOOL-aSparedSpawn-3 AC3 — THE WALL REACHES A TAIL RETRY. A 30 s ceiling and a 50 s wall, which
  #     fires by 55 s at its 5 s poll: the tail retry starts after the first attempt's 30 s and runs 30 s
  #     more, so it is alive at 55 s, and it starts before 50 s whenever the release takes under about
  #     18 s (10 to 14 s measured on node a, the worker's own post-processing included).
  H14="$HV/r14"; build_hv_repo "$H14"
  printf '[{"name": "sleeper", "argv": ["bash", "-c", "sleep 150"]},\n {"name": "stall", "argv": ["bash", "fx/hang.sh"], "ceiling": 30}]\n' > "$HV/tail-wall.json"
  run_hv_bar "$H14" "$HV/tail-wall.json" GATE_JOBS=2 GATE_WALL=50
  check_hv_line "aSS3 AC3 the breach names the leg whose tail retry it stopped" '^  still running at the wall: stall \(its serial retry\)$'
  check_hv_value "aSS3 AC3 and no line claims a verdict for it" "$(grep -cE '^GATE (ok|FAIL) +stall ' <<<"$HV_OUT")" 0

  # 9m. TOOL-aSparedSpawn-3 AC4 — A TAIL ATTEMPT THAT DOES NOT PASS DECIDES NOTHING. It is set aside as
  #     `.tail`, and the serial retry after the drain issues today's FAIL and its HOST note.
  H15="$HV/r15"; build_hv_repo "$H15"
  # The sleeper polls until the tail attempt's `.rc` exists, so that attempt has started and timed out
  # beside it, up to the 120 s hang bound 9k's uses (TOOL-aSparedSpawn-16 S12); never a fixed sleep.
  printf '#!/usr/bin/env bash\ni=0; while [ ! -f "$TMPDIR/../1.retry.rc" ] && [ "$i" -lt 1200 ]; do sleep 0.1; i=$((i + 1)); done\nexit 0\n' > "$H15/fx/sleeper.sh"
  ( cd "$H15" && git add -A && git commit -qm legs ) >/dev/null 2>&1
  printf '[{"name": "sleeper", "argv": ["bash", "fx/sleeper.sh"]},\n {"name": "stubborn", "argv": ["bash", "fx/hang.sh"], "ceiling": 2}]\n' > "$HV/tail-fail.json"
  rm -f "$HV/nofloor"   # an earlier bar wrote its floor there, and HOST must stay unread here
  run_hv_bar "$H15" "$HV/tail-fail.json" GATE_JOBS=2 GATE_SPAWN_FLOOR="$HV/nofloor"
  check_hv_value "aSS3 AC4 one FAIL line, the serial wording and the serial attempt's HOST note" \
    "$(grep -cxF <<<"$HV_OUT" 'GATE FAIL  stubborn  (timed out after 2s, again on its serial retry; no spawn floor is recorded for this clone, so HOST was not measured)')" 1
  _hvrec=$(ls -1td "$H15"/.git/gate-run/*/ 2>/dev/null | head -1)
  _hvse=$(awk -F'\t' '{ print $6 }' "${_hvrec}0.leg" 2>/dev/null)
  _hvts=$(awk -F'\t' '$2 == "timeout" { print $5 }' "${_hvrec}1.tail.leg" 2>/dev/null)
  _hvrs=$(awk -F'\t' '{ print $5 }' "${_hvrec}1.retry.leg" 2>/dev/null)
  check_hv_value "aSS3 AC4 the set-aside tail attempt timed out beside the sleeper ($_hvts, $_hvse)" \
    "$(case "$_hvts$_hvse" in ''|*[!0-9]*) echo unread ;; *) [ "$_hvts" -lt "$_hvse" ] && echo in-tail || echo after-drain ;; esac)" in-tail
  check_hv_value "aSS3 AC4 the deciding attempt started after the drain ($_hvrs, $_hvse)" \
    "$(case "$_hvrs$_hvse" in ''|*[!0-9]*) echo unread ;; *) [ "$_hvrs" -ge "$_hvse" ] && echo after-drain || echo in-tail ;; esac)" after-drain

  # 9n. TOOL-dWitnessedBar-8 AC1 — THE SAME-TREE RE-RUN. Under `GATE_RERUN=1` a leg that reds on its first
  #     run and greens on its second keeps the bar RED, writes `<i>.rerun.leg` reading ok and prints the
  #     sample's `nondeterministic` line; a leg whose own ceiling fired takes its serial retry and no
  #     re-run, which is TOOL-dWitnessedBar-30's quiet-host re-run. Gated with the ceiling arms for the
  #     second half, and counted on a host without one as well (41 -> 45).
  H16="$HV/r16"; build_hv_repo "$H16"
  export HV_ONCE="$HV/flaky.flag"; rm -f "$HV_ONCE"
  printf '#!/usr/bin/env bash\n[ -f "$HV_ONCE" ] && exit 0\n: > "$HV_ONCE"\necho "FAIL the first run"\nexit 1\n' > "$H16/fx/flaky.sh"
  ( cd "$H16" && git add -A && git commit -qm legs ) >/dev/null 2>&1
  printf '[{"name": "flaky", "argv": ["bash", "fx/flaky.sh"]},\n {"name": "stall", "argv": ["bash", "fx/hang.sh"], "ceiling": 1}]\n' > "$HV/rerun.json"
  run_hv_bar "$H16" "$HV/rerun.json" GATE_RERUN=1
  _hvrec=$(ls -1td "$H16"/.git/gate-run/*/ 2>/dev/null | head -1)
  check_hv_value "dWB8 AC1 a re-run that greens leaves the bar RED" "$HV_RC" 1
  check_hv_value "dWB8 AC1 the flaky leg's re-run row reads ok" "$(awk -F'\t' '{ print $2 }' "${_hvrec}0.rerun.leg" 2>/dev/null)" ok
  check_hv_line "dWB8 AC1 the output names it nondeterministic" '^nondeterministic · flaky$'
  check_hv_value "dWB8 AC1 the leg whose ceiling fired took its serial retry and no re-run" \
    "$([ -f "${_hvrec}1.retry.leg" ] && [ ! -f "${_hvrec}1.rerun.leg" ] && echo retried-only)" retried-only
  unset HV_ONCE
else
  n=$((n+45))
  echo "canary: SKIP the ceiling arms of section 9 — this host has no runnable 'timeout -k', so no ceiling can fire and nothing can be deferred, retried or read HOST here"
fi

# 9w. TOOL-aWarnedSuite-2 S7 — THE OWNER'S OPT-IN IN THE HOLD PASS. Three held legs under the held tier
#     and CLAUDECODE with no grant: a carrier of the opt-in block (THIS suite's own inline copy, which the
#     parity table holds to the canonical), a plain suite, and a non-carrier that exits 77. The carrier
#     is refused before dispatch and the 77 leg reads the same way: both are `GATE skip` lines naming
#     the absent opt-in and counted in `skips`, the plain leg is `GATE ok`, no full-green stamp is
#     written, the run record says REFUSED, and the exit is 77, so no caller records a whole held
#     tier. With a grant for the carrier, its line is `GATE ok`. Eight assertions, none gated.
HW="$HV/rw"; build_hv_repo "$HW"
{ printf '#!/usr/bin/env bash\n'
  sed -n '/^# >>> check_suite_grant/,/^# <<< check_suite_grant/p' "$HERE/${0##*/}"
  printf 'check_suite_grant "${0##*/}" "a fixture carrier"\nexit 0\n'; } > "$HW/fx/fxslow.sh"
printf '#!/usr/bin/env bash\necho "a leg that exits with the block'"'"'s status"\nexit 77\n' > "$HW/fx/x77.sh"
( cd "$HW" && git add -A && git commit -qm carriers ) >/dev/null 2>&1
printf '[{"name": "carrier", "argv": ["bash", "fx/fxslow.sh"], "subject": "kit"},\n {"name": "plain", "argv": ["bash", "fx/ok.sh"], "subject": "kit"},\n {"name": "leg77", "argv": ["bash", "fx/x77.sh"], "subject": "kit"}]\n' > "$HV/optin.json"
run_hv_bar "$HW" "$HV/optin.json" GATE_SELFTESTS=1 CLAUDECODE=1 CLAUDE_CODE_SESSION_ID=ws2canary
check_hv_line "WS2 AC10 the refused carrier is a skip naming the absent opt-in" '^GATE skip  carrier  \(skipped — owner opt-in absent: fx/fxslow\.sh\)$'
check_hv_line "WS2 AC10 a leg that exits 77 reads the same way" '^GATE skip  leg77  \(skipped — owner opt-in absent: fx/x77\.sh\)$'
check_hv_line "WS2 AC10 the plain held leg still runs" '^GATE ok    plain'
check_hv_value "WS2 AC10 the run exits 77, never 0" "$HV_RC" 77
check_hv_value "WS2 AC10 no full-green stamp is written" "$([ -e "$HW/.git/gate-full-green" ] && echo stamped || echo none)" none
check_hv_value "WS2 AC10 the run record says REFUSED" "$(read_hv_record "$HW" verdict)" REFUSED
mkdir -p "$HW/.git/suite-grants"
printf '%s\tws2canary\tfxslow.sh\n' "$EPOCHSECONDS" > "$HW/.git/suite-grants/ws2canary.tsv"
run_hv_bar "$HW" "$HV/optin.json" GATE_SELFTESTS=1 CLAUDECODE=1 CLAUDE_CODE_SESSION_ID=ws2canary
check_hv_line "WS2 AC10 with a grant the carrier runs" '^GATE ok    carrier'
check_hv_value "WS2 AC10 ...and the 77 leg still holds the exit at 77" "$HV_RC" 77

# 9x. TOOL-dLeanLanding-3 AC1 to AC5 — AN EXCLUSIVE LEG RUNS ALONE AFTER THE POOL DRAINS. Every leg is a
#     `bash -c` sleeper that appends EPOCHREALTIME to `<leg>.start` and `<leg>.end` under EX_IV; the
#     exclusive leg `x` is first in manifest order, so the reader reaches it first. AC1 and AC3 read
#     intervals from those files and AC4 from the run record's `.leg` rows, never from a clock the arm
#     keeps. Red on a runner that ignores the key: `x`
#     starts in the crowd, sorts by its prior, its deferral counts neighbours, and a malformed value runs.
#     Eighteen assertions; AC4's three need a live ceiling and are counted on a host without one as well.
HX="$HV/rx"; build_hv_repo "$HX"
export EX_IV="$HV/iv"
printf '%s\n' '#!/usr/bin/env bash' 'LC_ALL=C' 'echo "$EPOCHREALTIME" >> "$EX_IV/$1.start"' \
  'if [ "${3:-}" = once ] && [ ! -f "$EX_IV/$1.once" ]; then : > "$EX_IV/$1.once"; sleep 60; fi' \
  'sleep "$2"' 'echo "$EPOCHREALTIME" >> "$EX_IV/$1.end"' > "$HX/fx/iv.sh"
( cd "$HX" && git add -A && git commit -qm sleepers ) >/dev/null 2>&1
measure_ex_overlaps() { # leg… -> the count of overlapping pairs among their first intervals, or `unread`
  local l
  for l in "$@"; do
    printf '%s %s\n' "$(head -1 "$EX_IV/$l.start" 2>/dev/null)" "$(head -1 "$EX_IV/$l.end" 2>/dev/null)"
  done | awk 'NF != 2 { bad = 1 } { s[NR] = $1 + 0; e[NR] = $2 + 0 }
    END { if (bad) { print "unread"; exit } k = 0
          for (i = 1; i <= NR; i++) for (j = i + 1; j <= NR; j++) if (s[i] < e[j] && s[j] < e[i]) k++
          print k }'
}
printf '%s\n' '[{"name": "x", "argv": ["bash", "-c", "bash fx/iv.sh x 1"], "exclusive": true},' \
  ' {"name": "a", "argv": ["bash", "-c", "bash fx/iv.sh a 2"]},' ' {"name": "b", "argv": ["bash", "-c", "bash fx/iv.sh b 2"]},' \
  ' {"name": "c", "argv": ["bash", "-c", "bash fx/iv.sh c 2"]},' ' {"name": "d", "argv": ["bash", "-c", "bash fx/iv.sh d 2"]}]' \
  > "$HV/excl.json"
_hxord='GATE ok    x|GATE ok    a|GATE ok    b|GATE ok    c|GATE ok    d|'
rm -rf "$EX_IV"; mkdir -p "$EX_IV"
run_hv_bar "$HX" "$HV/excl.json" GATE_FULL=1 GATE_JOBS=4
_hxall=$(measure_ex_overlaps x a b c d); _hxord4=$(measure_ex_overlaps a b c d)
check_hv_value "dLL3 AC1 the exclusive leg overlaps no other leg ($_hxall pairs of all, $_hxord4 of the others)" \
  "$(case "$_hxall$_hxord4" in *unread*) echo unread ;; *) [ "$_hxall" = "$_hxord4" ] && echo alone || echo crowded ;; esac)" alone
check_hv_value "dLL3 AC1 at least two ordinary legs overlap at width 4" \
  "$(case "$_hxord4" in ''|*[!0-9]*) echo unread ;; *) [ "$_hxord4" -ge 1 ] && echo pooled || echo serial ;; esac)" pooled
_hvrec=$(ls -1td "$HX"/.git/gate-run/*/ 2>/dev/null | head -1)
_hxdisp=$(awk -F'\t' '$1 == "dispatch" { print $2 }' "${_hvrec}header" 2>/dev/null)
check_hv_value "dLL3 AC1 the header's dispatch key lists the exclusive leg last ($_hxdisp)" "${_hxdisp##* }" 0
check_hv_value "dLL3 AC2 every GATE ok line prints in manifest order, the exclusive leg's first" \
  "$(grep -E '^GATE ' <<<"$HV_OUT" | tr '\n' '|')" "$_hxord"
check_hv_value "dLL3 AC2 no line reads (no result)" "$(grep -c '(no result' <<<"$HV_OUT")" 0
check_hv_value "dLL3 AC2 the bar exits 0" "$HV_RC" 0
rm -rf "$EX_IV"; mkdir -p "$EX_IV"
run_hv_bar "$HX" "$HV/excl.json" GATE_FULL=1 GATE_JOBS=1
check_hv_value "dLL3 AC3 the rollback width exits 0" "$HV_RC" 0
check_hv_value "dLL3 AC3 with every leg's GATE ok line" "$(grep -E '^GATE ' <<<"$HV_OUT" | tr '\n' '|')" "$_hxord"
check_hv_value "dLL3 AC3 and no two intervals overlap" "$(measure_ex_overlaps x a b c d)" 0
# AC5 — a value other than true is refused by name, exit 2, before any leg starts: a string, then false.
for _hxv in '"yes"|'"'yes'" "false|False"; do
  sed "s/\"exclusive\": true/\"exclusive\": ${_hxv%%|*}/" "$HV/excl.json" > "$HV/excl-bad.json"
  rm -rf "$EX_IV"; mkdir -p "$EX_IV"
  run_hv_bar "$HX" "$HV/excl-bad.json" GATE_FULL=1 GATE_JOBS=4
  check_hv_value "dLL3 AC5 exclusive ${_hxv%%|*} exits 2" "$HV_RC" 2
  check_hv_line "dLL3 AC5 exclusive ${_hxv%%|*} is refused naming the leg and its value" \
    "^run-gates: leg 'x' declares exclusive ${_hxv#*|}: the key is true or absent$"
  check_hv_value "dLL3 AC5 exclusive ${_hxv%%|*} starts no leg" "$(ls "$EX_IV" | grep -c '\.start$')" 0
done
if [ "$HAVE_TIMEOUT" = 1 ]; then
  # AC4 — an ordinary leg `o` and the exclusive `x`, each with a ceiling of 1, sleep past it on their
  # first attempt and pass on the next, `o` at once and `x` after half a second. `o` is the ONLY
  # ordinary leg, so both guards of `run_tail_retry` are entered (TOOL-dLeanLanding-3's fix pass, the
  # closing review's H1). When `o` times out the pool is empty, so `x` starts and `o`'s `.defer` meets
  # the hold, which keeps it until `x`'s first attempt ends; without the hold, `o`'s retry starts
  # beside that attempt. Once `x` defers, `0.defer` globs first and meets the exclusive skip; without
  # it, `x`'s retry is released in the tail, and `o`'s beside it, so `x`'s retry no longer follows
  # every other attempt. `x`'s retry is the serial one after the final `wait`, and its deferral counts
  # nobody beside it. EVERY BOUND IS ONE UNIT (the review's M3): fields 5 and 6 of a run-record `.leg`
  # row, the start and end `runleg` stamps in nanoseconds, never an `iv.sh` reading in seconds, and
  # each is asserted a nineteen-digit integer before any is compared, so equal lengths compare exactly
  # as strings.
  printf '%s\n' '[{"name": "x", "argv": ["bash", "-c", "bash fx/iv.sh x 0.5 once"], "ceiling": 1, "exclusive": true},' \
    ' {"name": "o", "argv": ["bash", "-c", "bash fx/iv.sh o 0 once"], "ceiling": 1}]' > "$HV/excl-retry.json"
  rm -rf "$EX_IV"; mkdir -p "$EX_IV"
  run_hv_bar "$HX" "$HV/excl-retry.json" GATE_FULL=1 GATE_JOBS=4
  _hvrec=$(ls -1td "$HX"/.git/gate-run/*/ 2>/dev/null | head -1)
  # The start and end of o's retry, x's first attempt and x's retry, in that order, read by one awk.
  _hxor=$(awk -F'\t' '{ v[++m] = "" $5; v[++m] = "" $6 }
    $5 !~ /^[0-9]+$/ || length($5) != 19 || $6 !~ /^[0-9]+$/ || length($6) != 19 { bad = 1 }
    END { if (m != 6 || bad) { print "unread"; exit }
          k = 0; for (i = 3; i <= 5; i += 2) if (v[1] < v[i + 1] && v[i] < v[2]) k++
          print (k ? "overlaps" : "apart") }' "${_hvrec}1.retry.leg" "${_hvrec}0.leg" "${_hvrec}0.retry.leg" 2>/dev/null)
  check_hv_value "dLL3 AC4 the ordinary leg's retry overlaps no interval of the exclusive leg" "$_hxor" apart
  # x's retry start against the end of every other attempt, first attempts and o's retry alike.
  _hxaft=$(awk -F'\t' '$5 !~ /^[0-9]+$/ || length($5) != 19 || $6 !~ /^[0-9]+$/ || length($6) != 19 { bad = 1 }
    FILENAME ~ /\/0\.retry\.leg$/ { r = "" $5; next } { e[++m] = "" $6 }
    END { if (r == "" || m < 3 || bad) { print "unread"; exit }
          for (i = 1; i <= m; i++) if (r <= e[i]) { print "in-tail"; exit }
          print "after-drain" }' "${_hvrec}"*.leg 2>/dev/null)
  check_hv_value "dLL3 AC4 the exclusive leg's retry row starts after every first attempt's end and the ordinary leg's retry" \
    "$_hxaft" after-drain
  check_hv_line "dLL3 AC4 its deferral counts no neighbour" '^GATE retry  x  \(timed out after 1s beside 0 neighbours; '
else
  n=$((n+3))
  echo "canary: SKIP dLL3 AC4 — this host has no runnable 'timeout -k', so no ceiling can fire and no exclusive leg can be deferred here"
fi
unset EX_IV
rm -rf "$HV" 2>/dev/null || true

# ================================================================================================
# 10. THE PROFILE'S TWO BACKSTOP KEYS. TOOL-dDerivedDocket-27 S3. `--print-profile` prints `queue`, the
#     turnstile's bounded wait, and `ceiling_max`, the largest positive leg ceiling in the resolved
#     manifest, or `-` when no leg declares one, and no `ceiling_max` line at all when the manifest does
#     not parse. The TTL is pinned, so the expected queue is that TTL times the multiple the runner's
#     own source declares, read from the source rather than retyped. RED against a queue printed before
#     the TTL is resolved, which reads 0; the verb exits before the turnstile, so no bar runs here.
PP=$(mktemp -d) || { echo "canary: cannot create a scratch dir for the profile-key arms"; exit 2; }
build_hv_repo "$PP/r"
printf '[{"name": "a", "argv": ["bash", "fx/ok.sh"], "ceiling": 5},\n {"name": "b", "argv": ["bash", "fx/ok.sh"], "ceiling": 30},\n {"name": "c", "argv": ["bash", "fx/ok.sh"], "ceiling": "99"},\n {"name": "d", "argv": ["bash", "fx/ok.sh"], "ceiling": 0},\n {"name": "e", "argv": ["bash", "fx/ok.sh"], "ceiling": true}]\n' > "$PP/ceilings.json"
printf '[{"name": "a", "argv": ["bash", "fx/ok.sh"]}]\n' > "$PP/bare.json"
printf 'not json\n' > "$PP/broken.json"
read_pp_key() { # manifest · key -> that key's value on the profile the runner prints, the TTL pinned at 25 s
  ( cd "$PP/r" && env GATE_WALL= GATE_JOBS= GATE_PROFILES= GATE_PROFILE=minimal GATE_TURNSTILE_TTL=25 GATE_LEGS="$1" \
      bash $KIT_REL/run-gates.sh --print-profile 2>/dev/null ) | awk -F'\t' -v k="$2" '$1 == k { print $2 }'
}
check_pp_value() { # label · got · want -> one counted assertion
  n=$((n+1))
  [ "$2" = "$3" ] || { echo "canary: profile keys — $1: got [$2], wanted [$3]"; fail=1; }
}
_ppx=$(sed -n 's/^TS_MAXWAIT=\$(( TS_TTL \* \([0-9][0-9]*\) ))$/\1/p' "$KITDIR/run-gates.sh" | head -1)
check_pp_value "S3 the queue multiple is readable from the runner's source" "$([ -n "$_ppx" ] && echo read)" read
check_pp_value "S3 queue is the declared multiple of the resolved TTL" "$(read_pp_key "$PP/ceilings.json" queue)" "$(( 25 * ${_ppx:-0} ))"
check_pp_value "S3 queue is never 0 once the TTL resolves" "$([ "$(read_pp_key "$PP/ceilings.json" queue)" != 0 ] && echo nonzero)" nonzero
check_pp_value "S3 ceiling_max is the largest positive integer ceiling" "$(read_pp_key "$PP/ceilings.json" ceiling_max)" 30
check_pp_value "S3 a manifest declaring no ceiling reads -" "$(read_pp_key "$PP/bare.json" ceiling_max)" -
check_pp_value "S3 a manifest that does not parse prints no ceiling_max line" \
  "$( ( cd "$PP/r" && env GATE_WALL= GATE_JOBS= GATE_PROFILES= GATE_PROFILE=minimal GATE_LEGS="$PP/broken.json" \
        bash $KIT_REL/run-gates.sh --print-profile 2>/dev/null ) | grep -c '^ceiling_max' )" 0
rm -rf "$PP" 2>/dev/null || true

# ================================================================================================
# 11. THE MEMORY PAUSE. TOOL-aGraftedHelix-7. `mempause=<pct>` holds the NEXT dispatch while used
#     memory sits above the threshold and a leg still runs, and every hold ends: `fell`, `bound`,
#     `drained`, `unread`, or `wall` for one the wall's break left open. Every bar reads a FIXTURE
#     meminfo through `GATE_MEMINFO`, written OUTSIDE the scratch repository so the tree never moves,
#     and points `GATE_CGROUP_ROOT` at an empty directory so the host's cgroup files cannot vote. The
#     table is this section's own, wall 0, so no capture waits on the wall watcher's poll. Each arm's
#     legs carry names of their own: the ledger orders dispatch longest-first BY NAME, and a name one
#     arm timed would reorder the next arm's dispatch away from the trace it states.
MP=$(mktemp -d) || { echo "canary: cannot create a scratch dir for the memory-pause arms"; exit 2; }
mkdir -p "$MP/x" "$MP/cg"
build_hv_repo "$MP/r"
printf 't\t0\t0\twidth=3,timeout=0,wall=0\n' > "$MP/r/$KIT_REL/gate-profiles.txt"
cat > "$MP/r/fx/mp.sh" <<'SH'
#!/usr/bin/env bash
# mp.sh <secs> [pre] [write <file> <pct> | rm <file>] — sleep, and act on a fixture meminfo before
# (`pre`) or after the sleep.
secs=$1; shift; pre=""
[ "${1:-}" = pre ] && { pre=1; shift; }
act=${1:-}; f=${2:-}; pct=${3:-}
doit() {
  case "$act" in
    write) printf 'MemTotal: 1000 kB\nMemAvailable: %s kB\n' "$(( (100 - pct) * 10 ))" > "$f" ;;
    rm) rm -f "$f" ;;
  esac
}
[ -n "$pre" ] && doit
sleep "$secs"
[ -z "$pre" ] && doit
exit 0
SH
cat > "$MP/r/fx/await.sh" <<'SH'
#!/usr/bin/env bash
# await.sh <file> <secs> — wait, bounded at 60 s, for <file> to exist, then sleep <secs>. An arm
# whose verdict is an ORDER of completions keys each on the row of the leg it must follow.
for _ in $(seq 1 600); do [ -f "$1" ] && break; sleep 0.1; done
sleep "$2"
exit 0
SH
( cd "$MP/r" && git add -A && git commit -qm mempause ) >/dev/null 2>&1
write_mp_meminfo() { printf 'MemTotal: 1000 kB\nMemAvailable: %s kB\n' "$(( (100 - $2) * 10 ))" > "$1"; }
run_mp_bar() { # run id · manifest · VAR=value… -> MP_OUT (stdout), MP_ERR (stderr) and MP_RC
  # MP_BOUND=<s> set by the caller runs the nested runner under `timeout -k 5s <s>`, MP_RC 124 or 137
  # on expiry; unset, the runner runs exactly as before. Captured to files, the form arm 1c shows a
  # `timeout` bounds on the clock. Only arm 11g's FIFO read can block forever (TOOL-dRedressedBar-8).
  ( cd "$MP/r" && ${MP_BOUND:+timeout -k 5s "$MP_BOUND"} env GATE_FULL= GATE_BASE= GATE_REUSE= GATE_WALL= GATE_SELFTESTS= GATE_ATTRIBUTE= \
      GATE_PROFILES= GATE_PROFILE= GATE_JOBS= GATE_MEMPAUSE= GATE_MEMPAUSE_HOLD= GATE_MEMINFO= \
      GATE_TURNSTILE=0 GATE_CGROUP_ROOT="$MP/cg" GATE_RUN_ID="$1" GATE_LEGS="$2" "${@:3}" \
      bash $KIT_REL/run-gates.sh >"$MP/x/out" 2>"$MP/x/err" ); MP_RC=$?
  MP_OUT=$(cat "$MP/x/out"); MP_ERR=$(cat "$MP/x/err")
}
resolve_mp_record() { printf '%s' "$MP/r/.git/gate-run/$1"; }
read_mp_leg() { awk -F'\t' -v k="$3" '{ print $k }' "$(resolve_mp_record "$1")/$2.leg" 2>/dev/null; }
read_mp_ends() { cut -f6 "$(resolve_mp_record "$1")/pauses" 2>/dev/null | tr '\n' ' '; }
check_mp_value() { # label · got · want -> one counted assertion
  n=$((n+1))
  [ "$2" = "$3" ] || { echo "canary: memory pause — $1: got [$2], wanted [$3]"; printf '%s\n' "$MP_OUT" | sed 's/^/    /'; fail=1; }
}
read_mp_key() { # VAR=value… -> the `mempause` key and the profile line --print-profile prints, TAB-joined
  ( cd "$MP/r" && env GATE_PROFILES= GATE_PROFILE= GATE_JOBS= GATE_MEMPAUSE= GATE_MEMINFO= \
      GATE_CGROUP_ROOT="$MP/cg" "$@" bash $KIT_REL/run-gates.sh --print-profile 2>/dev/null ) \
    | awk -F'\t' '$1 == "mempause" { k = $2 } $1 == "line" { l = $2 } END { printf "%s\t%s", k, l }'
}
write_mp_meminfo "$MP/x/low" 10

# 11a. AC1 — the knob, its override and its refusal, through --print-profile over this section's table.
printf 't\t0\t0\twidth=2,timeout=0,wall=0,mempause=80\n' > "$MP/x/t80.txt"
_mpk=$(read_mp_key GATE_PROFILES="$MP/x/t80.txt" GATE_MEMINFO="$MP/x/low")
check_mp_value "AC1 the key prints the row's 80" "${_mpk%%$'\t'*}" 80
check_mp_value "AC1 the profile line carries mempause 80%" "$(case "${_mpk#*$'\t'}" in *'mempause 80%;'*) echo yes ;; esac)" yes
_mpk=$(read_mp_key GATE_PROFILES="$MP/x/t80.txt" GATE_MEMINFO="$MP/x/low" GATE_MEMPAUSE=0)
check_mp_value "AC1 GATE_MEMPAUSE=0 reaches the line as off" "$(case "${_mpk#*$'\t'}" in *'mempause off;'*) echo yes ;; esac)" yes
printf 't\t0\t0\twidth=2,timeout=0,wall=0,mempause=101\n' > "$MP/x/t101.txt"
_mpo=$( cd "$MP/r" && env GATE_PROFILES="$MP/x/t101.txt" GATE_PROFILE= GATE_MEMPAUSE= bash $KIT_REL/run-gates.sh --print-profile 2>&1 ); _mprc=$?
check_mp_value "AC1 a row carrying mempause=101 exits 2" "$_mprc" 2
check_mp_value "AC1 and its refusal names the knob" "$(printf '%s\n' "$_mpo" | grep -c "knob 'mempause'")" 1
_mpo=$( cd "$MP/r" && env GATE_PROFILES="$MP/x/t80.txt" GATE_PROFILE= GATE_MEMPAUSE=x GATE_MEMINFO="$MP/x/low" \
          GATE_CGROUP_ROOT="$MP/cg" bash $KIT_REL/run-gates.sh --print-profile 2>&1 )
check_mp_value "AC1 GATE_MEMPAUSE=x prints one NOTE" "$(printf '%s\n' "$_mpo" | grep -c '^run-gates: NOTE - GATE_MEMPAUSE=')" 1
check_mp_value "AC1 and leaves the pause off" "$(printf '%s\n' "$_mpo" | awk -F'\t' '$1 == "line" && /mempause off;/ { c++ } END { print c + 0 }')" 1

# 11s. THE SLOTS KNOB (TOOL-aPairedSlots-1 AC1 to AC3), over this section's fixture. `slots` is how
#      many bars the host turnstile admits; a row without it reads 1, `GATE_TURNSTILE_SLOTS` replaces
#      the row's value, a malformed override is ignored with a NOTE, 0 refuses, and the profile line
#      carries the field ONLY above 1, so a bar at the kit default prints the line it always printed.
read_slots_key() { # VAR=value… -> the `slots` key and the profile line --print-profile prints, TAB-joined
  ( cd "$MP/r" && env GATE_PROFILES= GATE_PROFILE= GATE_JOBS= GATE_TURNSTILE_SLOTS= GATE_MEMPAUSE= \
      GATE_CGROUP_ROOT="$MP/cg" "$@" bash $KIT_REL/run-gates.sh --print-profile 2>/dev/null ) \
    | awk -F'\t' '$1 == "slots" { k = $2 } $1 == "line" { l = $2 } END { printf "%s\t%s", k, l }'
}
printf 't\t0\t0\twidth=2,timeout=0,wall=0,mempause=0,slots=3\n' > "$MP/x/ts3.txt"
printf 't\t0\t0\twidth=2,timeout=0,wall=0,mempause=0\n' > "$MP/x/ts0.txt"
_slk=$(read_slots_key GATE_PROFILES="$MP/x/ts3.txt")
check_mp_value "slots AC1 a row declaring slots=3 prints 3" "${_slk%%$'\t'*}" 3
check_mp_value "slots AC3 and its line carries the field" "$(case "${_slk#*$'\t'}" in *'mempause off, slots 3;'*) echo yes ;; esac)" yes
_slk=$(read_slots_key GATE_PROFILES="$MP/x/ts0.txt")
check_mp_value "slots AC1 a row declaring none prints 1" "${_slk%%$'\t'*}" 1
check_mp_value "slots AC3 and its line is the kit-default line, no slots field" "$(case "${_slk#*$'\t'}" in *slots*) echo field ;; *'mempause off; '*) echo plain ;; esac)" plain
_slk=$(read_slots_key GATE_PROFILES="$MP/x/ts0.txt" GATE_TURNSTILE_SLOTS=2)
check_mp_value "slots AC2 GATE_TURNSTILE_SLOTS=2 over a row declaring none prints 2" "${_slk%%$'\t'*}" 2
_slo=$( cd "$MP/r" && env GATE_PROFILES="$MP/x/ts3.txt" GATE_PROFILE= GATE_TURNSTILE_SLOTS=abc GATE_CGROUP_ROOT="$MP/cg" \
          bash $KIT_REL/run-gates.sh --print-profile 2>&1 )
check_mp_value "slots AC2 GATE_TURNSTILE_SLOTS=abc prints one NOTE" "$(printf '%s\n' "$_slo" | grep -c "^run-gates: NOTE - GATE_TURNSTILE_SLOTS='abc'")" 1
check_mp_value "slots AC2 and leaves the row's 3" "$(printf '%s\n' "$_slo" | awk -F'\t' '$1 == "slots" { print $2 }')" 3
printf 't\t0\t0\twidth=2,timeout=0,wall=0,slots=0\n' > "$MP/x/tsz.txt"
_slo=$( cd "$MP/r" && env GATE_PROFILES="$MP/x/tsz.txt" GATE_PROFILE= GATE_TURNSTILE_SLOTS= bash $KIT_REL/run-gates.sh --print-profile 2>&1 ); _slrc=$?
check_mp_value "slots S1 a row carrying slots=0 exits 2" "$_slrc" 2
check_mp_value "slots S1 and its refusal names the knob" "$(printf '%s\n' "$_slo" | grep -c "knob 'slots'")" 1
# AT MOST 64 (TOOL-aPairedSlots-15): one slot path is built per slot before the queue, so a row above
# the ceiling refuses as 0 does, and an override above it is ignored with the NOTE.
printf 't\t0\t0\twidth=2,timeout=0,wall=0,slots=65\n' > "$MP/x/ts65.txt"
_slo=$( cd "$MP/r" && env GATE_PROFILES="$MP/x/ts65.txt" GATE_PROFILE= GATE_TURNSTILE_SLOTS= bash $KIT_REL/run-gates.sh --print-profile 2>&1 ); _slrc=$?
check_mp_value "slots S3 a row carrying slots=65 exits 2" "$_slrc" 2
check_mp_value "slots S3 and its refusal names the ceiling" "$(printf '%s\n' "$_slo" | grep -c "knob 'slots'.*at most 64")" 1
_slo=$( cd "$MP/r" && env GATE_PROFILES="$MP/x/ts3.txt" GATE_PROFILE= GATE_TURNSTILE_SLOTS=65 GATE_CGROUP_ROOT="$MP/cg" \
          bash $KIT_REL/run-gates.sh --print-profile 2>&1 )
check_mp_value "slots S3 GATE_TURNSTILE_SLOTS=65 prints one NOTE" "$(printf '%s\n' "$_slo" | grep -c "^run-gates: NOTE - GATE_TURNSTILE_SLOTS='65'")" 1
check_mp_value "slots S3 and leaves the row's 3" "$(printf '%s\n' "$_slo" | awk -F'\t' '$1 == "slots" { print $2 }')" 3

# 11b. AC5 — a held dispatch waits for the reading to FALL. A rewrites the meminfo to 10 % after 3 s.
write_mp_meminfo "$MP/x/m5" 95
printf '[{"name": "A5", "argv": ["bash", "fx/mp.sh", "3", "write", "%s", "10"]},\n {"name": "B5", "argv": ["bash", "fx/ok.sh"]},\n {"name": "C5", "argv": ["bash", "fx/ok.sh"]}]\n' \
  "$MP/x/m5" > "$MP/x/ac5.json"
run_mp_bar ac5 "$MP/x/ac5.json" GATE_MEMPAUSE=90 GATE_MEMINFO="$MP/x/m5"
check_mp_value "AC5 the bar is green" "$MP_RC" 0
check_mp_value "AC5 one episode, ending fell" "$(read_mp_ends ac5)" "fell "
check_mp_value "AC5 it held 2 s or more" "$([ "$(cut -f3 "$(resolve_mp_record ac5)/pauses" 2>/dev/null)" -ge 2 ] 2>/dev/null && echo yes)" yes
_mpae=$(read_mp_leg ac5 0 6)
check_mp_value "AC5 B and C start no earlier than A ends" \
  "$([ -n "$_mpae" ] && [ "$(read_mp_leg ac5 1 5)" -ge "$_mpae" ] && [ "$(read_mp_leg ac5 2 5)" -ge "$_mpae" ] && echo yes)" yes
check_mp_value "AC5 the verdict file reads paused 1" "$(awk -F'\t' '$1 == "paused" { print $2 }' "$(resolve_mp_record ac5)/verdict")" 1
check_mp_value "AC5 stdout carries one memory: 1 pause(s) line" "$(printf '%s\n' "$MP_OUT" | grep -c '^memory: 1 pause(s)')" 1

# 11c. AC6 — a hold is BOUNDED per episode, and a hold with nothing running is DRAINED. B turns the
#      pressure on as it ends at 1 s and D is held; C ends past D's calibrated bound, so D
#      is released `bound`; E is held from then until A ends after D and closes `drained`. B writes at its
#      END, never its start: a start-of-leg write races C's own dispatch decision, and C held there
#      turns every later episode into `drained` — observed twice in five runs before the move.
#      ORDERED BY ROWS WHERE IT CAN BE (TOOL-aMeteredSweep-1). A ended at a fixed 8 s, and on a host
#      where one leg's own bookkeeping takes seconds D was still running then, so E's episode closed
#      `bound`: red in a quiet re-run, while the loaded bar redded AC14 instead. A now ends only after
#      D's row exists, so the completion that empties the pool is A's. ONE CLOCK REMAINS and cannot
#      go: E's episode opens with A and D running, and D's completion must come inside the bound.
#      THE CLOCK IS CALIBRATED, NOT TYPED. A fixed 15 s bound still closed `bound bound` when a
#      neighbouring repository's bar made one spawn cost 0.8 s: D's bookkeeping alone outlived it.
#      So a one-leg bar of the same no-op fixture is timed first, a reading that includes the
#      runner's startup and therefore OVERSTATES one leg's bookkeeping, the safe direction. The bound
#      is twice that reading and never under 15 s, C ends the bound plus the reading plus 3 s after
#      B's row, and the run-length check, which bounds a HANG and not speed, scales with both.
write_mp_meminfo "$MP/x/m6" 10
printf '[{"name": "K6", "argv": ["bash", "fx/ok.sh"]}]\n' > "$MP/x/ac6cal.json"
_mpc0=$(date +%s); run_mp_bar ac6cal "$MP/x/ac6cal.json" GATE_MEMPAUSE=0; _mpcal=$(( $(date +%s) - _mpc0 ))
_mphold=$(( _mpcal * 2 )); [ "$_mphold" -ge 15 ] || _mphold=15
_mpcs=$(( _mphold + _mpcal + 3 )); _mpwall=$(( 4 * (_mphold + _mpcal) + 60 ))
echo "canary: memory pause — AC6 calibrated: a one-leg bar took ${_mpcal}s, so the bound is ${_mphold}s, C ends ${_mpcs}s after B's row, and the run must end inside ${_mpwall}s"
_mpr6=$(resolve_mp_record ac6)
printf '[{"name": "A6", "argv": ["bash", "fx/await.sh", "%s", "0"]},\n {"name": "B6", "argv": ["bash", "fx/mp.sh", "1", "write", "%s", "95"]},\n {"name": "C6", "argv": ["bash", "fx/await.sh", "%s", "%s"]},\n {"name": "D6", "argv": ["bash", "fx/ok.sh"]},\n {"name": "E6", "argv": ["bash", "fx/ok.sh"]}]\n' \
  "$_mpr6/3.leg" "$MP/x/m6" "$_mpr6/1.leg" "$_mpcs" > "$MP/x/ac6.json"
_mpt0=$(date +%s)
run_mp_bar ac6 "$MP/x/ac6.json" GATE_MEMPAUSE=90 GATE_MEMPAUSE_HOLD="$_mphold" GATE_MEMINFO="$MP/x/m6"; _mprc6=$MP_RC
_mpt1=$(date +%s)
check_mp_value "AC6 one episode ends bound and one drained" "$(read_mp_ends ac6)" "bound drained "
check_mp_value "AC6 every leg reports" "$(printf '%s\n' "$MP_OUT" | grep -c '^GATE ok ')" 5
check_mp_value "AC6 the bar finishes inside its calibrated bound" "$([ $(( _mpt1 - _mpt0 )) -lt "$_mpwall" ] && echo yes)" yes
write_mp_meminfo "$MP/x/m6" 10
run_mp_bar ac6off "$MP/x/ac6.json" GATE_MEMPAUSE=0 GATE_MEMINFO="$MP/x/m6"
check_mp_value "AC6 its exit equals the same fixture's with the pause off" "$_mprc6" "$MP_RC"

# 11d. AC7 — no reading is INERT, announced once, and never 0 % used.
printf '[{"name": "A7", "argv": ["bash", "fx/ok.sh"]}]\n' > "$MP/x/one.json"
run_mp_bar ac7 "$MP/x/one.json" GATE_MEMPAUSE=90 GATE_MEMINFO="$MP/x/no-such-meminfo"
check_mp_value "AC7 one NOTE names the pause INERT" "$(printf '%s\n' "$MP_ERR" | grep -c '^run-gates: NOTE .*memory pause is INERT')" 1
check_mp_value "AC7 the profile line carries mempause INERT" "$(printf '%s\n' "$MP_OUT" | grep -c '^gate profile: .*mempause INERT;')" 1
check_mp_value "AC7 no pauses row is written" "$(cat "$(resolve_mp_record ac7)/pauses" 2>/dev/null | wc -l | tr -d ' ')" 0
check_mp_value "AC7 the summary line opens memory: no reading" "$(printf '%s\n' "$MP_OUT" | grep -c '^memory: no reading')" 1

# 11e. AC12 — a reading that VANISHES mid-hold releases it as `unread`, at once.
write_mp_meminfo "$MP/x/m12" 95
printf '[{"name": "A12", "argv": ["bash", "fx/mp.sh", "3", "rm", "%s"]},\n {"name": "B12", "argv": ["bash", "fx/ok.sh"]},\n {"name": "C12", "argv": ["bash", "fx/ok.sh"]}]\n' \
  "$MP/x/m12" > "$MP/x/ac12.json"
run_mp_bar ac12 "$MP/x/ac12.json" GATE_MEMPAUSE=90 GATE_MEMINFO="$MP/x/m12"
check_mp_value "AC12 one episode, ending unread" "$(read_mp_ends ac12)" "unread "
_mpae=$(read_mp_leg ac12 0 6)
check_mp_value "AC12 B and C dispatch at A's end" \
  "$([ -n "$_mpae" ] && [ "$(read_mp_leg ac12 1 5)" -ge "$_mpae" ] && [ "$(read_mp_leg ac12 2 5)" -ge "$_mpae" ] && echo yes)" yes

# 11f. AC13 — the wall fires during a hold: its episode closes `wall`, the verdict carries both keys.
write_mp_meminfo "$MP/x/m13" 95
printf '[{"name": "A13", "argv": ["bash", "fx/mp.sh", "10"]},\n {"name": "B13", "argv": ["bash", "fx/ok.sh"]}]\n' > "$MP/x/ac13.json"
run_mp_bar ac13 "$MP/x/ac13.json" GATE_JOBS=2 GATE_WALL=3 GATE_MEMPAUSE=90 GATE_MEMINFO="$MP/x/m13"
check_mp_value "AC13 the walled run is red" "$MP_RC" 1
check_mp_value "AC13 its open episode closes wall" "$(read_mp_ends ac13)" "wall "
check_mp_value "AC13 the verdict file carries paused and paused_s" \
  "$(awk -F'\t' '$1 == "paused" || $1 == "paused_s" { c++ } END { print c + 0 }' "$(resolve_mp_record ac13)/verdict")" 2
check_mp_value "AC13 stdout carries one memory: line" "$(printf '%s\n' "$MP_OUT" | grep -c '^memory:')" 1
# S5's THIRD verdict writer, the refusal of a manifest whose every leg is held, carries both keys too:
# AC5 reads the ordinary writer and AC13 the wall's, and a key dropped from this one read green.
printf '[{"name": "K5", "argv": ["bash", "fx/ok.sh"], "subject": "kit"}]\n' > "$MP/x/held.json"
run_mp_bar held "$MP/x/held.json"
check_mp_value "S5 the held-only refusal's verdict file reads REFUSED and carries paused and paused_s" \
  "$(awk -F'\t' '$1 == "verdict" { v = $2 } $1 == "paused" || $1 == "paused_s" { c++ } END { print v "|" c + 0 }' "$(resolve_mp_record held)/verdict" 2>/dev/null)" "REFUSED|2"

# 11g. AC14 — the FORCED-PROGRESS branch decides too. First the block alone: an episode open, the
#      reading above the threshold, `check_dispatch_pause 0` dispatches and closes it `drained`.
_mpb=$( awk '/^# >>> mempause_sh/,/^# <<< mempause_sh/' "$KITDIR/run-gates.sh" | tr -d '\r' )
write_mp_meminfo "$MP/x/m14" 95
_mpo=$( GATE_MEMINFO="$MP/x/m14" GATE_CGROUP_ROOT="$MP/cg" bash -c "$_mpb"'
  MEMPAUSE=90; MEMPAUSE_INERT=0; MEMPAUSE_ROWS="$1"
  check_dispatch_pause 2; a=$?; check_dispatch_pause 0; b=$?
  printf "%s %s %s" "$a" "$b" "$(cut -f6 "$1")"' _ "$MP/x/rows14" )
check_mp_value "AC14 the block holds with a leg running, then check_dispatch_pause 0 dispatches as drained" "$_mpo" "0 1 drained"
#      Then the branch itself, which only a race reaches, made deterministic: the walk is [C, A, Y] and
#      the dispatch [A, Y, C] from the ledger a seed bar writes, so Y's completion starts a pass whose
#      FIRST candidate is C. That decision reads a FIFO whose writer answers only once A's `.leg` row
#      exists and a second more has passed, so C is held with NOTHING left running, and the next
#      dispatch is the forced branch's. Without its decision the episode outlives the loop as `wall`.
printf '[{"name": "C14", "argv": ["bash", "fx/ok.sh"]},\n {"name": "A14", "argv": ["bash", "fx/mp.sh", "3"]},\n {"name": "Y14", "argv": ["bash", "fx/mp.sh", "0.5"]}]\n' \
  > "$MP/x/ac14.json"
# THE RUN'S A ENDS ONLY ONCE THE DECISION HAS BEGUN (TOOL-aMeteredSweep-1). With a fixed 3 s, A could
# finish before the pass for C counted the pool, which then counted nothing and opened no episode:
# `[]`, red once in three runs beside a neighbouring bar. The seed keeps the 3 s A, so the ledger it
# writes still dispatches A first; the run's A waits for the go file the server writes as it starts
# answering that decision.
sed 's#"fx/mp.sh", "3"#"fx/await.sh", "'"$MP/x/ac14.go"'", "0"#' "$MP/x/ac14.json" > "$MP/x/ac14run.json"
cat > "$MP/x/serve.sh" <<'SH'
#!/usr/bin/env bash
# serve.sh <fifo> <file to await> <go file> <trigger>... — a read answers 10 % until any <trigger>
# row exists, then 95 %, and the first such read first writes <go file>, then waits for <file to
# await> and one second more. KEYED ON
# ROWS, NOT ON A READ COUNT (TOOL-aMeteredSweep-1): an MSYS reader can take two writer opens before
# its EOF, which advanced a count by two, served 95 % to the second dispatch and opened a second
# episode, red in two of three quiet runs. A doubled read now serves the same answer twice.
# IT OUTLIVES MSYS'S FIFO (TOOL-dRedressedBar-8). A loop that re-opened at once died in every scratch
# run on node d, 2026-10-14: after 31, 31 and 4 reads, twice because an open failed with `No such
# file or directory` on a FIFO that exists and `|| exit 0` ended it, once because a write met a
# reader that had left and SIGPIPE killed it, 141. A dead server leaves the runner's next dispatch
# decision blocked opening a FIFO with no writer, which held the canary to its ceiling. So SIGPIPE is
# ignored and a failed open retries after 0.1 s while the FIFO exists: that alone lived through 300
# reads in two runs, but 12 and 1 of them came back empty. With 0.2 s after each answer before the
# next open, all 300 carried a reading in two runs, with no failed open and no failed write.
trap '' PIPE
f=$1; await=$2; go=$3; shift 3; held=""
while [ -p "$f" ]; do
  exec 3>"$f" || { sleep 0.1; continue; }
  pct=10
  for t in "$@"; do [ -f "$t" ] && pct=95; done
  if [ "$pct" = 95 ] && [ -z "$held" ]; then
    : > "$go"
    for _ in $(seq 1 200); do [ -f "$await" ] && break; sleep 0.1; done
    sleep 1; held=1
  fi
  printf 'MemTotal: 1000 kB\nMemAvailable: %s kB\n' "$(( (100 - pct) * 10 ))" >&3
  exec 3>&-
  sleep 0.2
done
SH
# BOUNDED, AND THE SERVER READ BEFORE THE VERDICT (TOOL-dRedressedBar-8). The run's nested bar runs
# under arm 11c's calibrated wall, so a dead or silent server reds this half inside that bound and
# names itself, where it used to hold the leg to its ceiling. The wait's own status is the liveness
# reading, never `kill -0`, which still answers for a child that has exited and not been reaped: 143
# is this arm's TERM reaching a live server, anything else the status it died with. WHAT THIS DOES
# NOT CHECK: the bound proves the half ends, not that the forced branch decided, which the verdict
# check grades. The settle makes a lost answer rare but cannot rule it out under load, and a lost
# one reds as `[]` rather than hanging. A host with no runnable `timeout -k` skips the half, announced,
# because an unbounded read of a FIFO is the defect; its count stays above the branch either way.
n=$((n+1))
if [ "$HAVE_TIMEOUT" != 1 ]; then
  echo "canary: SKIP arm 11g's forced-branch half — this host has no runnable 'timeout -k', so the nested bar that reads the FIFO cannot be bounded"
elif ! mkfifo "$MP/x/fifo" 2>/dev/null; then
  echo "canary: SKIP arm 11g's forced-branch half — this host has no mkfifo, so the FIFO that holds a decision until the last leg is gone cannot be built"
else
  run_mp_bar ac14seed "$MP/x/ac14.json" GATE_JOBS=2 GATE_MEMPAUSE=0
  # The trigger is the FIRST quick leg's row, C's or Y's, whichever the seed's ledger dispatched second.
  bash "$MP/x/serve.sh" "$MP/x/fifo" "$(resolve_mp_record ac14)/1.leg" "$MP/x/ac14.go" \
    "$(resolve_mp_record ac14)/0.leg" "$(resolve_mp_record ac14)/2.leg" >/dev/null 2>"$MP/x/serve.err" & _mpsv=$!
  _mpa0=$(date +%s)
  MP_BOUND=$_mpwall run_mp_bar ac14 "$MP/x/ac14run.json" GATE_JOBS=2 GATE_MEMPAUSE=90 GATE_MEMINFO="$MP/x/fifo"
  _mpas=$(( $(date +%s) - _mpa0 ))
  # A writer blocked opening the FIFO is released by a read-write open, which never blocks itself.
  kill "$_mpsv" 2>/dev/null; exec 4<>"$MP/x/fifo"; exec 4>&-; wait "$_mpsv" 2>/dev/null; _mpsrc=$?
  if [ "$_mpsrc" != 143 ]; then
    echo "canary: memory pause — AC14 the FIFO server serve.sh died before the run ended (exit $_mpsrc), so a dispatch decision read a FIFO with no writer; the nested bar exited $MP_RC after ${_mpas}s"
    sed 's/^/    /' "$MP/x/serve.err" 2>/dev/null; fail=1
  elif [ "$MP_RC" = 124 ] || [ "$MP_RC" = 137 ]; then
    echo "canary: memory pause — AC14 the nested bar outlived its ${_mpwall}s bound (exit $MP_RC after ${_mpas}s) with the FIFO server serve.sh alive, so the server stopped answering"
    fail=1
  elif [ "$MP_RC" = 0 ] && [ "$(read_mp_ends ac14)" = "drained " ]; then :; else
    echo "canary: memory pause — AC14 the forced branch's held leg closed [$(read_mp_ends ac14)] with exit $MP_RC, wanted [drained ] and 0"
    printf '%s\n' "$MP_OUT" | sed 's/^/    /'; fail=1
  fi
fi
rm -rf "$MP" 2>/dev/null || true

# 12. THE SPAWN CALIBRATION AND THE SPAWN PAUSE. TOOL-aSparedSpawn-2. `--calibrate-width` caches the
#     knee of K concurrent spawn loops' rates, a bar narrows its row's width to that pick, and
#     `spawnpause=<n>` holds dispatch while one spawn costs over n times the floor. Clock-free through
#     the seams: `GATE_CALIBRATION_RATES` stands in for the timed loops and `GATE_SPAWN_NOW` for the
#     sampler's reading. Each arm's fixture is its own repository, so no cache crosses arms.
SP=$(mktemp -d) || { echo "canary: cannot create a scratch dir for the spawn-calibration arms"; exit 2; }
mkdir -p "$SP/x"
build_hv_repo "$SP/r"
printf 't\t0\t0\twidth=8,timeout=0,wall=0\n' > "$SP/r/$KIT_REL/gate-profiles.txt"
( cd "$SP/r" && git add -A && git commit -qm spawn ) >/dev/null 2>&1
SP_CACHE="$SP/r/.git/gate-host-calibration"
run_sp_verb() { # VAR=value… -> SP_OUT (stdout), SP_RC; the calibrate verb in the fixture
  SP_OUT=$( cd "$SP/r" && env GATE_PROFILES= GATE_PROFILE= GATE_JOBS= "$@" \
      bash $KIT_REL/run-gates.sh --calibrate-width 2>"$SP/x/err" ); SP_RC=$?
}
read_sp_key() { # key · VAR=value… -> that key of --print-profile in the fixture
  local k=$1; shift
  ( cd "$SP/r" && env GATE_PROFILES= GATE_PROFILE= GATE_JOBS= "$@" bash $KIT_REL/run-gates.sh --print-profile 2>/dev/null ) \
    | awk -F'\t' -v k="$k" '$1 == k { print $2 }'
}
check_sp_value() { # label · got · want -> one counted assertion
  n=$((n+1))
  [ "$2" = "$3" ] || { echo "canary: spawn calibration — $1: got [$2], wanted [$3]"; fail=1; }
}

# 12a. AC2 — the KNEE, not the maximum, and no clock under the seam: `false` as the spawn command
#      fails every timed loop, so a verb that timed anything exits 1 instead of picking.
run_sp_verb GATE_CALIBRATION_RATES=100,190,350,360,355 GATE_SPAWN_CMD=false
check_sp_value "AC2 rates flat after K=4 pick 4" "$(printf '%s\n' "$SP_OUT" | awk -F'\t' '$1 == "pick" { print $2 }')|$SP_RC" "4|0"
run_sp_verb GATE_CALIBRATION_RATES=100,190,350,500,700 GATE_SPAWN_CMD=false
check_sp_value "AC2 rates still rising at K=8 pick 8" "$(printf '%s\n' "$SP_OUT" | awk -F'\t' '$1 == "pick" { print $2 }')|$SP_RC" "8|0"
run_sp_verb GATE_CALIBRATION_RATES=100,190
check_sp_value "AC2 a seam naming two rates for five K exits 2" "$SP_RC" 2
# 12a2. TOOL-aSparedSpawn-16 S4 — the verb's two timed refusals, from the verb run WITHOUT the rates
#       seam. A blank spawn command (whitespace only) resolves no argv, and `false` fails the first timed
#       loop; each exits 1 with its whole text, and neither writes a pick.
run_sp_verb GATE_CALIBRATION_RATES= GATE_SPAWN_CMD=' '
check_sp_value "S4 a blank spawn command exits 1 naming that nothing resolves" \
  "$(grep -cF "run-gates: --calibrate-width: no spawn command resolves (no 'true' on PATH), so nothing can be timed" "$SP/x/err")|$SP_RC" "1|1"
run_sp_verb GATE_CALIBRATION_RATES= GATE_SPAWN_CMD=false
check_sp_value "S4 a failing spawn exits 1 naming the rate it could not measure" \
  "$(grep -cF "could not be measured (a spawn failed, or bash has no EPOCHREALTIME), so no pick is written" "$SP/x/err")|$SP_RC" "1|1"

# 12b. AC3 — the verb's cache is one line of four TAB fields, and the bar READS it: the row's 8 narrows
#      to the pick, on the --print-profile keys, its profile line, and a real bar's header.
run_sp_verb GATE_CALIBRATION_RATES=100,190,350,360,355
check_sp_value "AC3 the cache holds one line of four fields" \
  "$(awk -F'\t' 'NF == 4 { c++ } END { print NR "|" c + 0 }' "$SP_CACHE" 2>/dev/null)" "1|1"
check_sp_value "AC3 --print-profile reads the cached width" "$(read_sp_key width)|$(read_sp_key width_from)" "4|calibrated"
check_sp_value "AC3 its profile line says calibrated" \
  "$(case "$(read_sp_key line)" in *'width 4 calibrated,'*) echo yes ;; esac)" yes
printf '[{"name": "S1", "argv": ["bash", "fx/ok.sh"]}]\n' > "$SP/x/one.json"
( cd "$SP/r" && env GATE_FULL= GATE_BASE= GATE_REUSE= GATE_PROFILES= GATE_PROFILE= GATE_JOBS= GATE_TURNSTILE=0 \
    GATE_RUN_ID=sp3 GATE_LEGS="$SP/x/one.json" bash $KIT_REL/run-gates.sh >/dev/null 2>&1 )
check_sp_value "AC3 a bar's header records width 4 from calibrated" \
  "$(awk -F'\t' '$1 == "width" || $1 == "width_from" { printf "%s|", $2 }' "$SP/r/.git/gate-run/sp3/header" 2>/dev/null)" "4|calibrated|"

# 12c. AC4 — every failed test leaves the row's 8 and NAMES the test; GATE_JOBS outranks a valid cache.
check_sp_value "AC4 GATE_JOBS=3 outranks the valid cache" "$(read_sp_key width GATE_JOBS=3)|$(read_sp_key width_from GATE_JOBS=3)" "3|GATE_JOBS"
read_sp_why() { read_sp_key line | sed -n 's/.*width \([0-9]*\) uncalibrated: \([a-z ]*\),.*/\1 \2/p'; }
rm -f "$SP_CACHE"
check_sp_value "AC4 an absent cache leaves width 8, uncalibrated: absent" "$(read_sp_why)" "8 absent"
printf 'garbage\n' > "$SP_CACHE"
check_sp_value "AC4 a malformed cache leaves width 8, uncalibrated: malformed" "$(read_sp_why)" "8 malformed"
#      Stamped with THIS boot where the host reads one, so the age test alone can refuse it: with a `-`
#      there, a runner that skipped the age test was refused by the boot test instead, for another cause.
_spboot=-
{ read -r _spup _ < /proc/uptime; } 2>/dev/null && _spboot=$(( $(date +%s) - ${_spup%%.*} ))
printf '4\t1=100,2=190,4=350,6=360,8=355\t2020-01-01T00:00:00Z\t%s\n' "$_spboot" > "$SP_CACHE"
check_sp_value "AC4 a cache written in 2020 leaves width 8, uncalibrated: stale" "$(read_sp_why)" "8 stale"
if ! { read -r _spup _ < /proc/uptime; } 2>/dev/null; then
  echo "canary: SKIP arm 12c's other-boot half — this host has no readable /proc/uptime, so the runner skips the boot test and no other boot can be staged"
else
  n=$((n+1))
  _spup=${_spup%%.*}
  printf '4\t1=100,2=190,4=350,6=360,8=355\t%s\t%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
    "$(( $(date +%s) - _spup - 100000 ))" > "$SP_CACHE"
  [ "$(read_sp_why)" = "8 another boot" ] \
    || { echo "canary: spawn calibration — AC4 a cache from a boot 100000 s earlier: got [$(read_sp_why)], wanted [8 another boot]"; fail=1; }
fi
rm -f "$SP_CACHE"

# 12d. AC5 — the spawn pause HOLDS on a reading over the ratio, every hold ends `drained` or `bound`, and
#      every leg still reports. The floor is 1 ms through `GATE_SPAWN_FLOOR`, the reading 5 ms through
#      `GATE_SPAWN_NOW`, the ratio 2: B and C are held while a leg runs and released as it ends.
printf '1.000\t2026-01-01T00:00:00Z\n' > "$SP/x/floor"
printf '5000\n' > "$SP/x/now"
printf 't\t0\t0\twidth=3,timeout=0,wall=0,spawnpause=2\n' > "$SP/x/t2.txt"
printf '#!/usr/bin/env bash\nsleep 2\n' > "$SP/r/fx/two.sh"
printf '[{"name": "A5s", "argv": ["bash", "fx/two.sh"]},\n {"name": "B5s", "argv": ["bash", "fx/ok.sh"]},\n {"name": "C5s", "argv": ["bash", "fx/ok.sh"]}]\n' > "$SP/x/ac5.json"
run_sp_bar() { # run id · manifest · VAR=value… -> SP_OUT (stdout and stderr), SP_RC
  SP_OUT=$( cd "$SP/r" && env GATE_FULL= GATE_BASE= GATE_REUSE= GATE_WALL= GATE_PROFILE= GATE_JOBS= GATE_TURNSTILE=0 \
      GATE_PROFILES="$SP/x/t2.txt" GATE_RUN_ID="$1" GATE_LEGS="$2" "${@:3}" bash $KIT_REL/run-gates.sh 2>&1 ); SP_RC=$?
}
run_sp_bar ac5s "$SP/x/ac5.json" GATE_SPAWN_FLOOR="$SP/x/floor" GATE_SPAWN_NOW="$SP/x/now"
_spr="$SP/r/.git/gate-run/ac5s/pauses"
check_sp_value "AC5 the bar is green" "$SP_RC" 0
check_sp_value "AC5 every leg prints its verdict" "$(printf '%s\n' "$SP_OUT" | grep -c '^GATE ok ')" 3
check_sp_value "AC5 at least one hold, each ending drained or bound and held by spawn" \
  "$(awk -F'\t' '{ c++ } ($6 != "drained" && $6 != "bound") || $7 != "spawn" { b++ } END { print (c > 0 && b + 0 == 0) ? "yes" : "no:" c "/" b }' "$_spr" 2>/dev/null)" yes
check_sp_value "AC5 one spawn: line counts the holds, and the memory: line counts none" \
  "$(printf '%s\n' "$SP_OUT" | grep -c '^spawn: [1-9][0-9]* pause(s)')|$(printf '%s\n' "$SP_OUT" | grep -c '^memory: pause off$')" "1|1"
#      The control: the same reading UNDER the ratio holds nothing.
printf '1500\n' > "$SP/x/now"
run_sp_bar ac5c "$SP/x/ac5.json" GATE_SPAWN_FLOOR="$SP/x/floor" GATE_SPAWN_NOW="$SP/x/now"
check_sp_value "AC5 a reading under the ratio writes no pauses row" \
  "$(cat "$SP/r/.git/gate-run/ac5c/pauses" 2>/dev/null | wc -l | tr -d ' ')|$(printf '%s\n' "$SP_OUT" | grep -c '^spawn: no pause ')" "0|1"

# 12e. AC6 — no floor recorded: INERT, announced, never a threshold of zero. The reading is far over any
#      ratio, so a pause that read the absent floor as 0 would hold.
printf '5000\n' > "$SP/x/now"
run_sp_bar ac6s "$SP/x/ac5.json" GATE_SPAWN_FLOOR="$SP/x/no-such-floor" GATE_SPAWN_NOW="$SP/x/now"
check_sp_value "AC6 one NOTE names the spawn pause INERT" "$(printf '%s\n' "$SP_OUT" | grep -c '^run-gates: NOTE .*spawn pause is INERT')" 1
check_sp_value "AC6 the summary line says INERT" "$(printf '%s\n' "$SP_OUT" | grep -c '^spawn: no spawn floor recorded, so the 2x pause was INERT$')" 1
check_sp_value "AC6 no pauses row is written and every leg reports" \
  "$(cat "$SP/r/.git/gate-run/ac6s/pauses" 2>/dev/null | wc -l | tr -d ' ')|$(printf '%s\n' "$SP_OUT" | grep -c '^GATE ok ')" "0|3"

# 12f. S5's SAMPLER, the reading no seam stands in for: a census tick every second times three spawns
#      against a 1 us floor, which any real spawn exceeds, so C's decision, taken when B ends at 6 s
#      with A still running, reads the sampler's file and holds until A ends. Without the sampler's
#      write there is no reading, and C dispatches with nothing held.
printf '0.001\t2026-01-01T00:00:00Z\n' > "$SP/x/floor1"
printf '#!/usr/bin/env bash\nsleep "$1"\n' > "$SP/r/fx/nap.sh"
printf '[{"name": "A6f", "argv": ["bash", "fx/nap.sh", "10"]},\n {"name": "B6f", "argv": ["bash", "fx/nap.sh", "6"]},\n {"name": "C6f", "argv": ["bash", "fx/ok.sh"]}]\n' > "$SP/x/ac6f.json"
printf 't\t0\t0\twidth=2,timeout=0,wall=0,spawnpause=2\n' > "$SP/x/t2.txt"
run_sp_bar s5f "$SP/x/ac6f.json" GATE_SPAWN_FLOOR="$SP/x/floor1" GATE_CENSUS_EVERY=1
check_sp_value "S5 the sampler's own reading holds C, ending drained, held by spawn, and every leg reports" \
  "$(cut -f6,7 "$SP/r/.git/gate-run/s5f/pauses" 2>/dev/null | tr '\t\n' ': ')|$(printf '%s\n' "$SP_OUT" | grep -c '^GATE ok ')" "drained:spawn |3"
rm -rf "$SP" 2>/dev/null || true

# ---- 13. GATE_SELFTESTS=changed, TOOL-aSparedSpawn-12 AC1 to AC6 ---------------------------------
#    A scratch repository carrying this runner and a STUB govkit, laid out at govkit's resolved name,
#    that prints two kits' shipped rows from a file (`--epoch` keeps the epoch roles; GOVKIT_STUB_OFF
#    makes it exit 1). Kit kx ships its engine and suite, kit ky likewise, and uz is a selftests-chunk
#    suite no kit ships, guarded on one file. Seeded once by a GATE_SELFTESTS=1 run, then moved one
#    path at a time. Each arm reads the leg's OWN line, never a substring over the whole output.
SC=$(mktemp -d) || { echo "canary: cannot create a scratch dir for the held-tier selection arms"; exit 2; }
GK_DIR=$(resolve_kit_dir "$_rkd_py" govkit govkit.py "$HERE") || exit 2
GK="${GK_DIR##*/}"
SCR="$SC/r"; mkdir -p "$SCR/$KIT_REL" "$SCR/${KIT_REL%/*}/$GK" "$SCR/kx" "$SCR/ky" "$SCR/uz" "$SCR/fx"
cp "$KITDIR/run-gates.sh" "$KITDIR/gate-profiles.txt" "$KITDIR/gate-fingerprint.sh" "$SCR/$KIT_REL/" 2>/dev/null
#    The stub imports a sibling and starts `kid.py`, which imports one of its own, so a run whose child
#    may write bytecode leaves `sib` or `far` untracked in a tree with no ignore file. 13b reads that.
printf '%s\n' 'import os, sys' 'if os.environ.get("GOVKIT_STUB_OFF"):' '    sys.exit(1)' \
  'import subprocess, sib' \
  'subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "kid.py")], check=True)' \
  'rows = [r.split(chr(9)) for r in open(os.path.join("fx", "shipped.tsv")).read().splitlines() if r]' \
  'keep = ("engine", "seed", "rendered", "merged") if sys.argv[2:] == ["--epoch"] else None' \
  'sys.stdout.write("".join(chr(9).join(r) + chr(10) for r in rows if keep is None or r[1] in keep))' \
  > "$SCR/${KIT_REL%/*}/$GK/govkit.py"
for f in sib far; do printf 'X = 1\n' > "$SCR/${KIT_REL%/*}/$GK/$f.py"; done
printf '%s\n' 'import os, far' 'open(os.path.join(".git", "kid-ran"), "w").close()' > "$SCR/${KIT_REL%/*}/$GK/kid.py"
printf 'kx\tengine\tkx/engine.sh\nkx\tengine\tkx/x.test.sh\nkx\tproject-owned\tkx/notes.txt\nky\tengine\tky/engine.sh\nky\tengine\tky/y.test.sh\n' > "$SCR/fx/shipped.tsv"
for f in kx/engine.sh ky/engine.sh ky/y.test.sh uz/z.test.sh fx/ok.sh; do printf '#!/usr/bin/env bash\nexit 0\n' > "$SCR/$f"; done
printf '#!/usr/bin/env bash\n[ -n "${KX_RED:-}" ] && { echo "FAIL kx asked to red"; exit 1; }\nexit 0\n' > "$SCR/kx/x.test.sh"
printf 'n\n' > "$SCR/kx/notes.txt"; printf 'g\n' > "$SCR/uz/guarded.txt"; printf 'o\n' > "$SCR/uz/other.txt"
write_sc_legs() { # extra JSON fields for the uz row
  printf '[{"name": "repo ok", "argv": ["bash", "fx/ok.sh"]},\n {"name": "kx suite", "argv": ["bash", "kx/x.test.sh"], "subject": "kit", "guard": ["kx/"]},\n {"name": "ky suite", "argv": ["bash", "ky/y.test.sh"], "subject": "kit", "guard": ["ky/"]},\n {"name": "uz suite", "argv": ["bash", "uz/z.test.sh"], "chunk": "selftests", "guard": ["uz/guarded.txt"]%s}]\n' "$1" > "$SC/legs.json"
}
write_sc_legs ""
( cd "$SCR" && git init -q --template= -b main . && git add -A && git commit -qm base ) >/dev/null 2>&1
run_sc_bar() { # VAR=value… -> SC_OUT and SC_RC; the two variables that would hide a written .pyc are unset
  SC_OUT=$( cd "$SCR" && env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX \
      GATE_FULL=1 GATE_BASE= GATE_REUSE= GATE_WALL= GATE_ATTRIBUTE= GATE_VERDICT_BLOCKS= \
      GATE_INHERITED_RED_MAX_AGE= GATE_RUN_ID= GATE_PROFILES= GATE_JOBS=4 GATE_PROFILE=minimal GATE_TURNSTILE=0 \
      GATE_SELFTESTS_MAX_LAG= GATE_LEGS="$SC/legs.json" "$@" bash $KIT_REL/run-gates.sh 2>&1 ); SC_RC=$?
}
write_sc_commit() { ( cd "$SCR" && git add -A && git commit -q --allow-empty -m "$1" ) >/dev/null 2>&1; }
check_sc_line() { # label · ERE one whole line of SC_OUT must match
  n=$((n+1))
  printf '%s\n' "$SC_OUT" | grep -qE -- "$2" \
    || { echo "canary: held-tier selection — $1: no line matched /$2/ in:"; printf '%s\n' "$SC_OUT" | sed 's/^/    /'; fail=1; }
}
check_sc_value() { # label · got · want
  n=$((n+1))
  [ "$2" = "$3" ] || { echo "canary: held-tier selection — $1: got [$2], wanted [$3]"; fail=1; }
}
SCREC="$SCR/.git/gate-selftest-last"
read_sc_key() { printf '%s' "$1" | "$PYBIN" -c 'import hashlib, sys; print(hashlib.sha1(sys.stdin.buffer.read()).hexdigest()[:16])'; }
SCKX=$(read_sc_key 'kx suite'); SCKY=$(read_sc_key 'ky suite')

# 13a. S4 — a GATE_SELFTESTS=1 run on a clean tree seeds one record per executed held leg.
run_sc_bar GATE_SELFTESTS=1
check_sc_value "S4 a full run writes a record per held leg" "$(ls "$SCREC" 2>/dev/null | wc -l | tr -d ' ')" 3
# 13b. AC1 — only kx's engine moved: kx executes, ky is held naming its sha, and the fallback names uz.
printf '#!/usr/bin/env bash\n# moved\nexit 0\n' > "$SCR/kx/engine.sh"; write_sc_commit "kx engine moves"
run_sc_bar GATE_SELFTESTS=changed
#      TOOL-dSteadyBar-12 M5: the child and the program it starts wrote no bytecode, so the tree did not
#      move under the bar. `-B` on the child alone would leave `far`, since a flag is not inherited.
check_sc_value "M5 the bar is green, kid.py ran, and the govkit.py shipped child left the tree clean" \
  "$SC_RC $([ -f "$SCR/.git/kid-ran" ] && echo ran) $(cd "$SCR" && git status --porcelain --untracked-files=all)" "0 ran "
check_sc_line "AC1 kx executes when its engine moved" '^run-gates: selftests changed: kx suite runs \(kx/engine.sh moved since [0-9a-f]{8}\)$'
check_sc_line "AC1 ...and reports ok" '^GATE ok    kx suite$'
check_sc_line "AC1 ky is held unchanged" '^GATE held  ky suite  \(kit, unchanged since [0-9a-f]{8}\)$'
check_sc_value "AC1 ky does not execute" "$(printf '%s\n' "$SC_OUT" | grep -c '^GATE ok    ky suite$')" 0
check_sc_line "AC2 the fallback line names the unowned leg" '^run-gates: selftests changed: no kit ships the suite of 1 held leg\(s\), so each selects by its guard plus its suite file: uz suite$'
SC_OUT=""; [ -f "$SCR/.git/gate-full-green" ] && SC_OUT=$(<"$SCR/.git/gate-full-green")
check_sc_line "S7 the gate-full-green stamp of a changed run reads changed" $'^selftests\tchanged$'
# 13c. AC2 — only ky's suite file moved, and only uz's guard moved: both execute, kx is held.
printf '#!/usr/bin/env bash\n# moved\nexit 0\n' > "$SCR/ky/y.test.sh"; printf 'g2\n' > "$SCR/uz/guarded.txt"; write_sc_commit "ky suite and uz guard move"
run_sc_bar GATE_SELFTESTS=changed
check_sc_line "AC2 ky executes when only its suite file moved" '^run-gates: selftests changed: ky suite runs \(ky/y.test.sh moved since [0-9a-f]{8}\)$'
check_sc_line "AC2 uz executes when only its guard moved" '^run-gates: selftests changed: uz suite runs \(uz/guarded.txt moved since [0-9a-f]{8}\)$'
check_sc_line "AC2 kx is held" '^GATE held  kx suite  \(kit, unchanged since [0-9a-f]{8}\)$'
check_sc_value "AC2 the fallback line prints once" "$(printf '%s\n' "$SC_OUT" | grep -c '^run-gates: selftests changed: no kit ships')" 1
# 13d. AC3 — a deleted record, a non-ancestor sha, a manifest row that changed: each executes.
rm -f "$SCREC/$SCKX"
_scd=$(cd "$SCR" && git commit-tree "HEAD^{tree}" -m dangling)
printf 'sha\t%s\nrow\t%s\n' "$_scd" "$(sed -n 's/^row\t//p' "$SCREC/$SCKY")" > "$SCREC/$SCKY"
write_sc_legs ', "ceiling": 600'
run_sc_bar GATE_SELFTESTS=changed
check_sc_line "AC3 a deleted record executes" '^run-gates: selftests changed: kx suite runs \(no last-run record\)$'
check_sc_line "AC3 a non-ancestor sha executes" '^run-gates: selftests changed: ky suite runs \(recorded [0-9a-f]{8} is not an ancestor of HEAD\)$'
check_sc_line "AC3 a changed manifest row executes" '^run-gates: selftests changed: uz suite runs \(its manifest row changed since its record\)$'
# 13e. AC4 — eleven first-parent commits with nothing moved: held under a bound of 20, executed under 10.
for _sck in 1 2 3 4 5 6 7 8 9 10 11; do write_sc_commit "empty $_sck"; done
run_sc_bar GATE_SELFTESTS=changed GATE_SELFTESTS_MAX_LAG=20
check_sc_line "AC4 control: an 11-behind record holds under a bound of 20" '^GATE held  ky suite  \(kit, unchanged since [0-9a-f]{8}\)$'
run_sc_bar GATE_SELFTESTS=changed
check_sc_line "AC4 an 11-behind record executes under the default bound and names the lag" '^run-gates: selftests changed: ky suite runs \(recorded [0-9a-f]{8} is 11 first-parent commits behind HEAD, beyond the bound 10\)$'
# 13f. AC5 — a selected leg that reds loses its record; a green on a dirty tree writes none.
printf '#!/usr/bin/env bash\n# moved again\nexit 0\n' > "$SCR/kx/engine.sh"; write_sc_commit "kx engine moves again"
check_sc_value "AC5 setup: kx holds a record before the red run" "$([ -f "$SCREC/$SCKX" ] && echo yes)" yes
run_sc_bar GATE_SELFTESTS=changed KX_RED=1
check_sc_line "AC5 kx executes and reds" '^GATE FAIL  kx suite  \(exit 1\)$'
check_sc_value "AC5 the red leg's record is gone" "$([ -f "$SCREC/$SCKX" ] && echo yes)" ""
rm -f "$SCREC/$SCKY"; printf 'dirt\n' >> "$SCR/uz/other.txt"
run_sc_bar GATE_SELFTESTS=changed
check_sc_line "AC5 on a dirty tree ky executes green" '^GATE ok    ky suite$'
check_sc_value "AC5 a dirty-tree green writes no record" "$([ -f "$SCREC/$SCKY" ] && echo yes)" ""
( cd "$SCR" && git checkout -q -- uz/other.txt )
# 13g. AC6 — govkit unreachable: every held leg selects by its guard, and the bar says so once. ky
#      moves a file its kit does not ship, which holds ky while govkit answers and selects it by its
#      guard when govkit does not.
run_sc_bar GATE_SELFTESTS=1
printf '#!/usr/bin/env bash\nexit 0\n' > "$SCR/ky/extra.sh"; write_sc_commit "a ky file no kit ships"
run_sc_bar GATE_SELFTESTS=changed
check_sc_line "AC6 control: with govkit reachable an unshipped ky file holds ky" '^GATE held  ky suite  \(kit, unchanged since [0-9a-f]{8}\)$'
check_sc_line "PLAY-dOrderedCharter-70 S13 a reachable govkit fills the deployer slot" '^run-gates: selftests changed: slot point.flow.version · filled$'
run_sc_bar GATE_SELFTESTS=changed GOVKIT_STUB_OFF=1
check_sc_value "AC6 the unreachable line prints once" "$(printf '%s\n' "$SC_OUT" | grep -c '^run-gates: selftests changed: govkit is not reachable .*, so every held leg selects by its guard plus its suite file$')" 1
check_sc_line "AC6 ky selects by its guard" '^run-gates: selftests changed: ky suite runs \(ky/extra.sh moved since [0-9a-f]{8}\)$'
check_sc_line "AC6 kx is held on diff evidence" '^GATE held  kx suite  \(kit, unchanged since [0-9a-f]{8}\)$'
# 13h. PLAY-dOrderedCharter-70 S13 — the stub hidden, so the resolver raises LookupError: the slot reads
#      not-installed, and the not-reachable line follows it.
mv "$SCR/${KIT_REL%/*}/$GK/govkit.py" "$SC/govkit.py.hidden"
run_sc_bar GATE_SELFTESTS=changed
check_sc_line "S13 a govkit no resolver finds reads the slot not-installed" '^run-gates: selftests changed: slot point.flow.version · not-installed: '
check_sc_value "S13 ...and the not-reachable line follows it" "$(printf '%s\n' "$SC_OUT" | grep -A1 '^run-gates: selftests changed: slot point.flow.version · not-installed: ' | sed -n 2p | grep -c '^run-gates: selftests changed: govkit is not reachable ')" 1
rm -rf "$SC" 2>/dev/null || true

# ---- 14. THE PASS-LEG RUNNER, `pass-legs.sh`. TOOL-aNimbleMend-5 AC1 AC2 AC3 AC5 AC6 AC7 AC8 ------
#    A scratch repository carrying the runner, the declaration module and the adapter, with the
#    manifest as the kit dir's sibling: `alpha` unguarded and declared, `beta` declared and guarded
#    on `watched/`, `gamma` unguarded and NOT declared. Each row's script leaves a marker named after
#    it OUTSIDE the repository, so "ran" is read off the disk and never off the runner's output.
#    `gamma` is the liveness half: an adapter that handed the runner the whole manifest would leave
#    its marker. No policy kit sits in the fixture until arm 14j copies one in, so the switch reads
#    on under its NOTE line; the switch's `off` arm needs a policy file and is not this suite's.
#
#    WHAT THIS DOES NOT CHECK: the switch's two values (AC4), the adapter's unknown-value arm, which
#    is unreachable defence as 14j states, and the record's mode, which a Windows tree does
#    not hold. The overrun arms sleep four seconds against a fixture budget of 1 and a limit of 2,
#    figures edited into the fixture's OWN copy of the declaration module; the adapter types none.
PL=$(mktemp -d) || { echo "canary: cannot create a scratch dir for the pass-leg arms"; exit 2; }
PLR="$PL/r"; mkdir -p "$PLR/$KIT_REL" "$PLR/fx" "$PLR/watched" "$PL/marks" "$PL/ts"
#    The adapter writes each row behind the held tier's leg shim (TOOL-aNimbleMend-13), so the shim,
#    the module naming it and the module that one imports sit in the fixture kit too. Each marker
#    HOLDS what `GATE_LEGS` read when its script started, `unset` where it was not set. The shell-scan
#    module and the sibling it imports sit there too (TOOL-dEarlyRed-1): until arm 14h2 the manifest
#    holds neither scan's row and no commit touches a shell file, so each run reads it as one NOTE.
cp "$KITDIR/run-gates.sh" "$KITDIR/gate-profiles.txt" "$KITDIR/gate-fingerprint.sh" "$KITDIR/pass_legs.py" \
   "$KITDIR/pass-legs.sh" "$KITDIR/run-held-wsl.sh" "$KITDIR/held_halves.py" "$KITDIR/profile_bar.py" \
   "$KITDIR/pass_shell.py" "$KITDIR/precommit.py" "$PLR/$KIT_REL/" 2>/dev/null
printf '#!/usr/bin/env bash\necho "${GATE_LEGS:-unset}" > "%s/$1"\n[ "$1" = alpha ] && { sleep "${FX_SLEEP:-0}"; exit "${FX_RC:-0}"; }\nexit 0\n' "$PL/marks" > "$PLR/fx/mark.sh"
write_pl_legs() { # alpha's own extra fields · rows appended after gamma
  printf '[{"name": "alpha", %s"argv": ["bash", "fx/mark.sh", "alpha"]},\n {"name": "beta", "pass_leg": true, "argv": ["bash", "fx/mark.sh", "beta"], "guard": ["watched/"]},\n {"name": "gamma", "argv": ["bash", "fx/mark.sh", "gamma"]}%s]\n' "$1" "$2" > "$PLR/${PFX}gate-legs.json"
}
write_pl_figures() { # budget · limit -> the fixture's own copy of the declaration states them
  sed "s/^PASS_BUDGET_SECONDS = .*/PASS_BUDGET_SECONDS = $1/; s/^PASS_LIMIT_SECONDS = .*/PASS_LIMIT_SECONDS = $2/" \
    "$KITDIR/pass_legs.py" > "$PLR/$KIT_REL/pass_legs.py"
}
write_pl_commit() { ( cd "$PLR" && git add -A && git commit -q --allow-empty -m "$1" ) >/dev/null 2>&1; }
# `PYTHONDONTWRITEBYTECODE` is taken out of the adapter's environment (TOOL-dSteadyBar-1): this fixture
# ignores no `__pycache__/`, so the exit arms red when a program of the runner writes there, and a host
# exporting that variable would green them over a runner that does.
PL_ENV=(-u PYTHONDONTWRITEBYTECODE GATE_LEGS= GATE_REUSE= GATE_WALL= GATE_ATTRIBUTE= GATE_VERDICT_BLOCKS= GATE_INHERITED_RED_MAX_AGE=
  GATE_RUN_ID= GATE_PROFILES= GATE_DOCS_BASE= GATE_JOBS=4 GATE_PROFILE=minimal GATE_TURNSTILE_DIR="$PL/ts")
run_pl_legs() { # VAR=value… -- the adapter's arguments -> PL_OUT (stdout and stderr), PL_RC; markers cleared first
  local _pl_env=()
  while [ "$#" -gt 0 ] && [ "$1" != -- ]; do _pl_env+=("$1"); shift; done
  shift
  rm -f "$PL/marks"/* 2>/dev/null
  PL_OUT=$( cd "$PLR" && env "${PL_ENV[@]}" ${_pl_env[@]+"${_pl_env[@]}"} bash $KIT_REL/pass-legs.sh "$@" 2>&1 ); PL_RC=$?
}
read_pl_marks() { ls "$PL/marks" 2>/dev/null | tr '\n' ' '; }
read_pl_key() { awk -F'\t' -v k="$1" '$1 == k { print $2 }' "$PLR/.git/gate-pass-legs.txt" 2>/dev/null; }
read_pl_leg() { awk -F'\t' -v l="$1" '$1 == "leg" && $2 == l { print $3 }' "$PLR/.git/gate-pass-legs.txt" 2>/dev/null; }
check_pl_value() { # label · got · want -> one counted assertion
  n=$((n+1))
  [ "$2" = "$3" ] || { echo "canary: pass legs — $1: got [$2], wanted [$3]"; printf '%s\n' "$PL_OUT" | sed 's/^/    /'; fail=1; }
}
write_pl_legs '"pass_leg": true, ' ''
printf 'w\n' > "$PLR/watched/w.txt"; printf 'o\n' > "$PLR/fx/other.txt"
( cd "$PLR" && git init -q --template= -b main . && git add -A && git commit -qm base ) >/dev/null 2>&1

# 14a. AC1 — a pass that moved `watched/`: both declared rows run, the undeclared one does not.
printf 'w2\n' > "$PLR/watched/w.txt"; write_pl_commit "watched moves"
run_pl_legs -- --base HEAD~1
check_pl_value "AC1 the adapter exits with the runner's green" "$PL_RC" 0
check_pl_value "AC1 the two declared rows ran and the undeclared row did not" "$(read_pl_marks)" "alpha beta "
# 14a2. TOOL-aNimbleMend-13 AC1 — a pass leg starts with `GATE_LEGS` unset, so it reads the manifest
#      beside its kit and never the filtered list. The liveness half takes the wrap out of the
#      fixture's OWN copy of the adapter, and the same marker must then name the filtered file: a
#      marker that could only ever read `unset` would prove nothing. The adapter is uncommitted for
#      that one run, which moves no guard here, and the copy is restored before the next arm.
check_pl_value "13-AC1 a pass leg starts with GATE_LEGS unset" "$(tr -d '\r' < "$PL/marks/alpha" 2>/dev/null)" unset
sed 's/\["bash", held_halves\.SHIM, "--leg"\] + //' "$KITDIR/pass-legs.sh" > "$PLR/$KIT_REL/pass-legs.sh"
run_pl_legs -- --base HEAD~1
check_pl_value "13-AC1 ...and with the wrap taken out of the adapter it inherits the filtered list" \
  "$(tr -d '\r' < "$PL/marks/alpha" 2>/dev/null | grep -c 'gate-pass-legs\.json$')" 1
cp "$KITDIR/pass-legs.sh" "$PLR/$KIT_REL/pass-legs.sh"
run_pl_legs -- --base HEAD~1
# 14b. AC5 — the record of that run: every key, the declared count, and both legs ok.
_plk=""
for _k in run_id base head started exit verdict declared wall_s budget_s limit_s over held; do
  [ -n "$(read_pl_key "$_k")" ] || _plk="$_plk $_k"
done
check_pl_value "AC5 the record holds every key" "$_plk" ""
check_pl_value "AC5 declared counts the rows carrying the field" "$(read_pl_key declared)" 2
check_pl_value "AC5 a leg that ran green reads ok" "$(read_pl_leg alpha) $(read_pl_leg beta)" "ok ok"
check_pl_value "AC5 the record names the runner's own run directory" "$([ -f "$PLR/.git/gate-run/$(read_pl_key run_id)/verdict" ] && echo yes)" yes
# 14c. AC2 — no argument, and a base that names no commit: exit 2, the base named, nothing run.
run_pl_legs --
check_pl_value "AC2 no argument exits 2" "$PL_RC" 2
check_pl_value "AC2 ...on a usage line naming --base" "$(printf '%s\n' "$PL_OUT" | grep -c '^pass-legs: usage: .*--base <rev>')" 1
run_pl_legs -- --base no-such-rev
check_pl_value "AC2 an unresolvable base exits 2" "$PL_RC" 2
check_pl_value "AC2 ...naming the value" "$(printf '%s\n' "$PL_OUT" | grep -c "^pass-legs: --base 'no-such-rev' resolves to no commit")" 1
check_pl_value "AC2 ...and no leg ran" "$(read_pl_marks)" ""
# 14d. AC3 — a pass that moved nothing under `watched/`, with both widening flags exported by the
#      caller: the guard still decides, so `beta` is skipped and the record says not-run.
printf 'o2\n' > "$PLR/fx/other.txt"; write_pl_commit "other moves"
run_pl_legs GATE_SELFTESTS=1 GATE_FULL=1 -- --base HEAD~1
check_pl_value "AC3 the guarded row is skipped under an inherited GATE_FULL" "$(read_pl_marks)" "alpha "
check_pl_value "AC3 the skipped leg's record line reads not-run" "$(read_pl_leg beta)" not-run
# 14e. AC5 — a red declared leg: the leg line, the record's exit and the adapter's own exit all say so.
run_pl_legs FX_RC=1 -- --base HEAD~1
check_pl_value "AC5 the adapter exits with the runner's red" "$PL_RC" 1
check_pl_value "AC5 a failed leg reads fail and the record's exit reads 1" "$(read_pl_leg alpha) $(read_pl_key exit)" "fail 1"
# 14f. AC7 — a declared row the runner holds: one finding, no marker, not-run, and the exit unmoved.
write_pl_legs '"pass_leg": true, ' ',
 {"name": "delta", "pass_leg": true, "subject": "kit", "argv": ["bash", "fx/mark.sh", "delta"]}'
write_pl_commit "a declared kit-subject row"
run_pl_legs -- --base HEAD~1
check_pl_value "AC7 a held declared leg is one FINDING held line" "$(printf '%s\n' "$PL_OUT" | grep -c '^pass-legs: FINDING held: 1 declared leg(s) did not run')" 1
check_pl_value "AC7 the held row did not run" "$(read_pl_marks)" "alpha "
check_pl_value "AC7 its record line reads not-run, and the finding moved no exit" "$(read_pl_leg delta) $PL_RC" "not-run 0"
# 14g. AC8 — no row carries the field: no runner, the zero line, exit 0, and a record that says EMPTY.
printf '[{"name": "gamma", "argv": ["bash", "fx/mark.sh", "gamma"]}]\n' > "$PLR/${PFX}gate-legs.json"
write_pl_commit "no declared row"
run_pl_legs -- --base HEAD~1
check_pl_value "AC8 the zero line prints once" "$(printf '%s\n' "$PL_OUT" | grep -c '^pass-legs: 0 legs declared, nothing ran$')" 1
check_pl_value "AC8 no runner started and the exit is 0" "$(printf '%s\n' "$PL_OUT" | grep -c '^gates ') $(read_pl_marks)$PL_RC" "0 0"
check_pl_value "AC8 the record's verdict reads EMPTY" "$(read_pl_key verdict)" EMPTY
# 14h. AC6 — the wall time against the fixture's own figures: over the limit is a finding that moves
#      no exit, and the same run under a limit of 600 is a NOTE and no finding.
write_pl_legs '"pass_leg": true, ' ''; write_pl_figures 1 2; write_pl_commit "a budget of 1 and a limit of 2"
run_pl_legs FX_SLEEP=4 -- --base HEAD~1
check_pl_value "AC6 a run over the limit is one FINDING overrun line" "$(printf '%s\n' "$PL_OUT" | grep -c '^pass-legs: FINDING overrun: the run took [0-9]*s, over the 2s limit (budget 1s)$')" 1
check_pl_value "AC6 the record's over reads limit" "$(read_pl_key over)" limit
check_pl_value "AC6 the finding moved no exit" "$PL_RC" 0
write_pl_figures 1 600; write_pl_commit "a limit of 600"
run_pl_legs FX_SLEEP=4 -- --base HEAD~1
check_pl_value "AC6 inside the tolerance there is no overrun finding" "$(printf '%s\n' "$PL_OUT" | grep -c '^pass-legs: FINDING overrun')" 0
check_pl_value "AC6 ...and one NOTE line naming the budget" "$(printf '%s\n' "$PL_OUT" | grep -c '^pass-legs: NOTE the run took [0-9]*s, inside the tolerance above the 1s budget$') $(read_pl_key over)" "1 tolerance"
# 14h2. TOOL-dEarlyRed-1 — a pass growing a shell file past its shell-role row reds at the pass. The
#      fixture gains the shell-role leg's row, NOT a pass leg, the scanner beside it, and a ledger
#      holding `fx/grow.sh` at 2 and a row whose file is gone; one commit grows the file to 3. Only the
#      scan the adapter runs after its green runner can see it, so the finding, the remedy, exit 1 and
#      the record's `red` are the module's, and the gone file's untouched row is no finding of this pass. The
#      control takes the module out of the fixture kit: one NOTE, the record's `unarmed`, exit 0.
#      Without the scanner beside this kit the arm is an announced skip, counted the same.
if GL_DIR=$(resolve_kit_dir "$_rkd_py" gate-lint sh_hygiene.py "$HERE" 2>/dev/null); then
  mkdir -p "$PLR/$GL_DIR"
  cp "$ROOT/$GL_DIR/sh_hygiene.py" "$ROOT/$GL_DIR/legacy_ledger.py" "$ROOT/$GL_DIR/coverage_join.py" "$PLR/$GL_DIR/" 2>/dev/null
  printf '# ledger · shell-role · key site path · direction shrink-only · drain hunk\nfx/grow.sh\t2\t00000000\tseeded\nfx/gone.sh\t4\t00000000\tseeded\n' > "$PLR/fx/shell-role.txt"
  printf ': one\n: two\n' > "$PLR/fx/grow.sh"
  write_pl_legs '"pass_leg": true, ' ',
 {"name": "portability (shell lines only shrink)", "argv": ["python3", "{prefix}/gate-lint/sh_hygiene.py", "--shell-role", "fx/shell-role.txt", ".", ":!memory/"], "ceiling": 60}'
  write_pl_commit "the shell-role row, its scanner and its ledger"
  printf ': three\n' >> "$PLR/fx/grow.sh"; write_pl_commit "fx/grow.sh grows past its row"
  run_pl_legs -- --base HEAD~1
  check_pl_value "dEarlyRed-1 a pass growing a shell file past its row exits 1" "$PL_RC" 1
  _pl_hit=0; [[ $PL_OUT == *"pass-legs: FINDING shell: portability (shell lines only shrink): fx/grow.sh: 3 code line(s), above its row's 2 "* ]] && _pl_hit=1
  check_pl_value "dEarlyRed-1 ...on one FINDING shell line carrying the file, the measured figure and the row" "$_pl_hit" 1
  _pl_hit=0; [[ $PL_OUT == *"pass-legs: remedy: raise the row with "*"ratchet.py widen shell-role --key"* ]] && _pl_hit=1
  check_pl_value "dEarlyRed-1 ...followed by its remedy naming the ledger's widen door" "$_pl_hit" 1
  _pl_hit=0; [[ $PL_OUT == *"FINDING shell: portability (shell lines only shrink): fx/gone.sh"* ]] && _pl_hit=1
  check_pl_value "dEarlyRed-1 ...and no finding naming the untouched row whose file is gone" "$_pl_hit" 0
  check_pl_value "dEarlyRed-1 the runner itself stayed green and the record's shell reads red" "$(read_pl_key exit) $(read_pl_key shell)" "0 red"
  mv "$PLR/$KIT_REL/pass_shell.py" "$PL/pass_shell.py.hidden"
  run_pl_legs -- --base HEAD~1
  check_pl_value "dEarlyRed-1 control: no module beside the kit exits with the runner's green" "$PL_RC" 0
  _pl_hit=0; [[ $PL_OUT == *"pass-legs: NOTE shell scan unarmed — no pass_shell.py beside the kit"* && $PL_OUT != *"FINDING shell"* ]] && _pl_hit=1
  check_pl_value "dEarlyRed-1 control: ...on one NOTE and no shell finding" "$_pl_hit" 1
  check_pl_value "dEarlyRed-1 control: ...and the record's shell reads unarmed" "$(read_pl_key shell)" unarmed
  mv "$PL/pass_shell.py.hidden" "$PLR/$KIT_REL/pass_shell.py"
  # 14h2, EACH VERDICT OF THE SCAN. TOOL-dEarlyRed-13 AC9. A shrink is told to lower its row and never
  #      to widen it; a pass touching no shell file is `none`; a suite holding a forking `printf`
  #      substitution reds the spawn-idiom row, which scans the bar's own files; and
  #      four refusals each read `refused` on one line with no traceback, exit 1: a ledger the row names
  #      that is no file, a manifest beside the kit that does not parse while the adapter reads a good
  #      copy through `GATE_LEGS`, a scanner stub past its row's ceiling, and a kit copied without
  #      `precommit.py`, whose import failure read `shell red` while the codes sat on 0 to 4.
  write_pl_scan_row() { # the scanner · the shell-role row's ledger · its ceiling -> the manifest, alpha declared
    local row
    printf -v row ',\n {"name": "portability (shell lines only shrink)", "argv": ["python3", "%s", "--shell-role", "%s", ".", ":!memory/"], "ceiling": %s}' "$1" "$2" "$3"
    write_pl_legs '"pass_leg": true, ' "$row"
  }
  check_pl_refused() { # label · a fragment the refusal names -> two counted assertions
    _pl_hit=0
    [[ $PL_OUT == *"pass-legs: FINDING shell refused: "*"$2"* && $PL_OUT != *Traceback* \
       && $PL_OUT != *"pass-legs: FINDING shell refused: "*"pass-legs: FINDING shell refused: "* ]] && _pl_hit=1
    check_pl_value "dEarlyRed-13 $1 is one FINDING shell refused line naming it, with no traceback" "$_pl_hit" 1
    check_pl_value "dEarlyRed-13 ...the run exits 1 and the record's shell reads refused" "$PL_RC $(read_pl_key shell)" "1 refused"
  }
  printf ': one\n' > "$PLR/fx/grow.sh"; write_pl_commit "fx/grow.sh shrinks under its row"
  run_pl_legs -- --base HEAD~1
  _pl_hit=0; [[ $PL_OUT == *"pass-legs: FINDING shell: portability (shell lines only shrink): fx/grow.sh: count fell, 1 code line(s) under its row's 2 "* ]] && _pl_hit=1
  check_pl_value "dEarlyRed-13 a shell file shrunk under its row is one count fell finding" "$_pl_hit" 1
  _pl_tail=${PL_OUT#*count fell}; _pl_tail=${_pl_tail%%pass-legs: NOTE*}
  _pl_hit=0; [[ $_pl_tail == *"pass-legs: remedy: lower or delete the row"* && $_pl_tail != *widen* ]] && _pl_hit=1
  check_pl_value "dEarlyRed-13 ...told to lower its row, with no widen text after it" "$_pl_hit" 1
  printf 'o3\n' > "$PLR/fx/other.txt"; write_pl_commit "a non-shell file moves"
  run_pl_legs -- --base HEAD~1
  _pl_hit=0; [[ $PL_OUT == *"pass-legs: NOTE shell scan — no shell file touched since "* ]] && _pl_hit=1
  check_pl_value "dEarlyRed-13 a pass touching no shell file prints the none NOTE" "$_pl_hit" 1
  check_pl_value "dEarlyRed-13 ...exits 0 and the record's shell reads none" "$PL_RC $(read_pl_key shell)" "0 none"
  printf '# ledger · spawn-idiom-sites · key site path,class · direction shrink-only · drain hunk\n' > "$PLR/fx/spawn-sites.txt"
  printf '#!/usr/bin/env bash\nv=\044(printf %%s "$1")\necho "$v"\n' > "$PLR/fx/s.test.sh"
  write_pl_legs '"pass_leg": true, ' ',
 {"name": "shell hygiene (a fork spent on builtin work)", "argv": ["python3", "{prefix}/gate-lint/sh_hygiene.py", "--spawn-idioms", "fx/spawn-sites.txt", ".", ":!*.test.sh", ":!memory/"], "ceiling": 60}'
  write_pl_commit "a suite holding a forking printf substitution, and the spawn-idiom row"
  run_pl_legs -- --base HEAD~1
  _pl_hit=0; [[ $PL_OUT == *"pass-legs: FINDING shell: shell hygiene (a fork spent on builtin work): fx/s.test.sh: 1 "*"printf-subst"* ]] && _pl_hit=1
  check_pl_value "dEarlyRed-13 a suite's forking printf substitution is one spawn-idiom finding" "$_pl_hit" 1
  check_pl_value "dEarlyRed-13 ...the run exits 1 and the record's shell reads red" "$PL_RC $(read_pl_key shell)" "1 red"
  # 14h2, THE BAR'S OWN FILES. TOOL-aLeashedReaper-2 AC1 AC2 AC4. A touched file takes a function from a library
  #      this pass did not touch, and holds one more fork of it than its row; then the row is right and the
  #      ledger holds a line that does not parse. Red when the touched paths are appended to the scan again,
  #      which cannot see the function, and when the NOTE is cut, which drops the broken line unsaid.
  printf 'take_x() {\n  printf x\n}\n' > "$PLR/fx/takes.sh"
  printf '#!/usr/bin/env bash\n. fx/takes.sh\na=\044(take_x)\n' > "$PLR/fx/s.sh"
  printf 'fx/s.sh\tpure-fn-subst\t1\t00000000\tseeded\n' >> "$PLR/fx/spawn-sites.txt"
  write_pl_commit "a file taking a function from a library, at its row"
  printf 'b=\044(take_x)\n' >> "$PLR/fx/s.sh"; write_pl_commit "fx/s.sh takes it once more"
  run_pl_legs -- --base HEAD~1
  _pl_hit=0; [[ $PL_OUT == *"pass-legs: FINDING shell: shell hygiene (a fork spent on builtin work): fx/s.sh: the registry declares 1 "*"the scan measures 2 "*"pass-legs: remedy: raise the row with "*"ratchet.py widen spawn-idiom-sites"* ]] && _pl_hit=1
  check_pl_value "aLR2 AC2 a site calling an untouched library's function is counted, with the widen remedy" "$_pl_hit" 1
  check_pl_value "aLR2 AC2 ...the run exits 1 and the record's shell reads red" "$PL_RC $(read_pl_key shell)" "1 red"
  printf '# ledger · spawn-idiom-sites · key site path,class · direction shrink-only · drain hunk\nfx/s.sh\tpure-fn-subst\t2\t00000000\tseeded\nnot a row\n' > "$PLR/fx/spawn-sites.txt"
  printf ': more\n' >> "$PLR/fx/s.sh"; write_pl_commit "the row is right, and another line of the ledger does not parse"
  run_pl_legs -- --base HEAD~1
  _pl_hit=0; [[ $PL_OUT == *"pass-legs: NOTE shell scan — shell hygiene (a fork spent on builtin work): "*" finding(s) name no touched file, and the bar reds on them; the first: line 3: "*"not a row"* ]] && _pl_hit=1
  check_pl_value "aLR2 AC4 a ledger line that does not parse is quoted in the one NOTE" "$_pl_hit" 1
  check_pl_value "aLR2 AC4 ...the run exits 0 and the record's shell reads clean" "$PL_RC $(read_pl_key shell)" "0 clean"
  #      AC3, a WHOLE path anywhere in the line, over a stub scanner. Red when a finding must open with the touched
  #      path, and when any text holding it counts.
  mkdir -p "$PLR/fx/stub"; printf 'print("sh-hygiene: 2 finding(s).\\n  other.sh: names fx/s.sh later\\n  x/fx/s.sh: longer")\nraise SystemExit(1)\n' > "$PLR/fx/stub/sh_hygiene.py"
  write_pl_scan_row fx/stub/sh_hygiene.py fx/shell-role.txt 60
  printf ': again\n' >> "$PLR/fx/s.sh"; write_pl_commit "a stub scanner names fx/s.sh later in a line, and inside a longer path"
  run_pl_legs -- --base HEAD~1
  _pl_hit=0; [[ $PL_OUT == *"FINDING shell: portability (shell lines only shrink): other.sh: names fx/s.sh later"* ]] && _pl_hit=1
  check_pl_value "aLR2 AC3 a finding that names a touched path later in its line is the one kept" "$_pl_hit $(grep -c 'FINDING shell' <<<"$PL_OUT")" "1 1"
  _pl_hit=0; [[ $PL_OUT == *"NOTE shell scan"*": 1 finding(s) name no touched file, and the bar reds on them; the first: x/fx/s.sh: longer"* ]] && _pl_hit=1
  check_pl_value "aLR2 AC3 ...and one that holds it inside a longer path is only in the NOTE" "$_pl_hit" 1
  write_pl_scan_row "{prefix}/gate-lint/sh_hygiene.py" fx/no-ledger.txt 60
  printf ': two\n' >> "$PLR/fx/grow.sh"; write_pl_commit "the shell-role row names no ledger"
  run_pl_legs -- --base HEAD~1
  check_pl_refused "a shell-role row whose ledger names no file" "no ledger at"
  write_pl_scan_row "{prefix}/gate-lint/sh_hygiene.py" fx/shell-role.txt 60
  printf ': three\n' >> "$PLR/fx/grow.sh"; write_pl_commit "the shell-role row's ledger restored"
  cp "$PLR/${PFX}gate-legs.json" "$PLR/.git/legs.ok"; printf '[{' > "$PLR/${PFX}gate-legs.json"
  run_pl_legs GATE_LEGS=.git/legs.ok -- --base HEAD~1
  check_pl_refused "a manifest beside the kit that does not parse" "does not read as JSON"
  cp "$PLR/.git/legs.ok" "$PLR/${PFX}gate-legs.json"
  mkdir -p "$PLR/fx/stub"; printf 'import time\ntime.sleep(5)\n' > "$PLR/fx/stub/sh_hygiene.py"
  write_pl_scan_row fx/stub/sh_hygiene.py fx/shell-role.txt 1
  printf ': four\n' >> "$PLR/fx/grow.sh"; write_pl_commit "the shell-role row's scanner a stub past its ceiling"
  run_pl_legs -- --base HEAD~1
  check_pl_refused "a scan past its row's ceiling" "ran past its ceiling of 1s"
  mv "$PLR/$KIT_REL/precommit.py" "$PL/precommit.py.hidden"
  run_pl_legs -- --base HEAD~1
  check_pl_refused "a kit copied without precommit.py" "No module named"
  mv "$PL/precommit.py.hidden" "$PLR/$KIT_REL/precommit.py"
  rm -rf "$PLR/$GL_DIR" "$PLR/fx/grow.sh" "$PLR/fx/shell-role.txt" "$PLR/fx/spawn-sites.txt" "$PLR/fx/s.test.sh" "$PLR/fx/stub" "$PLR/fx/s.sh" "$PLR/fx/takes.sh"
  write_pl_legs '"pass_leg": true, ' ''; write_pl_commit "the shell-role row, its scanner and its ledger gone"
elif git -C "$ROOT" ls-files --error-unmatch -- ':(glob)**/sh_hygiene.py' >/dev/null 2>&1; then
  # TOOL-dEarlyRed-13 AC10: a skip is honest only where the layout lacks the kit. Here the source
  # repository tracks the scanner and the resolution still missed it, so the skip would count arms
  # that never ran toward the floor: that is a failure, and it adds no count.
  echo "canary: 14h2 FAILED — the gate-lint kit is tracked here and resolve_kit_dir did not find it"; fail=1
else
  echo "canary: 14h2 SKIPPED — the gate-lint kit's sh_hygiene.py does not resolve beside this kit, so the pass's shell scan was not run"
  n=$((n+28))
fi
# 14h3. TOOL-aCountedHours-37 AC1 AC2 AC3 AC4 AC5 AC6 — `--at`, a finished commit checked in a copy of its own.
#      One declared leg, `kappa`, whose verdict is the tracked file `fx/verdict` of the tree it runs in. It leaves
#      its process id as its marker, writes a red into the file FX_TURN names, sleeps, and only then reads its own
#      file. FX_TURN names the CALLER'S file, so a child started in the calling tree reads that red. Each ledger
#      read is of the caller's ledger. The kill arms wait for the marker, so a leg is running when the signal
#      lands. WHAT THIS DOES NOT CHECK: `readOpenReds`, which reads the row this arm reads and is the hooks kit's;
#      and a live process of another shell install, whose copy the owner arms stand in for with a line of their own.
cp "$KITDIR/lib-attribute.sh" "$PLR/$KIT_REL/" 2>/dev/null
printf '#!/usr/bin/env bash\necho $$ > "%s/kappa"\n[ -z "${FX_TURN:-}" ] || echo 1 > "$FX_TURN"\nsleep "${FX_SLEEP:-0}"\nread -r v < fx/verdict\nexit "$v"\n' "$PL/marks" > "$PLR/fx/at.sh"
write_pl_verdict() { printf '%s\n' "$1" > "$PLR/fx/verdict"; write_pl_commit "the verdict reads $1"; PL_SHA=$(git -C "$PLR" rev-parse HEAD); }
read_pl_row() { awk -F'\t' '$1 == "kappa" { print $3, $9 }' "$PLR/.git/gate-ledger.tsv" 2>/dev/null; }
read_pl_copies() { git -C "$PLR" worktree list | grep -c 'gate-pass\.'; }
run_pl_killed() { # signal · seconds the leg sleeps -> PL_RC, PL_PID, PL_LEG (the leg's own process id)
  local _i
  rm -f "$PL/marks"/* 2>/dev/null
  ( cd "$PLR" && exec env "${PL_ENV[@]}" FX_SLEEP="$2" bash $KIT_REL/pass-legs.sh --base HEAD~1 --at HEAD ) > "$PL/at.out" 2>&1 &
  PL_PID=$!; PL_LEG=""
  for ((_i = 0; _i < 300; _i++)); do [ -s "$PL/marks/kappa" ] && break; sleep 0.2; done
  read -r PL_LEG < "$PL/marks/kappa"
  kill -"$1" "$PL_PID"; wait "$PL_PID" 2>/dev/null; PL_RC=$?
  PL_OUT=$(<"$PL/at.out")
}
printf '[{"name": "kappa", "pass_leg": true, "argv": ["bash", "fx/at.sh"]}]\n' > "$PLR/${PFX}gate-legs.json"
write_pl_verdict 0
run_pl_legs FX_TURN="$PLR/fx/verdict" -- --base HEAD~1 --at HEAD
check_pl_value "CH37 AC1 a caller's tree turned red under the leg leaves the verdict green" "$PL_RC $(read_pl_leg kappa)" "0 ok"
check_pl_value "CH37 AC1 ...where the leg did turn it red" "$(<"$PLR/fx/verdict")" 1
check_pl_value "CH37 AC1 ...and the record's head is the checked commit" "$(read_pl_key head)" "$PL_SHA"
check_pl_value "CH37 AC4 no copy is left after a green" "$(read_pl_copies)" 0
git -C "$PLR" checkout -q -- fx/verdict
write_pl_verdict 1; _pl_red=$PL_SHA
run_pl_legs -- --base HEAD~1 --at HEAD
check_pl_value "CH37 AC2 a planted red exits 1 and its row is in the caller's ledger" "$PL_RC $(read_pl_row)" "1 fail $_pl_red"
check_pl_value "CH37 AC2 ...and so is the run directory its record names" "$([ -f "$PLR/.git/gate-run/$(read_pl_key run_id)/verdict" ] && echo yes)" yes
check_pl_value "CH37 AC4 no copy is left after a red" "$(read_pl_copies)" 0
( cd "$PLR" && git checkout -q -b pl-other HEAD~1 && git commit -q --allow-empty -m other && git checkout -q main ) >/dev/null 2>&1
run_pl_legs -- --base HEAD~1 --at pl-other
check_pl_value "CH37 AC3 a green of a branch without the red closes nothing" "$PL_RC $(read_pl_row)" "0 fail $_pl_red"
write_pl_verdict 0
run_pl_legs -- --base HEAD~1 --at HEAD
check_pl_value "CH37 AC3 a green at the fix closes the red" "$PL_RC $(read_pl_row)" "0 ok $PL_SHA"
#      Checks run in the background, so an older one can return last. Red with the red branch's `take = True`.
run_pl_legs -- --base "$_pl_red~1" --at "$_pl_red"
check_pl_value "CH37 AC3 a late red of the older commit leaves the newer green" "$PL_RC $(read_pl_row)" "1 ok $PL_SHA"
for _k in "--base HEAD~1 --at no-such-rev" "--base HEAD~1 --at -x" "--base HEAD~1 --at" "--at HEAD --base HEAD~1"; do
  run_pl_legs -- $_k
  check_pl_value "CH37 AC6 '$_k' exits 2 with no leg run and no copy left" "$PL_RC $(read_pl_marks)$(read_pl_copies)" "2 0"
done
run_pl_legs -- --base HEAD~1 --at ""
check_pl_value "CH37 AC6 an empty --at exits 2 with no leg run and no copy left" "$PL_RC $(read_pl_marks)$(read_pl_copies)" "2 0"
( cd "$PLR" && git checkout -q -b pl-bare && git rm -q --cached "$KIT_REL/pass-legs.sh" && git commit -qm bare && git checkout -qf main ) >/dev/null 2>&1
run_pl_legs -- --base HEAD~1 --at pl-bare
check_pl_value "CH37 AC6 a commit that holds no pass-legs.sh is refused" "$PL_RC $(read_pl_marks)$(read_pl_copies)" "2 0"
run_pl_killed TERM 60
check_pl_value "CH37 AC4 a TERM under a running leg exits 143 and leaves no copy" "$PL_RC $(read_pl_copies)" "143 0"
check_pl_value "CH37 AC4 ...and no leg" "${PL_LEG:+seen} $(kill -0 "${PL_LEG:-$$}" 2>/dev/null && echo alive)" "seen "
#      The killed run's own child goes on, so the next run waits for the record that child writes last.
run_pl_killed KILL 2
check_pl_value "CH37 AC4 a KILL leaves its copy" "$PL_RC $(read_pl_copies)" "137 1"
for ((_k = 0; _k < 300; _k++)); do [ -s "$PLR/.git/worktrees/gate-pass.$PL_PID/gate-pass-legs.txt" ] && break; sleep 0.2; done
sleep 1
#      `kill -0` fails for that dead process as it does for a live one of another shell install, container or
#      user, so only the owner line tells them apart. A copy with another's line, or with none, stays and is named.
_pl_own="$PLR/.git/worktrees/gate-pass.$PL_PID/gate-owner"; _pl_line=""
{ IFS= read -r _pl_line < "$_pl_own"; } 2>/dev/null
#      What that line is made of, each field read here and not from the script: two shell installs on one machine
#      differ in the mount alone, and two users in the id. A host with no /proc/mounts has no mount to compare.
_pl_want=""
[ ! -r /proc/mounts ] || while IFS= read -r _pl_want; do [[ $_pl_want != *" / "* ]] || break; done < /proc/mounts
check_pl_value "CH37 M5 the owner line holds the host, the system, the user and the root mount" "$_pl_line" "$HOSTNAME $OSTYPE $EUID $_pl_want"
#      The first of the three leaves the killed run's copy untouched, and starts the next run under another host name.
for _k in "another host's owner" "another owner" "no owner"; do
  _pl_host=$HOSTNAME
  case "$_k" in
    "another host's owner") _pl_host=elsewhere ;;
    "another owner") printf '%s\n' "x$_pl_line" > "$_pl_own" ;;
    *) rm -f "$_pl_own" ;;
  esac
  run_pl_legs HOSTNAME="$_pl_host" -- --base HEAD~1 --at HEAD
  _pl_hit=0; [[ $PL_OUT == *"pass-legs: NOTE the copy at "*"/gate-pass.$PL_PID is kept: "* ]] && _pl_hit=1
  check_pl_value "CH37 M1 a copy with $_k line is kept and named" "$PL_RC $(read_pl_copies) $_pl_hit" "0 1 1"
done
printf '%s\n' "$_pl_line" > "$_pl_own"
run_pl_legs -- --base HEAD~1 --at HEAD
check_pl_value "CH37 AC4 ...which the next run removes" "$PL_RC $(read_pl_copies)" "0 0"
#      The other half of the sweep: a copy with the run's own owner line whose process lives, here this suite's.
#      It stays with no NOTE, which is how the process id and not the owner line is seen to have kept it.
git -C "$PLR" worktree add -q --detach ".git/gate-pass.$$" >/dev/null 2>&1
printf '%s\n' "$_pl_line" > "$PLR/.git/worktrees/gate-pass.$$/gate-owner"
run_pl_legs -- --base HEAD~1 --at HEAD
_pl_hit=0; [[ $PL_OUT == *"/gate-pass.$$ is kept: "* ]] && _pl_hit=1
check_pl_value "CH37 M5 a copy of our own whose process lives is kept" "$PL_RC $(read_pl_copies) $_pl_hit" "0 1 0"
git -C "$PLR" worktree remove --force ".git/gate-pass.$$" >/dev/null 2>&1
#      Two shell installs can hand out one process id. `exec` keeps the id, so the copy planted under it is
#      in the run's own place, and the run neither removes it nor lets its trap do so.
PL_OUT=$( cd "$PLR" && env "${PL_ENV[@]}" bash -c 'git worktree add -q --detach ".git/gate-pass.$$" && exec bash "$0" --base HEAD~1 --at HEAD' "$KIT_REL/pass-legs.sh" 2>&1 ); PL_RC=$?
check_pl_value "CH37 M1 another's copy under this run's own process id is refused and left" "$PL_RC $(read_pl_copies)" "2 1"
for _k in "$PLR"/.git/gate-pass.*; do git -C "$PLR" worktree remove --force "$_k" >/dev/null 2>&1; done
# 14h4. TOOL-aLeashedReaper-1 AC7 AC8 — A RUN THAT STARTS NO LEG SAYS SO. The fixture's runner is a stub that waits on
#      a sleeping child and writes no start record, and the fixture's own declaration sets the start limit to
#      3 s. A sleeper this suite started outlives that end, and a stub that writes a start record in time outlives
#      the limit. Then two runs that end with no leg started keep their own code: a stub that exits 5, and the REAL
#      runner over one leg its guard skips. Between them, under the shipped limit, the first stub again: TERM to
#      the wrapper ends it within its grace. Red when the watch is cut, when it takes no `*.start` file for a leg,
#      when the end reaches past the runner's tree, and when the trap waits for the stub's child.
#      Last, the end alone, cut from the script with a grace of 3 s, over a runner that exits on TERM beside a child
#      whose KILL does nothing: a runner that has ended, before the end, inside it or at a second entry, gets no
#      signal, since its pid can name another process by then. Red with any one of the three job checks cut.
#      A live runner gets its TERM though the git dir is gone: red when the job check asks a file. And the watch loop,
#      cut too, over a runner that is alive as the watch asks and has ended as the end does: its own code stands. Red
#      with the `|| break` cut, with the end's 1 made 0, and with the watch back on `kill -0`.
write_pl_legs '"pass_leg": true, ' ''
sed 's/^PASS_START_LIMIT_SECONDS = .*/PASS_START_LIMIT_SECONDS = 3/' "$KITDIR/pass_legs.py" > "$PLR/$KIT_REL/pass_legs.py"
printf '#!/usr/bin/env bash\ntrap "exit 143" TERM\n( echo "$$ $BASHPID" > "%s/stub"; exec sleep 60 )\n' "$PL" > "$PLR/$KIT_REL/run-gates.sh"
write_pl_commit "a runner that starts no leg"
cp "$PLR/$KIT_REL/run-gates.sh" "$PL/stub.sh"; sleep 300 & _pl_by=$!
run_pl_legs -- --base HEAD~1
check_pl_value "aLR1 AC7 a process beside the ended run is alive" "$(kill -0 "$_pl_by" 2>/dev/null && echo alive)" alive
kill -9 "$_pl_by" 2>/dev/null; wait "$_pl_by" 2>/dev/null
_pl_hit=0; [[ $PL_OUT == *"pass-legs: FINDING no leg started: "*"s passed and the runner waits on sleep (pid "* ]] && _pl_hit=1
check_pl_value "aLR1 AC7 a run that starts no leg is one finding naming the process it waits on" "$_pl_hit" 1
check_pl_value "aLR1 AC7 ...it exits 1 and its record reads NOT-STARTED" "$PL_RC $(read_pl_key verdict)" "1 NOT-STARTED"
_pl_hit=""; read -r _pl_run _pl_kid < "$PL/stub"
for _k in "$_pl_run" "$_pl_kid"; do kill -0 "$_k" 2>/dev/null && { _pl_hit="$_pl_hit $_k"; kill -9 "$_k"; }; done
check_pl_value "aLR1 AC7 ...and neither the runner nor its child is left" "${_pl_kid:+seen}$_pl_hit" seen
printf '#!/usr/bin/env bash\nexit 5\n' > "$PLR/$KIT_REL/run-gates.sh"
run_pl_legs -- --base HEAD~1
check_pl_value "aLR1 AC8 a runner that ends by itself with no leg started keeps its code and verdict" "$PL_RC $(read_pl_key verdict)" "5 NO-VERDICT"
printf '#!/usr/bin/env bash\nd=.git/gate-run/$GATE_RUN_ID; mkdir -p "$d"; sleep 1; : > "$d/0.start"; sleep 5; exit 6\n' > "$PLR/$KIT_REL/run-gates.sh"
run_pl_legs -- --base HEAD~1
check_pl_value "aLR1 AC8 a run whose leg started in time runs on past the limit" "$PL_RC $(grep -c 'FINDING no leg started' <<<"$PL_OUT")" "6 0"
cp "$KITDIR/pass_legs.py" "$PLR/$KIT_REL/pass_legs.py"; cp "$PL/stub.sh" "$PLR/$KIT_REL/run-gates.sh"; rm -f "$PL/stub"
( cd "$PLR" && exec env "${PL_ENV[@]}" bash $KIT_REL/pass-legs.sh --base HEAD~1 ) > "$PL/term.out" 2>&1 & PL_PID=$!
for ((_i = 0; _i < 300; _i++)); do [ -s "$PL/stub" ] && break; sleep 0.2; done
_i=$SECONDS; kill -TERM "$PL_PID"; wait "$PL_PID"; PL_RC=$?; _i=$((SECONDS - _i)); PL_OUT=$(<"$PL/term.out")
check_pl_value "aLR1 AC8 TERM to a wrapper whose runner waits on a long child exits 143 inside the grace" "$PL_RC $((_i < 20))" "143 1"
_pl_hit=""; read -r _pl_run _pl_kid < "$PL/stub"
for _k in "$_pl_run" "$_pl_kid"; do kill -0 "$_k" 2>/dev/null && { _pl_hit="$_pl_hit $_k"; kill -9 "$_k"; }; done
check_pl_value "aLR1 AC8 ...and neither the runner nor its child is left" "${_pl_kid:+seen}$_pl_hit" seen
awk '/^(check_runner_job|remove_runner_tree)\(\) \{/,/^}/' "$KITDIR/pass-legs.sh" \
  | sed 's/SECONDS + 10/SECONDS + 3/; s/kill -/run_signal -/g; s/|| echo "pass-legs: FINDING/|| print_finding "pass-legs: FINDING/' > "$PL/tree.sh"
printf 'trap "exit 143" TERM\nsleep 60 &\necho "$!" > "$1"; wait\n' > "$PL/held.sh"
( . "$PL/tree.sh"; PL_GD=$PL
  # Each signal to the runner is printed, and only the first is sent: by the next one its pid may be another's.
  run_signal() {
    case "$1 $2" in
      -0*) kill "$@" ;;
      *" $_pl_held") ;;
      *" $PL_RUNNER") echo "sent $1"; [ -n "$_pl_over" ] || { _pl_over=1; kill "$@"; } ;;
      *) kill "$@" ;;
    esac
  }
  # The free runner ends as its finding is printed, after its tree was listed and before the TERM.
  print_finding() { echo "$@"; [ -n "$_pl_held" ] || { _pl_over=1; kill -9 "$PL_RUNNER"; wait "$PL_RUNNER"; }; }
  for _k in held free lost; do
    bash "$PL/held.sh" "$PL/$_k.kid" & PL_RUNNER=$!; _pl_over=""; _pl_held=""
    for ((_i = 0; _i < 100; _i++)); do [ -s "$PL/$_k.kid" ] && break; sleep 0.1; done
    if [ "$_k" = held ]; then
      read -r _pl_held < "$PL/held.kid"
      remove_runner_tree > "$PL/end.1"; remove_runner_tree 3 > "$PL/end.2"; echo "rc $?" >> "$PL/end.2"
      kill -9 "$_pl_held"
    elif [ "$_k" = free ]; then
      remove_runner_tree 3 > "$PL/end.3"
    else
      PL_GD=$PL/none; remove_runner_tree > "$PL/end.4"
    fi
  done ) 2>/dev/null
sed -n '/^  PL_RUNNER=\$!/,/^  \[ -n "\$PL_VERDICT" \]/p' "$KITDIR/pass-legs.sh" > "$PL/watch.sh"
( . "$PL/tree.sh"; run_signal() { kill "$@"; }; print_finding() { echo "$@"; }
  _pl_over=""; check_runner_job() { [ -z "$_pl_over" ] || return 1; _pl_over=1; }
  PL_GD=$PL; PL_RUN=none; PL_START=0; PL_VERDICT=""; PL_RC=-; _pl_t0=$SECONDS
  bash -c 'sleep 2; exit 5' &
  . "$PL/watch.sh"; echo "$PL_RC ${PL_VERDICT:-own}" ) > "$PL/end.5" 2>/dev/null
PL_OUT=$(<"$PL/end.1"); read -r _pl_kid < "$PL/held.kid"
check_pl_value "aLR1 H1 a runner that ended on its TERM gets no KILL, though a child of it is left" "$PL_OUT" \
  "sent -TERM"$'\n'"pass-legs: NOTE still running after the run was ended: $_pl_kid"
PL_OUT=$(<"$PL/end.2")
check_pl_value "aLR1 H1 a second end of a runner that is gone sends nothing, names nothing and says so by its code" "$PL_OUT" "rc 1"
PL_OUT=$(<"$PL/end.3"); _pl_hit=0; [[ $PL_OUT == "pass-legs: FINDING no leg started: 3s passed and "*", so the run was ended" ]] && _pl_hit=1
check_pl_value "aLR1 H1 a runner that ends while its tree is listed gets no TERM" "$_pl_hit" 1
PL_OUT=$(<"$PL/end.4")
check_pl_value "aLR1 M1 a live runner gets its TERM though the git dir is gone" "$PL_OUT" "sent -TERM"
PL_OUT=$(<"$PL/end.5")
check_pl_value "aLR1 M2 a runner that ends by itself right at the limit keeps its own code" "$PL_OUT" "5 own"
cp "$KITDIR/run-gates.sh" "$PLR/$KIT_REL/run-gates.sh"
write_pl_legs '' ''; write_pl_commit "only the guarded row is declared"; printf 'o4\n' > "$PLR/fx/other.txt"; write_pl_commit "nothing watched moves"
run_pl_legs -- --base HEAD~1
_pl_hit=0; [[ $PL_OUT == *"FINDING no leg started"* ]] && _pl_hit=1
check_pl_value "aLR1 AC8 a run whose every leg is skipped is not failed" "$PL_RC $(read_pl_leg beta) $_pl_hit" "0 not-run 0"
# 14i. TOOL-aNimbleMend-15 S6 S10 — the adapter THROUGH the runner's freshness preflight. Every arm
#      above runs with no `regen.py` beside the runner, so its preflight prints `NOT checked`. Here the
#      fixture kit gains `regen.py` and the kit's own descriptor, whose staged row runs
#      `pass_legs.py --check` behind the leg shim, and a red row and a cost row for `alpha` and `beta`,
#      so the RULE selects the two rows that carry the field. The runner is started with `GATE_LEGS`
#      naming the filtered list, and the check must still grade the manifest beside the kit: a
#      `"pass_leg": false` typed on `gamma` is a field the rule does not give it, and it is absent
#      from the filtered list, which keeps only a row whose field is true. So the refusal is red when
#      the shim is taken out of the fixture's descriptor: the check then reads the filtered list and
#      finds nothing. The fixture's module is the kit's own again, with 14h's figures gone.
cp "$KITDIR/regen.py" "$KITDIR/kit.toml" "$KITDIR/pass_legs.py" "$PLR/$KIT_REL/" 2>/dev/null
printf '# window\t1\t-\t-\tf\t2026-11-12\nalpha\t1\t-\nbeta\t1\t-\n' > "$PLR/$KIT_REL/pass-leg-evidence.txt"
printf 'alpha\t1.0\t1\tf\t2026-11-12\trunner\nbeta\t1.0\t1\tf\t2026-11-12\trunner\n' > "$PLR/$KIT_REL/ceiling-evidence.txt"
write_pl_legs '"pass_leg": true, ' ''; write_pl_commit "the descriptor, the regen verb and the rule's evidence"
run_pl_legs -- --base HEAD~1
check_pl_value "S10 a pass-leg run whose preflight ran exits 0" "$PL_RC" 0
check_pl_value "S10 ...with no NOT checked line" "$(printf '%s\n' "$PL_OUT" | grep -c 'generated outputs NOT checked')" 0
check_pl_value "S10 ...and the preflight proved the staged row fresh" "$(printf '%s\n' "$PL_OUT" | grep -c '^regen: fresh · stage 2 · .* · the pass_leg field of the leg manifest')" 1
sed 's/{"name": "gamma", /&"pass_leg": false, /' "$PLR/${PFX}gate-legs.json" > "$PL/legs.typed" && cp "$PL/legs.typed" "$PLR/${PFX}gate-legs.json"
write_pl_commit "a pass_leg typed on gamma"
run_pl_legs -- --base HEAD~1
check_pl_value "S6 a pass_leg typed on a row of the manifest refuses the pass-leg run at the preflight" "$PL_RC" 2
check_pl_value "S6 ...on the check's own line naming the row, under the runner's refusal" \
  "$(printf '%s\n' "$PL_OUT" | grep -c 'pass-legs: `gamma` carries a pass_leg field the rule does not give it') $(printf '%s\n' "$PL_OUT" | grep -c '^run-gates: REFUSED')" "1 1"
check_pl_value "S6 ...and no leg ran" "$(read_pl_marks)" ""
write_pl_legs '"pass_leg": true, ' ''; write_pl_commit "the typed field gone"
# 14j. TOOL-aNimbleMend-15 S11 — a REFUSED key read runs nothing and exits 0. The policy kit is copied
#      beside the fixture kit, untracked, at its resolved name, and `GOV_DEFAULT_BRANCH` names no
#      branch, so the kit's reader refuses on its own stderr line. The run record of the arm above
#      must stand byte for byte. Without that kit the arm is an announced skip, counted the same.
#      WHAT THIS DOES NOT CHECK: the unknown-value arm of the adapter, `pass.fast-legs answered …`,
#      which is unreachable defence: the reader refuses a value that is neither on nor off before
#      the adapter sees one, so no fixture reaches it through the policy file.
if POL_DIR=$(resolve_kit_dir "$_rkd_py" policy policy.py "$HERE" 2>/dev/null); then
  run_pl_legs -- --base HEAD~1
  _pl_rec=$(cksum < "$PLR/.git/gate-pass-legs.txt" 2>/dev/null)
  cp -r "$ROOT/$POL_DIR" "$PLR/${KIT_REL%/*}/${POL_DIR##*/}" 2>/dev/null
  run_pl_legs GOV_DEFAULT_BRANCH=no-such-branch -- --base HEAD~1
  check_pl_value "S11 a refused key read exits 0" "$PL_RC" 0
  check_pl_value "S11 ...under the reader's own line, with no NOTE that the kit is absent" \
    "$(printf '%s\n' "$PL_OUT" | grep -c '^policy: refused · .* names no commit in this repository') $(printf '%s\n' "$PL_OUT" | grep -c '^pass-legs: NOTE')" "1 0"
  check_pl_value "S11 ...with no leg run and the run record unmoved" "$(read_pl_marks)$([ "$(cksum < "$PLR/.git/gate-pass-legs.txt" 2>/dev/null)" = "$_pl_rec" ] && echo same)" same
  run_pl_legs GOV_DEFAULT_BRANCH=no-such-branch -- --base HEAD~1 --at HEAD
  check_pl_value "CH37 AC6 ...and with --at the key is asked before any copy is made" "$PL_RC $(read_pl_copies) $(grep -c '^pass-legs: ' <<< "$PL_OUT")" "0 0 0"
else
  echo "canary: 14j SKIPPED — no policy kit resolves beside this kit, so the adapter's refused key read was not run"
  n=$((n+4))
fi
rm -rf "$PL" 2>/dev/null || true

# ---- 15. THE SCOPE PASS. TOOL-aLoweredFloor-6 AC7 ---------------------------------------------------
#    A scratch repository carrying the runner and the proof module's siblings, with the manifest as
#    the kit dir's sibling: `kid` carries `scope_of` naming `big`, and `big` is guarded on `watched/`
#    and on `bad/`, which it reads. A guarded leg's key covers its guard, its row and its entry script
#    alone (TOOL-aLoweredFloor-3), so a guard without `bad/` keyed 15b's red tree as 15a's green one:
#    the cache disagreed, quarantined `big`'s row, and 15f's second bar could not reuse it.
#    `big` prints one `ROW <name>` per file under `bad/` and reds when it printed any; `kid` does the
#    same for `bad/one` alone and leaves a marker OUTSIDE the repository, so "executed" is read off
#    the disk. The pair is proven by the verb itself, in the fixture, and the proof row committed.
#    Six states: both due, a planted violation, a stale proof, and the parent guard-skipped, held by
#    a selection in both modes, and reused. `run_hv_bar`, `check_hv_line` and `check_hv_value` are
#    arm 9's, so a failure here prints under their `honest verdicts` prefix with this arm's label.
#
#    WHAT THIS DOES NOT CHECK: the three real pairs, which the proving verb decides; a parent the
#    docs mode skipped or the opt-in refused, which reach the pass as the same `.rc` file a guard
#    skip writes; and a form of a form, which no manifest declares.
SO=$(mktemp -d) || { echo "canary: cannot create a scratch dir for the scope arm"; exit 2; }
SOR="$SO/r"; mkdir -p "$SO/marks"
build_hv_repo "$SOR"
cp "$KITDIR/pass_legs.py" "$KITDIR/held_halves.py" "$KITDIR/measure_legs.py" "$KITDIR/profile_bar.py" "$KITDIR/regen.py" "$SOR/$KIT_REL/" 2>/dev/null
mkdir -p "$SOR/watched"; printf 'w\n' > "$SOR/watched/w.txt"
#    The proving verb run below imports its siblings, and the bytecode it writes beside them must not
#    dirty the tree arm 15a needs clean for the stamp.
printf '__pycache__/\n' > "$SOR/.gitignore"
printf '#!/usr/bin/env bash\nrc=0\nfor f in bad/*; do [ -e "$f" ] && { echo "ROW ${f##*/}"; rc=1; }; done\nexit $rc\n' > "$SOR/fx/big.sh"
printf '#!/usr/bin/env bash\n[ -d "%s" ] && echo ran > "%s/kid"\n[ -e bad/one ] && { echo "ROW one"; exit 1; }\nexit 0\n' "$SO/marks" "$SO/marks" > "$SOR/fx/kid.sh"
SOM="$SOR/${PFX}gate-legs.json"
printf '[{"name": "kid", "argv": ["bash", "fx/kid.sh"], "scope_of": "big", "ceiling": 60},\n {"name": "big", "argv": ["bash", "fx/big.sh"], "guard": ["watched/", "bad/"], "ceiling": 60}]\n' > "$SOM"
printf '{"kid": {"rows": "^ROW ", "cases": [{"name": "two-bad", "subject": "case", "plant": {"bad/one": "x\\n", "bad/two": "x\\n"}, "expect": ["ROW one"]}]}}\n' > "$SOR/$KIT_REL/scope-cases.json"
write_so_commit() { ( cd "$SOR" && git add -A && git commit -q --allow-empty -m "$1" ) >/dev/null 2>&1; }
write_so_commit "the stub pair"
_so_prove=$( cd "$SOR" && env -u GATE_LEGS GOV_NODE=f "$PYBIN" $KIT_REL/pass_legs.py --scope-prove kid 2>&1 )
write_so_commit "the proof row"
_so_n=0; _so_r=$'\n'"$_so_prove"; _so_k=$'\n''scope-prove: PROVEN kid under big '; while [[ $_so_r == *"$_so_k"* ]]; do _so_r=${_so_r#*"$_so_k"}; _so_n=$((_so_n+1)); done
check_hv_value "scope: the fixture's pair is proven by the verb, so the arms below are not vacuous" "$_so_n" 1
# 15a. Both due on a clean full bar: the child is skipped under its own tail, counted apart from the
#      skips, never executed, and the full green is still stamped.
rm -f "$SO/marks"/*; run_hv_bar "$SOR" "$SOM" GATE_FULL=1
check_hv_line "scope: a proven child is skipped while its parent executes" '^GATE skip  kid  \(scoped: big runs in this bar\)$'
check_hv_line "scope: the closing line counts it, outside the skipped note" '^gates GREEN — 1/1 legs passed \(1 scoped\)$'
check_hv_value "scope: the verdict record counts the scoped child" "$(read_hv_record "$SOR" scoped)" 1
check_hv_value "scope: the skipped child left no marker" "$(ls "$SO/marks" 2>/dev/null | tr -d '\n')" ""
check_hv_value "scope: a clean full bar with a scoped child still stamps its full green" \
  "$([ -f "$SOR/.git/gate-full-green" ] && echo stamped || echo none)" stamped
# 15b. A planted violation: the bar is red, the child is still skipped, and the parent carries its row.
mkdir -p "$SOR/bad"; printf 'x\n' > "$SOR/bad/one"; write_so_commit "a violation"
run_hv_bar "$SOR" "$SOM" GATE_FULL=1
check_hv_value "scope: a planted violation reds the bar" "$HV_RC" 1
check_hv_line "scope: ...with the child still skipped" '^GATE skip  kid  \(scoped: big runs in this bar\)$'
check_hv_line "scope: ...and its row printed under the parent" '^ *ROW one$'
( cd "$SOR" && git rm -q bad/one ) >/dev/null 2>&1; write_so_commit "the violation gone"
# 15c. A byte added to the child's script: the proof is stale, the child executes, and stderr says why.
cp "$SOR/fx/kid.sh" "$SO/kid.keep"; printf '#\n' >> "$SOR/fx/kid.sh"
rm -f "$SO/marks"/*; run_hv_bar "$SOR" "$SOM" GATE_FULL=1
check_hv_value "scope: a child whose proof is stale executes" "$(ls "$SO/marks" 2>/dev/null | tr -d '\n')" kid
check_hv_line "scope: ...under the line naming the reason" '^run-gates: scope — kid runs: proof stale$'
cp "$SO/kid.keep" "$SOR/fx/kid.sh"
# 15d. The parent guard-skipped: nothing under `watched/` or `bad/` moved since the base, so the child runs.
run_hv_bar "$SOR" "$SOM" GATE_BASE=HEAD
check_hv_line "scope: control, the parent is guard-skipped" '^GATE skip  big  \(unchanged vs [^)]*\)$'
check_hv_line "scope: a child whose parent was guard-skipped runs" '^GATE ok    kid$'
# 15e. The parent held by a selection, unrun and then run outside the verdict: the child runs in both.
printf 'held\tbig\tquarantine\tplanted\n' > "$SO/hold.sel"
run_hv_bar "$SOR" "$SOM" GATE_FULL=1 GATE_SELECTION="$SO/hold.sel"
check_hv_line "scope: control, the parent is held by the selection" '^GATE held  big  \(quarantine, planted\)$'
check_hv_line "scope: a child whose parent is held runs" '^GATE ok    kid$'
printf 'held\tbig\tquarantine\tplanted\trun\n' > "$SO/run.sel"
run_hv_bar "$SOR" "$SOM" GATE_FULL=1 GATE_SELECTION="$SO/run.sel"
check_hv_line "scope: control, the parent runs outside the verdict" '^GATE held  big  \(quarantine, planted; run outside the verdict: ok\)$'
check_hv_line "scope: a child whose parent runs outside the verdict runs" '^GATE ok    kid$'
# 15f. The parent reused. `watched/` moves so the guard fires; the first bar executes the parent, which
#      skips the child and earns the cache entry, and the second reuses the parent, so the child runs.
printf 'w2\n' > "$SOR/watched/w.txt"; write_so_commit "watched moves"
run_hv_bar "$SOR" "$SOM" GATE_BASE=HEAD~1
check_hv_line "scope: control, a scoped bar whose parent executes skips the child" '^GATE skip  kid  \(scoped: big runs in this bar\)$'
run_hv_bar "$SOR" "$SOM" GATE_BASE=HEAD~1 GATE_REUSE=1
check_hv_line "scope: control, the parent is reused" '^GATE reuse big  '
#      Counted, not matched on `GATE ok`: the child earned a cache entry of its own in 15d and 15e, and
#      whether this tree's key meets it is the cache's business, not this arm's.
_so_n=0; _so_r=$HV_OUT; while [[ $_so_r == *'(scoped: '* ]]; do _so_r=${_so_r#*'(scoped: '}; _so_n=$((_so_n+1)); if [[ $_so_r == *$'\n'* ]]; then _so_r=${_so_r#*$'\n'}; else _so_r=; fi; done
check_hv_value "scope: a child whose parent was reused is not scoped" "$_so_n" 0
check_hv_value "scope: ...and the verdict record counts none scoped" "$(read_hv_record "$SOR" scoped)" 0
rm -rf "$SO" 2>/dev/null || true

# ---- 16. THE OLD HEALTH LOG'S MOVE. TOOL-dWellOiledMachine-34 AC8 ------------------------------------
# `write_retired_health_log`, read out of the runner by its function lines and sourced, over a scratch
# common dir holding a planted old `health.log`: the file lands at `runlog/health.v0.log` byte-identical
# and nothing named `health.log` is left at the top; a second run, and a run over a dir holding both
# names, moves nothing. RED where the move leaves the old file at the top or changes it. WHAT THIS DOES
# NOT CHECK: that the bar runs the move before its first leg, which the call's place in the runner holds.
WR=$(mktemp -d) || { echo "canary: cannot create a scratch dir for the health-log move arm"; exit 2; }; mkdir -p "$WR/c"
awk '/^write_retired_health_log\(\) \{/{f=1} f{print} f && /^}/{exit}' "$KITDIR/run-gates.sh" > "$WR/fn.sh"
printf 'old\tline\n' > "$WR/c/health.log"; cp "$WR/c/health.log" "$WR/orig"
run_wr() { bash -c '. "$1"; write_retired_health_log "$2"' _ "$WR/fn.sh" "$WR/c" 2>&1; }
check_hv_value "AC8 the move is cut from the runner, non-empty" "$(grep -c '^write_retired_health_log() {' "$WR/fn.sh")" 1
run_wr >/dev/null
check_hv_value "AC8 the old health.log is at runlog/health.v0.log byte-identical, none left at the top" \
  "$(cmp -s "$WR/orig" "$WR/c/runlog/health.v0.log" && echo same || echo differs) $([ -e "$WR/c/health.log" ] && echo left || echo gone)" "same gone"
run_wr >/dev/null
check_hv_value "AC8 a second run moves nothing" "$(ls "$WR/c" | tr '\n' ' ')$(cmp -s "$WR/orig" "$WR/c/runlog/health.v0.log" && echo same)" "runlog same"
printf 'newer\n' > "$WR/c/health.log"
run_wr >/dev/null
check_hv_value "AC8 a dir holding both names moves nothing" \
  "$(<"$WR/c/health.log") $(cmp -s "$WR/orig" "$WR/c/runlog/health.v0.log" && echo same)" "newer same"
rm -rf "$WR" 2>/dev/null || true

# ---- 16b. THE MODES OF THE HELD-SUITE RUNNER. The closing review of dShippedRelease, M8 -------------------
#    `run-held-wsl.sh` over a scratch repository of its own that carries the kit's programs, a manifest of two held legs, a plain one
#    and the platform matrix's own, and three stubs: a runner that leaves the record it is told to, a `uname` that answers what it is
#    told, and a `wsl.exe` that runs what follows its `-e` here, over a scratch mirror, on a PATH with no Windows system directory, as
#    WSL's side has. HW_RUNNER says what each half's runner leaves by the word its run id holds: `<word>=red`, `<word>=none`, else green.
#    WHAT THIS DOES NOT CHECK: a real distro, a real suite, `--setup`, `--paired`, and the owner's opt-in, which the legs here do not
#    carry. The step that measures the install ahead of a bar is driven where this kit's `check_currency.py` can record alone or the
#    script names that program, and said to be skipped where neither does.
HW=$(mktemp -d) || { echo "canary: cannot create a scratch dir for the held-suite runner's arm"; exit 2; }
HWR="$HW/r"; HWK="$HWR/$KIT_REL"; mkdir -p "$HWK" "$HWR/.githooks" "$HW/bin"
cp "$KITDIR"/*.py "$KITDIR/run-held-wsl.sh" "$KITDIR/gate-fingerprint.sh" "$HWK/"
printf '__pycache__/\n' > "$HWR/.gitignore"
printf 'GATE_WSL_MIRROR_DEFAULT=%s\nGATE_WSL_PARITY_RUNS=1\n' "$HW/mirror" > "$HWR/.githooks/gate-env.sh"
printf 'held here\tit reads the registry\n' > "$HWK/windows-only-legs.txt"
printf '[{"name": "held here", "argv": ["bash", "x.sh"], "subject": "kit"},\n {"name": "held there", "argv": ["bash", "x.sh"], "subject": "kit"},\n {"name": "plain", "argv": ["bash", "x.sh"]},\n {"name": "platform matrix", "argv": ["python", "{prefix}/run-gates/platform_matrix.py", "bar"]}]\n' > "$HWR/${PFX}gate-legs.json"
printf 'import os, sys\nopen(os.environ["HW_LOG"], "a", encoding="utf-8").write("currency " + " ".join(sys.argv[1:]) + "\\n")\nsys.exit(1)\n' > "$HWK/check_currency.py"
cat > "$HWK/run-gates.sh" <<'STUB'
#!/usr/bin/env bash
# The fixture's runner: what it was handed, in HW_LOG, and the run record and the lines HW_RUNNER asks for.
names=$("$GOV_PYTHON" -c 'import json, sys
sys.stdout.reconfigure(newline="")
print("\n".join(leg["name"] for leg in json.load(open(sys.argv[1], encoding="utf-8"))))' "$GATE_LEGS")
printf 'runner %s · full=%s · selftests=%s · %s\n' "${GATE_RUN_ID%-20*}" "$GATE_FULL" "$GATE_SELFTESTS" "${names//$'\n'/, }" >> "$HW_LOG"
case " $HW_RUNNER " in
  *" ${GATE_RUN_ID:5:3}=none "*) exit 2 ;;
  *" ${GATE_RUN_ID:5:3}=red "*) verdict=RED word=FAIL ;;
  *) verdict=GREEN word=ok ;;
esac
while IFS= read -r name; do printf 'GATE %-5s %s\n' "$word" "$name"; done <<<"$names"
at=$(git rev-parse --absolute-git-dir)/gate-run/$GATE_RUN_ID; mkdir -p "$at"
printf 'head\t%s\n' "$(git rev-parse HEAD)" > "$at/header"
printf 'verdict\t%s\nfingerprint_end\t%s\ntree_moved\tno\n' "$verdict" "$(bash "${BASH_SOURCE[0]%/*}/gate-fingerprint.sh")" > "$at/verdict"
[ "$verdict" = GREEN ]
STUB
printf '#!/usr/bin/env bash\necho "$HW_UNAME"\n' > "$HW/bin/uname"
cat > "$HW/bin/wsl.exe" <<'STUB'
#!/usr/bin/env bash
# The fixture's WSL: the command after `-e`, here, with no directory on PATH that holds a Windows system program.
while [ "$#" -gt 0 ] && [ "$1" != -e ]; do shift; done
shift; unset MSYS_NO_PATHCONV MSYS2_ARG_CONV_EXCL; kept=
IFS=: read -ra dirs <<<"$PATH"
for d in "${dirs[@]}"; do [ -e "$d/tasklist.exe" ] || kept="${kept:+$kept:}$d"; done
PATH=$kept exec "$@"
STUB
chmod +x "$HW/bin/uname" "$HW/bin/wsl.exe"
( cd "$HWR" && git init -q --template= -b main . && git add -A && git commit -qm base \
    && git clone -q --no-checkout --origin win "$HWR" "$HW/mirror" ) >/dev/null 2>&1
_hwbin=$(cygpath -u "$HW/bin" 2>/dev/null) || _hwbin=$HW/bin
# run_hw — the script in the scratch repository, its three stubs first on PATH, with no record and no log line of an earlier run.
run_hw() { # uname · HW_RUNNER · the script's arguments -> HW_RC, HW_OUT, and HW_LOG's lines in HW_SAID
  local u=$1 r=$2; shift 2
  rm -rf "$HWR/.git/platform-verdict"; : > "$HW/log"
  HW_OUT=$( cd "$HWR" && env PATH="$_hwbin:$PATH" GOV_PYTHON="$PYBIN" HW_UNAME="$u" HW_RUNNER="$r" HW_LOG="$HW/log" \
      GATE_FULL= GATE_SELFTESTS= bash "$KIT_REL/run-held-wsl.sh" "$@" 2>&1 < /dev/null ); HW_RC=$?
  HW_SAID=$(grep '^runner ' "$HW/log")
}
# read_hw_record — what the script filed for the platforms, one word group each.
read_hw_record() { # -> `<platform> <verdict> <kind>` of each record filed at the fixture's commit, by `·`
  local f out=; for f in "$HWR/.git/platform-verdict/$HW_SHA"/*; do
    [ -f "$f" ] && out="${out:+$out · }${f##*/} $(awk -F'\t' '$1 == "verdict" || $1 == "kind" { printf "%s%s", s, $2; s = " " }' "$f")"
  done; printf '%s' "${out:-none}"
}
HW_SHA=$(git -C "$HWR" rev-parse HEAD); HW_WIN=MINGW64_NT-10.0
# --native: the half of the host that `uname` names, in a clone, its verdict filed and exited by.
for _hwc in "ok|0 · linux GREEN held" "nat=red|1 · linux RED held" "nat=none|2 · linux NONE held"; do
  run_hw Linux "${_hwc%%|*}" --native
  check_hv_value "M8 --native over a runner that is told ${_hwc%%|*}" "$HW_RC · $(read_hw_record)" "${_hwc#*|}"
done
check_hv_value "M8 --native runs its half as a held run asks, and no other leg" "$HW_SAID" \
  "runner held-native · full=1 · selftests=1 · held there"
run_hw Darwin ok --native
check_hv_value "M8 --native on a host no row names runs nothing" "$HW_RC · $(read_hw_record) · $HW_SAID" "2 · none · "
# --half <S> <tree> <out> bar: what `--bar` runs inside WSL. The plain bar, so nothing asks the runner for a held suite.
git clone -q "$HWR" "$HW/tree" 2>/dev/null
if command -v tasklist.exe >/dev/null 2>&1; then
  run_hw "$HW_WIN" ok --half "$HW_SHA" "$HW/tree" "$HW/half0"
  check_hv_value "M8 --half refuses where a Windows system program is on PATH" "$HW_RC · $HW_SAID" "2 · "
else
  echo "canary: SKIP --half beside a Windows system program — this host has none on PATH"; n=$((n+1))
fi
HW_OUT=$( cd "$HWR" && : > "$HW/log" && env PATH="$_hwbin:$PATH" GOV_PYTHON="$PYBIN" HW_RUNNER=ok HW_LOG="$HW/log" GATE_FULL=1 GATE_SELFTESTS=1 \
    wsl.exe -e bash "$HW/tree/$KIT_REL/run-held-wsl.sh" --half "$HW_SHA" "$HW/tree" "$HW/half" bar 2>&1 < /dev/null ); HW_RC=$?
check_hv_value "M8 --half with bar writes a half of the kind bar" "$HW_RC · $(awk -F'\t' '$1 == "kind" || $1 == "runner_rc" { printf "%s ", $2 }' "$HW/half/meta" 2>/dev/null)" "0 · bar 0 "
check_hv_value "M8 ...and empties what asks for a full bar and a held suite, over the whole manifest less the matrix's leg" \
  "$(grep '^runner ' "$HW/log")" "runner held-wsl-tree · full= · selftests= · held here, held there, plain"
if grep -q 'record-only' "$KITDIR/check_currency.py" || grep -q 'check_currency\.py' "$KITDIR/run-held-wsl.sh"; then
  check_hv_value "M8 the install is measured ahead of that bar, and a measure that fails ends nothing" \
    "$(awk '{ printf "%s ", $1 == "currency" ? $1 " " $2 : $1 }' "$HW/log")" "currency measure runner "
else
  echo "canary: SKIP the measure step ahead of the plain bar — neither this kit's check_currency.py nor its run-held-wsl.sh knows one"; n=$((n+1))
fi
# --bar, from the Windows side: that half over the mirror, its record the kind bar and its exit the record's.
for _hwc in "ok|0 · linux GREEN bar" "wsl=red|1 · linux RED bar"; do
  run_hw "$HW_WIN" "${_hwc%%|*}" --bar
  check_hv_value "M8 --bar over a runner that is told ${_hwc%%|*}" "$HW_RC · $(read_hw_record)" "${_hwc#*|}"
done
# No argument: both halves, a record for each platform, and the combiner's own exit whatever either record says.
for _hwc in "ok|0 · linux GREEN held · windows-gitbash GREEN held" "win=red|1 · linux GREEN held · windows-gitbash RED held" \
            "wsl=none|2 · linux NONE held · windows-gitbash GREEN held"; do
  run_hw "$HW_WIN" "${_hwc%%|*}"
  check_hv_value "M8 a combined run over a runner that is told ${_hwc%%|*}" "$HW_RC · $(read_hw_record)" "${_hwc#*|}"
done
check_hv_value "M8 ...each half runs its own held legs" "$(sort <<<"$HW_SAID")" \
  "$(printf 'runner held-windows · full=1 · selftests=1 · held here\nrunner held-wsl · full=1 · selftests=1 · held there')"
rm -rf "$HW" 2>/dev/null || true

# ---- 17. THE PROCESS-MONITOR SPAWNS WRITE NO BYTECODE. TOOL-dSteadyBar-12 M5 --------------------------
#    A scratch repository with no ignore file, carrying a `.process-monitor.conf` and a stub kit whose
#    `scope.py`, `reap.py` and `tether.py` each import a sibling. The bar's scope probe and its residue call are read off a whole run; the
#    two reap calls, bounded and not, off `run_leg_reap` sliced out of the runner and driven at a live
#    process. Each half starts with no `.pyc` in the tree, so a lost `-B` reds its own line. The two
#    variables that would hide one are taken out of this shell: this is the suite's last section. On a
#    host with no `timeout`, the bounded call finds a stand-in on PATH that only runs its command.
PM=$(mktemp -d) || { echo "canary: cannot create a scratch dir for the process-monitor arm"; exit 2; }
unset PYTHONDONTWRITEBYTECODE PYTHONPYCACHEPREFIX
build_hv_repo "$PM/r"; PMK="$PM/r/${PFX}process-monitor"; mkdir -p "$PMK" "$PM/bin"
printf '# fixture\n' > "$PM/r/.process-monitor.conf"
for f in scope reap tether; do printf 'import %s_sib\nprint("IN SCOPE, the %s stub ran")\n' "$f" "$f" > "$PMK/$f.py"; printf 'X = 1\n' > "$PMK/${f}_sib.py"; done
printf '[{"name": "ok", "argv": ["bash", "fx/ok.sh"]}]\n' > "$PM/legs.json"
( cd "$PM/r" && git add -A && git commit -qm kit ) >/dev/null 2>&1
# scan_pm_bytecode — the .pyc files in the stub kit, each name and a space, and the cache dir removed.
scan_pm_bytecode() { local f; for f in "$PMK"/__pycache__/*.pyc; do [ -e "$f" ] && printf '%s ' "${f##*/}"; done; rm -rf "$PMK/__pycache__"; }
if [ -r "/proc/$$/winpid" ]; then
  run_hv_bar "$PM/r" "$PM/legs.json" GATE_FULL=1
  check_hv_line "M5 the bar's scope probe ran the fixture's stub" '^run-gates: process-monitor: delegating tree kills to process-monitor$'
  check_hv_value "M5 ...and left the tree unmoved, with no bytecode" "$HV_RC $(scan_pm_bytecode)" "0 "
else
  echo "canary: SKIP the process-monitor scope probe — this host's /proc names no Windows pid, so the runner never spawns it"; n=$((n+2))
fi
awk '/^read_ps_table\(\) \{/,/^}/; /^print_process_rows\(\) \{/,/^}/; /^read_process_rows\(\) \{/,/^}/; /^scan_descendants\(\) \{/,/^}/; /^remove_descendants\(\) \{/,/^}/; /^run_leg_reap\(\) \{/,/^}/' "$KITDIR/run-gates.sh" > "$PM/reap.sh"; _pmb=$(cygpath -u "$PM" 2>/dev/null) || _pmb=$PM
for _pml in 1 0; do
  sleep 60 & _pmp=$!
  _pmo=$( PROCMON_OK=1; CEILINGS_LIVE=$_pml; ROOT="$PM/r"; PROCMON_REAP="$PMK/reap.py"
          [ "$_pml" = 0 ] || command -v timeout >/dev/null 2>&1 || { printf '#!/bin/sh\nshift 3\nexec "$@"\n' > "$PM/bin/timeout"; chmod +x "$PM/bin/timeout"; PATH="$PATH:$_pmb/bin"; }
          . "$PM/reap.sh"; run_leg_reap "$_pmp" 2>&1 )
  wait "$_pmp" 2>/dev/null; _pmr=silent; [[ $_pmo == *"the reap stub ran"* ]] && _pmr=ran
  check_hv_value "M5 run_leg_reap at CEILINGS_LIVE=$_pml ran the reap stub and left no bytecode" \
    "$_pmr $(scan_pm_bytecode)" "ran "
done
rm -rf "$PM" 2>/dev/null || true

[ "$n" -ge "$FLOOR_ASSERTIONS" ] || { echo "canary: executed $n assertions, below the pinned floor $FLOOR_ASSERTIONS"; fail=1; }
[ "$fail" = 0 ] && echo "PASS ($n assertions)"
[ "$fail" = 0 ] && exit 0 || exit 1
