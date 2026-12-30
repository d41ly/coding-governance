#!/usr/bin/env bash
# push-main.test.sh — proves push-main.sh + the pre-push marker gate (TOOL-aLeasedGauntlet-1),
# against a scratch bare remote with a STUBBED gate (GOV_GATE_CMD). Exit 0 = all cases pass.
#
# Cases 1-8 are the ATTENDED landing, from a primary tree with the default branch checked out, and
# so are the cases after them up to AC1 (TOOL-aRepatriatedFork-5, -8: the lander marker, the one
# dirty definition, the refusal channel). Then cases 9-23 AGAIN, a separate block: the IN-PLACE
# landing flags (TOOL-dDerivedDocket-2), over a second fixture that adds
# what they need: a linked worktree on a run branch, and a local default branch carrying commits
# nobody pushed. What this file does NOT check: anything about a real remote or a real bar — the
# gate is stubbed and every remote here is a path on disk.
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
check_suite_grant "${0##*/}" "the push-main self-test leg"
unset CLAUDECODE
# THE SUBJECT IS FOUND FROM THIS FILE'S OWN LOCATION (TOOL-aRepatriatedFork-8 S6). This suite ships
# beside its lander to whatever prefix an adopter installs the kit at (`scripts/` at adopter ic), and it
# used to spell `<prefix>/` for both, so an adopter had to fork it to run it. KIT_REL is where the pair
# sits relative to the root, as git reports it: `<prefix>/` here, empty at a root install.
HERE=$(cd "$(dirname "$0")" && pwd)
SRC=$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-toplevel 2>/dev/null) || { echo "not a git repo"; exit 2; }
KIT_REL=$(unset GIT_DIR GIT_WORK_TREE; git -C "$HERE" rev-parse --show-prefix 2>/dev/null)
[ -f "$HERE/push-main.sh" ] || { echo "push-main.sh missing beside this suite"; exit 1; }
[ -f "$SRC/.githooks/pre-push" ] || { echo ".githooks/pre-push missing"; exit 1; }
lander="${KIT_REL}push-main.sh"   # the lander's path inside every fixture, the same prefix as here
# The launcher resolver, INLINE: arm 33 runs the prepared merge's own checks, which are Python, and
# this suite ships beside its lander where `<prefix>/lib/` does not travel (TOOL-dGroundRules-25 S2).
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

tmp=$(mktemp -d) || exit 2
trap 'rm -rf "$tmp"' EXIT
# Fixture identity and line endings for every git below, the racers' included, through the
# environment and not per repo (TOOL-aSparedSpawn-9 S1): no spawn, and command scope outranks a
# node's global autocrlf=true, which used to reach a clone's first checkout before its config did.
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@e GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@e
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.autocrlf GIT_CONFIG_VALUE_0=false
fail=0
# THE COUNT AND ITS FLOOR (TOOL-dPlacedRequest-98). `ok` counts the rows it prints and every
# dependency skip sets `skipped`; the closing lines compare the count with the pin only where no
# dependency skip fired, the install where every block runs, so a block whose arms stop running
# there reds rather than ending `all cases ok`. A skip is admissible only for a dependency genuinely
# absent, never for a fixture step that failed. PINNED on node d, 2026-11-21: the ok rows the suite
# runs with every block running, DERIVED from its 97 `ok` call sites plus the 14 loop's second file
# and the 37 loop's three further plantable rows, owed the main loop's first reading of the leg;
# every later unit adding an `ok` row that runs there raises it.
# 103 = 101 + TOOL-dPlacedRequest-99 S3's two fenced-landing rows, 55 and 56, one `ok` call site run
# twice by its loop, counted off the block; no suite ran in the pass.
# 108 = 103 + TOOL-aTetheredBrood-5's five rows of 57, counted off the block; no suite ran in the pass.
# 111 = 108 + TOOL-aTetheredBrood-10's three rows of 57, one `ok` call site run twice by its loop and
# the hang's, counted off the block; no suite ran in the pass.
# 113 = 111 + TOOL-dTotalRecall-24's two RE AC7 rows, one per landing path, counted off the block; no
# suite ran in the pass. The two counts met at the reconcile merge of origin/main.
# 115 = 113 + TOOL-dWellOiledMachine-33's two rows of 58, the owner's landing and the act's, counted off the
# block; no suite ran in the pass.
# 120 = 115 + TOOL-dWellOiledMachine-60's five rows, 59 to 63, counted off the block; no suite ran in the pass.
# 137 = 126 + 10 + 1 (TOOL-dSteadyBar-6), PINNED 2026-12-23: the 126 `ok` rows and the ten `FAIL` rows, each one row
# that should have passed, of the held job's run 51049694464 at dcfa9270, and arm 37's `fold before regeneration`
# row. It is the first MEASURED reading, the one the text above says was owed; the counts before it were taken off
# the source and read low.
# 138 = 137 + TOOL-dMendedMail-15's row 20b, counted off the block; no suite ran in the pass. The two counts
# met at the merge of origin/main.
# 132 = 120 + TOOL-aQueuedLanding-1's twelve rows, 64 to 75, counted off the block; no suite ran in the pass.
# 140 = 132 + TOOL-aQueuedLanding-3's eight rows, F7h to F7o, counted off the block; no suite ran in the pass.
# 143 = 140 + its closing review's three rows, F7p to F7r, counted off the block; no suite ran in the pass.
# 154 = 143 + TOOL-aQueuedLanding-1's closing review, eleven rows, 76 to 86, counted off the block; no suite ran
# in the pass.
# 155 = 120 + the 1 row of one side and the 34 of the other, added at the merge of branch/fix-landing-b9d878.
# 163 = 155 + TOOL-aProvenMerge-1's eight rows, F7s to F7z, counted off the block; no suite ran in the pass.
# 172 = 163 + its closing review's nine rows, F7aa to F7af, whose one site runs four times by its loop, counted
# off the block; no suite ran in the pass.
# 176 = 172 + TOOL-aProvenMerge-2's four rows, F7ag to F7aj, counted off the block; no suite ran in the pass.
# 181 = 176 + the second round of TOOL-aQueuedLanding-1's closing review, five rows, 87 to 91, counted off the
# block; no suite ran in the pass.
# 198 = 138 + the 60 rows of the other side, its 181 less the 121 both sides started from, added at the merge of
# origin/main at 1416e63c45; no suite ran in the pass.
# 199 = 198 + TOOL-aLapsedWaiver-2's one row, 68b, counted off the block; no suite ran in the pass.
# 200 = 199 + its closing review's one row, 28b, counted off the block; no suite ran in the pass.
# 206 = 200 + DEPL-dShippedRelease-12's six rows, 92 to 97, counted off the block; no suite ran in the pass.
# 207 = 206 + DEPL-dShippedRelease-72's one row, 98, counted off the block; no suite ran in the pass.
# 209 = 207 + the two rows of DEPL-dShippedRelease-72's fix pass, 99 and 100, counted off the block; no suite ran
# in the pass.
# 212 = 209 + DEPL-dShippedRelease-93's three rows, 101 to 103, counted off the block; no suite ran in the pass.
# 215 = 212 + DEPL-dShippedRelease-13's three rows, pm10 to pm12, counted off the block; no suite ran in the pass.
# 216 = 215 + DEPL-dShippedRelease-68's one row, 104, counted off the block; no suite ran in the pass.
# 209 = 198 + TOOL-aNumberedPlace-1's eleven rows, 92 to 102, counted off the block; no suite ran in the pass.
# 218 = 209 + its closing review's nine rows, 103 to 111, counted off the block; no suite ran in the pass.
# 223 = 218 + the second round of that review, five rows, 112 to 116, counted off the block; no suite ran in the pass.
# 222 = 223 - row 116, removed in the fix pass after the third round of that review; no suite ran in the pass.
# 224 = 222 + the two rows of the other side, its 200 less the 198 both sides started from, added at the merge of
# origin/main at 04fefcde5c; no suite ran in the pass.
# 260 = 251, this build's count at its second merge of main, + the nine rows of TOOL-aNamedLanding-1, 117 to 124, joined at
# dShippedRelease's fourth merge of main. Counted by adding; no suite ran.
# 261 = 260 + the one row of DEPL-dShippedRelease-106, 125, counted off the block; no suite ran in the pass.
# 262 = 261 + the one row of DEPL-dShippedRelease-144, 24b, counted off the block; no suite ran in the pass.
FLOOR_ASSERTIONS=262
# An arm that meets another landing's ticket fails at once instead of waiting for it (TOOL-aQueuedLanding-1).
# The life is the lander's default: one inherited from the machine would red arms 65 and 66.
export GOV_LANDING_TICKET_WAIT=0; unset GOV_LANDING_TICKET_LIFE
n=0; skipped=0
ok()  { echo "  ok   — $1"; n=$((n + 1)); }
bad() { echo "  FAIL — $1"; fail=1; }

# stub gate: RED iff $tmp/gate-fail; on $tmp/race-once, advance origin behind our back, then remove it.
# A RED run prints `connection`, the word the pre-S2 lander read as an unreachable remote (case 4c).
cat > "$tmp/stub.sh" <<STUB
#!/usr/bin/env bash
if [ -f "$tmp/race-once" ]; then rm -f "$tmp/race-once"; git -C "$tmp/racer" commit -q --allow-empty -m race; git -C "$tmp/racer" push -q origin main; fi
if [ -f "$tmp/race2-once" ]; then rm -f "$tmp/race2-once"; git -C "$tmp/racer2" commit -q --allow-empty -m race2; git -C "$tmp/racer2" push -q origin main; fi
# race2-left holds how many more gates the remote moves during, so a lander that never counts still ends.
if [ -s "$tmp/race2-left" ]; then r=\$(cat "$tmp/race2-left"); if [ "\$r" -gt 0 ]; then echo \$((r - 1)) > "$tmp/race2-left"; git -C "$tmp/racer2" commit -q --allow-empty -m "race2 \$r"; git -C "$tmp/racer2" push -q origin main; fi; fi
[ -f "$tmp/gate-fail" ] && { echo "FAKE LEG: lost its connection to the test database"; exit 1; } || exit 0
STUB
chmod +x "$tmp/stub.sh"
export GOV_GATE_CMD="bash $tmp/stub.sh"
# THE DECLARED TEST ESCAPE (TOOL-aRepatriatedFork-5). The stub above lives under mktemp and is
# untracked by construction, and .githooks/pre-push refuses an untracked merge bar. This waives the
# tracked-file requirement, marks the hook's decision line 'bar: STUB', and makes push-main withhold
# the lander marker, which case 9 grades. Case 9b unsets it deliberately.
export GOV_GATE_CMD_TEST=1
# The scratch work repo is `git init`+`remote add` (origin/HEAD unset); pin the default so the hook's
# and lander's fail-CLOSED resolution doesn't refuse every case (that path is tested by cases 7-8).
export GOV_DEFAULT_BRANCH=main

# THE TRUSTED HOOKS (TOOL-dWellOiledMachine-10 S14): the lander refuses a landing unless core.hooksPath names
# `<git-common-dir>/gov/hooks`, the copy check-wiring's session arm writes. Each fixture wires its hooks
# the same way: the directory given is copied there, and core.hooksPath set to the copy.
set_trusted_hooks() { # a hooks directory -> copied into this repository's trusted copy, core.hooksPath naming it
  local c
  c=$(git rev-parse --path-format=absolute --git-common-dir)/gov/hooks || return 1
  rm -rf "$c" && mkdir -p "$c" && cp -R "$1"/. "$c"/ && git config core.hooksPath "$c"
}

# NO TWO ARMS SHARE A FIXTURE DIRECTORY (TOOL-dSteadyBar-6 S6): `git init` in an earlier arm's clone is a no-op, so
# the later arm would run on that clone's files and hooks. Both builders refuse a directory that exists, by name.
setup_repo() {  # $1 = repo dir · $2 = remote name (origin) · $3 = remote path ($tmp/remote.git)
  local r=$1 name=${2:-origin} url=${3:-$tmp/remote.git}
  [ ! -e "$r" ] || { echo "setup_repo: $r exists already, so an earlier arm's fixture would be reused" >&2; exit 2; }
  git init -q --template= "$r"; cd "$r" || exit 2
  mkdir -p "./$KIT_REL" .githooks
  cp "$HERE/push-main.sh" "$lander"
  cp "$SRC/.githooks/pre-push"  .githooks/pre-push
  set_trusted_hooks .githooks
  git add -A && git commit -q -m init && git branch -M main
  git remote add "$name" "$url"
}

git init -q --template= --bare "$tmp/remote.git"
setup_repo "$tmp/work"
git push -q --no-verify origin main
git -C "$tmp/remote.git" symbolic-ref HEAD refs/heads/main
git clone -q "$tmp/remote.git" "$tmp/racer"
git -C "$tmp/racer" checkout -q -B main origin/main
cd "$tmp/work" || exit 2
gitdir=$(git rev-parse --git-dir)
read_refusal_token() { [ -s "$gitdir/pre-push-refusal" ] && cut -f1 < "$gitdir/pre-push-refusal" || echo ""; }

# 1 — hook refuses a raw default-branch push (no marker)
git commit -q --allow-empty -m c1
if git push -q origin main 2>/dev/null; then bad "1 raw push must be refused (no marker)"; else ok "1 raw push refused (no marker)"; fi
# FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the arm above ran the subject, and a probe stops here.
if [ "${FOREIGN_PREFIX_PROBE:-0}" = 1 ]; then echo "foreign-prefix-probe: stopped after 1 arm"; [ "${fail:-0}" = 0 ] && echo "PASS (${probe_n:-1} assertions)" || echo "FAIL (${probe_n:-1} assertions)"; [ "${fail:-0}" = 0 ] && exit 0; exit 1; fi
# 1b — and records WHY as a machine token the lander reads, not as prose (TOOL-aRepatriatedFork-8 S2).
[ "$(read_refusal_token)" = raw-push ] && ok "1b the refusal is recorded as the token raw-push" || bad "1b refusal token should be raw-push, got '$(read_refusal_token)'"

# 2 — push-main lands it; marker cleared after
if bash "$lander" >/dev/null 2>&1; then ok "2 push-main lands (marker + green gate)"; else bad "2 push-main should land"; fi
[ -f "$gitdir/push-main-active" ] && bad "2b marker leaked" || ok "2b marker cleared"
# 2c — case 1's token does not survive a later SUCCESSFUL push, or the lander would one day report a
#      refusal that never happened.
[ -f "$gitdir/pre-push-refusal" ] && bad "2c a stale refusal token survived a successful push" || ok "2c a successful push leaves no refusal token"

# 3 — reconcile-before-gate
git -C "$tmp/racer" pull -q; git -C "$tmp/racer" commit -q --allow-empty -m ahead; git -C "$tmp/racer" push -q origin main
git commit -q --allow-empty -m c3
if bash "$lander" >/dev/null 2>&1 && git log -1 --format=%s | grep -q 'push-main reconcile'; then ok "3 reconcile-before-gate then landed"; else bad "3 should reconcile then land"; fi

# 4 — red gate surfaced, not retried
touch "$tmp/gate-fail"; git commit -q --allow-empty -m c4
out4=$(bash "$lander" 2>&1); rc4=$?
if [ "$rc4" -eq 0 ]; then bad "4 red gate must block"; else ok "4 red gate surfaced"; fi
# 4c — reported as a bar that RAN and is red, from the hook's token. The stub printed `connection`,
#      which the pre-S2 lander, grepping the push's own output, reported as an unreachable remote.
case "$out4" in
  *"could not reach"*)      bad "4c a red bar was misreported as an unreachable remote: $out4" ;;
  *"no leg ran"*)           bad "4c a red bar was misreported as a precondition refusal: $out4" ;;
  *"bar RAN and is RED"*"gate-last-summary.txt"*) ok "4c a red bar is reported as a bar that ran, naming its summary file" ;;
  *)                        bad "4c the red-bar message is unrecognised: $out4" ;;
esac
rm -f "$tmp/gate-fail"

# 5 — mid-gate race → re-gate → land
git -C "$tmp/racer" pull -q; touch "$tmp/race-once"; git commit -q --allow-empty -m c5
if bash "$lander" >/dev/null 2>&1; then ok "5 mid-gate race recovered + landed"; else bad "5 should recover from a mid-gate race"; fi
rm -f "$tmp/race-once"

# 6 — conflicting reconcile aborts clean
git -C "$tmp/racer" pull -q; echo racer > "$tmp/racer/CONF"; git -C "$tmp/racer" add CONF; git -C "$tmp/racer" commit -q -m rc; git -C "$tmp/racer" push -q origin main
echo mine > CONF; git add CONF; git commit -q -m mc
bash "$lander" >/dev/null 2>&1
if [ -z "$(git status --porcelain)" ] && [ ! -f "$gitdir/push-main-active" ]; then ok "6 conflict aborted clean, marker gone"; else bad "6 conflict must abort clean"; fi

# 7 — a DIRTY working tree is refused early (commit/stash), NOT misreported as a reconcile conflict
echo v1 > junk; git add junk; git commit -q -m junk; echo v2 > junk
out7=$(bash "$lander" 2>&1)
case "$out7" in *"uncommitted changes"*) ok "7 dirty tree refused early (commit/stash)";; *) bad "7 dirty tree must be refused: $out7";; esac
git checkout -q -- junk 2>/dev/null || true

# 8 — the lander fails CLOSED when the default branch is unresolvable (origin/HEAD unset here)
out8=$( ( unset GOV_DEFAULT_BRANCH; bash "$lander" 2>&1 ) )
case "$out8" in *"determine the default branch"*) ok "8 unresolvable default → fail closed";; *) bad "8 expected fail-closed: $out8";; esac

# 9 — a push gated by the declared STUB is not a landing: with LANDER_MARKER declared, push-main lands
#     the push under GOV_GATE_CMD_TEST, writes NO marker, and says why. Without this, a stub-gated push
#     leaves exactly the artifact `unattended.sh --landed` accepts (TOOL-aRepatriatedFork-5).
#     Back onto origin first: case 6 left a conflicting commit that would stop the reconcile.
git fetch -q origin main && git reset -q --hard origin/main
printf 'LANDER_MARKER=unattended-landed\n' > .unattended.conf
git add .unattended.conf && git commit -q -m lander-conf
gcd=$(cd "$(git rev-parse --git-common-dir)" && pwd)
rm -f "$gcd/unattended-landed"
out9=$(bash "$lander" 2>&1); rc9=$?
if [ "$rc9" -ne 0 ]; then bad "9 push-main should land under the stub: $out9"
elif [ -f "$gcd/unattended-landed" ]; then bad "9 a STUB-gated push wrote the lander marker: $(cat "$gcd/unattended-landed")"
else
  case "$out9" in
    *"NOT writing the lander marker"*) ok "9 a STUB-gated landing writes no lander marker, and says so" ;;
    *) bad "9 the marker was withheld without saying why: $out9" ;;
  esac
fi

# 9b — ITS CONTROL: the same lander with a TRACKED bar and no escape writes the marker naming the
#      pushed commit. Without it, 9 passes on a push-main that never writes a marker at all.
#      The bar is DECLARED as the conf's GATE_CMD, since the hook refuses an undeclared one (closing
#      review round 1 M1), and the marker names it by class and path after the pushed commit.
printf '#!/usr/bin/env bash\nexit 0\n' > bar.sh
printf 'GATE_CMD="bash bar.sh"\n' >> .unattended.conf
git add bar.sh .unattended.conf && git commit -q -m tracked-bar
out9b=$( ( unset GOV_GATE_CMD_TEST; GOV_GATE_CMD="bash bar.sh" bash "$lander" 2>&1 ) ); rc9b=$?
if [ "$rc9b" -eq 0 ] && grep -q "$(git rev-parse HEAD) by push-main bar tracked bar.sh " "$gcd/unattended-landed" 2>/dev/null; then
  ok "9b control — a push gated by a tracked bar writes the lander marker naming the pushed commit and the bar"
else
  bad "9b a tracked-bar landing did not write its marker naming the bar (rc $rc9b): $out9b | $(cat "$gcd/unattended-landed" 2>/dev/null)"
fi
# SG AC4 (TOOL-aSignalledHook-1) — and the hook that allowed 9b's push says so: its allow record
#      names the pushed commit, which is the record the lander now requires before it says landed.
if [ "$(cut -f1 "$gitdir/pre-push-allow" 2>/dev/null)" = "$(git rev-parse HEAD)" ]; then
  ok "SG AC4 a gated landing leaves the hook's allow record naming the pushed commit"
else
  bad "SG AC4 the allow record after 9b reads '$(cat "$gitdir/pre-push-allow" 2>/dev/null)', not $(git rev-parse --short HEAD)"
fi

# SG AC3 (TOOL-aSignalledHook-1) — A PUSH GIT CALLS SUCCESSFUL WITH NO HOOK VERDICT. On Git for Windows
#      a hook killed by a signal, KILL included, reads to git as exit 0, and 69e0ff0f landed that way.
#      The stand-in reproduces what such a hook leaves, on any platform: it vets the bar as `default`,
#      as the real hook does before its bar runs, and ends 0 with no allow record. The lander must say
#      the push landed UNGATED, exit 4 and withhold the marker; before the record existed it wrote one.
mkdir -p "$tmp/killed-hook"
printf '#!/usr/bin/env bash\nprintf "default\\tstub-bar.sh\\t0\\n" > "$(git rev-parse --git-dir)/pre-push-bar"\nexit 0\n' \
  > "$tmp/killed-hook/pre-push"
chmod +x "$tmp/killed-hook/pre-push"
git commit -q --allow-empty -m sg-ac3
rm -f "$gcd/unattended-landed"
set_trusted_hooks "$tmp/killed-hook"
_bl0=$(grep -c 'decision=bypass' "$gcd/runlog/pushes.log" 2>/dev/null); _bl0=${_bl0:-0}
outsg=$( ( unset GOV_GATE_CMD_TEST; bash "$lander" 2>&1 ) ); rcsg=$?
set_trusted_hooks .githooks
case "$rcsg|$([ -f "$gcd/unattended-landed" ] && echo marker || echo none)|$(git -C "$tmp/remote.git" rev-parse main)" in
  "4|none|$(git rev-parse HEAD)")
    case "$outsg" in
      *"landed UNGATED"*) ok "SG AC3 a push with no hook allow record is reported landed UNGATED, exit 4, no lander marker" ;;
      *) bad "SG AC3 exit 4 and no marker, but the UNGATED line is missing: $outsg" ;;
    esac ;;
  0*) bad "SG AC3 the lander called a push with no hook verdict landed (rc 0): $outsg" ;;
  *) bad "SG AC3 expected rc 4, no marker and the remote at HEAD, got rc $rcsg marker $([ -f "$gcd/unattended-landed" ] && echo yes || echo no): $outsg" ;;
esac
# BYP AC2 (TOOL-dWitnessedBar-2) — AND THE UNGATED LANDING IS RECORDED: the journal under the common dir
#      gains ONE `decision=bypass` line, `bypass=ungated-landing`, naming the pushed sha, the policy and
#      a `tree_verdict` field (`none` here, where no run-gates kit sits beside the fixture lander), and
#      stderr carries its `bypass:` line. Red when the UNGATED path prints its line and records nothing.
_bl=$(grep 'decision=bypass' "$gcd/runlog/pushes.log" 2>/dev/null | tail -1)
case "$rcsg|$(grep -c 'decision=bypass' "$gcd/runlog/pushes.log" 2>/dev/null)|$_bl|$outsg" in
  "4|$((_bl0 + 1))|"*$'\tev=once\tdecision=bypass\tbypass=ungated-landing\tsha='"$(git rev-parse HEAD)"$'\tpolicy=allowed\ttree_verdict=none'*"bypass: ungated-landing · "*)
    ok "BYP AC2 the UNGATED landing writes one bypass line naming the pushed sha, its policy and its tree verdict, and says so on stderr" ;;
  *) bad "BYP AC2 expected rc 4 and one ungated-landing line naming $(git rev-parse --short HEAD), got rc $rcsg: $_bl | $outsg" ;;
esac
# SG re-run (closing review round 1) — NOTHING PUSHED IS NOT UNGATED. The remote now holds HEAD, so git
#      runs the real hook with no ref lines, it exits as skip-nondefault and writes no allow record, and
#      git still exits 0. The lander must say nothing was pushed, not that a hook was killed.
outre=$( ( unset GOV_GATE_CMD_TEST; bash "$lander" 2>&1 ) ); rcre=$?
case "$rcre|$outre" in
  *"landed UNGATED"*) bad "SG re-run a push of nothing was reported landed UNGATED (rc $rcre): $outre" ;;
  "0|"*"already held"*"nothing was pushed"*) ok "SG re-run a lander with nothing to push says so and exits 0, not UNGATED" ;;
  *) bad "SG re-run expected rc 0 and 'nothing was pushed', got rc $rcre: $outre" ;;
esac

# H1 — ONE CHANNEL (closing review round 1 H1). The hook and this lander used to answer "was the bar a
#      stub?" from two environments, and the hook's includes whatever gate-env.sh sets. Here a
#      COMMITTED gate-env.sh sets the escape and names `true`, over a default bar that would be RED
#      (this fixture has no runner at all). The lander's own environment carries no escape, and it
#      must still withhold the marker, because the hook's verdict says `stub`.
mkdir -p .githooks
printf 'GOV_GATE_CMD_TEST=1\nGOV_GATE_CMD=true\n' > .githooks/gate-env.sh
git add .githooks/gate-env.sh && git commit -q -m h1-env
rm -f "$gcd/unattended-landed"
outh1=$( ( unset GOV_GATE_CMD GOV_GATE_CMD_TEST; bash "$lander" 2>&1 ) ); rch1=$?
if [ -f "$gcd/unattended-landed" ]; then
  bad "H1 a stub set by a committed gate-env.sh still got the lander marker: $(cat "$gcd/unattended-landed")"
else
  case "$rch1:$outh1" in
    0:*"STUB"*"NOT writing the lander marker"*) ok "H1 a stub set by gate-env.sh lands with NO marker, read from the hook's verdict" ;;
    *) bad "H1 expected a landing with the marker withheld as a STUB (rc $rch1): $outh1" ;;
  esac
fi
git rm -q .githooks/gate-env.sh && git commit -q -m h1-env-gone

# H1b — the same file UNTRACKED and hidden by .git/info/exclude, which `git status` never reports, so
#       neither dirty check sees it. The hook must refuse to source it, so nothing lands and no marker.
printf 'GOV_GATE_CMD_TEST=1\nGOV_GATE_CMD=true\n' > .githooks/gate-env.sh
mkdir -p "$gitdir/info"; cp "$gitdir/info/exclude" "$tmp/exclude.keep" 2>/dev/null || : > "$tmp/exclude.keep"
printf '.githooks/gate-env.sh\n' >> "$gitdir/info/exclude"
before1b=$(git -C "$tmp/remote.git" rev-parse main)
outh1b=$( ( unset GOV_GATE_CMD GOV_GATE_CMD_TEST; bash "$lander" 2>&1 ) ); rch1b=$?
if [ -f "$gcd/unattended-landed" ]; then
  bad "H1b an excluded gate-env.sh setting the escape still got the lander marker: $(cat "$gcd/unattended-landed")"
elif [ "$before1b" != "$(git -C "$tmp/remote.git" rev-parse main)" ]; then
  bad "H1b an excluded gate-env.sh was sourced and the push LANDED (rc $rch1b): $outh1b"
else
  case "$outh1b" in
    *"gate-env.sh"*"bar-refused"*) ok "H1b an excluded gate-env.sh is refused before it is sourced: no landing, no marker" ;;
    *) bad "H1b nothing landed, but not for the stated reason (rc $rch1b): $outh1b" ;;
  esac
fi
rm -f .githooks/gate-env.sh; cp "$tmp/exclude.keep" "$gitdir/info/exclude"

# 11 — an untracked file in the SUPERPROJECT blocks (S3). `-uno`, this lander's old definition of
#      dirty, passed it, and the bar then certified a file the push did not carry.
echo 'x = 1' > brand_new_module.py
out11=$(bash "$lander" 2>&1)
case "$out11" in
  *"uncommitted changes"*"brand_new_module.py"*) ok "11 an untracked superproject file blocks, and is named" ;;
  *) bad "11 an untracked superproject file must block: $out11" ;;
esac
rm -f brand_new_module.py

# 12 — no wording in the bar's output can FAKE a race or an outage (S2; adopter ic's ABL-aWeighedAssay-2).
#      The remote refuses by pre-receive while the stub, GREEN, floods both poison words. The remote
#      does not move and the hook wrote no verdict, so the one correct reading is "reachable,
#      unchanged, unclaimed", reported once, after exactly one bar run. A re-gate is the regression.
cat > "$tmp/noise.sh" <<'NOISE'
#!/usr/bin/env bash
echo "  ! [rejected] some-fixture -> some-fixture (fetch first, stale info)"
echo "  worker: connection reset by peer, could not read from remote"
exit 0
NOISE
git commit -q --allow-empty -m c12
before12=$(git -C "$tmp/remote.git" rev-parse main)
mkdir -p "$tmp/remote.git/hooks"   # the remote is initialised with no template, so no hooks dir
printf '#!/bin/sh\nexit 1\n' > "$tmp/remote.git/hooks/pre-receive"; chmod +x "$tmp/remote.git/hooks/pre-receive"
out12=$(GOV_GATE_CMD="bash $tmp/noise.sh" bash "$lander" 2>&1); rc12=$?
rm -f "$tmp/remote.git/hooks/pre-receive"
gates12=$(printf '%s\n' "$out12" | grep -c 'gating + pushing')
if [ "$before12" != "$(git -C "$tmp/remote.git" rev-parse main)" ]; then
  bad "12 fixture broken: the remote accepted a push it was told to refuse"
else
  case "$out12" in
    *"advanced during the gate"*|*"moving faster than the gate"*) bad "12 the bar's output faked a race; the bar ran $gates12 time(s)" ;;
    *"could not reach"*) bad "12 the bar's output faked an unreachable remote: $out12" ;;
    *) if [ "$rc12" = 1 ] && [ "$gates12" = 1 ]; then ok "12 the bar's own words cannot fake a race or an outage (one run, rc 1)"
       else bad "12 expected one bar run and rc 1 (rc $rc12, runs $gates12): $out12"; fi ;;
  esac
fi

# AC5 — an unreachable remote with no verdict is reported only after a PROBE of it fails. The push
#       URL is pointed at nothing while the fetch URL still works, so the push dies before the hook.
git remote set-url --push origin "$tmp/nowhere.git"
out5u=$(bash "$lander" 2>&1); rc5u=$?
git config --unset remote.origin.pushurl
case "$rc5u:$out5u" in
  1:*"could not reach origin"*"probe"*) ok "AC5 an unreachable push URL is reported after its probe fails" ;;
  *) bad "AC5 expected the probed-unreachable verdict at rc 1, got rc $rc5u: $out5u" ;;
esac

# 13 — ONE definition of dirty, in the lander and the hook alike (S3). When they disagreed at adopter ic
#      (ARCH-dWaryGatepost-1) the lander cleared a push the hook then refused. Compared as a STRING:
#      the failure this gates is a divergence in the flag.
DIRTY_PRED='git status --porcelain --ignore-submodules=untracked'
pm_hits=$(grep -cF -- "$DIRTY_PRED" "$HERE/push-main.sh" || true)
hk_hits=$(grep -cF -- "$DIRTY_PRED" "$SRC/.githooks/pre-push" || true)
if [ "${pm_hits:-0}" -ge 1 ] && [ "${hk_hits:-0}" -ge 1 ]; then
  ok "13 the lander and the hook share one dirty definition"
else
  bad "13 the dirty definition diverged: push-main.sh ${pm_hits:-0}, .githooks/pre-push ${hk_hits:-0} occurrence(s) of '$DIRTY_PRED'"
fi

# 14 — and the RETIRED spelling does not come back beside it, which is what a careless merge makes.
for f in "$HERE/push-main.sh" "$SRC/.githooks/pre-push"; do
  if grep -qE 'git status --porcelain -uno' "$f"; then bad "14 ${f##*/} carries the retired '-uno' dirty definition"
  else ok "14 ${f##*/} carries no retired dirty definition"; fi
done

# AC1 — a remote NOT named origin (adopter ic's node `d` names it after the project): the lander resolves the remote
#       first and reads ITS HEAD, and the hook reads the remote git names in $1. With no
#       GOV_DEFAULT_BRANCH exported, the pre-S1 lander exited 2 before its first fetch.
git init -q --template= --bare "$tmp/mirror.git"
setup_repo "$tmp/wi" mirror "$tmp/mirror.git"
git push -q --no-verify mirror main
git -C "$tmp/mirror.git" symbolic-ref HEAD refs/heads/main
git remote set-head mirror main >/dev/null 2>&1
git commit -q --allow-empty -m ci
out1i=$( ( unset GOV_DEFAULT_BRANCH; bash "$lander" 2>&1 ) ); rc1i=$?
if [ "$rc1i" -eq 0 ] && [ "$(git -C "$tmp/mirror.git" rev-parse main)" = "$(git rev-parse HEAD)" ]; then
  ok "AC1 a remote named mirror lands with no GOV_DEFAULT_BRANCH"
else
  bad "AC1 a remote named mirror did not land (rc $rc1i): $out1i"
fi
# ...and with SEVERAL remotes and none configured for the branch it refuses rather than guess (F2).
git remote add second "$tmp/remote.git"
out2r=$( ( unset GOV_DEFAULT_BRANCH; bash "$lander" 2>&1 ) ); rc2r=$?
case "$rc2r:$out2r" in
  2:*"GOV_REMOTE"*) ok "AC1 several remotes and none configured is refused, naming GOV_REMOTE" ;;
  *) bad "AC1 expected a refusal naming GOV_REMOTE with two remotes, got rc $rc2r: $out2r" ;;
esac
cd "$tmp" || exit 2

# ---- THE IN-PLACE LANDING FLAGS — TOOL-dDerivedDocket-2 -----------------------------------------
# A SECOND fixture, because these cases need a shape the one above does not have: a bare remote, a
# primary tree with the default branch checked out, and a LINKED WORKTREE on a run branch. Every arm
# below was observed RED against a staged break of the flag it covers before it landed — the push
# spelled as the local default branch, the carry set computed as T minus that branch, a precondition
# that accepts any two-parent HEAD, an observation failure sharing exit 2 with an argument refusal,
# an unrecognised argument falling through to the attended path, a prepare that merges the tip INTO
# the branch, and a conflict path that does not put the branch back.
#
# FOUR CASES PIN MESSAGE TEXT, and an edit to any of these strands its case silently — the case goes
# on passing for the wrong reason or fails for a reason that is not a defect. They are `--prepare`
# in case 18, `git merge origin/main` in case 19, `landed main on origin` in case 21b, and the whole
# merge subject in case 9. Change one of those strings and change its case in the same commit. The
# F7 arms pin a SHAPE as well: the carry line's `<sha8> · <build> ·` and its trailing `FOREIGN`.
git init -q --template= --bare "$tmp/remote2.git"
setup_repo "$tmp/work2" origin "$tmp/remote2.git"
echo seed > src-seed.txt; git add src-seed.txt; git commit -q -m seed
git push -q --no-verify origin main
git -C "$tmp/remote2.git" symbolic-ref HEAD refs/heads/main
git clone -q "$tmp/remote2.git" "$tmp/racer2"
git worktree add -q "$tmp/wt" -b feat main

build_main() {  # [commit] -> local main back onto it, the remote tip by default; the caller adds what it needs on top
  git -C "$tmp/work2" fetch -q origin
  git -C "$tmp/work2" reset -q --hard "${1:-origin/main}"
}
build_feat() {  # the run branch, off the remote tip, carrying one commit of this build
  git -C "$tmp/wt" checkout -q -B feat "$(git -C "$tmp/work2" rev-parse refs/remotes/origin/main)"
  echo "u1 $RANDOM" > "$tmp/wt/src-u1.txt"
  git -C "$tmp/wt" add src-u1.txt
  git -C "$tmp/wt" commit -q -m "TOOL-tFix-1: unit one"
}
run_wt() { ( cd "$tmp/wt" && bash "$lander" "$@" ) ; }

# 9 — --prepare makes the merge the whole design rests on: onto the ADVERTISED tip, branch moved
build_main; build_feat
oldb=$(git -C "$tmp/wt" rev-parse HEAD)
R=$(git ls-remote "$tmp/remote2.git" refs/heads/main | awk '{print $1}')
out9=$(run_wt --prepare --slug tFix 2>&1); rc9=$?
t=$(git -C "$tmp/wt" rev-parse HEAD)
p1=$(git -C "$tmp/wt" rev-parse HEAD^1); p2=$(git -C "$tmp/wt" rev-parse HEAD^2)
subj=$(git -C "$tmp/wt" log -1 --format=%s)
[ "$rc9" = 0 ] && [ "$p1" = "$R" ] && [ "$p2" = "$oldb" ] \
  && [ "$(git -C "$tmp/wt" rev-parse refs/heads/feat)" = "$t" ] \
  && [ "$(git -C "$tmp/wt" symbolic-ref --short HEAD)" = feat ] \
  && case "$subj" in "merge: tFix — land onto origin/main at ${R:0:8}") true ;; *) false ;; esac \
  && ok "9 prepared: first parent the advertised tip, second the old tip, branch moved, subject names the slug" \
  || bad "9 rc=$rc9 subj='$subj' p1=${p1:0:8} R=${R:0:8} p2=${p2:0:8} old=${oldb:0:8} $out9"
# 9b — and NO unit id in it: build_commit joins a commit to a unit by the id as a whole token, so an
# id here would make the landing merge some unit's build commit.
case "$subj" in *TOOL-*|*PLAY-*|*KICK-*|*DEPL-*) bad "9b the merge subject names a unit id: $subj" ;;
  *) ok "9b the merge subject names no unit id" ;; esac

# 10 — --prepared agrees with that, and writes nothing
st=$(git -C "$tmp/wt" rev-parse HEAD)$(git -C "$tmp/wt" rev-parse refs/heads/feat)$(git -C "$tmp/wt" status --porcelain)
out10=$(run_wt --prepared --slug tFix 2>&1); rc10=$?
st2=$(git -C "$tmp/wt" rev-parse HEAD)$(git -C "$tmp/wt" rev-parse refs/heads/feat)$(git -C "$tmp/wt" status --porcelain)
[ "$rc10" = 0 ] && [ "$st" = "$st2" ] && ok "10 --prepared 0 on a prepared HEAD, nothing moved" \
  || bad "10 rc=$rc10 $out10"

# 11 — the unattended kit's own build_commit answers the same before and after the prepare, which is
#      what the merge subject's missing unit id buys. The library is LOCATED and never spelled: this
#      file ships to adopters who install kits at their own prefix, or who carry no such kit at all,
#      and a skip that looks like a pass is indistinguishable from coverage.
lib=$(git -C "$SRC" ls-files -- '*lib-unattended.sh' 2>/dev/null | head -1)
if [ -n "$lib" ] && [ -f "$SRC/$lib" ]; then
  ( cd "$tmp/wt" && . "$SRC/$lib"
    build_commit "$(git rev-parse HEAD^2^)..HEAD^2" TOOL-tFix-1 memory/builds/tFix "" "" > "$tmp/bc-before" )
  ( cd "$tmp/wt" && . "$SRC/$lib"
    build_commit "$(git rev-parse HEAD^1)..HEAD" TOOL-tFix-1 memory/builds/tFix "" "" > "$tmp/bc-after" )
  if [ -s "$tmp/bc-before" ] && [ "$(cat "$tmp/bc-before")" = "$(cat "$tmp/bc-after")" ]; then
    ok "11 build_commit returns the same commit before and after --prepare"
  else
    bad "11 before=$(cat "$tmp/bc-before" 2>/dev/null) after=$(cat "$tmp/bc-after" 2>/dev/null)"
  fi
else
  skipped=1; echo "  skip — 11 build_commit: this tree carries no unattended-kit library, so the join this case grades does not exist here"
fi

# 12 — the hook refuses an unmarked worktree push; --land is accepted; and the foreign commit
#      sitting unpushed on local main stays there, which is the defect these flags close.
git -C "$tmp/work2" commit -q --allow-empty -m "TOOL-zOther-3: another build unit"
foreign=$(git -C "$tmp/work2" rev-parse HEAD)
if ( cd "$tmp/wt" && git push -q origin HEAD:refs/heads/main 2>/dev/null ); then
  bad "12 raw worktree push must be refused (no marker)"; else ok "12 raw worktree push refused"; fi
out12=$(run_wt --land --slug tFix 2>&1); rc12=$?
rem=$(git ls-remote "$tmp/remote2.git" refs/heads/main | awk '{print $1}')
[ "$rc12" = 0 ] && [ "$rem" = "$t" ] && ok "12b --land pushed exactly the prepared merge" \
  || bad "12b rc=$rc12 remote=${rem:0:8} T=${t:0:8} $out12"
if git -C "$tmp/remote2.git" merge-base --is-ancestor "$foreign" "$rem" 2>/dev/null; then
  bad "12c the foreign commit on local main reached the remote"
else ok "12c the foreign commit on local main did not reach the remote"; fi
[ -f "$(git -C "$tmp/wt" rev-parse --git-dir)/push-main-active" ] && bad "12d marker leaked" || ok "12d marker cleared"

# 13 — merged in, that same commit refuses the landing, and --carry names the sha --land names
build_main
git -C "$tmp/work2" commit -q --allow-empty -m "TOOL-zOther-4: another build unit again"
foreign2=$(git -C "$tmp/work2" rev-parse HEAD)
build_feat
git -C "$tmp/wt" merge -q --no-ff -m "merge local main" main
run_wt --prepare --slug tFix >/dev/null 2>&1
outc=$(run_wt --carry --slug tFix 2>&1); rcc=$?
outl=$(run_wt --land --slug tFix 2>&1); rcl=$?
rem2=$(git ls-remote "$tmp/remote2.git" refs/heads/main | awk '{print $1}')
[ "$rcc" = 1 ] && [ "$rcl" = 1 ] && [ "$rem2" = "$rem" ] \
  && case "$outc" in *"${foreign2:0:8}"*) true ;; *) false ;; esac \
  && case "$outl" in *"${foreign2:0:8}"*zOther*) true ;; *) false ;; esac \
  && ok "13 --carry and --land both refuse, both naming ${foreign2:0:8} as zOther, remote unchanged" \
  || bad "13 rcc=$rcc rcl=$rcl carry=$outc land=$outl"

# 14 — a carry of THIS build's own commit is not foreign and lands
build_main
mkdir -p "$tmp/work2/memory/builds/tFix"
echo note > "$tmp/work2/memory/builds/tFix/NOTE.md"
git -C "$tmp/work2" add memory/builds/tFix/NOTE.md
git -C "$tmp/work2" commit -q -m "records for this build"
ownc=$(git -C "$tmp/work2" rev-parse HEAD)
build_feat
git -C "$tmp/wt" merge -q --no-ff -m "merge local main" main
run_wt --prepare --slug tFix >/dev/null 2>&1
out14=$(run_wt --carry --slug tFix 2>&1); rc14=$?
out14b=$(run_wt --land --slug tFix 2>&1); rc14b=$?
rem=$(git ls-remote "$tmp/remote2.git" refs/heads/main | awk '{print $1}')
[ "$rc14" = 0 ] && [ "$rc14b" = 0 ] && [ "$rem" = "$(git -C "$tmp/wt" rev-parse HEAD)" ] \
  && case "$out14" in *"${ownc:0:8}"*tFix*) true ;; *) false ;; esac \
  && ok "14 a carry attributed to this build by its folder lands" \
  || bad "14 rc-carry=$rc14 rc-land=$rc14b carry=$out14 land=$out14b"

# 15 — and one that names no unit id and touches no build folder is `unknown`, which is foreign
build_main
echo x > "$tmp/work2/src-loose.txt"
git -C "$tmp/work2" add src-loose.txt
git -C "$tmp/work2" commit -q -m "a commit naming nothing"
unkn=$(git -C "$tmp/work2" rev-parse HEAD)
build_feat
git -C "$tmp/wt" merge -q --no-ff -m "merge local main" main
run_wt --prepare --slug tFix >/dev/null 2>&1
out15=$(run_wt --carry --slug tFix 2>&1); rc15=$?
[ "$rc15" = 1 ] && case "$out15" in *"${unkn:0:8}"*unknown*) true ;; *) false ;; esac \
  && ok "15 an unattributable carry is named unknown and refuses" || bad "15 rc=$rc15 $out15"

# F7 — OWNERSHIP IS CLAIMED ONLY AT A SUBJECT'S HEAD, AND THE BUILD FOLDERS DECIDE FIRST (closing diff
#      review round 1, F7). The rule these arms replace took the first unit id ANYWHERE in the subject
#      as the owner, before the folders. Each arm puts one commit on local main and merges it in.
build_carry() {  # subject · build folder to touch, or "" -> the carry's sha; B merged local main and is prepared
  build_main
  if [ -n "$2" ]; then
    mkdir -p "$tmp/work2/memory/builds/$2"
    echo "row $RANDOM" >> "$tmp/work2/memory/builds/$2/BACKLOG.md"
    git -C "$tmp/work2" add "memory/builds/$2/BACKLOG.md"
  fi
  git -C "$tmp/work2" commit -q --allow-empty -m "$1"
  git -C "$tmp/work2" rev-parse HEAD
  build_carry_branch
}
# The run branch merges local main as it stands and is prepared; nothing is printed.
build_carry_branch() {
  build_feat >/dev/null 2>&1
  git -C "$tmp/wt" merge -q --no-ff -m "merge local main" main >/dev/null 2>&1
  run_wt --prepare --slug tFix >/dev/null 2>&1
}
# F7a — the finding's own shape: another build's records commit, touching ONLY its own folder, whose
#       subject cites this build's unit id first. Before the fix `--land` published it unflagged.
f7a=$(build_carry "records(zOther): TOOL-tFix-1 closes behind TOOL-zOther-2" zOther)
remf7=$(git ls-remote "$tmp/remote2.git" refs/heads/main | awk '{print $1}')
outf7a=$(run_wt --land --slug tFix 2>&1); rcf7a=$?
[ "$rcf7a" = 1 ] && [ "$(git ls-remote "$tmp/remote2.git" refs/heads/main | awk '{print $1}')" = "$remf7" ] \
  && case "$outf7a" in *"${f7a:0:8} · zOther ·"*FOREIGN*) true ;; *) false ;; esac \
  && ok "F7a another build's commit citing this build's id first is FOREIGN, and --land refuses it with the remote unchanged" \
  || bad "F7a rc=$rcf7a $outf7a"
# F7b — a CITATION alone is no claim: no build folder, and this build's id cited after the head.
f7b=$(build_carry "records: TOOL-tFix-1 cited by a commit that claims nothing" "")
outf7b=$(run_wt --carry --slug tFix 2>&1); rcf7b=$?
[ "$rcf7b" = 1 ] && case "$outf7b" in *"${f7b:0:8} · unknown ·"*FOREIGN*) true ;; *) false ;; esac \
  && ok "F7b an id cited after the subject's head claims nothing, so the carry is unknown and refuses" \
  || bad "F7b rc=$rcf7b $outf7b"
# F7c — the reverse: every folder is this build's, and the head claims another build.
f7c=$(build_carry "records(zOther): disposes TOOL-tFix-1 in its home build" tFix)
outf7c=$(run_wt --carry --slug tFix 2>&1); rcf7c=$?
[ "$rcf7c" = 1 ] && case "$outf7c" in *"${f7c:0:8} · zOther ·"*FOREIGN*) true ;; *) false ;; esac \
  && ok "F7c a head claiming another build is FOREIGN even when every folder it touches is this build's" \
  || bad "F7c rc=$rcf7c $outf7c"
# F7d — ITS CONTROL: this build's head claim citing a foreign id, touching no folder, is this build's.
#       Without it, the three arms above pass on a rule that refuses every subject carrying an id.
f7d=$(build_carry "records(tFix): TOOL-zOther-3 is cited here, not owned" "")
outf7d=$(run_wt --carry --slug tFix 2>&1); rcf7d=$?
[ "$rcf7d" = 0 ] && case "$outf7d" in *"${f7d:0:8} · tFix ·"*) true ;; *) false ;; esac \
  && ok "F7d control — this build's head claim citing another build's id is this build's and does not refuse" \
  || bad "F7d rc=$rcf7d $outf7d"
# F7e — a `<verb>(<unit id>):` head claims the build the id names (TOOL-aAnsweredPark-7). Before it the
#       scope read whole, as a build named by the whole unit id, and this build's own unit commit refused.
f7e=$(build_carry "feat(TOOL-tFix-1): unit-scoped work of this build" tFix)
outf7e=$(run_wt --carry --slug tFix 2>&1); rcf7e=$?
[ "$rcf7e" = 0 ] && case "$outf7e" in *"${f7e:0:8} · tFix ·"*) true ;; *) false ;; esac \
  && case "$outf7e" in *FOREIGN*) false ;; *) true ;; esac \
  && ok "F7e a head scoped by this build's unit id is this build's and does not refuse" \
  || bad "F7e rc=$rcf7e $outf7e"
# F7f — another build's unit id as the scope claims THAT build, so it is FOREIGN by name.
f7f=$(build_carry "feat(TOOL-zOther-2): another build's unit scope" tFix)
outf7f=$(run_wt --carry --slug tFix 2>&1); rcf7f=$?
[ "$rcf7f" = 1 ] && case "$outf7f" in *"${f7f:0:8} · zOther ·"*FOREIGN*) true ;; *) false ;; esac \
  && ok "F7f a head scoped by another build's unit id is that build's and FOREIGN" \
  || bad "F7f rc=$rcf7f $outf7f"
# F7g — ITS CONTROL: a scope that only looks like a unit id has no slug in its middle and reads as
#       itself. Without it, F7e and F7f pass on a rule that strips every `FAMILY-…-n` scope.
f7g=$(build_carry "feat(TOOL-x-1): a scope that only looks like a unit id" tFix)
outf7g=$(run_wt --carry --slug tFix 2>&1); rcf7g=$?
[ "$rcf7g" = 1 ] && case "$outf7g" in *"${f7g:0:8} · TOOL-x-1 ·"*FOREIGN*) true ;; *) false ;; esac \
  && ok "F7g control — a scope whose middle is no slug reads as itself and is FOREIGN" \
  || bad "F7g rc=$rcf7g $outf7g"

# F7h to F7r — A MERGE THAT ONLY BRINGS IN THE DEFAULT BRANCH IS ITS FIRST PARENT'S (TOOL-aQueuedLanding-3).
#      Each arm to F7o starts local main at $ownc, this build's commit that case 14 landed, and makes there one
#      merge whose subject names no build. It reads that merge's own carry line whole, since another
#      build's side commit prints a FOREIGN line of its own.
write_loose_merge() {  # [-m subject] rev… -> local main merges them, by default under a subject that names nothing
  local subj="a merge naming nothing"
  [ "$1" != -m ] || { subj=$2; shift 2; }
  git -C "$tmp/work2" merge -q --no-ff -m "$subj" "$@" >/dev/null 2>&1
}
# One refusal arm: --carry exits 1 and the merge's own line names the build given and says FOREIGN.
check_foreign_merge() {  # arm · that build · what the arm shows
  local m s out rc
  m=$(git -C "$tmp/work2" rev-parse HEAD); s=$(git -C "$tmp/work2" log -1 --format=%s)
  build_carry_branch
  out=$(run_wt --carry --slug tFix 2>&1); rc=$?
  [ "$rc" = 1 ] && case "$out" in *"carry ${m:0:8} · $2 · $s  FOREIGN"*) true ;; *) false ;; esac \
    && ok "$1 $3" || bad "$1 rc=$rc merge=${m:0:8} $out"
}
# Its counterpart: HEAD is a merge, --carry exits 0, the merge's own line names this build, and no line says FOREIGN.
check_own_merge() {  # arm · what the arm shows
  local m out rc
  m=$(git -C "$tmp/work2" rev-parse HEAD)
  build_carry_branch
  out=$(run_wt --carry --slug tFix 2>&1); rc=$?
  [ "$rc" = 0 ] && git -C "$tmp/work2" rev-parse -q --verify "$m^2" >/dev/null && case "$out" in *FOREIGN*) false ;; *"carry ${m:0:8} · tFix · "*) true ;; *) false ;; esac \
    && ok "$1 $2" || bad "$1 rc=$rc merge=${m:0:8} $out"
}
# F7h — the false alarm itself: an own commit merged with the tip is this build's, and it lands.
build_main "$ownc"
git -C "$tmp/work2" commit -q --allow-empty -m "TOOL-tFix-2: own"
write_loose_merge origin/main
f7h=$(git -C "$tmp/work2" rev-parse HEAD)
build_carry_branch
outf7h=$(run_wt --carry --slug tFix 2>&1); rcf7h=$?
outf7hl=$(run_wt --land --slug tFix 2>&1); rcf7hl=$?
[ "$rcf7h" = 0 ] && [ "$rcf7hl" = 0 ] \
  && case "$outf7h" in *FOREIGN*) false ;; *"carry ${f7h:0:8} · tFix · a merge naming nothing"*) true ;; *) false ;; esac \
  && git -C "$tmp/remote2.git" merge-base --is-ancestor "$f7h" refs/heads/main 2>/dev/null \
  && ok "F7h a merge of the default branch onto this build's commit is this build's, and --land publishes it" \
  || bad "F7h rc-carry=$rcf7h rc-land=$rcf7hl carry=$outf7h land=$outf7hl"
# F7i — two such merges in a row: the second one's first parent is the first one.
build_main "$ownc"
git -C "$tmp/work2" commit -q --allow-empty -m "TOOL-tFix-3: own, not the commit F7h landed"
write_loose_merge origin/main^2; f7i1=$(git -C "$tmp/work2" rev-parse HEAD)
write_loose_merge origin/main; f7i2=$(git -C "$tmp/work2" rev-parse HEAD)
build_carry_branch
outf7i=$(run_wt --carry --slug tFix 2>&1); rcf7i=$?
[ "$rcf7i" = 0 ] && [ "$(git -C "$tmp/work2" rev-parse "$f7i2^1")" = "$f7i1" ] \
  && case "$outf7i" in *"carry ${f7i1:0:8} · tFix · a merge naming nothing"*) true ;; *) false ;; esac \
  && case "$outf7i" in *"carry ${f7i2:0:8} · tFix · a merge naming nothing"*) true ;; *) false ;; esac \
  && case "$outf7i" in *FOREIGN*) false ;; *) true ;; esac \
  && ok "F7i a merge onto such a merge is read through to this build's commit" \
  || bad "F7i rc=$rcf7i first=${f7i1:0:8} second=${f7i2:0:8} $outf7i"
# F7j, F7k — a parent the remote does not hold keeps the merge unknown, as the second or as the third.
f7side=$(git -C "$tmp/work2" commit-tree -p "$ownc" -m "TOOL-zOther-1: an unlanded side commit" "$ownc^{tree}")
build_main "$ownc"
git -C "$tmp/work2" commit -q --allow-empty -m "TOOL-tFix-2: own"
write_loose_merge "$f7side"
check_foreign_merge F7j unknown "a merge of another build's unlanded commit stays unknown and FOREIGN"
build_main "$ownc"
git -C "$tmp/work2" commit -q --allow-empty -m "TOOL-tFix-2: own"
write_loose_merge origin/main "$f7side"
check_foreign_merge F7k unknown "an octopus with the tip second and that commit third stays unknown and FOREIGN"
# F7l — the merge commit itself adds a file of another build's folder, and the folder still answers first.
build_main "$ownc"
git -C "$tmp/work2" commit -q --allow-empty -m "TOOL-tFix-2: own"
write_loose_merge --no-commit origin/main
mkdir -p "$tmp/work2/memory/builds/zOther"
echo row > "$tmp/work2/memory/builds/zOther/BACKLOG.md"
git -C "$tmp/work2" add memory/builds/zOther/BACKLOG.md
git -C "$tmp/work2" commit -q -m "a merge naming nothing"
check_foreign_merge F7l zOther "a merge that itself edits another build's folder is that build's and FOREIGN"
# F7m, F7n — the first parent's own answer is the merge's: unknown stays unknown, another build's its own.
build_main "$ownc"
git -C "$tmp/work2" commit -q --allow-empty -m "a loose commit"
write_loose_merge origin/main
check_foreign_merge F7m unknown "a merge onto a commit naming nothing stays unknown and FOREIGN"
build_main "$ownc"
git -C "$tmp/work2" commit -q --allow-empty -m "TOOL-zOther-2: another build's commit"
write_loose_merge origin/main
check_foreign_merge F7n zOther "a merge onto another build's commit is that build's and FOREIGN"
# F7o — the first parent has already landed, so it says nothing about who made the merge. The merge is git's
#       own, so the first parent alone refuses it.
build_main "$ownc"
write_loose_merge origin/main
check_foreign_merge F7o unknown "a merge onto this build's landed commit stays unknown and FOREIGN"
# F7p to F7r — A MERGE WHOSE TREE IS NOT GIT'S OWN stays unknown (closing review round 1, H1). Another build
#      lands two versions of a file in its folder and of one outside. Each arm starts at the first version,
#      merges the second in and puts something back, which `git show` on the merge does not list. Before both
#      versions lands a file the remote marks generated, which F7w re-renders.
git -C "$tmp/racer2" pull -q; mkdir -p "$tmp/racer2/memory/builds/zOther"
echo g1 > "$tmp/racer2/gen.txt"; echo "gen.txt merge=ours" > "$tmp/racer2/.gitattributes"
git -C "$tmp/racer2" add gen.txt .gitattributes; git -C "$tmp/racer2" commit -q -m "TOOL-zOther-5: a generated file"
for v in 1 2; do
  echo "v$v" > "$tmp/racer2/memory/builds/zOther/BACKLOG.md"; echo "v$v" > "$tmp/racer2/src-zother.txt"
  printf '%s\n' "v$v" 2 3 4 5 6 7 8 9 > "$tmp/racer2/src-long.txt"   # room for a second edit that does not conflict
  git -C "$tmp/racer2" add memory/builds/zOther/BACKLOG.md src-zother.txt src-long.txt
  git -C "$tmp/racer2" commit -q -m "TOOL-zOther-5: version $v"
done
git -C "$tmp/racer2" push -q origin main
build_main; build_main origin/main^
git -C "$tmp/work2" commit -q --allow-empty -m "TOOL-tFix-2: own"
write_loose_merge --no-commit origin/main
git -C "$tmp/work2" checkout -q HEAD -- memory/builds/zOther
git -C "$tmp/work2" commit -q -m "a merge naming nothing"
check_foreign_merge F7p unknown "a merge that puts another build's folder back to the first parent's copy is FOREIGN"
build_main origin/main^
git -C "$tmp/work2" commit -q --allow-empty -m "TOOL-tFix-2: own"
write_loose_merge -s ours origin/main
check_foreign_merge F7q unknown "a merge made with -s ours is FOREIGN"
build_main origin/main^
git -C "$tmp/work2" commit -q --allow-empty -m "TOOL-tFix-2: own"
write_loose_merge origin/main
git -C "$tmp/work2" checkout -q HEAD^1 -- src-zother.txt
git -C "$tmp/work2" commit -q --amend --no-edit
check_foreign_merge F7r unknown "a clean merge amended to revert a landed file outside every build folder is FOREIGN"
# F7s to F7z — A MERGE THAT NAMES THIS BUILD KEEPS THE NAME ONLY BY ITS CONTENT (TOOL-aProvenMerge-1). Each arm
#      starts at the first version, as F7p does. Its merge claims this build by subject, but F7u's by folder.
named="merge: TOOL-tFix-2 the default branch"
build_own() {  # [file · line] -> local main at the first version, plus this build's commit, which appends the line
  build_main origin/main^
  [ "$#" = 0 ] || { echo "$2" >> "$tmp/work2/$1"; git -C "$tmp/work2" add "$1"; }
  git -C "$tmp/work2" commit -q --allow-empty -m "TOOL-tFix-2: own"
}
# F7s — THE CONTROL: the honest merge. Without it, F7t to F7z pass on a rule that refuses every named merge.
build_own; write_loose_merge -m "$named" origin/main
check_own_merge F7s "control — a named clean merge of the default branch is this build's and does not refuse"
# F7t — git's own merge, amended to put a landed file back.
build_own; write_loose_merge -m "$named" origin/main
git -C "$tmp/work2" checkout -q HEAD^1 -- src-zother.txt
git -C "$tmp/work2" commit -q --amend --no-edit
check_foreign_merge F7t unknown "a named merge that puts a landed file back is FOREIGN"
# F7u — the subject claims nothing, this build's folder answers, and another build's folder is put back unlisted.
build_own; write_loose_merge --no-commit origin/main
git -C "$tmp/work2" checkout -q HEAD -- memory/builds/zOther
echo u >> "$tmp/work2/memory/builds/tFix/NOTE.md"
git -C "$tmp/work2" commit -q -a -m "a merge naming nothing"
check_foreign_merge F7u unknown "a merge this build's folder answers for, putting another build's folder back, is FOREIGN"
# F7v — git's own merge again, but of a commit that is another build's and has not landed.
build_own; write_loose_merge -m "$named" "$f7side"
check_foreign_merge F7v unknown "a named merge of another build's unlanded commit is FOREIGN"
# F7w — every hand edit the rule allows, in one merge: a conflict outside the build folders, this build's folder,
#       a file the remote marks generated, and the generated map.
build_own src-zother.txt mine; write_loose_merge -m "$named" origin/main
echo "v2 and mine" > "$tmp/work2/src-zother.txt"; echo g2 > "$tmp/work2/gen.txt"
echo w >> "$tmp/work2/memory/builds/tFix/NOTE.md"
mkdir -p "$tmp/work2/memory/map/generated"; echo m > "$tmp/work2/memory/map/generated/MAP.md"
git -C "$tmp/work2" add -A; git -C "$tmp/work2" commit -q -m "$named"
check_own_merge F7w "a named merge holding only the allowed hand edits is this build's and does not refuse"
# F7x — a conflict resolved by hand excuses no other file, and neither does this build's own unlanded word that
#       the other file is generated.
build_own .gitattributes "src-seed.txt merge=ours"
echo mine >> "$tmp/work2/src-zother.txt"; git -C "$tmp/work2" commit -q -a -m "TOOL-tFix-2: own too"
write_loose_merge -m "$named" origin/main
echo "v2 and mine" > "$tmp/work2/src-zother.txt"; echo rewritten > "$tmp/work2/src-seed.txt"
git -C "$tmp/work2" commit -q -a -m "$named"
check_foreign_merge F7x unknown "a file rewritten beside a resolved conflict is FOREIGN, though this build marks it generated"
# F7y — a conflict in another build's folder, kept whole at the first parent's copy, which `git show` does not list.
build_own memory/builds/zOther/BACKLOG.md mine; write_loose_merge -m "$named" origin/main
git -C "$tmp/work2" checkout -q --ours -- memory/builds/zOther
git -C "$tmp/work2" commit -q -a -m "$named"
check_foreign_merge F7y unknown "a named merge that resolves a conflict in another build's folder is FOREIGN"
# F7z — an octopus, its tree git's own and its third parent another build's unlanded commit.
build_own; write_loose_merge -m "$named" origin/main "$f7side"
check_foreign_merge F7z unknown "a named octopus with the tip second and that commit third is FOREIGN"
# F7aa to F7af — the closing review of that unit, round 1. F7aa and F7ab: this build's own unlanded word that a
#       file is generated makes git drop the landed edit without a conflict, once the driver is set as
#       check-wiring sets it. A re-merge that reads the same word drops it too, and finds the merge clean.
git -C "$tmp/work2" config merge.ours.driver true
build_own .gitattributes "src-long.txt merge=ours"
echo mine >> "$tmp/work2/src-long.txt"; git -C "$tmp/work2" commit -q -a -m "TOOL-tFix-2: own too"
f7mark=$(git -C "$tmp/work2" rev-parse HEAD)
write_loose_merge -m "$named" origin/main
check_foreign_merge F7aa unknown "a named merge that this build's own unlanded merge=ours made drop a landed edit is FOREIGN"
build_main "$f7mark"; write_loose_merge origin/main
check_foreign_merge F7ab unknown "the same merge under a subject naming nothing is FOREIGN"
git -C "$tmp/work2" config --unset merge.ours.driver
# F7ac — a merge that keeps the old pointer of a submodule whose own setting hides it from `git diff`. Both
#       pointers are this build's and unlanded, so no later case meets a submodule.
build_own .gitmodules $'[submodule "sub"]\n\tpath = sub\n\turl = ./sub\n\tignore = all'
git -C "$tmp/work2" update-index --add --cacheinfo "160000,$ownc,sub"; git -C "$tmp/work2" commit -q -m "TOOL-tFix-2: a submodule"
f7old=$(git -C "$tmp/work2" rev-parse HEAD)
git -C "$tmp/work2" update-index --cacheinfo "160000,$f7side,sub"; git -C "$tmp/work2" commit -q -m "TOOL-tFix-3: its pointer moves"
f7new=$(git -C "$tmp/work2" rev-parse HEAD)
build_main "$f7old"; write_loose_merge -m "$named" -s ours "$f7new"
check_foreign_merge F7ac unknown "a named merge that keeps the old pointer of a submodule set to ignore = all is FOREIGN"
# F7ad — A CREDIT ARM: the second parent brings a commit, this build's own. F7s and F7w bring none, so they pass on
#       a rule that refuses every named merge that does.
build_main origin/main^; echo unit > "$tmp/work2/src-unit.txt"; git -C "$tmp/work2" add src-unit.txt
git -C "$tmp/work2" commit -q -m "TOOL-tFix-3: unit"; f7unit=$(git -C "$tmp/work2" rev-parse HEAD)
build_own; write_loose_merge -m "merge: TOOL-tFix-3 the unit" "$f7unit"
check_own_merge F7ad "a named merge of this build's own unlanded unit is this build's and does not refuse"
# F7ae — a landed file moved into this build's folder, which a diff that follows renames lists only at its new place.
build_own; write_loose_merge -m "$named" origin/main
git -C "$tmp/work2" mv src-seed.txt memory/builds/tFix/; git -C "$tmp/work2" commit -q --amend --no-edit
check_foreign_merge F7ae unknown "a named merge that moves a landed file into this build's folder is FOREIGN"
# F7af — A FAILED READ REFUSES: F7s's merge, with one of the check's four git reads failing at a time. The shim
#       prints the real answer and then exits 128, so only the test of the exit can refuse.
mkdir -p "$tmp/git-bin"
printf '#!/usr/bin/env bash\ncase " $* " in *"$F7AF_FAILS"*) "%s" "$@"; exit 128 ;; esac\nexec "%s" "$@"\n' "$(type -P git)" "$(type -P git)" > "$tmp/git-bin/git"
chmod +x "$tmp/git-bin/git"; f7path=$(cd "$tmp/git-bin" && pwd):$PATH
build_own; write_loose_merge -m "$named" origin/main; f7af=$(git -C "$tmp/work2" rev-parse HEAD)
build_carry_branch
for f7call in '^@ ' ' --no-merges ' ' merge-tree ' ' --no-renames '; do
  outf7af=$(PATH=$f7path F7AF_FAILS=$f7call run_wt --carry --slug tFix 2>&1); rcf7af=$?
  [ "$rcf7af" = 1 ] && case "$outf7af" in *"carry ${f7af:0:8} · unknown · $named  FOREIGN"*) true ;; *) false ;; esac \
    && ok "F7af a named merge is FOREIGN while the git read with '$f7call' fails" || bad "F7af '$f7call' rc=$rcf7af $outf7af"
done
# F7ag to F7aj — A COMMIT TOUCHES THE FOLDER A MOVED FILE LEFT, AND A FILE WHOSE NAME GIT QUOTES (TOOL-aProvenMerge-2).
#      Each arm is one commit on the remote tip that is no merge. Git's defaults list a moved file only at its new
#      place, and put a non-ASCII name in quotes, so the first three read as this build's.
build_main; git -C "$tmp/work2" mv memory/builds/zOther/BACKLOG.md memory/builds/tFix/MOVED.md
git -C "$tmp/work2" commit -q -m "records(tFix): moves it"
check_foreign_merge F7ag zOther "a commit claiming this build that moves another build's file into this build's folder is FOREIGN"
build_main; git -C "$tmp/work2" mv memory/builds/zOther/BACKLOG.md memory/builds/tFix/MOVED.md
git -C "$tmp/work2" commit -q -m "records: moves it"
check_foreign_merge F7ah zOther "the same move under a subject that claims nothing is FOREIGN"
build_main; f7name=memory/builds/zOther/$'\303\251.md'; echo e > "$tmp/work2/$f7name"
git -C "$tmp/work2" add "$f7name"; git -C "$tmp/work2" commit -q -m "records(tFix): writes it"
check_foreign_merge F7ai zOther "a commit claiming this build that writes a file with a non-ASCII name in another build's folder is FOREIGN"
# F7aj — THEIR CONTROL: a move inside this build's folder. Its subject claims nothing, so the folder list alone
#        answers. Without it, the arms above pass on a rule that refuses every move.
build_main; git -C "$tmp/work2" mv memory/builds/tFix/NOTE.md memory/builds/tFix/NOTE2.md
git -C "$tmp/work2" commit -q -m "records: moves it inside"; f7aj=$(git -C "$tmp/work2" rev-parse HEAD)
build_carry_branch
outf7aj=$(run_wt --carry --slug tFix 2>&1); rcf7aj=$?
[ "$rcf7aj" = 0 ] && case "$outf7aj" in *FOREIGN*) false ;; *"carry ${f7aj:0:8} · tFix · records: moves it inside"*) true ;; *) false ;; esac \
  && ok "F7aj control — a move inside this build's own folder is this build's and does not refuse" \
  || bad "F7aj rc=$rcf7aj $outf7aj"

# 16 — a single-parent records commit on top of T is accepted, and HEAD is what gets pushed
build_main; build_feat
run_wt --prepare --slug tFix >/dev/null 2>&1
git -C "$tmp/wt" commit -q --allow-empty -m "close records"
out16p=$(run_wt --prepared --slug tFix 2>&1); rc16p=$?
out16=$(run_wt --land --slug tFix 2>&1); rc16=$?
rem=$(git ls-remote "$tmp/remote2.git" refs/heads/main | awk '{print $1}')
[ "$rc16p" = 0 ] && [ "$rc16" = 0 ] && [ "$rem" = "$(git -C "$tmp/wt" rev-parse HEAD)" ] \
  && ok "16 a records commit on the prepared merge lands, HEAD and not T being what was pushed" \
  || bad "16 rc-prepared=$rc16p rc-land=$rc16 prepared=$out16p land=$out16"

# 17 — a SECOND merge on top of it is not a prepared merge, and both readers say so
build_main
git -C "$tmp/wt" checkout -q -B side "$(git -C "$tmp/work2" rev-parse refs/remotes/origin/main)"
echo s > "$tmp/wt/src-side.txt"; git -C "$tmp/wt" add src-side.txt; git -C "$tmp/wt" commit -q -m "a side line"
build_feat
run_wt --prepare --slug tFix >/dev/null 2>&1
git -C "$tmp/wt" merge -q --no-ff -m "a second merge" side
out17p=$(run_wt --prepared --slug tFix 2>&1); rc17p=$?
out17=$(run_wt --land --slug tFix 2>&1); rc17=$?
rem2=$(git ls-remote "$tmp/remote2.git" refs/heads/main | awk '{print $1}')
[ "$rc17p" = 1 ] && [ "$rc17" = 1 ] && [ "$rem2" = "$rem" ] \
  && ok "17 a second merge on the prepared one is refused by --prepared and by --land alike" \
  || bad "17 rc-prepared=$rc17p rc-land=$rc17 $out17"

# 18 — the attended reconcile shape (a plain merge of the remote INTO the branch) is refused, and
#      the refusal names the flag that makes the right shape
build_main; build_feat
git -C "$tmp/racer2" pull -q; git -C "$tmp/racer2" commit -q --allow-empty -m "remote moved"
git -C "$tmp/racer2" push -q origin main
git -C "$tmp/wt" fetch -q origin main
git -C "$tmp/wt" merge -q --no-ff -m "reconcile" FETCH_HEAD
out18p=$(run_wt --prepared --slug tFix 2>&1); rc18p=$?
out18=$(run_wt --land --slug tFix 2>&1); rc18=$?
[ "$rc18p" = 1 ] && [ "$rc18" = 1 ] && case "$out18" in *--prepare*) true ;; *) false ;; esac \
  && ok "18 a plain reconcile is refused and the refusal names --prepare" \
  || bad "18 rc-prepared=$rc18p rc-land=$rc18 $out18"

# 19 — a conflicting prepare leaves the branch exactly where it was, checked out, with a clean tree
build_main; build_feat
git -C "$tmp/racer2" pull -q; echo racer > "$tmp/racer2/src-seed.txt"; git -C "$tmp/racer2" add src-seed.txt
git -C "$tmp/racer2" commit -q -m "racer edits seed"; git -C "$tmp/racer2" push -q origin main
echo mine > "$tmp/wt/src-seed.txt"; git -C "$tmp/wt" add src-seed.txt
git -C "$tmp/wt" commit -q -m "TOOL-tFix-2: mine edits seed"
before19=$(git -C "$tmp/wt" rev-parse refs/heads/feat)
out19=$(run_wt --prepare --slug tFix 2>&1); rc19=$?
[ "$rc19" = 1 ] \
  && [ "$(git -C "$tmp/wt" rev-parse refs/heads/feat)" = "$before19" ] \
  && [ "$(git -C "$tmp/wt" symbolic-ref --short HEAD 2>/dev/null)" = feat ] \
  && [ -z "$(git -C "$tmp/wt" status --porcelain)" ] \
  && case "$out19" in *"git merge origin/main"*) true ;; *) false ;; esac \
  && ok "19 conflict: branch unmoved, HEAD on it, tree clean, the reconcile to run named" \
  || bad "19 rc=$rc19 head=$(git -C "$tmp/wt" symbolic-ref --short HEAD 2>/dev/null) $out19"

# 20 — the remote advancing DURING the gate re-prepares onto the new tip and lands, with the merge
#      that was already graded still an ancestor of what is finally pushed
build_main
git -C "$tmp/wt" checkout -q -B feat "$(git -C "$tmp/work2" rev-parse refs/remotes/origin/main)"
echo u2 > "$tmp/wt/src-u2.txt"; git -C "$tmp/wt" add src-u2.txt
git -C "$tmp/wt" commit -q -m "TOOL-tFix-3: unit three"
run_wt --prepare --slug tFix >/dev/null 2>&1
t20=$(git -C "$tmp/wt" rev-parse HEAD)
touch "$tmp/race2-once"
out20=$(run_wt --land --slug tFix 2>&1); rc20=$?
rm -f "$tmp/race2-once"
rem=$(git ls-remote "$tmp/remote2.git" refs/heads/main | awk '{print $1}')
[ "$rc20" = 0 ] && [ "$rem" = "$(git -C "$tmp/wt" rev-parse HEAD)" ] \
  && git -C "$tmp/wt" merge-base --is-ancestor "$t20" "$rem" \
  && ok "20 raced, re-prepared, landed; the first prepared merge is an ancestor of the pushed tip" \
  || bad "20 rc=$rc20 $out20"

# 20b — TOOL-dMendedMail-15 AC5: a remote that moves during EVERY gate ends the landing at the default three
#      attempts, exit 1, never re-preparing without end. The stub moves it for six gates at most, so a lander
#      that leaves the attempt count where it was after a race lands on the seventh and this row reds.
build_main; build_feat
git -C "$tmp/racer2" pull -q
run_wt --prepare --slug tFix >/dev/null 2>&1
echo 6 > "$tmp/race2-left"
out20b=$( unset GOV_PUSH_MAIN_MAX_RETRIES; run_wt --land --slug tFix 2>&1 ); rc20b=$?
left20b=$(cat "$tmp/race2-left"); rm -f "$tmp/race2-left"
case "$rc20b|$left20b|$out20b" in
  "1|3|"*"attempt 1/3"*"attempt 2/3"*"attempt 3/3"*"moving faster than the gate (3 attempts exhausted)"*)
    ok "20b a remote moving during every gate ends --land after three attempts, exit 1" ;;
  *) bad "20b rc=$rc20b, $left20b of 6 races left: $out20b" ;;
esac

# SG AC3b (TOOL-aSignalledHook-1, closing review round 1) — the --land path, the one 69e0ff0f took: a
#      prepared merge pushed through the killed-hook stand-in from SG AC3 is reported landed UNGATED
#      and exits 4. SG AC3 drives only the attended path, so this guard could be deleted unseen.
build_main
git -C "$tmp/wt" checkout -q -B feat "$(git -C "$tmp/work2" rev-parse refs/remotes/origin/main)"
echo u3 > "$tmp/wt/src-u3.txt"; git -C "$tmp/wt" add src-u3.txt
git -C "$tmp/wt" commit -q -m "TOOL-tFix-4: unit four"
run_wt --prepare --slug tFix >/dev/null 2>&1
t3b=$(git -C "$tmp/wt" rev-parse HEAD)
(cd "$tmp/wt" && set_trusted_hooks "$tmp/killed-hook")
out3b=$( ( unset GOV_GATE_CMD_TEST; run_wt --land --slug tFix 2>&1 ) ); rc3b=$?
(cd "$tmp/wt" && set_trusted_hooks .githooks)
case "$rc3b|$(git ls-remote "$tmp/remote2.git" refs/heads/main | awk '{print $1}')|$out3b" in
  "4|$t3b|"*"landed UNGATED"*) ok "SG AC3b --land through a hook that left no allow record reports landed UNGATED and exits 4" ;;
  0*) bad "SG AC3b --land called a push with no hook verdict landed (rc 0): $out3b" ;;
  *) bad "SG AC3b expected rc 4, the remote at ${t3b:0:8} and landed UNGATED, got rc $rc3b: $out3b" ;;
esac

# 21 — a MISTYPED flag refuses instead of falling through to the attended path, which from this tree
#      would push the local default branch. Run where that fallthrough would actually land.
rembefore=$(git ls-remote "$tmp/remote2.git" refs/heads/main | awk '{print $1}')
out21=$( cd "$tmp/work2" && git checkout -q main && bash "$lander" --lnad 2>&1 ); rc21=$?
remafter=$(git ls-remote "$tmp/remote2.git" refs/heads/main | awk '{print $1}')
[ "$rc21" = 2 ] && [ "$rembefore" = "$remafter" ] && ok "21 --lnad exits 2 and pushes nothing" \
  || bad "21 rc=$rc21 $out21"
# 21b — and the no-argument invocation is still the BASE attended landing
out21b=$( cd "$tmp/work2" && bash "$lander" 2>&1 ); rc21b=$?
[ "$rc21b" = 0 ] && case "$out21b" in *"landed main on origin"*) true ;; *) false ;; esac \
  && ok "21b the no-argument invocation still lands from the primary tree" || bad "21b rc=$rc21b $out21b"

# RE AC7 (TOOL-dTotalRecall-24 S5) — EACH LANDING PATH APPENDS THE LANDED RANGE'S RECORD EVENTS to the
#      node's change feed, the common dir's `gov-feed.log` the worktree and the primary tree share: a
#      run branch carrying a record commit lands through --land, then a record commit on the primary
#      tree's default branch lands through the attended path. Staged RED by deleting either success
#      branch's `add_record_events` call: that landing's line is absent.
re_feed="$(git -C "$tmp/work2" rev-parse --path-format=absolute --git-common-dir)/gov-feed.log"
build_main; build_feat
mkdir -p "$tmp/wt/memory"; echo "r $RANDOM" > "$tmp/wt/memory/land.md"; git -C "$tmp/wt" add memory/land.md
git -C "$tmp/wt" commit -q -m "TOOL-tFix-5: a record"; re_c=$(git -C "$tmp/wt" rev-parse HEAD)
re_out=$(run_wt --prepare --slug tFix 2>&1 && run_wt --land --slug tFix 2>&1); re_rc=$?
printf -v re_l 'refs/heads/main\trecord\t%s\t%s' "$(git -C "$tmp/wt" rev-parse "$re_c:memory/land.md")" "$re_c"
[ "$re_rc" = 0 ] && cut -f2-5 "$re_feed" 2>/dev/null | grep -qxF "$re_l" \
  && ok "RE AC7 --land appends the landed record commit's event to the feed" \
  || bad "RE AC7 --land (rc $re_rc) left no record event for ${re_c:0:8} in the feed: $re_out"
build_main; git -C "$tmp/work2" checkout -q main
mkdir -p "$tmp/work2/memory"; echo "a $RANDOM" > "$tmp/work2/memory/attended.md"; git -C "$tmp/work2" add memory/attended.md
git -C "$tmp/work2" commit -q -m "a record, landed attended"; re_c=$(git -C "$tmp/work2" rev-parse HEAD)
re_out=$( cd "$tmp/work2" && bash "$lander" 2>&1 ); re_rc=$?
printf -v re_l 'refs/heads/main\trecord\t%s\t%s' "$(git -C "$tmp/work2" rev-parse "$re_c:memory/attended.md")" "$re_c"
[ "$re_rc" = 0 ] && cut -f2-5 "$re_feed" 2>/dev/null | grep -qxF "$re_l" \
  && ok "RE AC7 the attended path appends the landed record commit's event to the feed" \
  || bad "RE AC7 the attended landing (rc $re_rc) left no record event for ${re_c:0:8} in the feed: $re_out"

# 22 — an OBSERVATION failure exits 3 and never 2, so a driver cannot read a network fault as a
#      misdeclared flag. Two causes, one code.
git -C "$tmp/wt" symbolic-ref -d refs/remotes/origin/HEAD 2>/dev/null || true
out22=$( cd "$tmp/wt" && unset GOV_DEFAULT_BRANCH && bash "$lander" --carry --slug tFix 2>&1 ); rc22=$?
[ "$rc22" = 3 ] && ok "22 an undeterminable default branch exits 3" || bad "22 rc=$rc22 $out22"
build_main
git -C "$tmp/wt" checkout -q -B feat "$(git -C "$tmp/work2" rev-parse refs/remotes/origin/main)"
echo u4 > "$tmp/wt/src-u4.txt"; git -C "$tmp/wt" add src-u4.txt
git -C "$tmp/wt" commit -q -m "TOOL-tFix-4: unit four"
run_wt --prepare --slug tFix >/dev/null 2>&1
remb=$(git ls-remote "$tmp/remote2.git" refs/heads/main | awk '{print $1}')
git -C "$tmp/wt" remote set-url origin "$tmp/gone.git"
out22b=$(run_wt --carry --slug tFix 2>&1); rc22b=$?
out22c=$(run_wt --prepared --slug tFix 2>&1); rc22c=$?
git -C "$tmp/wt" remote set-url origin "$tmp/remote2.git"
rema=$(git ls-remote "$tmp/remote2.git" refs/heads/main | awk '{print $1}')
[ "$rc22b" = 3 ] && [ "$rc22c" = 3 ] && [ "$remb" = "$rema" ] \
  && ok "22b an unreachable remote exits 3 from both read-only flags, and pushes nothing" \
  || bad "22b rc-carry=$rc22b rc-prepared=$rc22c $out22b $out22c"

# 23 — TOOL-aMendedFleet-3 AC8: --prepare over a branch carrying a merge that LOSES a definition one
#      parent carried refuses BEFORE the branch moves, naming it. The fixture's sideB adds `fb`; the
#      run branch merges sideB resolving the conflict to its own side, merge `01c22e155`'s shape. The
#      lexicon kit is the directory beside this lander that holds its anchor, copied beside the
#      fixture's lander under the same name, where the lander looks for it. Observed RED against the
#      base lander, which moved the branch to the prepared merge and exited 0.
_ml_lex=$(cd "$HERE" && for d in */; do [ -f "$d/lexicon.py" ] && { printf '%s' "${d%/}"; break; }; done)
if [ -n "$_ml_lex" ]; then
  git init -q --template= --bare "$tmp/remote3.git"
  setup_repo "$tmp/work3" origin "$tmp/remote3.git"
  cp -r "$HERE/$_ml_lex" "./$KIT_REL$_ml_lex"; rm -rf "./$KIT_REL$_ml_lex/__pycache__"
  printf 'LANGS="sh:shell-tokens:parser"\n' > .lexicon.conf
  printf '__pycache__/\n' > .gitignore
  printf 'fa() { :; }\n' > a.sh
  git add -A; git commit -q -m "lexicon and a.sh"
  git push -q --no-verify origin main
  git -C "$tmp/remote3.git" symbolic-ref HEAD refs/heads/main
  git checkout -q -b sideB
  printf 'fa() { echo B; }\nfb() { :; }\n' > a.sh; git commit -q -am "side B"
  git checkout -q -b feat main
  printf 'fa() { echo A; }\n' > a.sh; git commit -q -am "TOOL-tFix-5: side A"
  git merge -q --no-ff --no-commit sideB >/dev/null 2>&1
  printf 'fa() { echo A; }\n' > a.sh; git add a.sh; git commit -q -m "merge sideB, taking side A"
  before23=$(git rev-parse refs/heads/feat)
  out23=$(bash "$lander" --prepare --slug fxFix 2>&1); rc23=$?
  [ "$rc23" = 1 ] && [ "$(git rev-parse refs/heads/feat)" = "$before23" ] \
    && [ "$(git symbolic-ref --short HEAD 2>/dev/null)" = feat ] \
    && case "$out23" in *"a.sh: fb"*) true ;; *) false ;; esac \
    && ok "23 --prepare refuses a merge losing fb, naming it; the branch is unmoved and checked out" \
    || bad "23 rc=$rc23 head=$(git symbolic-ref --short HEAD 2>/dev/null) $out23"
else
  bad "23 no directory beside this lander holds the lexicon kit, so the merge-loss arm did not run"
fi

# 23b — TOOL-dWellOiledMachine-39 AC8: --carry grades the act bindings of R..HEAD after the carry lines.
#      A `Gov-Act:` naming no act refuses, exit 1, printing the check's line for its commit; an act-made
#      commit whose binding the remote holds passes, exit 0, `bound ref`. The runtime kit is the directory
#      beside this lander holding bindings.py, and the playbook kit's edges.toml, which registers the
#      `Gov-Act` key, sits beside it, each copied beside the fixture's lander under the same name. The
#      binding is planted by plumbing in S1's shape: this arm grades the lander, not the writer. Staged
#      red by a check_carry_bindings that returns 0. An install without either kit says so and skips.
_cb_rt=$(cd "$HERE" && for d in */; do [ -f "$d/bindings.py" ] && { printf '%s' "${d%/}"; break; }; done)
_cb_pb=$(cd "$HERE" && for d in */; do [ -f "$d/edges.toml" ] && { printf '%s' "${d%/}"; break; }; done)
if [ -n "$_cb_rt" ] && [ -n "$_cb_pb" ]; then
  git init -q --template= --bare "$tmp/remote7.git"
  setup_repo "$tmp/work7" origin "$tmp/remote7.git"
  cp -r "$HERE/$_cb_rt" "./$KIT_REL$_cb_rt"; rm -rf "./$KIT_REL$_cb_rt/__pycache__"
  mkdir -p "./$KIT_REL$_cb_pb"; cp "$HERE/$_cb_pb/edges.toml" "./$KIT_REL$_cb_pb/edges.toml"
  printf '__pycache__/\n' > .gitignore
  git add -A; git commit -q -m "the runtime kit and the trailer table"
  git push -q --no-verify origin main
  git -C "$tmp/remote7.git" symbolic-ref HEAD refs/heads/main
  git checkout -q -b feat7
  git commit -q --allow-empty -m "TOOL-fx-1: names no act" -m "Gov-Act: not-an-act"
  _cb_na=$(git rev-parse HEAD)
  out23b=$(bash "$lander" --carry --slug fxFix 2>/dev/null); rc23b=$?
  [ "$rc23b" = 1 ] && case "$out23b" in *"act — ${_cb_na:0:8} · no act · not-an-act"*"bindings — 0 bound · 0 not-local · 1 red"*) true ;; *) false ;; esac \
    && ok "23b --carry over a Gov-Act: naming no act prints the bindings check's lines and exits 1" \
    || bad "23b expected exit 1 naming ${_cb_na:0:8} no act, got rc $rc23b: $out23b"
  _cb_act=act-3f9c0a1b2d4e
  git checkout -q -B feat7b main
  GIT_COMMITTER_NAME=gov-act GIT_COMMITTER_EMAIL="$_cb_act@gov-act.invalid" \
    git commit -q --allow-empty -m "TOOL-fx-2: an act's work" -m "Gov-Act: $_cb_act"
  _cb_b=$(git commit-tree "$(git mktree </dev/null)" -m "gov-binding $_cb_act" \
    -m "act: $_cb_act"$'\n'"epoch: 1"$'\n'"node: a"$'\n'"task-sha: 9b1c44e0a2f7")
  git push -q --no-verify origin "$_cb_b:refs/gov/bindings/$_cb_act"
  out23c=$(bash "$lander" --carry --slug fxFix 2>/dev/null); rc23c=$?
  [ "$rc23c" = 0 ] && case "$out23c" in *"· bound ref · $_cb_act"*"bindings — 1 bound · 0 not-local · 0 red"*) true ;; *) false ;; esac \
    && ok "23b --carry over an act-made commit the remote holds a binding for prints bound ref and exits 0" \
    || bad "23b expected exit 0 with $_cb_act bound ref, got rc $rc23c: $out23c"
else
  skipped=1; echo "  skip — 23b act bindings: no directory beside this lander holds the runtime kit's bindings.py and the playbook kit's edges.toml"
fi

# 24 — TOOL-aMendedFleet-65 AC1: --prepare MINTS the kit versions the landing owes INTO the prepared
#      merge. A clone of this repository at its committed HEAD, pushed to a bare remote as main; a
#      branch adds a comment line to the runlog kit's extract.py and is prepared. The merge's diff
#      against its first parent moves KIT_RUNLOG_VERSION to the tip's value plus one, and the lander
#      prints one `mint: runlog` line. Observed RED against the base lander, which merged the move
#      under the old value. Needs gov's deployer beside the lander; an install without one says so.
# A clone of this repository holds its `.process-monitor.conf`, so a lander run there would register in
# the clone and start the kit's real watcher, which outlives the arm and stands in the clone's git dir,
# and no arm over a clone grades that (TOOL-aTetheredBrood-5). The file leaves the work tree alone: the
# index keeps it, so the status stays clean.
remove_clone_conf() { git update-index --skip-worktree .process-monitor.conf 2>/dev/null && rm -f .process-monitor.conf; }
_mt_gk=$(cd "$HERE" && for d in */; do [ -f "$d/govkit.py" ] && [ -f "$d/registry.toml" ] && { printf '%s' "${d%/}"; break; }; done)
_mt_rl=$(cd "$HERE" && for d in */; do [ -f "$d/runlog_lib.py" ] && { printf '%s' "${d%/}"; break; }; done)
if [ -n "$_mt_gk" ] && [ -n "$_mt_rl" ]; then
  git clone -q --bare "$SRC" "$tmp/remote4.git"
  git clone -q "$tmp/remote4.git" "$tmp/work4"
  (
    cd "$tmp/work4" || exit 1
    git checkout -q -B main "$(git -C "$SRC" rev-parse HEAD)"; remove_clone_conf
    git push -q -f origin main
    git -C "$tmp/remote4.git" symbolic-ref HEAD refs/heads/main
    R4=$(git rev-parse HEAD)
    v0=$(sed -n 's/^KIT_RUNLOG_VERSION = "\([0-9.]*\)".*/\1/p' "${KIT_REL}$_mt_rl/runlog_lib.py")
    v1="${v0%.*}.$(( ${v0##*.} + 1 ))"
    git checkout -q -b feat
    printf '# a comment line, push-main.test case 24\n' >> "${KIT_REL}$_mt_rl/extract.py"
    git commit -q -am "move runlog"
    out24=$(unset GATE_PUSH_BASE; bash "$lander" --prepare --slug tMint 2>/dev/null); rc24=$?
    moved=$(git diff HEAD^1 HEAD -- "${KIT_REL}$_mt_rl/runlog_lib.py" | grep -c "^+KIT_RUNLOG_VERSION = \"$v1\"")
    [ "$rc24" = 0 ] && [ "$(git rev-parse HEAD^1)" = "$R4" ] && [ "$moved" = 1 ] \
      && [ "$(printf '%s\n' "$out24" | grep -c '^mint: runlog')" = 1 ] && [ -z "$(git status --porcelain)" ]
  ) && ok "24 --prepare mints runlog's next version into the prepared merge and says so once" \
    || bad "24 the prepared merge does not carry the minted runlog version (or the tree was left dirty)"
else
  skipped=1; echo "  skip — 24 no govkit deployer or runlog kit beside this lander, so the mint arm did not run"
fi

# 24b — DEPL-dShippedRelease-144 AC14, and DEPL-dShippedRelease-122 AC3 with it: --prepare lands a move of the
#       integrations kit, whose one regenerate exits as the stop its descriptor declares, over an answer of gov's
#       own deploy.toml that a target's context refuses and that a plant makes the kit name. The lander reads that
#       exit in gov's own context, so the merge holds the raised version, and the raise and the stop are said once each.
#       The clone holds what is committed here with the deployer's uncommitted edits over it, so a break of `mint`
#       staged in this tree is what runs: put the target's context back there and the refusal resets the landing.
#       No git config of this machine is read, by the clone or by anything the lander starts.
_mt_in=$(cd "$HERE" && for d in */; do [ -f "$d/ci/ci_emit.py" ] && { printf '%s' "${d%/}"; break; }; done)
if [ -n "$_mt_gk" ] && [ -n "$_mt_in" ]; then
  if (
    export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null; unset GATE_PUSH_BASE
    git clone -q --bare "$SRC" "$tmp/remote4b.git" && git clone -q "$tmp/remote4b.git" "$tmp/work4b" && cd "$tmp/work4b" || exit 1
    git checkout -q -B main "$(git -C "$SRC" rev-parse HEAD)"; remove_clone_conf
    git -C "$SRC" diff HEAD --binary -- "$HERE/$_mt_gk" > "$tmp/edits4b.patch"
    [ ! -s "$tmp/edits4b.patch" ] || git apply --index "$tmp/edits4b.patch" || exit 1
    printf '\n[mint-plant]\nanswer = "{stream_ownership}"\n' >> "${KIT_REL}$_mt_in/kit.toml"
    git commit -q -am "the tree under test"
    git push -q -f origin main; git -C "$tmp/remote4b.git" symbolic-ref HEAD refs/heads/main; git remote set-head origin main
    r4b=$(git rev-parse HEAD); git checkout -q -b feat
    printf '# a comment line, push-main.test case 24b\n' >> "${KIT_REL}$_mt_in/ci/ci_emit.py"
    git commit -q -am "move the integrations kit"
    bash "$lander" --prepare --slug tMint >"$tmp/out24b.txt" 2>&1; rc4b=$?
    kit4b=$(sed -n 's/^id = "\(.*\)"$/\1/p' "${KIT_REL}$_mt_in/kit.toml" | head -n 1)
    raised=$(sed -n "s/^mint: $kit4b · [0-9.]* -> \([0-9.]*\)$/\1/p" "$tmp/out24b.txt")
    [ "$rc4b" = 0 ] && [ "$(git rev-parse HEAD^1)" = "$r4b" ] && [[ $raised =~ ^[0-9.]+$ ]] \
      && [ "$(grep -c "^mint: $kit4b · ci-not-declared · regenerate stopped" "$tmp/out24b.txt")" = 1 ] \
      && git diff HEAD^1 HEAD -- "${KIT_REL}$_mt_in" | grep -q "^+.*$raised" && [ -z "$(git status --porcelain)" ]
  ); then
    ok "24b --prepare lands a move of the integrations kit past the stop its render declares, no answer of deploy.toml read"
  else
    bad "24b the move of the integrations kit did not land: $(grep -m 2 -e 'govkit: ' -e 'FAILED' "$tmp/out24b.txt" 2>/dev/null; tail -n 3 "$tmp/out24b.txt" 2>/dev/null)"
  fi
else
  skipped=1; echo "  skip — 24b no govkit deployer or integrations kit beside this lander, so its move was not landed"
fi

# 25 — TOOL-aMendedFleet-111 AC2: THIS lander run in a tree that lacks the lexicon and govkit files
#      SKIPS both checks by name. The kits resolve beside the lander, but the files are read under the
#      cwd's toplevel, so before the file test python's exit 2 for a missing script read as a DEAD
#      PROBE and a REFUSED mint. Staged red by removing the two file tests.
if [ -n "$_mt_gk" ] && [ -n "$_ml_lex" ]; then
  git clone -q --bare "$SRC" "$tmp/remote5.git"
  git clone -q "$tmp/remote5.git" "$tmp/work5"
  out25=$(
    cd "$tmp/work5" || exit 1
    git checkout -q -B main "$(git -C "$SRC" rev-parse HEAD)"; remove_clone_conf
    git rm -q -- "${KIT_REL}$_ml_lex/lexicon.py" "${KIT_REL}$_mt_gk/govkit.py"
    # The regeneration goes too (TOOL-aPrimedIndex-8): with it present, `--prepare` regenerates after
    # the mint, the lexicon render cannot read its deleted version, and the landing is refused before
    # the merge-loss check prints the skip this arm asserts. Absent, the lander names that skip too.
    _rg25=$(cd "$HERE" && for d in */; do [ -f "$d/regen.py" ] && { printf '%s' "${d%/}"; break; }; done)
    [ -z "$_rg25" ] || git rm -q -- "${KIT_REL}$_rg25/regen.py"
    git commit -q --no-verify -m "drop the lexicon and govkit files"
    git push -q -f --no-verify origin main
    git -C "$tmp/remote5.git" symbolic-ref HEAD refs/heads/main
    git checkout -q -b feat
    echo u25 > src-u25.txt; git add src-u25.txt 2>/dev/null; git commit -q --no-verify -m "TOOL-tFix-25: unit"
    unset GATE_PUSH_BASE; bash "$HERE/push-main.sh" --prepare --slug tSkip 2>&1
  )
  # PLAY-dOrderedCharter-17 AC4: each hidden kit is a slot whose line names its point and fallback.
  case "$out25" in *"slot point.flow.leg-pack · not-installed: the pre-push hook grades the landing again — no lexicon kit beside this lander"*) l25=1 ;; *) l25=0 ;; esac
  case "$out25" in *"slot point.flow.version · not-installed: the version check of the push bar grades the landing — no govkit deployer beside this lander"*) g25=1 ;; *) g25=0 ;; esac
  case "$out25" in *"DEAD PROBE"*|*"REFUSED"*) x25=1 ;; *) x25=0 ;; esac
  # TOOL-dSafePassage-8 AC6: the same prepare names the skipped gov-first walk once, with its reason.
  printf '%s\n' "$out25" >"$tmp/out25.txt"
  f25=0; while IFS= read -r ln25; do
    [[ $ln25 == *'slot point.flow.version · not-installed: the gov-first walk is skipped'* ]] && f25=$((f25 + 1))
  done <"$tmp/out25.txt"
  [ "$l25$g25$x25$f25" = 1101 ] \
    && ok "25 a tree without the lexicon and govkit files skips both checks and the gov-first walk by name, with no DEAD PROBE or REFUSED" \
    || bad "25 lexicon-skip=$l25 govkit-skip=$g25 dead-or-refused=$x25 gov-first-skip-lines=$f25 $out25"
else
  skipped=1; echo "  skip — 25 no govkit deployer or lexicon kit beside this lander, so the missing-file arm did not run"
fi

# ---- THE POST-MERGE BAR AFTER A LANDING — TOOL-aFrugalTurnstile-8 ---------------------------------
# A sixth fixture behind a stub pre-push hook that allows, so a landing costs seconds: a stub post-merge script in
# a run-gates dir beside the fixture lander sleeps 8 s, then writes its argv to $MARK. Each case
# commits its own gate-env declaration and lands; the markers are read once, after one wait. Observed
# RED against the lander at bef97330 (no marker, no line in any case) and GREEN against the change.
git init -q --bare "$tmp/remote6.git"
setup_repo "$tmp/work6" origin "$tmp/remote6.git"
# An ALLOWING stub hook, not none: the lander requires the hook's allow record (TOOL-aSignalledHook-1),
# so a hookless push reads landed UNGATED and exits 4 (TOOL-aPrimedIndex-10).
mkdir -p "$tmp/allow-hook"
printf '#!/usr/bin/env bash\nwhile read -r _ sha _ _; do printf "%%s\\tstub\\n" "$sha" > "$(git rev-parse --git-dir)/pre-push-allow"; done\nexit 0\n' \
  > "$tmp/allow-hook/pre-push"
chmod +x "$tmp/allow-hook/pre-push"
set_trusted_hooks "$tmp/allow-hook"
pmk="./${KIT_REL}run-gates"   # the stub kit dir beside the fixture lander; spelled bare for the install-prefix ban
mkdir -p "$pmk"
printf '#!/usr/bin/env bash\nsleep 8\necho "$*" > "$MARK"\n' > "$pmk/post-merge.sh"
git add -A; git commit -q -m "stub post-merge"
git push -q --no-verify origin main
git -C "$tmp/remote6.git" symbolic-ref HEAD refs/heads/main
gcd6=$(cd "$(git rev-parse --git-common-dir)" && pwd)
run_pm_case() {  # case · gate-env GATE_POST_MERGE line or '' -> pm_out pm_rc pm_secs pm_sha
  export MARK="$tmp/pm-mark-$1"
  printf 'GATE_JOBS=1\n%s' "$2" > .githooks/gate-env.sh
  echo "$1 $RANDOM" > "src-pm-$1.txt"; git add -A; git commit -q -m "pm case $1"
  local s; s=$(date +%s)
  pm_out=$(bash "$lander" 2>&1); pm_rc=$?
  pm_secs=$(( $(date +%s) - s )); pm_sha=$(git rev-parse HEAD)
}
run_pm_case p1 $'GATE_POST_MERGE=local\n'; o1=$pm_out; r1=$pm_rc; s1=$pm_secs; h1=$pm_sha
run_pm_case p3 $'GATE_POST_MERGE=ci\n'; o3=$pm_out; h3=$pm_sha
run_pm_case p4 ''; o4=$pm_out; h4=$pm_sha
run_pm_case p5 $'GATE_POST_MERGE=yes\n'; o5=$pm_out
run_pm_case p6r $'GATE_POST_MERGE=local\n'
run_pm_case p6 ''; o6=$pm_out                       # R declares local, the landed commit deletes it
GATE_POST_MERGE=local run_pm_case p6e ''; o6e=$pm_out  # the environment says local, the tip says nothing
git rm -q "$pmk/post-merge.sh"
run_pm_case p7 $'GATE_POST_MERGE=local\n'; o7=$pm_out; r7=$pm_rc; h7=$pm_sha
t7=$(git ls-remote "$tmp/remote6.git" refs/heads/main | cut -f1)   # now: pm8 lands on this remote before the reads
git checkout -q HEAD~1 -- "$pmk/post-merge.sh"
git add -A; git commit -q -m "stub back"; git push -q --no-verify origin main
git worktree add -q "$tmp/wt6" -b feat6 main
export MARK="$tmp/pm-mark-p8"
o8=$(cd "$tmp/wt6" && echo u8 > src-u8.txt && git add src-u8.txt && git commit -q -m "TOOL-tBFix-1: unit" \
  && bash "$lander" --prepare --slug tBFix >/dev/null 2>&1 && bash "$lander" --land --slug tBFix 2>&1)
h8=$(git -C "$tmp/wt6" rev-parse HEAD)
rec8=$(cat "$gcd6/gate-post-merge.start" 2>/dev/null)
# --post-merge, DEPL-dShippedRelease-13 S4: p4's commit declares no key and started nothing; asked by name it
# starts, and asked again it is shown. p3's declares `ci`. Neither call lands or takes a ticket.
export MARK="$tmp/pm-mark-p10"
o10=$(bash "$lander" --post-merge "$h4" --slug tBFix 2>&1); r10=$?
rec10=$(cat "$gcd6/gate-post-merge.start" 2>/dev/null)
export MARK="$tmp/pm-mark-p10b"
o10b=$(bash "$lander" --post-merge "$h4" --slug tBFix 2>&1); r10b=$?
export MARK="$tmp/pm-mark-p11"
o11=$(bash "$lander" --post-merge "$h3" --slug tBFix 2>&1); r11=$?
o11b=$(bash "$lander" --post-merge 0123456789abcdef0123456789abcdef01234567 --slug tBFix 2>&1); r11b=$?
o11c=$(bash "$lander" --post-merge 2>&1); r11c=$?
sleep 12
read_pm_mark() { [ -f "$tmp/pm-mark-$1" ] && cat "$tmp/pm-mark-$1" || echo absent; }
# AC1 — local: the capture returns before the 8 s child finishes, and the child ran on the landed tip
[ "$r1" = 0 ] && [ "$s1" -lt 8 ] && [ "$(read_pm_mark p1)" = "$h1 --remote origin" ] \
  && ok "pm1 GATE_POST_MERGE=local starts the post-merge bar on the landed tip, detached (${s1}s capture)" \
  || bad "pm1 rc=$r1 secs=$s1 marker='$(read_pm_mark p1)' tip=$h1 $o1"
# AC2 — the stderr line and the start record in the common dir
rec=$(cat "$gcd6/gate-post-merge.start" 2>/dev/null)
rlog=$(printf '%s\n' "$rec" | awk -F'\t' '$1=="log"{print $2}')
[ "$(printf '%s\n' "$o1" | grep -c "post-merge bar started on ${h1:0:8} — pid")" = 1 ] \
  && printf '%s\n' "$rec" | grep -q "^pid	[0-9]" && printf '%s\n' "$rec" | grep -q "^by	push-main$" \
  && [ -n "$rlog" ] && [ -f "$rlog" ] \
  && ok "pm2 the start is one stderr line and a sha/pid/log/by record" || bad "pm2 record='$rec' $o1"
# (the record now names the in-place landing's sha, the last start; check AC2's sha on p8 below)
# AC3, AC4, AC5 — ci says so, undeclared is silent, a value outside the set is named; none starts
[ "$(printf '%s\n' "$o3" | grep -c 'remote CI runs it')" = 1 ] && [ "$(read_pm_mark p3)" = absent ] \
  && ok "pm3 ci prints one line and starts nothing" || bad "pm3 marker='$(read_pm_mark p3)' $o3"
[ "$(printf '%s\n' "$o4" | grep -c 'post-merge')" = 0 ] && [ "$(read_pm_mark p4)" = absent ] \
  && ok "pm4 undeclared prints nothing and starts nothing" || bad "pm4 marker='$(read_pm_mark p4)' $o4"
case "$o5" in *"is 'yes', outside 'local ci'"*) l5=1 ;; *) l5=0 ;; esac
[ "$l5" = 1 ] && [ "$(read_pm_mark p5)" = absent ] \
  && ok "pm5 a value outside 'local ci' is named and starts nothing" || bad "pm5 marker='$(read_pm_mark p5)' $o5"
# AC6 — read at the landed tip only: not R, not the environment
[ "$(printf '%s\n%s\n' "$o6" "$o6e" | grep -c 'post-merge')" = 0 ] && [ "$(read_pm_mark p6)$(read_pm_mark p6e)" = absentabsent ] \
  && ok "pm6 the declaration is read at the landed tip, never from R or the environment" \
  || bad "pm6 markers='$(read_pm_mark p6)' '$(read_pm_mark p6e)' $o6 $o6e"
# AC7 — no kit: a line, exit 0, the landing stands
[ "$r7" = 0 ] && case "$o7" in *"no run-gates kit holding post-merge.sh"*) true ;; *) false ;; esac \
  && [ "$t7" = "$h7" ] \
  && ok "pm7 a missing post-merge script is one line and exit 0; the landing stands" || bad "pm7 rc=$r7 $o7"
# AC8 — the in-place path starts it too, on the prepared merge
[ "$(read_pm_mark p8)" = "$h8 --remote origin" ] && grep -q "^sha	$h8$" <<<"$rec8" \
  && ok "pm8 --land starts the post-merge bar on the prepared merge" || bad "pm8 marker='$(read_pm_mark p8)' tip=$h8 $o8"
# DEPL-dShippedRelease-13 AC3 — the start asked for by name, on an undeclared key and under `ci`, once per sha
[ "$r10$r10b" = 00 ] && [ "$(read_pm_mark p10)" = "$h4 --remote origin" ] && grep -q "^sha	$h4$" <<<"$rec10" \
  && [[ $o10b == *"post-merge bar already shows for ${h4:0:8}"* ]] && [ "$(read_pm_mark p10b)" = absent ] \
  && ok "pm10 --post-merge starts the bar on an undeclared key, and a second ask is shown and starts none" \
  || bad "pm10 rc=$r10$r10b markers='$(read_pm_mark p10)' '$(read_pm_mark p10b)' $o10 $o10b"
[ "$r11" = 0 ] && [ "$(read_pm_mark p11)" = "$h3 --remote origin" ] && [ "$r11b$r11c" = 22 ] \
  && [[ $o11b == *"names no commit in this repository."* && $o11c == *"needs the landed sha"* ]] \
  && ok "pm11 --post-merge starts under ci too, and a sha that is none is an argument refusal" \
  || bad "pm11 rc=$r11 $r11b $r11c marker='$(read_pm_mark p11)' $o11 $o11b $o11c"
# DEPL-dShippedRelease-13 AC2 — `--publish` of the run-gates kit's own script: a remote that refuses the ref leaves
# the verdict and its failed publication on two keys, and the second try reads pushed with no bar run.
pm12=("$HERE"/*/post-merge.sh)
if [ -f "${pm12[0]}" ]; then
  printf '#!/usr/bin/env bash\n[ "$1" != refs/gov/bar-red ] || exit 1\n' > "$tmp/remote6.git/hooks/update"
  chmod +x "$tmp/remote6.git/hooks/update"
  o12=$(bash "${pm12[0]}" --publish "$h4" --verdict RED --run-id pm-12 2>&1); r12=$?
  rec12=$(cat "$gcd6/gate-post-merge.d/$h4" 2>/dev/null)
  rm -f "$tmp/remote6.git/hooks/update"
  o12b=$(bash "${pm12[0]}" --publish "$h4" 2>&1); r12b=$?
  rec12b=$(cat "$gcd6/gate-post-merge.d/$h4" 2>/dev/null)
  [ "$r12$r12b" = 11 ] && [[ $o12 == *"publish FAILED"* ]] && [[ $o12$o12b != *"gate queue"* ]] \
    && [[ $rec12 == *$'\nverdict: RED\npublished: failed\n'* && $rec12b == *$'\nverdict: RED\npublished: pushed\n'* ]] \
    && [[ $rec12b == *$'\nrun_id: pm-12\n'* ]] && [ "$(git ls-remote "$tmp/remote6.git" refs/gov/bar-red | cut -f1)" = "$h4" ] \
    && ok "pm12 --publish keeps the verdict and a failed publication apart, and a second try publishes it with no bar" \
    || bad "pm12 rc=$r12$r12b $o12 $o12b | $rec12 | $rec12b"
else
  skipped=1; echo "  skip — pm12 no run-gates kit beside this lander, so --publish did not run"
fi
cd "$SRC" || exit 2
# AC9 — the copied parser is byte-identical to the hook's; a one-byte break in a scratch copy shows
read_parser_slice() { awk '/^read_policy_key\(\)/,/^}/' "$1"; }
sed 's/ hit=1 ;;/ hit=2 ;;/' "$HERE/push-main.sh" > "$tmp/pm-copy.sh"
d9=$(diff <(read_parser_slice "$HERE/push-main.sh") <(read_parser_slice "$SRC/.githooks/pre-push")); d9b=$(diff <(read_parser_slice "$tmp/pm-copy.sh") <(read_parser_slice "$SRC/.githooks/pre-push"))
[ -z "$d9" ] && [ -n "$(read_parser_slice "$HERE/push-main.sh")" ] && [ -n "$d9b" ] \
  && ok "pm9 read_policy_key is byte-identical to the pre-push hook's, and a staged break shows" \
  || bad "pm9 parity diff: $d9 | break diff empty: $([ -z "$d9b" ] && echo yes || echo no)"
# BYP S2 (TOOL-dWitnessedBar-2) — the bypass record's writer is byte-identical to the hook's, held as
#      pm9 holds the parser; a one-byte break in a scratch copy shows.
read_bypass_slice() { awk '/^write_bypass_line\(\)/,/^}/' "$1"; }
sed 's/decision=bypass/decision=bypasz/' "$HERE/push-main.sh" > "$tmp/pm-copy.sh"
d9c=$(diff <(read_bypass_slice "$HERE/push-main.sh") <(read_bypass_slice "$SRC/.githooks/pre-push")); d9d=$(diff <(read_bypass_slice "$tmp/pm-copy.sh") <(read_bypass_slice "$SRC/.githooks/pre-push"))
[ -z "$d9c" ] && [ -n "$(read_bypass_slice "$HERE/push-main.sh")" ] && [ -n "$d9d" ] \
  && ok "BYP S2 write_bypass_line is byte-identical to the pre-push hook's, and a staged break shows" \
  || bad "BYP S2 parity diff: $d9c | break diff empty: $([ -z "$d9d" ] && echo yes || echo no)"
# 26 — TOOL-aRoutedQuill-3 AC11: the ATTENDED landing's mint commit names the newest unit the pushed
#      range attributes, `mint: kit versions onto origin/main at <sha8> for <unit>`, and carries a
#      `Pass: none` trailer, because it touches version carriers under ROUTED_PATHS and the pre-push
#      routed-commits leg reds a routed commit naming no unit. A clone of this repository at its
#      committed HEAD is the remote; one commit naming a unit moves the runlog kit, and the lander
#      runs from main. Observed RED against the base lander, whose mint subject named no unit.
#      THE FIXTURE DEFINES ITS UNIT (TOOL-aPrimedIndex-8): the newest-unit reader names only an id a spec
#      at HEAD defines (TOOL-aRoutedQuill-12), so without one the mint named nothing and this arm redded
#      against every lander. The spec lands in the clone's first build folder that holds one, because
#      the index generator refuses a build folder with no README.
write_unit_spec() { # unit id -> a one-line spec defining it, committed into the fixture's first spec folder
  local mr d
  mr=$(sed -n 's/^MEMORY_ROOT=//p' .memory-tree.conf 2>/dev/null | tr -d "\"'" | tail -n 1)
  for d in "${mr:-memory}"/builds/*/spec; do [ -d "$d" ] && break; done
  [ -d "$d" ] || return 1
  printf '# %s — a fixture unit\n' "$1" > "$d/2026-01-01-spec-$1.md"
  git add "$d/2026-01-01-spec-$1.md" && git commit -q --no-verify -m "a fixture spec defining $1"
}
_mt_rc=$(cd "$HERE" && for d in */; do [ -f "$d/routed_commits.py" ] && { printf '%s' "${d%/}"; break; }; done)
if [ -n "$_mt_gk" ] && [ -n "$_mt_rl" ] && [ -n "$_mt_rc" ]; then
  git clone -q --bare "$SRC" "$tmp/remote26.git"
  git clone -q "$tmp/remote26.git" "$tmp/work26"
  out26=$(
    cd "$tmp/work26" || exit 1
    set_trusted_hooks "$tmp/allow-hook"   # a clone wires no hook; the lander wants its allow record
    git checkout -q -B main "$(git -C "$SRC" rev-parse HEAD)"; remove_clone_conf
    git push -q -f --no-verify origin main
    git -C "$tmp/remote26.git" symbolic-ref HEAD refs/heads/main
    R6=$(git rev-parse HEAD)
    write_unit_spec TOOL-tFix-26 || exit 1
    printf '# a comment line, push-main.test case 26\n' >> "${KIT_REL}$_mt_rl/extract.py"
    # The unit's SPEC is write_unit_spec's, above (TOOL-dHomedResolver-8 found the same need): a new
    # README-less build folder for it would make the lander's index regeneration refuse the landing.
    git add -A
    git commit -q --no-verify -m "TOOL-tFix-26: move runlog"
    unset GATE_PUSH_BASE; bash "$lander" >/dev/null 2>&1 || echo "rc=$?"
    printf 'tip=%s\n' "$(git rev-parse origin/main)"
    printf 'head=%s\n' "$(git rev-parse HEAD)"
    # The mint commit is FOUND BY ITS SUBJECT, not read as the newest: the regeneration
    # TOOL-aPrimedIndex-4 adds commits after it whenever a generated output moved.
    m26=$(git log -1 --format=%H --grep='^mint: kit versions onto' HEAD)
    printf 'subject=%s\n' "$(git log -1 --format=%s "${m26:-HEAD}")"
    printf 'pass=%s\n' "$(git log -1 --format='%(trailers:key=Pass,valueonly)' "${m26:-HEAD}" | tr -d '\n')"
    printf 'want=mint: kit versions onto origin/main at %s for TOOL-tFix-26\n' "${R6:0:8}"
  )
  _w26=$(printf '%s\n' "$out26" | sed -n 's/^want=//p')
  case "$out26" in *rc=*) l26=0 ;; *) l26=1 ;; esac
  [ "$l26" = 1 ] && printf '%s\n' "$out26" | grep -qxF "subject=$_w26" && printf '%s\n' "$out26" | grep -qx 'pass=none' \
    && [ "$(printf '%s\n' "$out26" | sed -n 's/^tip=//p')" = "$(printf '%s\n' "$out26" | sed -n 's/^head=//p')" ] \
    && ok "26 the attended mint commit names the range's newest unit and carries Pass: none, and it lands" \
    || bad "26 the attended mint subject or trailer is wrong, or the landing failed: $out26"
else
  skipped=1; echo "  skip — 26 no govkit deployer, runlog kit or memory-tree kit beside this lander, so the mint-subject arm did not run"
fi

# 27 — TOOL-aRoutedQuill-12 AC16: a `--newest-unit` that REFUSES names no unit. Its refusal prints on
# stdout and exits 2, so a helper piping it into `head` minted the refusal text as the unit id. The
# helper runs cut from the lander, its python and kit resolvers stubbed to a shell stub.
out27=$(
  eval "$(sed -n '/^read_mint_unit() {/,/^}/p' "$lander")"
  eval "$(sed -n '/^resolve_lander_kit() {/,/^}/p' "$lander")"  # TOOL-dSafePassage-26 S52: its one kit resolution
  resolve_python() { echo bash; }
  resolve_kit_dir() { echo k; }
  top="$tmp/mint27"; self_dir="$top"; mkdir -p "$top/k"
  printf 'echo "routed-commits REFUSED — x"; exit 2\n' > "$top/k/routed_commits.py"
  printf 'refused=[%s]\n' "$(read_mint_unit HEAD~1..HEAD)"
  printf 'echo TOOL-xFix-1; exit 0\n' > "$top/k/routed_commits.py"
  printf 'named=[%s]\n' "$(read_mint_unit HEAD~1..HEAD)"
)
printf '%s\n' "$out27" | grep -qx 'refused=\[\]' && printf '%s\n' "$out27" | grep -qx 'named=\[TOOL-xFix-1\]' \
  && ok "27 a refusing --newest-unit mints no unit, and an answering one mints its id" \
  || bad "27 read_mint_unit kept a refusal or lost an answer: $out27"

# 28-32 — TOOL-aPrimedIndex-4 and -8: the lander REGENERATES the declared generated outputs over the tree it
#      is about to push. Each arm is a clone of this repository at its committed HEAD, pushed to a bare
#      remote as main, whose memory root's bug-class index loses one row in a commit; the stale row is
#      what a reconcile merge leaves behind when the index resolves `merge=ours`. The memory root is
#      read from the clone's conf. Needs the run-gates kit's regen.py beside the lander; an install
#      without one says so. Observed RED against the base lander, which pushed the stale row.
_rg_k=$(cd "$HERE" && for d in */; do [ -f "$d/regen.py" ] && { printf '%s' "${d%/}"; break; }; done)
# The one interpreter arms 33, 34, 37 and 40 run under, resolved once; empty when no launcher runs.
_py_arms=$(resolve_python 2>/dev/null) || _py_arms=""
build_regen_fixture() { # remote dir · work dir -> a clone at SRC's HEAD on main, pushed, with origin/HEAD at main; 1 where either exists
  local d
  for d in "$1" "$2"; do
    [ ! -e "$d" ] || { echo "build_regen_fixture: $d exists already, so an earlier arm's fixture would be reused" >&2; return 1; }
  done
  git clone -q --bare "$SRC" "$1"
  git clone -q "$1" "$2"
  cd "$2" || return 1
  git config user.email t@e; git config user.name t; git config core.autocrlf false
  set_trusted_hooks "$tmp/allow-hook"   # a clone wires no hook; the lander wants its allow record
  git checkout -q -B main "$(git -C "$SRC" rev-parse HEAD)"; remove_clone_conf
  git push -q -f --no-verify origin main
  git -C "$1" symbolic-ref HEAD refs/heads/main
  git remote set-head origin main >/dev/null 2>&1
  _mr=$(sed -n 's/^MEMORY_ROOT=//p' .memory-tree.conf 2>/dev/null | tr -d "\"'" | tail -n 1)
  _gi="${_mr:-memory}/gotchas/INDEX.md"
}
write_stale_index() { # -> one table row of the bug-class index removed and committed, naming a unit
  local n
  n=$(grep -n '^| \[' "$_gi" | sed -n 3p | cut -d: -f1)
  [ -n "$n" ] || return 1
  sed -i "${n}d" "$_gi"
  git commit -q --no-verify -am "TOOL-tFix-$1: a stale bug-class index"
}
# THE PLANTED UPGRADE STEP (TOOL-dSteadyBar-6 S8): the one spelling of the row the gov-first arms plant. The row is
# left uncommitted, and the caller commits it. Each python is one line holding no double quote and no backslash.
add_planted_step() { # slug · witness python · [up python, `pass`] -> `govkit/<slug>` appended to the fixture's steps file
  printf '\n[[upgrade]]\nid = "govkit/%s"\nup = ["python", "-c", "%s"]\ndown = ["python", "-c", "pass"]\nwitness = ["python", "-c", "%s"]\nsurfaces = []\nneeds-target = false\n' \
    "$1" "${3:-pass}" "$2" >> "${KIT_REL}$_mt_gk/steps.toml"
}
if [ -n "$_rg_k" ]; then
  # 28 (AC1) — --prepare folds the regenerated index into the prepared merge, and the tree is clean.
  out28=$(
    build_regen_fixture "$tmp/remote8.git" "$tmp/work8" || exit 1
    R8=$(git rev-parse HEAD)
    git checkout -q -b feat
    write_stale_index 28 || exit 1
    unset GATE_PUSH_BASE; bash "$lander" --prepare --slug tRegen >/dev/null 2>&1 || echo "rc=$?"
    [ "$(git rev-parse HEAD^1)" = "$R8" ] && echo parent=ok
    git diff --quiet "$R8" HEAD -- "$_gi" && echo index=restored
    [ -z "$(git status --porcelain)" ] && echo tree=clean
  )
  case "$out28" in
    *rc=*) bad "28 --prepare refused over a stale bug-class index: $out28" ;;
    *parent=ok*index=restored*tree=clean*) ok "28 --prepare regenerates the stale bug-class index into the prepared merge and leaves a clean tree" ;;
    *) bad "28 the prepared merge carries the stale bug-class index, or the tree was left dirty: $out28" ;;
  esac

  # 28b — TOOL-aLapsedWaiver-2, its closing review's M4: with two remotes and no GOV_REMOTE, --prepare hands the remote it
  #      chose on the branch to what it starts with HEAD detached. The regeneration files a landed bad commit in the
  #      debt file of the prepared merge, and the merge's commit-msg hook reads the name. Staged by each hand-over cut.
  #      The clone drops the deployer, as an adopter has none: beside one the gov-first walk asks for the remote itself,
  #      and refuses. WHAT THIS DOES NOT CHECK: that walk, and the attended path, whose HEAD is on the branch.
  _rw28=$(cd "$HERE" && for d in */; do [ -f "$d/routed_commits.py" ] && { printf '%s' "${d%/}"; break; }; done)
  if [ -z "$_rw28" ] || [ -z "$_py_arms" ]; then
    skipped=1; echo "  skip — 28b no memory-tree kit beside this lander, or no python launcher, so the two-remote arm did not run"
  else
    out28b=$(
      unset GOV_REMOTE GATE_PUSH_BASE; build_regen_fixture "$tmp/remote28b.git" "$tmp/work28b" || exit 1
      p28=$(sed -n 's/^ROUTED_PATHS=//p' .memory-tree.conf | tr -d "\"'" | cut -d' ' -f1); echo x > "${p28%/}/fix-28b.txt"
      [ -z "$_mt_gk" ] || git rm -q -- "${KIT_REL}$_mt_gk/govkit.py"
      git add -A && git commit -q --no-verify -m "fix: landed with no unit" && git push -q --no-verify origin main || exit 1
      B28=$(git rev-parse HEAD); git remote add up "$tmp/remote28b.git"
      git checkout -q -b feat; git config branch.feat.remote origin; git commit -q --no-verify --allow-empty -m "TOOL-tFix-28: work"
      printf '#!/usr/bin/env bash\necho "$GOV_REMOTE" > "%s/seen28b"\n' "$tmp" > "$(git config core.hooksPath)/commit-msg"
      chmod +x "$(git config core.hooksPath)/commit-msg"
      bash "$lander" --prepare --slug tTwoRemotes 2>&1; echo "rc=$?"
      git show "HEAD:${_mr:-memory}/project/routed-debt.txt" 2>/dev/null | grep -q "^$B28"$'\t' && echo filed=1
      echo "hook=$([ ! -f "$tmp/seen28b" ] || echo "$(<"$tmp/seen28b")")"
    )
    case "$out28b" in
      *rc=0*filed=1*hook=origin*) ok "28b ALW2 M4 of two remotes --prepare hands the one it chose to the regeneration, which files a landed bad commit, and to the merge" ;;
      *) bad "28b ALW2 M4 a detached step of --prepare did not learn the remote: $out28b" ;;
    esac
  fi

  # 29 (AC2) — the attended landing commits the regeneration as `regen: …` with `Pass: none`, and lands it.
  out29=$(
    build_regen_fixture "$tmp/remote9.git" "$tmp/work9" || exit 1
    R9=$(git rev-parse HEAD)
    write_unit_spec TOOL-tFix-29 || exit 1
    write_stale_index 29 || exit 1
    unset GATE_PUSH_BASE; bash "$lander" >/dev/null 2>&1 || echo "rc=$?"
    printf 'subject=%s\n' "$(git log -1 --format=%s)"
    printf 'pass=%s\n' "$(git log -1 --format='%(trailers:key=Pass,valueonly)' | tr -d '\n')"
    printf 'want=regen: generated outputs onto origin/main at %s for TOOL-tFix-29\n' "${R9:0:8}"
    [ "$(git rev-parse origin/main)" = "$(git rev-parse HEAD)" ] && echo landed=1
    git diff --quiet "$R9" origin/main -- "$_gi" && echo index=restored
  )
  _w29=$(printf '%s\n' "$out29" | sed -n 's/^want=//p')
  case "$out29" in *rc=*) l29=0 ;; *) l29=1 ;; esac
  [ "$l29" = 1 ] && [ -n "$_w29" ] && printf '%s\n' "$out29" | grep -qxF "subject=$_w29" \
    && printf '%s\n' "$out29" | grep -qx 'pass=none' && printf '%s\n' "$out29" | grep -qx 'landed=1' \
    && printf '%s\n' "$out29" | grep -qx 'index=restored' \
    && ok "29 the attended landing commits the regeneration as its own regen: commit with Pass: none, and lands it" \
    || bad "29 the attended regen commit is missing, misnamed or untrailered, or the landing failed: $out29"

  # 30 (AC3) — a regen.py that exits 1 refuses --prepare and leaves the branch where it was. It writes
  #      an untracked file first, as a new ledger shard or a render's temporary would, and the refused
  #      landing leaves the tree clean (TOOL-aPrimedIndex-8).
  out30=$(
    build_regen_fixture "$tmp/remote10.git" "$tmp/work10" || exit 1
    git checkout -q -b feat
    printf 'import pathlib, sys\npathlib.Path("regen-litter.txt").write_text("x", encoding="utf-8")\nsys.exit(1)\n' > "${KIT_REL}$_rg_k/regen.py"
    git commit -q --no-verify -am "TOOL-tFix-30: a failing regeneration"
    B30=$(git rev-parse HEAD)
    unset GATE_PUSH_BASE; bash "$lander" --prepare --slug tRegenFail 2>&1 >/dev/null; echo "rc=$?"
    printf 'branch=%s\n' "$(git rev-parse --abbrev-ref HEAD)"
    [ "$(git rev-parse feat)" = "$B30" ] && echo unmoved=1
    [ -z "$(git status --porcelain)" ] && echo clean=1
  )
  case "$out30" in
    *"could NOT be regenerated"*"rc=1"*"branch=feat"*"unmoved=1"*"clean=1"*) ok "30 a failing regeneration refuses --prepare, leaves the branch unmoved and checked out, and cleans what it created" ;;
    *) bad "30 a failing regeneration was not refused with the branch left where it was: $out30" ;;
  esac

  # 31 (AC4) — no regen.py beside the lander: one line says so, and --prepare still prepares. The
  #      removal is on the remote's tip as well as the branch, because a branch that deleted it alone
  #      would publish a merge losing its definitions, which the merge-loss check refuses first.
  out31=$(
    build_regen_fixture "$tmp/remote11.git" "$tmp/work11" || exit 1
    git rm -q -- "${KIT_REL}$_rg_k/regen.py"
    git commit -q --no-verify -m "TOOL-tFix-31: no regeneration"
    git push -q --no-verify origin main
    R11=$(git rev-parse HEAD)
    git checkout -q -b feat
    git commit -q --no-verify --allow-empty -m "TOOL-tFix-31: a unit"
    unset GATE_PUSH_BASE; bash "$lander" --prepare --slug tRegenAbsent 2>&1; echo "rc=$?"
    [ "$(git rev-parse HEAD^1)" = "$R11" ] && echo parent=ok
  )
  case "$out31" in
    *"no regen.py beside this lander"*"rc=0"*"parent=ok"*) ok "31 a lander with no regen.py beside it says so in one line and still prepares" ;;
    *) bad "31 a missing regen.py was silent, or refused the landing: $out31" ;;
  esac
  # 32 (AC3, the attended path) — a regen.py that exits 1 refuses the attended landing with its own
  #      line, and the remote's main does not move.
  out32=$(
    build_regen_fixture "$tmp/remote12.git" "$tmp/work12" || exit 1
    R12=$(git rev-parse HEAD)
    printf 'import sys\nsys.exit(1)\n' > "${KIT_REL}$_rg_k/regen.py"
    git commit -q --no-verify -am "TOOL-tFix-32: a failing regeneration"
    unset GATE_PUSH_BASE; bash "$lander" 2>&1; echo "rc=$?"
    [ "$(git ls-remote origin refs/heads/main | cut -f1)" = "$R12" ] && echo unpushed=1
  )
  case "$out32" in
    *"push-main: the generated outputs this landing owes could not be regenerated (named above). Aborted (no push)."*"rc=1"*"unpushed=1"*)
      ok "32 a failing regeneration refuses the attended landing with its own line, and nothing is pushed" ;;
    *) bad "32 a failing regeneration did not refuse the attended landing, or something was pushed: $out32" ;;
  esac

  # 42 (TOOL-dSettledStage-1 AC1) — the attended landing over a regeneration that leaves a tracked file
  #      dirty by line endings only: a planted regen.py rewrites eol-only.txt, checked out with CRLF
  #      bytes under core.autocrlf=true, with its committed LF bytes. Status names the file, staging
  #      stages nothing, and the lander skips the empty regen commit and reaches the bar. The liveness
  #      echoes first prove this git still produces the shape. Red at the base lander 12764ec2.
  out42=$(
    build_regen_fixture "$tmp/remote42e.git" "$tmp/work42e" || exit 1
    R42=$(git rev-parse HEAD)
    printf 'one\ntwo\n' > eol-only.txt
    printf 'import pathlib\npathlib.Path("eol-only.txt").write_bytes(b"one\\ntwo\\n")\n' > "${KIT_REL}$_rg_k/regen.py"
    git add eol-only.txt "${KIT_REL}$_rg_k/regen.py"
    git commit -q --no-verify -m "TOOL-tFix-42: a regeneration rewriting a file with its committed bytes"
    export GIT_CONFIG_VALUE_0=true
    rm eol-only.txt; git checkout -q -- eol-only.txt
    "$_py_arms" "${KIT_REL}$_rg_k/regen.py" --write >/dev/null 2>&1
    [ -n "$(git status --porcelain -- eol-only.txt)" ] && echo eol-dirty=1
    git add -A 2>/dev/null; git diff --cached --quiet && echo eol-empty=1
    rm eol-only.txt; git checkout -q -- eol-only.txt
    [ -z "$(git status --porcelain)" ] && echo clean=1
    unset GATE_PUSH_BASE; bash "$lander" 2>&1; echo "rc=$?"
    [ "$(git rev-parse origin/main)" = "$(git rev-parse HEAD)" ] && echo landed=1
    echo "regen-commits=$(git log --format=%s "$R42..HEAD" | grep -c '^regen: generated outputs')"
  )
  _l42=0
  for w42 in eol-dirty=1 eol-empty=1 clean=1 rc=0 landed=1 regen-commits=0; do
    [[ $'\n'$out42$'\n' == *$'\n'"$w42"$'\n'* ]] || _l42=1
  done
  [[ $out42 == *"gating + pushing"* ]] || _l42=1
  [ "$_l42" = 0 ] \
    && ok "42 the attended landing skips a regen stage that line endings left empty and reaches the bar" \
    || bad "42 the attended landing over a line-ending-only regeneration did not skip the empty stage and land: $out42"

  # 44 (TOOL-dSettledStage-3 AC1) — the attended landing over a regeneration that writes a real change
  #      and then holds the git dir's index.lock: the regen stage fails, so the lander refuses with its
  #      own stage line and pushes nothing. The liveness echoes after the landing prove the
  #      regeneration ran and held the lock at the stage, and left the change in the tree. Red at the
  #      lander of 41e57fca5, which skipped the regen commit, pushed and exited 0.
  out44=$(
    build_regen_fixture "$tmp/remote44.git" "$tmp/work44" || exit 1
    R44=$(git rev-parse HEAD)
    printf 'one\n' > lock-real.txt
    cat > "${KIT_REL}$_rg_k/regen.py" <<'PY'
import pathlib, subprocess
pathlib.Path("lock-real.txt").write_bytes(b"two\n")
gd = subprocess.check_output(["git", "rev-parse", "--git-dir"], text=True).strip()
pathlib.Path(gd, "index.lock").write_bytes(b"")
PY
    git add lock-real.txt "${KIT_REL}$_rg_k/regen.py"
    git commit -q --no-verify -m "TOOL-tFix-44: a regeneration that holds the index lock over a real change"
    unset GATE_PUSH_BASE; bash "$lander" 2>&1; echo "rc=$?"
    gd44=$(git rev-parse --git-dir)
    [ -f "$gd44/index.lock" ] && echo locked=1
    [ -n "$(git status --porcelain -- lock-real.txt)" ] && echo dirty=1
    [ "$(git ls-remote origin refs/heads/main | cut -f1)" = "$R44" ] && echo unpushed=1
    rm -f "$gd44/index.lock"
  )
  case "$out44" in
    *"gating + pushing"*) bad "44 the attended landing reached the push over a regen stage the index lock refused: $out44" ;;
    *"push-main: could not stage the regenerated outputs. Aborted (no push)."*"rc=1"*"locked=1"*"dirty=1"*"unpushed=1"*)
      ok "44 a regen stage the index lock refuses refuses the attended landing with its own line, and nothing is pushed" ;;
    *) bad "44 a failed regen stage did not refuse the attended landing with its own line, or something was pushed: $out44" ;;
  esac

  # 33 (TOOL-dGroundRules-25 S2-S4) — a policy-file change on `feat`, landed through the real
  #      --prepare, which stales the mirror (it records the policy file's blob): the prepared merge's
  #      own checks, the installed regen.py --check and the policy kit's mirror --check, must each
  #      exit 0 at the prepared HEAD. The lander is asserted to have prepared FIRST, by its exit, its
  #      `push-main: prepared` line and a second parent: a refused --prepare is graded by its exit
  #      status, never by checks over the unmerged branch. Needs the policy kit beside the lander; an
  #      install without one says so, as 28-32 do without regen.py.
  _pk_k=$(cd "$HERE" && for d in */; do [ -f "$d/policy.py" ] && [ -f "$d/catalogue.toml" ] && { printf '%s' "${d%/}"; break; }; done)
  if [ -z "$_pk_k" ]; then
    skipped=1; echo "  skip — 33 no policy kit beside this lander, so the policy-landing arm did not run"
  elif [ -z "$_py_arms" ]; then
    bad "33 no python launcher runs, so the prepared merge's checks cannot be read"
  else
    out33=$(
      build_regen_fixture "$tmp/remote13.git" "$tmp/work13" || exit 1
      git checkout -q -b feat
      printf '# a policy change landed through --prepare (TOOL-dGroundRules-25 S2)\n' >> .governance/policy.toml
      git commit -q --no-verify -am "TOOL-tFix-33: a policy change"
      unset GATE_PUSH_BASE; o33=$(bash "$lander" --prepare --slug tPolicy 2>&1); rc33=$?
      printf '%s\n' "$o33"; echo "prepare-rc=$rc33"
      [ "$rc33" = 0 ] || exit 0
      git rev-parse -q --verify 'HEAD^2' >/dev/null && echo merge=1
      "$_py_arms" "${KIT_REL}$_rg_k/regen.py" --check >/dev/null 2>&1; echo "regen-rc=$?"
      "$_py_arms" "${KIT_REL}$_pk_k/policy.py" mirror --check >/dev/null 2>&1; echo "mirror-rc=$?"
    )
    _rc33=$(printf '%s\n' "$out33" | sed -n 's/^prepare-rc=//p')
    if [ "$_rc33" != 0 ]; then
      bad "33 --prepare over a policy-file change exited ${_rc33:-(it never ran)}, so neither check was read: $out33"
    elif [[ $'\n'$out33 != *$'\n''push-main: prepared '* || $'\n'$out33$'\n' != *$'\n'merge=1$'\n'* ]]; then
      bad "33 --prepare exited 0 without printing push-main: prepared and leaving a second parent: $out33"
    elif [[ $'\n'$out33$'\n' == *$'\n'regen-rc=0$'\n'* && $'\n'$out33$'\n' == *$'\n'mirror-rc=0$'\n'* ]]; then
      ok "33 a policy-file change landed through --prepare carries generated outputs regen.py --check and mirror --check both call fresh"
    else
      bad "33 the prepared merge carries a generated output its own checks call stale: $(printf '%s\n' "$out33" | grep -E '^(regen|mirror)-rc=' | tr '\n' ' ')"
    fi
  fi
else
  skipped=1; echo "  skip — 28-32, 42 and 44 no run-gates kit holding regen.py beside this lander, so the regeneration arms did not run"
fi

# 34 — TOOL-dSafePassage-8 AC5: --prepare walks every declared upgrade step on gov's own tree first,
#      into the prepared merge. A clone of this repository at its committed HEAD, pushed to a bare
#      remote as main: a branch with one unit commit prepares a merge whose tree holds gov's
#      source-mode receipt, every declared step applied, and no row but a live step's or one the registry
#      retires (TOOL-dSteadyBar-6 S1); a branch whose steps file carries a planted
#      row with a failing witness is refused naming it, the branch unmoved. Needs gov's deployer
#      beside the lander; an install without one says so. Staged red by dropping the call to
#      `run_gov_first` from cmd_prepare.
if [ -n "$_mt_gk" ] && [ -n "$_py_arms" ]; then
  out34=$(
    build_regen_fixture "$tmp/remote34.git" "$tmp/work34" || exit 1
    git checkout -q -b feat
    git commit -q --no-verify --allow-empty -m "TOOL-tFix-34: a unit"
    unset GATE_PUSH_BASE; bash "$lander" --prepare --slug tGovFirst >/dev/null 2>&1; echo "clean-rc=$?"
    git show HEAD:.governance/install.json > "$tmp/gf34.json" 2>/dev/null && "$_py_arms" - "${KIT_REL}$_mt_gk" "$tmp/gf34.json" <<'PY' && echo applied=all
import json, pathlib, sys
sys.path.insert(0, sys.argv[1])
import upgrade_steps as u
r = json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"))
live = {x.id for x in u.read_steps(".", "HEAD", None)}
retired = {x.id for x in u.read_retired(".", "HEAD", None)}
rows = r.get("steps") or []
got = {x["id"] for x in rows if x.get("state") == "applied"}
held = live and live <= got and got - live <= retired and all(x.get("state") == "applied" for x in rows)
sys.exit(0 if r.get("mode") == "source" and held else 1)
PY
    git checkout -q -b plant main
    add_planted_step planted-witness-fails "raise SystemExit(1)"
    git commit -q --no-verify -am "TOOL-tFix-34: a planted step whose witness never holds"
    B34=$(git rev-parse HEAD)
    bash "$lander" --prepare --slug tGovFirstPlant 2>&1 >/dev/null; echo "plant-rc=$?"
    [ "$(git rev-parse refs/heads/plant)" = "$B34" ] && echo unmoved=1
    # TOOL-dSafePassage-25 AC1/AC2: the refusal leaves nothing the walk made, and the retry without
    # the plant prepares a merge whose .governance (receipt, steps, outbox) is the clean run's.
    st34=$(git status --porcelain); [ -z "$st34" ] && echo plant-clean=1 || echo "plant-left=[$st34]"
    git checkout -q main -- "${KIT_REL}$_mt_gk/steps.toml"
    git commit -q --no-verify -m "TOOL-tFix-34: the planted step removed"
    bash "$lander" --prepare --slug tGovFirstRetry >/dev/null 2>&1; echo "retry-rc=$?"
    gf34a=$(git ls-tree -r --name-only HEAD -- .governance)
    gf34b=$(git ls-tree -r --name-only refs/heads/feat -- .governance)
    [ "$gf34a" = "$gf34b" ] && echo retry-merge=clean || echo "retry-merge=[$gf34a] clean-run=[$gf34b]"
  )
  case "$out34" in
    *"clean-rc=0"*"applied=all"*"govkit/planted-witness-fails"*"plant-rc=1"*"unmoved=1"*"plant-clean=1"*"retry-rc=0"*"retry-merge=clean"*)
      ok "34 --prepare walks every declared step on gov first into the prepared merge, and refuses a step whose witness never holds, the branch unmoved and no file of the walk left behind, so the retry's merge holds none" ;;
    *) bad "34 the prepared merge lacks gov's receipt of every applied step, or a failing step was not refused with the branch unmoved and the tree clean, or the retry folded the refused walk's leftovers: $out34" ;;
  esac
  # 36 — TOOL-dSafePassage-27 AC1/AC2: the walk passes and a committed regen.py exits 1. The
  #      regeneration's refusal cleans against the snapshot taken BEFORE the walk, so the tree is
  #      clean after it, and the retry with the regen.py reverted prepares (exit 0) a merge holding no
  #      leftover of the refused run. Staged red by a lander copy whose regeneration refusal cleans
  #      against a snapshot taken after the walk. Needs regen.py beside the lander too. The receipt is a
  #      tracked file, so the walk's liveness is the row of `planted-walk` in it, never its presence
  #      (TOOL-dSteadyBar-6 S4).
  if [ -n "$_rg_k" ]; then
    out36=$(
      build_regen_fixture "$tmp/remote16.git" "$tmp/work16" || exit 1
      git checkout -q -b feat
      printf 'import sys\nsys.exit(1)\n' > "${KIT_REL}$_rg_k/regen.py"
      add_planted_step planted-walk pass
      git commit -q --no-verify -am "TOOL-tFix-36: a failing regeneration, and a passing step for the walk to record"
      B36=$(git rev-parse HEAD)
      unset GATE_PUSH_BASE; bash "$lander" --prepare --slug tRegenAfterWalk 2>&1 >/dev/null; echo "fail-rc=$?"
      [ "$(git rev-parse refs/heads/feat)" = "$B36" ] && echo unmoved=1
      st36=$(git status --porcelain); [ -z "$st36" ] && echo fail-clean=1 || echo "fail-left=[$st36]"
      git checkout -q main -- "${KIT_REL}$_rg_k/regen.py"
      git commit -q --no-verify -m "TOOL-tFix-36: the failing regeneration reverted"
      bash "$lander" --prepare --slug tRegenAfterWalkRetry >/dev/null 2>&1; echo "retry-rc=$?"
      git rev-parse -q --verify 'HEAD^2' >/dev/null && echo merge=1
      # the walk records the planted step, or fail-clean=1 proves nothing
      git show HEAD:.governance/install.json 2>/dev/null | grep -q 'govkit/planted-walk' && echo walk-receipt=1
      printf 'steps-outbox=[%s]\n' "$(git ls-tree -r --name-only HEAD -- .governance/steps .governance/outbox | tr '\n' ' ')"
    )
    case "$out36" in
      *"could NOT be regenerated"*"fail-rc=1"*"unmoved=1"*"fail-clean=1"*"retry-rc=0"*"merge=1"*"walk-receipt=1"*)
        ok "36 a regeneration refused after a passing gov-first walk leaves no file of the walk behind, and the retry prepares a clean merge" ;;
      *) bad "36 a refused regeneration after a passing walk left the walk's files untracked, or the retry folded or refused on them: $out36" ;;
    esac
  else
    skipped=1; echo "  skip — 36 no run-gates kit holding regen.py beside this lander, so the walk-then-regeneration arm did not run"
  fi
  # 39 — TOOL-dSafePassage-35 AC10: a snapshot that cannot be written refuses before the walk. With
  #      TMPDIR naming a file, `mktemp` fails, so --prepare exits 1 with the gov-first stage's own
  #      snapshot refusal, the branch unmoved, and the walk never ran: the receipt, a tracked file, names
  #      no `planted-walk`, the passing step main plants for either landing to record
  #      (TOOL-dSteadyBar-6 S3), and no untracked before-image stands. Staged red by a lander copy whose
  #      snapshot site keeps its inline line, which falls through to the walk: --prepare then lacks the
  #      refusal's text, its receipt reset by a later refusal, and the attended receipt names the step.
  out39=$(
    build_regen_fixture "$tmp/remote39.git" "$tmp/work39" || exit 1
    add_planted_step planted-walk pass
    git commit -q --no-verify -am "TOOL-tFix-39: a passing step for the walk to record"
    git checkout -q -b feat
    git commit -q --no-verify --allow-empty -m "TOOL-tFix-39: a unit"
    B39=$(git rev-parse HEAD)
    : > "$tmp/tmpdir39"
    unset GATE_PUSH_BASE; TMPDIR="$tmp/tmpdir39" bash "$lander" --prepare --slug fxFix 2>&1 >/dev/null; echo "rc=$?"
    [ "$(git rev-parse refs/heads/feat)" = "$B39" ] && echo unmoved=1
    grep -q 'govkit/planted-walk' .governance/install.json && echo receipt=walked || echo receipt=unwalked
    [ -z "$(git ls-files --others -- '.governance/*.before.json')" ] && echo images=absent
    # TOOL-dSafePassage-82 S4: the ATTENDED landing's own snapshot refusal, from main, the same file
    # as TMPDIR: it exits 1 with its full message, main unmoved and the planted step not recorded.
    git checkout -q main
    M39=$(git rev-parse HEAD)
    TMPDIR="$tmp/tmpdir39" bash "$lander" 2>&1 >/dev/null; echo "land-rc=$?"
    [ "$(git rev-parse HEAD)" = "$M39" ] && echo land-unmoved=1
    grep -q 'govkit/planted-walk' .governance/install.json && echo land-receipt=walked || echo land-receipt=unwalked
  )
  case "$out39" in
    *"gov first could not snapshot the untracked files"*"rc=1"*"unmoved=1"*"receipt=unwalked"*"images=absent"*)
      ok "39 --prepare whose snapshot cannot be written refuses at gov first before the walk, recording no step and leaving no before-image" ;;
    *) bad "39 an unwritable snapshot fell through to the walk, or the refusal did not name gov first's snapshot: $out39" ;;
  esac
  case "$out39" in
    *"push-main: gov first could not snapshot the untracked files before its walk, so the walk did not run. Aborted (no push)."*"land-rc=1"*"land-unmoved=1"*"land-receipt=unwalked"*)
      ok "39 the attended landing whose snapshot cannot be written refuses at gov first before the walk, main unmoved" ;;
    *) bad "39 the attended landing's unwritable snapshot fell through to the walk, or its refusal is not the full message: $out39" ;;
  esac
else
  skipped=1; echo "  skip — 34, 36 and 39 no govkit deployer beside this lander or no python launcher, so the gov-first arms did not run"
fi

# 35 — TOOL-dSafePassage-8 AC6: `run_gov_first` cut from the lander. No deployer beside it, with or
#      without a python, is one `slot point.flow.version · not-installed` line and exit 0; a deployer beside it
#      with the resolver refusing is exit 1, because no later gate runs a step on gov. Staged red by
#      making the no-python branch return 0 whatever is beside the lander.
out35=$(
  eval "$(sed -n '/^run_gov_first() {/,/^}/p' "$lander")"
  eval "$(sed -n '/^resolve_lander_kit() {/,/^}/p' "$lander")"  # TOOL-dSafePassage-26 S52: its one kit resolution
  top="$tmp/gf35"; self_dir="$top/kits"; mkdir -p "$self_dir"
  resolve_python() { return 1; }
  printf 'nopy-absent=[%s]\n' "$(run_gov_first 2>&1; echo "rc=$?")"
  resolve_python() { echo bash; }
  resolve_kit_dir() { return 1; }
  printf 'py-absent=[%s]\n' "$(run_gov_first 2>&1; echo "rc=$?")"
  k35=govkit; mkdir -p "$self_dir/$k35"; : > "$self_dir/$k35/$k35.py"
  resolve_python() { return 1; }
  printf 'nopy-present=[%s]\n' "$(run_gov_first 2>&1; echo "rc=$?")"
)
printf '%s\n' "$out35" >"$tmp/out35.txt"
n35=0; while IFS= read -r ln35; do
  [[ $ln35 == *'slot point.flow.version · not-installed: the gov-first walk is skipped'* ]] && n35=$((n35 + 1))
done <"$tmp/out35.txt"
case "$out35" in
  *"nopy-absent=["*"rc=0]"*"py-absent=["*"rc=0]"*"nopy-present=["*"no usable python launcher"*"rc=1]"*)
    [ "$n35" = 2 ] && ok "35 no deployer beside the lander is one skip line and exit 0; a deployer with no python refuses" \
      || bad "35 the skip line was printed $n35 time(s) over two absent-deployer runs: $out35" ;;
  *) bad "35 run_gov_first skipped a deployer it could not run, or refused an adopter's landing: $out35" ;;
esac

# 37 — TOOL-dSafePassage-28: EVERY refusal of --prepare's merge path after the gov-first walk leaves a
#      clean tree, gated as a class. PREPARE_REFUSALS holds one row per `return 1` line of write_prepared_merge from
#      its `run_gov_first` call to its end, in source order: stage | plant | expect. The arm derives
#      that count from the lander beside this suite and reds when the table's row count differs, so a
#      refusal added later joins the table or reds here. A refusal spelled other than `return 1` is
#      not counted. A plantable row runs one fixture landing, the walk passing unless the row plants
#      its refusal, and asserts exit 1, the branch where `expect` says (`old`: unmoved; `moved`: at the
#      sha the planted regen.py moved it to and recorded under .git), the branch checked out, an empty
#      `git status --porcelain` and no untracked path under .governance. An `unplantable:` row prints a
#      skip line on every run and runs no case. Staged red by a lander copy carrying one extra refusal
#      branch with no row, by one whose regeneration refusal cleans against a snapshot taken after the
#      walk, and by the compare-and-swap row's expect set to `old`.
PREPARE_REFUSALS=(
  "gov-first|planted-witness-fails|old"
  "fold before regeneration|step-writes-unstageable|old"
  "regeneration|regen-exits-1|old"
  "commit-tree|unplantable: no fixture fails git commit-tree or git update-ref without a lander switch|-"
  "merge-loss|merge-loses-definition|old"
  "compare-and-swap|regen-moves-branch|moved"
  "final checkout|unplantable: no fixture fails the closing git checkout without a lander switch|-"
)
# TOOL-dSafePassage-42 S12 and S13: the count reads check-arms' blanked lines (`scan_shell_lines`), so
# a comment or a quoted `return 1` is not counted, from the `if ! run_gov_first` call, never the first
# mention of the name, to the closing brace of write_prepared_merge, cmd_prepare's merge path since
# TOOL-dWitnessedBar-4 S5, here-document and continued lines aside.
measure37() {  # lander path -> the count on stdout
  "$_py_arms" -c '
import importlib.util, re, sys
spec = importlib.util.spec_from_file_location("check_arms", sys.argv[1])
arms = importlib.util.module_from_spec(spec)
spec.loader.exec_module(arms)
rows = [r for r in arms.scan_shell_lines(open(sys.argv[2], encoding="utf-8").read()) if r]
start = next(i for i, r in enumerate(rows) if r[0].startswith("write_prepared_merge()"))
end = next(i for i in range(start, len(rows)) if rows[i][0].startswith("}"))
at = next((i for i in range(start, end) if re.match(r"[ \t]*if ! run_gov_first\b", rows[i][1])), end)
print(sum(1 for raw, code, cont, here in rows[at:end] if not cont and not here and re.search(r"\breturn 1\b", code)))
' "$HERE/$_mt_rc/check-arms.py" "$1" 2>/dev/null || echo 0
}
# TOOL-dSafePassage-46 S2: check-arms.py is loaded from the memory-tree kit arm 26's scan found
# beside this lander (`_mt_rc`), never by a typed kit path, so the arm runs at any install prefix.
# TOOL-dSafePassage-100: the arm runs only under the launcher line 1093 resolved, so measure37 names no default.
if [ -n "$_mt_rc" ] && [ -n "$_py_arms" ] && [ -f "$HERE/$_mt_rc/check-arms.py" ]; then
  d37=$(measure37 "$HERE/push-main.sh")
  if [ "$d37" -gt 0 ] && [ "$d37" = "${#PREPARE_REFUSALS[@]}" ]; then
    ok "37 cmd_prepare refuses $d37 way(s) after the gov-first walk, and PREPARE_REFUSALS carries a row for each"
  else
    bad "37 cmd_prepare refuses $d37 way(s) after the gov-first walk (0 means the anchor matched nothing), PREPARE_REFUSALS carries ${#PREPARE_REFUSALS[@]} row(s)"
  fi
  # AC9's blanking: a lander copy carrying a `# return 1` comment and an `echo "return 1"` line after
  # the call, and a comment naming run_gov_first above the mint block, counts the same.
  awk '/^  if ! run_minter/ { print "  # run_gov_first is named above the call" }
       { print }
       /^  if ! run_gov_first; then/ { print "    # return 1"; print "    echo \"return 1\" >/dev/null" }' \
    "$HERE/push-main.sh" > "$tmp/lander37-blanked.sh"
  b37=$(measure37 "$tmp/lander37-blanked.sh")
  # the anchors occur twice in the lander, so the plant's liveness is read inside write_prepared_merge: three more lines
  measure_raw37() { awk '/^write_prepared_merge\(\)/,/^}/' "$1" | grep -c -e 'return 1' -e 'run_gov_first'; }
  if [ "$d37" -gt 0 ] && [ "$b37" = "$d37" ] && [ "$(measure_raw37 "$tmp/lander37-blanked.sh")" = "$(( $(measure_raw37 "$HERE/push-main.sh") + 3 ))" ]; then
    ok "37 a commented and a quoted return 1, and run_gov_first named above the call, leave the count at $d37"
  else
    bad "37 the derived count moved on a lander copy carrying a commented and a quoted return 1 and an earlier run_gov_first: $b37, not $d37"
  fi
else
  skipped=1; echo "  skip — 37 no memory-tree kit (check-arms.py) or python launcher beside this lander, so the derived-count arm is NOT covered"
fi
n37=0
for _row37 in "${PREPARE_REFUSALS[@]}"; do
  n37=$((n37 + 1))
  IFS='|' read -r st37 pl37 ex37 <<< "$_row37"
  case "$pl37" in unplantable:*) echo "  skip — 37 $st37: ${pl37#unplantable: }, so this refusal is NOT covered"; continue ;; esac
  if [ -z "$_mt_gk" ] || [ -z "$_rg_k" ] || [ -z "$_ml_lex" ] || [ -z "$_py_arms" ]; then
    skipped=1; echo "  skip — 37 $st37: no govkit deployer, regen.py, lexicon kit or python launcher beside this lander, so this refusal is NOT covered"
    continue
  fi
  out37=$(
    build_regen_fixture "$tmp/remote37-$n37.git" "$tmp/work37-$n37" || exit 1
    git checkout -q -b feat
    case "$pl37" in
      planted-witness-fails)
        add_planted_step planted-witness-fails "raise SystemExit(1)"
        git commit -q --no-verify -am "TOOL-tFix-37: a planted step whose witness never holds"
        want37="did not hold on gov first" ;;
      step-writes-unstageable)
        # The step's `up` writes a CRLF line into a .toml file, which .gitattributes pins to LF, and
        # core.safecrlf=true makes `git add` refuse it, so the fold's stage fails. The witness is the
        # file itself: one that held before the `up` would be recorded with the `up` never run.
        git config core.safecrlf true
        add_planted_step planted-unstageable "import os; raise SystemExit(not os.path.exists('fx37.toml'))" \
          "import pathlib; pathlib.Path('fx37.toml').write_bytes(b'a = 1' + bytes([13, 10]))"
        git commit -q --no-verify -am "TOOL-tFix-37: a planted step writing a file git will not stage"
        want37="could not fold the upgrade steps' output" ;;
      regen-exits-1)
        printf 'import pathlib, sys\npathlib.Path("regen-litter.txt").write_text("x", encoding="utf-8")\nsys.exit(1)\n' > "${KIT_REL}$_rg_k/regen.py"
        git commit -q --no-verify -am "TOOL-tFix-37: a failing regeneration"
        want37="could NOT be regenerated" ;;
      merge-loses-definition)
        printf 'fa() { :; }\n' > fx37.sh; git add fx37.sh
        git commit -q --no-verify -m "TOOL-tFix-37: fx37.sh"
        git checkout -q -b side37
        printf 'fa() { echo B; }\nfb() { :; }\n' > fx37.sh; git commit -q --no-verify -am "side B"
        git checkout -q feat
        printf 'fa() { echo A; }\n' > fx37.sh; git commit -q --no-verify -am "TOOL-tFix-37: side A"
        git merge -q --no-ff --no-commit side37 >/dev/null 2>&1
        printf 'fa() { echo A; }\n' > fx37.sh; git add fx37.sh
        git commit -q --no-verify -m "merge side37, taking side A"
        want37="would publish a merge that loses a definition" ;;
      regen-moves-branch)
        # A sibling moving the branch between the regeneration and the swap: the branch's own tree,
        # committed onto it, HEAD and the working tree untouched, the sha recorded under .git.
        cat > "${KIT_REL}$_rg_k/regen.py" <<'PY'
import pathlib, subprocess
def git(*a):
    return subprocess.check_output(("git",) + a, text=True).strip()
b = git("rev-parse", "refs/heads/feat")
c = git("commit-tree", b + "^{tree}", "-p", b, "-m", "a sibling moved the branch")
git("update-ref", "refs/heads/feat", c, b)
pathlib.Path(git("rev-parse", "--git-dir"), "cas37-moved").write_text(c, encoding="utf-8")
PY
        git commit -q --no-verify -am "TOOL-tFix-37: a regeneration that moves the branch"
        want37="moved while this merge was being made" ;;
      *) echo "unknown-plant=$pl37"; exit 0 ;;
    esac
    oldb=$(git rev-parse refs/heads/feat)
    unset GATE_PUSH_BASE; e37=$(bash "$lander" --prepare --slug fxFix 2>&1 >/dev/null); echo "rc=$?"
    # the refusal is the row's own stage, or a case refused earlier would pass for it
    case "$e37" in *"$want37"*) echo stage=refused ;; *) echo "stage-missing=[$e37]" ;; esac
    nowb=$(git rev-parse refs/heads/feat)
    if [ "$ex37" = moved ]; then
      f37="$(git rev-parse --git-dir)/cas37-moved"; mv37=""; [ -f "$f37" ] && mv37=$(<"$f37")
      [ -n "$mv37" ] && [ "$nowb" = "$mv37" ] && [ "$nowb" != "$oldb" ] && echo branch=expected || echo "branch=[$nowb] old=[$oldb] recorded=[$mv37]"
    else
      [ "$nowb" = "$oldb" ] && echo branch=expected || echo "branch=[$nowb] old=[$oldb]"
    fi
    printf 'head=%s\n' "$(git symbolic-ref --short HEAD 2>/dev/null)"
    st37=$(git status --porcelain); [ -z "$st37" ] && echo clean=1 || echo "left=[$st37]"
    gv37=$(git ls-files --others --exclude-standard -- .governance); [ -z "$gv37" ] && echo governance=clean || echo "governance=[$gv37]"
  )
  case "$out37" in
    *rc=1*stage=refused*branch=expected*head=feat*clean=1*governance=clean*)
      ok "37 $st37: its own refusal exits 1 with the branch $ex37 and checked out, and leaves a clean tree" ;;
    *) bad "37 $st37: the refusal did not exit 1 with the branch $ex37, checked out, on a clean tree: $out37" ;;
  esac
done

# 38 — TOOL-dSafePassage-26 AC50: every stage resolving a kit calls `resolve_lander_kit`, the one place
#      `resolve_kit_dir "$py"` runs, and prints the lines it printed before the extraction. Each stage
#      runs cut from the lander under three stubbed resolutions — no python, no kit, a kit whose file
#      echoes its argv — and its lines are compared with the ones measured over the lander before the
#      extraction, pinned below. Staged red by giving one stage its own resolve_kit_dir call back.
out38=$(
  for f in resolve_lander_kit check_merge_losses run_regen run_minter run_gov_first read_mint_unit; do
    eval "$(sed -n "/^$f() {/,/^}/p" "$lander")"
  done
  top="$tmp/lk38"; self_dir="$top"; mkdir -p "$top/k"
  for f in lexicon.py regen.py govkit.py routed_commits.py; do printf 'echo "ran %s $*"\n' "$f" > "$top/k/$f"; done
  for c38 in nopy nokit kit; do
    case $c38 in
      nopy) resolve_python() { return 1; } ;;
      nokit) resolve_python() { echo bash; }; resolve_kit_dir() { return 1; } ;;
      kit) resolve_python() { echo bash; }; resolve_kit_dir() { echo k; } ;;
    esac
    echo "== $c38"
    echo "merge-losses: $(check_merge_losses A B 2>&1; echo "rc=$?")"
    echo "regen: $(run_regen 2>&1; echo "rc=$?")"
    echo "minter: $(run_minter A 2>&1; echo "rc=$?")"
    echo "gov-first: $(run_gov_first 2>&1; echo "rc=$?")"
    echo "mint-unit: $(read_mint_unit A..B 2>&1; echo "rc=$?")"
  done
)
nl38=$'\n'; top38="$tmp/lk38"
want38="== nopy
merge-losses: push-main: the merge-loss check did NOT run — no usable python launcher; the pre-push hook grades the landing again.${nl38}rc=0
regen: push-main: generated outputs were NOT regenerated — no usable python launcher; the push bar's preflight grades them.${nl38}rc=0
minter: push-main: kit versions were NOT minted — no usable python launcher; the version check of the push bar grades the landing.${nl38}rc=0
gov-first: push-main: slot point.flow.version · not-installed: the gov-first walk is skipped as not gov's tree — no govkit deployer beside this lander.${nl38}rc=0
mint-unit: rc=0
== nokit
merge-losses: push-main: slot point.flow.leg-pack · not-installed: the pre-push hook grades the landing again — no lexicon kit beside this lander.${nl38}rc=0
regen: push-main: generated outputs were NOT regenerated — no regen.py beside this lander; the push bar's preflight grades them.${nl38}rc=0
minter: push-main: slot point.flow.version · not-installed: the version check of the push bar grades the landing — no govkit deployer beside this lander, so kit versions were NOT minted.${nl38}rc=0
gov-first: push-main: slot point.flow.version · not-installed: the gov-first walk is skipped as not gov's tree — no govkit deployer beside this lander.${nl38}rc=0
mint-unit: rc=0
== kit
merge-losses: push-main: slot point.flow.leg-pack · searched-empty${nl38}rc=0
regen: ran regen.py --write${nl38}rc=0
minter: ran govkit.py mint --base A${nl38}push-main: slot point.flow.version · filled${nl38}rc=0
gov-first: ran govkit.py update --target $top38 --write${nl38}push-main: slot point.flow.version · filled${nl38}rc=0
mint-unit: ran routed_commits.py --newest-unit A..B${nl38}rc=0"
n38=$(grep -c 'resolve_kit_dir "$py"' "$lander")
s38=$(for f in run_post_merge check_merge_losses run_regen run_minter run_gov_first read_mint_unit; do
  sed -n "/^$f() {/,/^}/p" "$lander" | grep -q 'resolve_lander_kit ' || echo "$f"; done)
{ [ "$out38" = "$want38" ] && [ "$n38" = 1 ] && [ -z "$s38" ]; } \
  && ok "38 every lander stage resolves its kit through resolve_lander_kit and prints the lines it printed before" \
  || bad "38 resolve_kit_dir \"\$py\" runs $n38 time(s), stages without resolve_lander_kit: [${s38//$'\n'/ }], or a stage's lines moved: $out38"

# 40 — TOOL-dSafePassage-35 AC11: the ATTENDED landing's gov-first refusal cleans what its walk made.
#      A clone of this repository at its committed HEAD is the remote; a commit on main plants a step
#      whose witness never holds, and the attended lander exits 1 with `git status --porcelain`
#      empty. The retry without the plant exits 0, and its mint, steps and regeneration commits name
#      no file of the refused run: no `.governance/steps` or `.governance/outbox` path of the planted
#      step, and a receipt that records no row of it. The retry plants `planted-retry`, a passing step,
#      so its walk owes a `steps:` commit to read: every live step is applied in the committed receipt
#      (TOOL-dSteadyBar-6 S3). Staged red by a lander copy whose attended
#      gov-first refusal does not clean against its snapshot.
if [ -n "$_mt_gk" ] && [ -n "$_py_arms" ]; then
  out40=$(
    build_regen_fixture "$tmp/remote40.git" "$tmp/work40" || exit 1
    R40=$(git rev-parse HEAD)
    add_planted_step planted-witness-fails "raise SystemExit(1)"
    git commit -q --no-verify -am "TOOL-tFix-40: a planted step whose witness never holds"
    unset GATE_PUSH_BASE; e40=$(bash "$lander" 2>&1 >/dev/null); echo "plant-rc=$?"
    case "$e40" in *"push-main: the upgrade steps this landing declares did not hold on gov first (named above). Aborted (no push)."*) echo stage=gov-first ;; *) echo "stage-missing=[$e40]" ;; esac
    st40=$(git status --porcelain); [ -z "$st40" ] && echo plant-clean=1 || echo "plant-left=[$st40]"
    git checkout -q "$R40" -- "${KIT_REL}$_mt_gk/steps.toml"
    add_planted_step planted-retry pass
    # -a, because the row is written after the checkout staged the file, and a dirty tree is refused
    git commit -q --no-verify -am "TOOL-tFix-40: the planted step removed, and a passing one planted"
    bash "$lander" >/dev/null 2>&1; echo "retry-rc=$?"
    n40=0
    for c40 in $(git log --format=%H -E --grep='^(mint: kit versions|steps: gov first|regen: generated outputs) onto' "$R40..HEAD"); do
      n40=$((n40 + 1))
      git show --name-only --format= "$c40" | grep -E '^\.governance/(steps|outbox)/' | grep -F 'planted-witness-fails' \
        | sed 's/^/leftover=/'
      git show "$c40:.governance/install.json" 2>/dev/null | grep -q 'planted-witness-fails' && echo "receipt-row=$c40"
    done
    echo "commits=$n40"
  )
  case "$out40" in
    *"plant-rc=1"*"stage=gov-first"*"plant-clean=1"*"retry-rc=0"*)
      case "$out40" in
        *leftover=*|*receipt-row=*|*"commits=0"*) bad "40 the attended retry's commits carry the refused walk's files, or none was found to read: $out40" ;;
        *) ok "40 the attended gov-first refusal leaves a clean tree, and the retry's mint, steps and regeneration commits hold no file of the refused run" ;;
      esac ;;
    *) bad "40 the attended landing with a failing witness did not refuse at gov first on a clean tree, or the retry did not land: $out40" ;;
  esac
else
  skipped=1; echo "  skip — 40 no govkit deployer beside this lander or no python launcher, so the attended gov-first arm did not run"
fi

# 41 — PLAY-dOrderedCharter-85 AC1: --prepare folds gov first's walk into the merge BEFORE it
#      regenerates. The branch commits a planted step that passes and a regen.py that, as the policy
#      mirror does, refuses any uncommitted change; the prepare exits 0 with one merge onto the
#      advertised tip, a clean tree, and a receipt at HEAD recording the planted step. Red at the base
#      lander, which regenerates over the walk's uncommitted receipt and refuses `could NOT be regenerated`.
if [ -n "$_mt_gk" ] && [ -n "$_rg_k" ] && [ -n "$_py_arms" ]; then
  out41=$(
    build_regen_fixture "$tmp/remote41.git" "$tmp/work41" || exit 1
    R41=$(git rev-parse HEAD)
    git checkout -q -b feat
    add_planted_step planted-fold pass
    printf 'import subprocess, sys\ns = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout\nsys.stderr.write(s)\nsys.exit(1 if s.strip() else 0)\n' > "${KIT_REL}$_rg_k/regen.py"
    git commit -q --no-verify -am "TOOL-tFix-41: a planted passing step and a regen.py refusing an uncommitted change"
    B41=$(git rev-parse HEAD)
    unset GATE_PUSH_BASE; bash "$lander" --prepare --slug tFoldBeforeRegen 2>&1; echo "prepare-rc=$?"
    [ "$(git rev-parse HEAD^1)" = "$R41" ] && [ "$(git rev-parse HEAD^2)" = "$B41" ] && echo one-merge=1
    st41=$(git status --porcelain); [ -z "$st41" ] && echo clean=1 || echo "left=[$st41]"
    git show HEAD:.governance/install.json 2>/dev/null | grep -q 'govkit/planted-fold' && echo receipt=1
  )
  case "$out41" in
    *"prepare-rc=0"*"one-merge=1"*"clean=1"*"receipt=1"*)
      ok "41 --prepare folds gov first's walk into the merge before the regeneration, so a regen.py refusing an uncommitted change passes and the receipt records the planted step" ;;
    *) bad "41 --prepare regenerated over gov first's uncommitted walk, or left no single clean merge holding the planted step's receipt: $out41" ;;
  esac
else
  skipped=1; echo "  skip — 41 no govkit deployer or no run-gates kit holding regen.py beside this lander, or no python launcher, so the fold-before-regeneration arm did not run"
fi

# 42 — TOOL-dWitnessedBar-4 AC7: `verdict.tree` planted as `build-tip`, through a policy reader
#      committed beside the lander that prints FIX_VERDICT_TREE for that key, answers `verdict` and
#      `hooks.bypass`, which check_landing_verdict asks before a push, and refuses any other. --prepare
#      leaves HEAD where it was and its witness line names build-tip, the tip and its tree; under `prepared-merge` it names the merge
#      it made. --land on the pinned branch under build-tip then makes the landing merge itself, so the
#      fixture remote's main is a merge whose first parent is the advertised tip and second the pinned
#      tip. Its own remote, so the planted reader never reaches another case's branch. Red at the base
#      lander, which merges at --prepare whatever the value says.
out42=$(
  git init -q --template= --bare "$tmp/remote42.git"
  setup_repo "$tmp/work42" origin "$tmp/remote42.git" >/dev/null
  git push -q --no-verify origin main && git -C "$tmp/remote42.git" symbolic-ref HEAD refs/heads/main
  R42=$(git rev-parse HEAD)
  git checkout -q -b feat
  pk=policy  # the planted reader's kit directory and file stem, named once
  mkdir -p "./${KIT_REL}$pk"
  printf 'import os, sys\nanswers = {"verdict.tree": os.environ.get("FIX_VERDICT_TREE", "prepared-merge"), "verdict": "local-hook", "hooks.bypass": "allowed"}\nif len(sys.argv) != 3 or sys.argv[1] != "get" or sys.argv[2] not in answers:\n    sys.exit(2)\nprint(answers[sys.argv[2]])\n' > "./${KIT_REL}$pk/$pk.py"
  echo "u42" > src-u42.txt
  git add -A && git commit -q -m "TOOL-tFix-42: a unit and the planted verdict.tree reader"
  T42=$(git rev-parse HEAD)
  o=$(FIX_VERDICT_TREE=build-tip bash "$lander" --prepare --slug tFix 2>&1); echo "pin-rc=$?"
  [ "$(git rev-parse HEAD)" = "$T42" ] && echo head-kept=1
  case "$o" in *"push-main: test.merge build-tip ${T42:0:8} tree $(git rev-parse "$T42^{tree}")"*) echo pin-witness=1 ;; esac
  git checkout -q -b feat-merge "$T42"
  o=$(FIX_VERDICT_TREE=prepared-merge bash "$lander" --prepare --slug tFix 2>&1); echo "merge-rc=$?"
  M42=$(git rev-parse HEAD)
  [ "$(git rev-parse HEAD^1)" = "$R42" ] && case "$o" in *"push-main: test.merge prepared-merge ${M42:0:8} tree $(git rev-parse "$M42^{tree}")"*) echo merge-witness=1 ;; esac
  git checkout -q feat
  o=$(FIX_VERDICT_TREE=build-tip bash "$lander" --land --slug tFix 2>&1); echo "land-rc=$?"
  L42=$(git -C "$tmp/remote42.git" rev-parse refs/heads/main)
  [ "$(git -C "$tmp/remote42.git" rev-parse "$L42^1")" = "$R42" ] && [ "$(git -C "$tmp/remote42.git" rev-parse "$L42^2")" = "$T42" ] && echo landed-merge=1
  printf '%s\n' "$o" | tail -5
)
case "$out42" in
  *"pin-rc=0"*"head-kept=1"*"pin-witness=1"*"merge-rc=0"*"merge-witness=1"*"land-rc=0"*"landed-merge=1"*)
    ok "42 build-tip pins the tip at --prepare with its witness line, prepared-merge names its merge, and --land makes the landing merge onto the advertised tip" ;;
  *) bad "42 expected the pinned tip, both witness lines and a landing merge of the pinned tip onto the advertised tip: $out42" ;;
esac

# 43 — TOOL-dWitnessedBar-6 AC9: under `verdict = "peer-node"` with no peer verdict, the fixture lander
#      of `verdict_backends.py --fixture --plant lander-peer` publishes refs/gov/candidate/<sha> and
#      exits 1 naming NONE, its remote's main unmoved. The plant builds the fixture repository and its
#      bare remote in the system temp dir, beside a copy of THIS lander, and owes its all-held line.
#      Red at a lander that skips the verdict read before its push and lands on its own hook.
_vb_k=$(cd "$HERE" && for d in */; do [ -f "$d/verdict_backends.py" ] && { printf '%s' "${d%/}"; break; }; done)
if [ -n "$_vb_k" ] && [ -n "$_py_arms" ]; then
  out43=$("$_py_arms" "$HERE/$_vb_k/verdict_backends.py" --fixture --plant lander-peer 2>&1); rc43=$?
  case "$rc43:$out43" in
    "0:"*"plant lander-peer · "*"all held"*)
      ok "43 under peer-node with no peer verdict the lander publishes its candidate, exits 1 naming NONE and lands nothing" ;;
    *) bad "43 the lander-peer plant exited $rc43 or missed a scenario: $(printf '%s\n' "$out43" | grep -E 'MISSED|not run' | tr '\n' ' ')" ;;
  esac
else
  echo "  skip — 43 no run-gates kit holding verdict_backends.py beside this lander, or no python launcher, so the peer-node landing arm did not run"
fi

# 44 — TOOL-dWitnessedBar-2 AC5: `off-node --backend local-hook` exits 1 naming peer-node and remote-ci,
#      and the fixture lander of `verdict_backends.py --fixture --plant lander-refused`, under
#      `hooks.bypass = "refused"` and `verdict = "local-hook"`, exits 1 before any push naming verdict and
#      those two off-node names, its remote's refs unchanged. Red at a lander that honours `refused` on
#      the node it claims to guard, which its own bypass skips.
if [ -n "$_vb_k" ] && [ -n "$_py_arms" ]; then
  out44=$("$_py_arms" "$HERE/$_vb_k/verdict_backends.py" --fixture --plant lander-refused 2>&1); rc44=$?
  case "$rc44:$out44" in
    "0:"*"plant lander-refused · "*"all held"*)
      ok "44 under hooks.bypass refused and verdict local-hook the lander refuses before any push, naming the off-node backends" ;;
    *) bad "44 the lander-refused plant exited $rc44 or missed a scenario: $(printf '%s\n' "$out44" | grep -E 'MISSED|not run' | tr '\n' ' ')" ;;
  esac
else
  echo "  skip — 44 no run-gates kit holding verdict_backends.py beside this lander, or no python launcher, so the refused-bypass landing arm did not run"
fi


# 42-51 — TOOL-dPlacedRequest-15: THE FENCED PUSH. A bare remote and clone A, each push's hook a stub
#      that writes the allow record `check_push_allow` reads and exits 0, the unattended kit beside
#      this lander standing at the fixture's own `<prefix>unattended/` as a one-line launcher of a
#      copy of it in the fixture's own kit tree (below),
#      leases on, and clone A's session `sA` holding the build lease `fxFix` under fleet tag `a`. Clone B
#      takes the lease over as fleet tag `b`, same session, which the `lease` column reads `same`.
#      A planted fence read stands in a stub driver committed at the same place. Staged against the
#      base lander, which pushes one ref and reads no fence: 42 moves no lease, 43 lands, 44 to 47
#      land, and 48 lands the attended `--slug`, which the base refuses outright. The hook also runs,
#      once, a planted script from clone B: 52 and 53 (TOOL-dPlacedRequest-29) plant a lease commit
#      there, over a fixture made again after 51 took the driver away. Staged against
#      TOOL-dPlacedRequest-15's lander, which classifies both `fenced`: 52 exits 1 and lands nothing.
#      WHAT THIS DOES NOT CHECK: a real remote's `--atomic` (the spec's AC1, at the build run), and
#      the change-feed census over this lander, which the lib dir's own suite reads.
#      THE FIXTURE'S OWN REGISTRY (TOOL-dPlacedRequest-98): the launcher execs a COPY of the driver's
#      kit in a scratch kit tree under FX, beside a copy of the playbook kit whose `fleet.toml` holds
#      the fixture's two rows, so `resolve_fleet_tag` finds that registry by its kit probe and never
#      the live one; the tree is a git root of its own because the probe's answer is repo-relative.
#      The launcher runs the copy with GOV_NODE unset, so every driver call made through it, the
#      fixture's acquire, the lander's fence reads and the hook's take-over, ignores the ambient node.
_fn_k=$(cd "$HERE" && for d in */; do [ -f "$d/unattended.sh" ] && [ -f "$d/lib-unattended.sh" ] && { printf '%s' "${d%/}"; break; }; done)
_fn_pb=$(cd "$HERE" && for d in */; do [ -f "$d/render_playbook.py" ] && { printf '%s' "${d%/}"; break; }; done)
FX="$tmp/fxFix"
write_fence_fixture() { # -> FX/o.git, FX/a holding the lease fxFix, FX/b; rc 1 with the failed step's own line in fx_line
  rm -rf "$FX"; mkdir -p "$FX"
  fx_line="no playbook kit holding render_playbook.py beside this lander, so the fixture's registry has no reader to copy"
  [ -n "$_fn_pb" ] || return 1
  fx_line="the fixture's kit tree could not be made under $FX/kit"
  git init -q --template= "$FX/kit" && cp -R "$HERE/$_fn_k" "$FX/kit/$_fn_k" && cp -R "$HERE/$_fn_pb" "$FX/kit/$_fn_pb" \
    && printf '[[node]]\ntag = "%s"\nuser = "%s"\nhost = ""\nprojects_root = "%s"\nvariances = ""\n\n' a daily-agent "$FX" b agent5 "$FX" \
      > "$FX/kit/$_fn_pb/fleet.toml" || return 1
  # memory-tree since TOOL-dTotalRecall-5: the driver reads every slug through that kit's slug grammar.
  # runtime since TOOL-dWellOiledMachine-58: the record door reads its writer's binding through session_binding.py.
  for _fn_s in policy loop memory-tree runtime; do # the driver's siblings its lease verbs resolve, where this install has them
    [ ! -d "$HERE/$_fn_s" ] || cp -R "$HERE/$_fn_s" "$FX/kit/$_fn_s" || return 1
  done
  fx_line="the fixture's remote and clones could not be made under $FX"
  git init -q --template= --bare -b main "$FX/o.git"
  git init -q --template= -b main "$FX/a"
  ( cd "$FX/a" || exit 1
    mkdir -p "./${KIT_REL}$_fn_k" .githooks memory/builds/fxFix
    cp "$HERE/push-main.sh" "$lander"
    printf '#!/usr/bin/env bash\nexec env -u GOV_NODE bash "%s" "$@"\n' "$FX/kit/$_fn_k/unattended.sh" > "${KIT_REL}$_fn_k/unattended.sh"
    printf '#!/usr/bin/env bash\ngd=$(git rev-parse --git-dir)\nwhile read -r _l s r _o; do [ "$r" = refs/heads/main ] && printf "%%s\\tstub\\n" "$s" > "$gd/pre-push-allow"; done\nif [ -f "%s/take-once" ]; then rm -f "%s/take-once"; ( unset GIT_DIR GIT_WORK_TREE; cd "%s/b" && USERNAME=agent5 bash "%s" --lease take-over build fxFix >&2 ); fi\nif [ -f "%s/plant-once" ]; then mv -f "%s/plant-once" "%s/plant-ran"; ( unset GIT_DIR GIT_WORK_TREE; cd "%s/b" && bash "%s/plant-ran" >&2 ); fi\nexit 0\n' \
      "$FX" "$FX" "$FX" "${KIT_REL}$_fn_k/unattended.sh" "$FX" "$FX" "$FX" "$FX" "$FX" > .githooks/pre-push
    printf '%s\n' 'MEMORY_ROOT=memory' 'RUN_CLAIMS="on"' 'LANDER="echo land"' 'LANDER_MODE="primary"' 'BYPASS_BAN="--no-verify"' \
      'GATE_CMD="true"' 'GATE_WALL="21600"' \
      'GATE_BOUND=3600' 'UNIT_STALL_BOUND=1800' 'RESUME_STALE_BOUND=5400' > .unattended.conf
    echo x > memory/builds/fxFix/README.md
    set_trusted_hooks .githooks
    git add -A && git commit -q -m base && git remote add origin "$FX/o.git" \
      && git push -q --no-verify origin main && git remote set-head origin -a >/dev/null ) || return 1
  git clone -q "$FX/o.git" "$FX/b" && (cd "$FX/b" && set_trusted_hooks .githooks) || return 1
  # THE RECORD DOOR (TOOL-dWellOiledMachine-58 §8 F7): the lander's door resolves gov_record.py beside it in clone
  # A, so its kit and the siblings it reads sit there untracked and excluded; and each clone's writer is bound,
  # sA on tag a in A and, for the hook's take-over in B, sA on tag b, through the binding store's one writer.
  fx_line="the record door's kits or its writers' bindings could not be planted under $FX"
  mkdir -p "$FX/a/.git/info" || return 1
  for _fn_s in memory-tree runtime loop; do
    cp -R "$FX/kit/$_fn_s" "$FX/a/${KIT_REL}$_fn_s" && printf '/%s%s/\n' "$KIT_REL" "$_fn_s" >> "$FX/a/.git/info/exclude" || return 1
  done
  _fn_rt=$(cd "$FX/kit" && for d in */; do [ -f "$d/session_binding.py" ] && { printf '%s' "${d%/}"; break; }; done)
  (cd "$FX/a" && "$_py_arms" "$FX/kit/$_fn_rt/session_binding.py" set sA node a >/dev/null) \
    && (cd "$FX/b" && "$_py_arms" "$FX/kit/$_fn_rt/session_binding.py" set sA node b >/dev/null) || return 1
  fx_line=$(cd "$FX/a" && bash "${KIT_REL}$_fn_k/unattended.sh" --lease acquire build fxFix 2>&1)
  [[ $'\n'$fx_line == *$'\n''lease — fxFix/build · create'* ]]
}
read_fence_tips() { echo "main $(git --git-dir="$FX/o.git" rev-parse refs/heads/main) lease $(git --git-dir="$FX/o.git" rev-parse -q --verify refs/gov/leases/fxFix/build)"; }
run_fence_land() { ( cd "$FX/a" && bash "$lander" "$@" 2>&1 ); }
write_fence_stub() { # stub driver body -> committed in clone A, the branch prepared again
  printf '#!/usr/bin/env bash\n%s\n' "$1" > "$FX/a/${KIT_REL}$_fn_k/unattended.sh"
  git -C "$FX/a" commit -qam "TOOL-fxFix-9: a planted fence read"
  ( cd "$FX/a" && bash "$lander" --prepare --slug fxFix >/dev/null 2>&1 )
}
_fn_u=${USERNAME-}; _fn_sid=${CLAUDE_CODE_SESSION_ID-}; _fn_gct=${GOV_GATE_CMD_TEST-}
export GOV_RUNLOG=0 USERNAME=daily-agent CLAUDE_CODE_SESSION_ID=sA; unset GOV_GATE_CMD_TEST GATE_PUSH_BASE
if [ -z "$_fn_k" ] || [ -z "$_py_arms" ]; then
  skipped=1; echo "  skip — 42-54 no unattended kit beside this lander, or no python launcher, so the fenced-push arms did not run"
elif ! write_fence_fixture; then
  bad "42-54 the fenced-push fixture could not be made, so the fenced-push arms did not run: ${fx_line//$'\n'/ · }"
else
  # 42 — AC4: a fenced landing moves the branch and the lease together, the beat on the tip read,
  #      `renews: no`, and clone A's feed holds one event for the lease at the beat.
  tip42=$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)
  git -C "$FX/a" checkout -q -b feat && git -C "$FX/a" commit -q --allow-empty -m "TOOL-fxFix-1: work"
  ( cd "$FX/a" && bash "$lander" --prepare --slug fxFix >/dev/null 2>&1 )
  out42=$(run_fence_land --land --slug fxFix); rc42=$?
  b42=$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)
  g42="$rc42 $([ "$(git --git-dir="$FX/o.git" rev-parse main)" = "$(git -C "$FX/a" rev-parse HEAD)" ] && echo main) $([ "$b42" != "$tip42" ] && [ "$(git --git-dir="$FX/o.git" rev-parse "$b42^")" = "$tip42" ] && echo beat) $(git --git-dir="$FX/o.git" log -1 --format=%B "$b42" | sed -n 's/^renews: //p') $(grep -c "refs/gov/leases/fxFix/build.*$b42" "$FX/a/.git/gov-feed.log" 2>/dev/null)"
  [ "$g42" = "0 main beat no 1" ] && ok "42 a fenced landing pushes the branch and a beat parented on the tip read, renews: no, one feed event" \
    || bad "42 the fenced landing did not move the branch and the lease together, or the feed missed the beat: [$g42] $out42"
  # 42b — TOOL-dPlacedRequest-34 AC6 (S6): the landing's beat is clone A's cache ref, so its feed checks
  #       clean. Staged against `add_feed_event` alone in the lander's fenced push: the cache stays on
  #       the tip the fence read, and `--feed check` exits 1 printing `extra` for the beat.
  c42=$(git -C "$FX/a" rev-parse -q --verify refs/gov/remote/leases/fxFix/build)
  f42=$(cd "$FX/a" && bash "${KIT_REL}$_fn_k/unattended.sh" --feed check 2>&1); fr42=$?
  [ -n "$b42" ] && [ "$c42 $fr42" = "$b42 0" ] && ok "42b the fenced landing sets the cache ref to its beat and the feed checks clean" \
    || bad "42b the cache ref does not name the landed beat, or the feed check refused: [$c42 $fr42, beat $b42] $f42"
  # 43 — AC2: clone B takes the lease over inside A's hook, after the fence read; A's atomic push lands
  #      nothing and the lander exits 1 naming `fenced`, the branch unchanged and the lease B's.
  git -C "$FX/a" commit -q --allow-empty -m "TOOL-fxFix-2: more"
  ( cd "$FX/a" && bash "$lander" --prepare --slug fxFix >/dev/null 2>&1 )
  m43=$(git --git-dir="$FX/o.git" rev-parse main); : > "$FX/take-once"
  out43=$(run_fence_land --land --slug fxFix); rc43=$?
  g43="$rc43 $([ "$(git --git-dir="$FX/o.git" rev-parse main)" = "$m43" ] && echo unchanged) $(git --git-dir="$FX/o.git" log -1 --format=%B refs/gov/leases/fxFix/build | sed -n 's/^fleet-tag: //p')"
  case "$g43|$out43" in
    "1 unchanged b|"*"push-main: fenced — the lease"*) ok "43 a lease taken over after the fence read lands nothing: exit 1, fenced, the branch unchanged, the lease B's" ;;
    *) bad "43 a lease taken over mid-push did not refuse as fenced with the branch unchanged: [$g43] $out43" ;;
  esac
  # 44 — AC5: against the lease B now holds, the fence read refuses `live-holder` and nothing moves.
  t44=$(read_fence_tips); out44=$(run_fence_land --land --slug fxFix); rc44=$?
  case "$rc44 $([ "$(read_fence_tips)" = "$t44" ] && echo unchanged)|$out44" in
    "1 unchanged|"*"lease refused — live-holder · fxFix/build"*) ok "44 a lease another holds refuses the landing live-holder and pushes nothing" ;;
    *) bad "44 a lease clone B holds did not refuse the landing: $out44" ;;
  esac
  # 45 — AC6: a remote that advertises no `--atomic` refuses the fenced push, `unfenced`, never a fallback.
  ( cd "$FX/b" && USERNAME=agent5 bash "${KIT_REL}$_fn_k/unattended.sh" --lease release build fxFix >/dev/null 2>&1 )
  ( cd "$FX/a" && bash "${KIT_REL}$_fn_k/unattended.sh" --lease acquire build fxFix >/dev/null 2>&1 )
  git --git-dir="$FX/o.git" config receive.advertiseAtomic false
  t45=$(read_fence_tips); out45=$(run_fence_land --land --slug fxFix); rc45=$?
  git --git-dir="$FX/o.git" config --unset receive.advertiseAtomic
  case "$rc45 $([ "$(read_fence_tips)" = "$t45" ] && echo unchanged)|$out45" in
    "1 unchanged|"*"push-main: unfenced — the remote refused the atomic push"*) ok "45 a remote without atomic pushes refuses the fenced landing as unfenced, the branch and the lease unchanged" ;;
    *) bad "45 a remote without atomic pushes did not refuse as unfenced with nothing moved: $out45" ;;
  esac
  # 46 — AC9: a driver exiting 2 with nothing, and one exiting 0 with two fence lines, refuse unparsed.
  cp "$FX/a/${KIT_REL}$_fn_k/unattended.sh" "$FX/real-driver"
  t46=$(read_fence_tips)
  write_fence_stub 'exit 2'; out46=$(run_fence_land --land --slug fxFix); rc46=$?
  write_fence_stub 'echo "fence — none · leases are off"; echo "fence — none · leases are off"'
  out46b=$(run_fence_land --land --slug fxFix); rc46b=$?
  case "$rc46 $rc46b $([ "$(read_fence_tips)" = "$t46" ] && echo unchanged)|$out46|$out46b" in
    "1 1 unchanged|"*"push-main: fence read unparsed — exit 2 · (empty)"*"|"*"push-main: fence read unparsed — exit 0 · fence — none"*)
      ok "46 an empty odd-exit fence read and a two-line one each refuse unparsed, nothing pushed" ;;
    *) bad "46 an unparsed fence read landed or was not named: $out46 | $out46b" ;;
  esac
  # 47 — AC3: a fence line whose beat IS its tip, the unchanged re-push no remote checks, refuses first.
  lt47=$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)
  write_fence_stub "echo \"fence — refs/gov/leases/fxFix/build $lt47 $lt47\""
  out47=$(run_fence_land --land --slug fxFix); rc47=$?
  case "$rc47 $([ "$(read_fence_tips)" = "$t46" ] && echo unchanged)|$out47" in
    "1 unchanged|"*"IS the lease tip, an unchanged lease ref the remote never checks"*) ok "47 check_fence_beat refuses a beat equal to the tip before any push" ;;
    *) bad "47 a fence beat equal to its tip was not refused before the push: $out47" ;;
  esac
  # 48 — AC5 and AC7: leases off, the driver prints one `fence — none` line and the landing is a
  #      single-ref push; the attended `--slug` fences as --land does, and no argument reads no fence.
  cp "$FX/real-driver" "$FX/a/${KIT_REL}$_fn_k/unattended.sh"
  sed -i 's/^RUN_CLAIMS="on"/RUN_CLAIMS="off"/' "$FX/a/.unattended.conf"
  git -C "$FX/a" commit -qam "TOOL-fxFix-9: leases off"
  ( cd "$FX/a" && bash "$lander" --prepare --slug fxFix >/dev/null 2>&1 )
  lb48=$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)
  out48=$(run_fence_land --land --slug fxFix); rc48=$?
  case "$rc48 $([ "$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)" = "$lb48" ] && echo unmoved)|$out48" in
    "0 unmoved|"*"push-main: fence — none · leases are off"*"landed main"*) ok "48 with leases off the landing reads fence — none and pushes the branch alone" ;;
    *) bad "48 a landing with leases off was refused or moved the lease: $out48" ;;
  esac
  ( cd "$FX/a" && git checkout -q main && git fetch -q origin && git reset -q --hard origin/main \
      && sed -i 's/^RUN_CLAIMS="off"/RUN_CLAIMS="on"/' .unattended.conf && git commit -qam "TOOL-fxFix-9: leases on" \
      && git commit -q --allow-empty -m "TOOL-fxFix-3: attended" )
  lb48=$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)
  out48b=$(run_fence_land --slug fxFix); rc48b=$?
  nb48=$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)
  git -C "$FX/a" commit -q --allow-empty -m "TOOL-fxFix-4: attended plain"
  out48c=$(run_fence_land); rc48c=$?
  case "$rc48b $rc48c $([ "$(git --git-dir="$FX/o.git" rev-parse "$nb48^")" = "$lb48" ] && echo fenced) $([ "$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)" = "$nb48" ] && echo unmoved) $([ "$(git --git-dir="$FX/o.git" rev-parse main)" = "$(git -C "$FX/a" rev-parse main)" ] && echo main)|$out48b|$out48c" in
    "0 0 fenced unmoved main|"*"push-main: fence — refs/gov/leases/fxFix/build"*"|"*)
      case "$out48c" in *"fence"*) bad "48 the attended landing with no argument read a fence: $out48c" ;;
        *) ok "48 the attended --slug fences on the build's lease, and no argument lands with no fence read" ;; esac ;;
    *) bad "48 the attended --slug was refused or did not fence, or no argument moved the lease: $out48b | $out48c" ;;
  esac
  # 49 — S6: an attended `--slug` outside the build-folder grammar refuses at exit 2 before any read.
  out49=$(run_fence_land --slug 'a b'); rc49=$?
  case "$rc49|$out49" in
    "2|push-main: --slug <slug>, a build-folder name"*) ok "49 an attended --slug outside the build-folder grammar exits 2" ;;
    *) bad "49 a malformed attended --slug was not refused at exit 2: $out49" ;;
  esac
  # 50 — S3: a fence line naming another lease ref refuses unparsed, and a beat not parented on the
  #      tip refuses at check_fence_beat; the attended `--slug` pushes nothing either time.
  t50=$(read_fence_tips); lt50=$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)
  m50=$(git --git-dir="$FX/o.git" rev-parse main)
  write_fence_stub "echo \"fence — refs/gov/leases/other/build $lt50 $m50\""
  out50=$(run_fence_land --slug fxFix); rc50=$?
  write_fence_stub "echo \"fence — refs/gov/leases/fxFix/build $lt50 $m50\""
  out50b=$(run_fence_land --slug fxFix); rc50b=$?
  case "$rc50 $rc50b $([ "$(read_fence_tips)" = "$t50" ] && echo unchanged)|$out50|$out50b" in
    "1 1 unchanged|"*"push-main: fence read unparsed — exit 0 · fence — refs/gov/leases/other/build"*"|"*"so it does not stand on the tip the fence read"*)
      ok "50 a fence line naming another lease, and a beat not parented on the tip, each refuse with nothing pushed" ;;
    *) bad "50 a foreign lease ref or an unparented beat was not refused before the push: $out50 | $out50b" ;;
  esac
  # 51 — S3: no unattended driver beside the lander is no fence, and the attended `--slug` lands alone.
  git -C "$FX/a" rm -rq "${KIT_REL}$_fn_k" && git -C "$FX/a" commit -qm "TOOL-fxFix-9: no driver"
  lb51=$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)
  out51=$(run_fence_land --slug fxFix); rc51=$?
  case "$rc51 $([ "$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)" = "$lb51" ] && echo unmoved)|$out51" in
    "0 unmoved|"*"push-main: fence — none · no unattended driver beside this lander"*"landed main"*) ok "51 with no driver beside the lander the --slug landing reads no fence and lands the branch alone" ;;
    *) bad "51 a lander with no driver beside it refused or moved the lease: $out51" ;;
  esac
  if write_fence_fixture; then
    # 52 — TOOL-dPlacedRequest-29 AC1: inside the first push's hook, clone B pushes the lease one
    #      commit on, parented on the tip and carrying its record: this holder's own beat at the same
    #      epoch. The atomic push fails its compare-and-swap, the re-fence reads `refenced`, and the
    #      retry lands without re-preparing: the branch at the prepared merge, the lease the landing's
    #      beat parented on the planted commit.
    git -C "$FX/a" checkout -q -b feat && git -C "$FX/a" commit -q --allow-empty -m "TOOL-fxFix-1: work"
    ( cd "$FX/a" && bash "$lander" --prepare --slug fxFix >/dev/null 2>&1 )
    m52=$(git --git-dir="$FX/o.git" rev-parse main)
    printf '%s\n' 'git fetch -q origin +refs/gov/leases/fxFix/build:refs/plant/tip || exit 1' \
      'git log -1 --format=%B refs/plant/tip | git commit-tree "refs/plant/tip^{tree}" -p refs/plant/tip > ../planted || exit 1' \
      'git push -q --no-verify origin "$(<../planted):refs/gov/leases/fxFix/build"' > "$FX/plant-once"
    out52=$(run_fence_land --land --slug fxFix); rc52=$?
    p52=""; [ ! -f "$FX/planted" ] || p52=$(<"$FX/planted"); l52=$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)
    g52="$rc52 $([ "$(git --git-dir="$FX/o.git" rev-parse main)" = "$(git -C "$FX/a" rev-parse HEAD)" ] && [ "$(git -C "$FX/a" rev-parse HEAD^1)" = "$m52" ] && echo main) $([ -n "$p52" ] && [ "$l52" != "$p52" ] && [ "$(git --git-dir="$FX/o.git" rev-parse "$l52^")" = "$p52" ] && echo beat)"
    case "$g52|$out52" in
      *"re-preparing"*) bad "52 a same-holder lease move re-prepared the landing: [$g52] $out52" ;;
      "0 main beat|"*"push-main: the lease moved under this holder's own write; re-fencing on ${p52:0:8} (attempt 2/"*"landed main"*)
        ok "52 a lease moved by its own holder's beat inside the hook is refenced and the retry lands, the lease the landing's beat on the planted commit" ;;
      *) bad "52 a same-holder lease move was not refenced and landed: [$g52] $out52" ;;
    esac
    # 53 — TOOL-dPlacedRequest-29 AC2: the planted commit raises the epoch under another session, a
    #      take-over; the re-fence is refused, the landing exits 1 `fenced` and the branch is unmoved.
    git -C "$FX/a" commit -q --allow-empty -m "TOOL-fxFix-2: more"
    ( cd "$FX/a" && bash "$lander" --prepare --slug fxFix >/dev/null 2>&1 )
    m53=$(git --git-dir="$FX/o.git" rev-parse main)
    printf '%s\n' 'git fetch -q origin +refs/gov/leases/fxFix/build:refs/plant/tip || exit 1' \
      'e=$(git log -1 --format=%B refs/plant/tip | sed -n "s/^epoch: //p")' \
      'git log -1 --format=%B refs/plant/tip | sed -e "s/^epoch: .*/epoch: $((e + 1))/" -e "s/^session: .*/session: sB/" | git commit-tree "refs/plant/tip^{tree}" -p refs/plant/tip > ../planted || exit 1' \
      'git push -q --no-verify origin "$(<../planted):refs/gov/leases/fxFix/build"' > "$FX/plant-once"
    out53=$(run_fence_land --land --slug fxFix); rc53=$?
    p53=""; [ ! -f "$FX/planted" ] || p53=$(<"$FX/planted")
    g53="$rc53 $([ "$(git --git-dir="$FX/o.git" rev-parse main)" = "$m53" ] && echo unchanged) $([ "$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)" = "$p53" ] && echo planted)"
    case "$g53|$out53" in
      *"re-fencing on"*) bad "53 a take-over at the epoch plus one was retried as the holder's own write: [$g53] $out53" ;;
      "1 unchanged planted|"*"push-main: fenced — the lease"*) ok "53 a take-over at the epoch plus one under another session refuses the landing fenced, the branch unmoved" ;;
      *) bad "53 a take-over at the epoch plus one did not refuse as fenced with the branch unmoved: [$g53] $out53" ;;
    esac
  else
    bad "52-53 the fenced-push fixture, made once above, could not be made again: ${fx_line//$'\n'/ · }"
  fi
  if write_fence_fixture; then
    # 54 — TOOL-dPlacedRequest-43 AC28: the lease moves inside the first push's hook as 52's does, and
    #      a stub driver answers the `--after` re-fence read `lease refused — offline`, the driver's
    #      line for a read that did not answer, passing every other call to the fixture's launcher. The
    #      landing exits 1 `unreachable`, no abort remedy and never `fenced`, the branch unmoved.
    #      Staged against TOOL-dPlacedRequest-29's lander, which reads every refusal there `fenced`.
    git -C "$FX/a" checkout -q -b feat && git -C "$FX/a" commit -q --allow-empty -m "TOOL-fxFix-1: work"
    cp "$FX/a/${KIT_REL}$_fn_k/unattended.sh" "$FX/real-driver"
    write_fence_stub "case \" \$* \" in *' --after '*) echo 'lease refused — offline · fxFix/build · the remote did not answer the claim read'; exit 1 ;; esac
exec bash \"$FX/real-driver\" \"\$@\""
    m54=$(git --git-dir="$FX/o.git" rev-parse main)
    printf '%s\n' 'git fetch -q origin +refs/gov/leases/fxFix/build:refs/plant/tip || exit 1' \
      'git log -1 --format=%B refs/plant/tip | git commit-tree "refs/plant/tip^{tree}" -p refs/plant/tip > ../planted || exit 1' \
      'git push -q --no-verify origin "$(<../planted):refs/gov/leases/fxFix/build"' > "$FX/plant-once"
    out54=$(run_fence_land --land --slug fxFix); rc54=$?
    g54="$rc54 $([ "$(git --git-dir="$FX/o.git" rev-parse main)" = "$m54" ] && echo unchanged)"
    case "$g54|$out54" in
      *"push-main: fenced —"*|*"claim-lost"*) bad "54 a re-fence read that did not answer told the holder to abort: [$g54] $out54" ;;
      "1 unchanged|"*"push-main: unreachable — the lease refs/gov/leases/fxFix/build moved"*)
        ok "54 a killed --after read refuses the landing unreachable, no abort remedy, the branch unmoved" ;;
      *) bad "54 a killed --after read did not refuse as unreachable with the branch unmoved: [$g54] $out54" ;;
    esac
    # 55, 56 — TOOL-dPlacedRequest-99 S3: over 54's fixture, the lease moves inside the push's hook
    #      again, and the stub driver answers the `--after` re-fence read with what is no refusal by
    #      the lease: 55 an exit-2 `lease not written — x` line, 56 a fence line whose beat is the
    #      branch tip, not parented on the lease tip. Each landing exits 1 `unreachable`, never
    #      `fenced` and never the `claim-lost` remedy, the branch unmoved. Staged against the lander
    #      of 95c3103ad, which returns 1 for both reads and classifies both `fenced` with claim-lost.
    for a55 in 55 56; do
      if [ "$a55" = 55 ]; then
        write_fence_stub "case \" \$* \" in *' --after '*) echo 'lease not written — x'; exit 2 ;; esac
exec bash \"$FX/real-driver\" \"\$@\""
      else
        m56=$(git --git-dir="$FX/o.git" rev-parse main)
        write_fence_stub "case \" \$* \" in *' --after '*) a=\"\$*\"; a=\${a##*--after }; echo \"fence — refs/gov/leases/fxFix/build \${a%% *} $m56\"; exit 0 ;; esac
exec bash \"$FX/real-driver\" \"\$@\""
      fi
      m55=$(git --git-dir="$FX/o.git" rev-parse main)
      printf '%s\n' 'git fetch -q origin +refs/gov/leases/fxFix/build:refs/plant/tip || exit 1' \
        'git log -1 --format=%B refs/plant/tip | git commit-tree "refs/plant/tip^{tree}" -p refs/plant/tip > ../planted || exit 1' \
        'git push -q --no-verify origin "$(<../planted):refs/gov/leases/fxFix/build"' > "$FX/plant-once"
      out55=$(run_fence_land --land --slug fxFix); rc55=$?
      g55="$rc55 $([ "$(git --git-dir="$FX/o.git" rev-parse main)" = "$m55" ] && echo unchanged)"
      case "$g55|$out55" in
        *"push-main: fenced —"*|*"claim-lost"*) bad "$a55 TOOL-dPlacedRequest-99 S3 a re-fence read that is no refusal by the lease told the holder to abort: [$g55] $out55" ;;
        "1 unchanged|"*"push-main: unreachable — the lease refs/gov/leases/fxFix/build moved"*)
          ok "$a55 TOOL-dPlacedRequest-99 S3 an --after read answering $([ "$a55" = 55 ] && echo 'lease not written' || echo 'a bad beat') refuses the landing unreachable, never claim-lost, the branch unmoved" ;;
        *) bad "$a55 TOOL-dPlacedRequest-99 S3 an --after read that is no refusal did not refuse as unreachable with the branch unmoved: [$g55] $out55" ;;
      esac
    done
  else
    bad "54 the fenced-push fixture could not be made a third time: ${fx_line//$'\n'/ · }"
  fi
  # 59-63 — TOOL-dWellOiledMachine-60: THE LANDING'S `landed` NOTICE IN THE ONE ATOMIC PUSH. The fenced-push
  #      fixture made a fourth time, clone A's README of fxFix carrying the `gen:build-edges` region the
  #      memory-tree kit's `render_edges` returns for one dependent, fyDep, so the driver's `--mail landing`
  #      builds one `landed` message on clone A's mail ref, refs/gov/mail/fxFix/a/sA. 59 (AC2): the
  #      remote's planted pre-receive refuses every mail ref, and the landing exits 1 `unfenced` naming
  #      the four refspecs, the landing ticket's last (DEPL-dShippedRelease-12 S5), the branch, the lease and the
  #      mail ref each where it was. 60 (AC1): the hook gone, ONE push moves all three, the mail ref a `landed` message to build:fyDep whose body is the
  #      landed sha, and clone A's cache ref names it. 61 (AC4): the same landing again prints `already
  #      held`, pushes nothing, and the mail ref holds one `landed` message for the sha. 62 (AC3): the
  #      lease after 60 reads `live` at the epoch it read before, and a stub driver's fence line naming a
  #      beat whose record reads `status: released` is refused before the push. 63 (AC6): clone B takes
  #      the lease over inside A's hook, after A's fence read, and A exits 1 `fenced`, the branch
  #      unmoved; the stub lander, a plain push of the same prepared merge, then lands that stale write,
  #      which shows the case live. Staged against TOOL-dPlacedRequest-15's two-refspec lander: 59 and 60
  #      push no mail ref, 61 exits 1 at its prepared-merge check, 62 pushes the released beat.
  #      WHAT THIS DOES NOT CHECK: the commit queue's push through the fence, the runtime kit's arm.
  _fn_mt=$(cd "$HERE" && for d in */; do [ -f "$d/gen_build_index.py" ] && { printf '%s' "${d%/}"; break; }; done)
  if [ -z "$_fn_mt" ]; then
    skipped=1; echo "  skip — 59-63 no memory-tree kit holding gen_build_index.py beside this lander, so the dependent's region cannot be rendered"
  elif write_fence_fixture && "$_py_arms" -c 'import sys; sys.path.insert(0, sys.argv[1]); from gen_build_index import render_edges
print("\n" + render_edges({"parents": [], "children": ["fyDep"], "relations": [], "relation_types": []}))' "$HERE/$_fn_mt" >> "$FX/a/memory/builds/fxFix/README.md" \
      && git -C "$FX/a" commit -qam "fxFix: the dependent fyDep" && git -C "$FX/a" push -q --no-verify origin main; then
    mr59=refs/gov/mail/fxFix/a/sA
    read_notice_tips() { echo "$(read_fence_tips) mail $(git --git-dir="$FX/o.git" rev-parse -q --verify "$mr59")"; }
    git -C "$FX/a" checkout -q -b feat && git -C "$FX/a" commit -q --allow-empty -m "TOOL-fxFix-1: work"
    ( cd "$FX/a" && bash "$lander" --prepare --slug fxFix >/dev/null 2>&1 )
    mkdir -p "$FX/o-hooks"
    printf '#!/bin/sh\nwhile read o n r; do case "$r" in refs/gov/mail/*) echo "no mail ref"; exit 1 ;; esac; done\nexit 0\n' > "$FX/o-hooks/pre-receive"
    chmod +x "$FX/o-hooks/pre-receive"; git --git-dir="$FX/o.git" config core.hooksPath "$FX/o-hooks"
    t59=$(read_notice_tips); out59=$(run_fence_land --land --slug fxFix); rc59=$?
    git --git-dir="$FX/o.git" config --unset core.hooksPath
    case "$rc59 $([ "$(read_notice_tips)" = "$t59" ] && echo unchanged)|$out59" in
      "1 unchanged|"*"push-main: unfenced — the remote refused the atomic push of HEAD:refs/heads/main "*":refs/gov/leases/fxFix/build "*":$mr59 "*":refs/gov/landing-ticket/main while"*)
        ok "59 WOM60 AC2 a refused notice lands nothing of the four: exit 1, unfenced naming the four refspecs, the branch, the lease and the mail ref unmoved" ;;
      *) bad "59 WOM60 AC2 a refused notice did not refuse the whole landing as unfenced with nothing moved: [$t59] $out59" ;;
    esac
    l59=$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)
    e59=$(git --git-dir="$FX/o.git" log -1 --format=%B "$l59" | sed -n 's/^epoch: //p')
    out60=$(run_fence_land --land --slug fxFix); rc60=$?
    h60=$(git -C "$FX/a" rev-parse HEAD); b60=$(git --git-dir="$FX/o.git" rev-parse refs/gov/leases/fxFix/build)
    n60=$(git --git-dir="$FX/o.git" rev-parse -q --verify "$mr59"); m60=$(git --git-dir="$FX/o.git" log -1 --format=%B "$n60" 2>/dev/null)
    g60="$rc60 $([ "$(git --git-dir="$FX/o.git" rev-parse main)" = "$h60" ] && echo main) $([ "$(git --git-dir="$FX/o.git" rev-parse "$b60^")" = "$l59" ] && echo beat) $(sed -n '1s/^gov-mail fxFix\/[0-9a-f]\{12\}$/subject/p; s/^kind: //p; s/^to: //p' <<<"$m60" | tr '\n' ' ')$(grep -cx "$h60" <<<"$m60") $(grep -c 'gating + pushing' <<<"$out60") $([ "$(git -C "$FX/a" rev-parse -q --verify refs/gov/remote/mail/fxFix/a/sA)" = "$n60" ] && echo cache)"
    case "$g60|$out60" in
      "0 main beat subject build:fyDep landed 1 1 cache|"*"push-main: notice — $mr59 0 $n60"*) ok "60 WOM60 AC1 one push moves the branch, the lease to a beat on the tip read and the mail ref to a landed notice to build:fyDep" ;;
      *) bad "60 WOM60 AC1 the landing did not carry the branch, the beat and the notice in one push: [$g60] $out60" ;;
    esac
    t61=$(read_notice_tips); out61=$(run_fence_land --land --slug fxFix); rc61=$?
    k61=$(git --git-dir="$FX/o.git" log --format=%B "$mr59" 2>/dev/null | grep -c "^pass: ${h60:0:8}$")
    case "$rc61 $([ "$(read_notice_tips)" = "$t61" ] && echo unchanged) $k61|$out61" in
      *"fence —"*|*"notice —"*|*"gating + pushing"*) bad "61 WOM60 AC4 a re-run landing read a fence or a notice, or pushed: $out61" ;;
      "0 unchanged 1|"*"already held ${h60:0:8}"*) ok "61 WOM60 AC4 a re-run landing prints already held, pushes nothing, and the mail ref holds one landed notice for the sha" ;;
      *) bad "61 WOM60 AC4 a re-run landing did not stop at already held with one notice: [$rc61 $k61] $out61" ;;
    esac
    cp "$FX/a/${KIT_REL}$_fn_k/unattended.sh" "$FX/real-driver"
    git -C "$FX/a" commit -q --allow-empty -m "TOOL-fxFix-2: more"
    write_fence_stub 'git fetch -q origin +refs/gov/leases/fxFix/build:refs/plant/tip || exit 1
t=$(git rev-parse refs/plant/tip); b=$(git log -1 --format=%B "$t" | sed "s/^status: .*/status: released/" | git commit-tree "$t^{tree}" -p "$t")
echo "fence — refs/gov/leases/fxFix/build $t $b"'
    t62=$(read_notice_tips); out62=$(run_fence_land --land --slug fxFix); rc62=$?
    s62="$(git --git-dir="$FX/o.git" log -1 --format=%B "$b60" | sed -n 's/^status: //p') $(git --git-dir="$FX/o.git" log -1 --format=%B "$b60" | sed -n 's/^epoch: //p')"
    case "$rc62 $([ "$(read_notice_tips)" = "$t62" ] && echo unchanged) $s62|$out62" in
      "1 unchanged live $e59|"*"push-main: the landing beat must release nothing (status)"*)
        ok "62 WOM60 AC3 the landed lease reads live at its epoch, and a released beat is refused before the push" ;;
      *) bad "62 WOM60 AC3 the lease did not live on, or a released beat was not refused before the push: [$rc62 $s62, epoch $e59] $out62" ;;
    esac
    write_fence_stub "exec bash \"$FX/real-driver\" \"\$@\""
    m63=$(git --git-dir="$FX/o.git" rev-parse main); : > "$FX/take-once"
    out63=$(run_fence_land --land --slug fxFix); rc63=$?
    g63="$rc63 $([ "$(git --git-dir="$FX/o.git" rev-parse main)" = "$m63" ] && echo unchanged)"
    git -C "$FX/a" push -q --no-verify origin HEAD:refs/heads/main 2>/dev/null
    g63="$g63 $([ "$(git --git-dir="$FX/o.git" rev-parse main)" = "$(git -C "$FX/a" rev-parse HEAD)" ] && echo stale-landed)"
    case "$g63|$out63" in
      "1 unchanged stale-landed|"*"push-main: fenced — the lease"*) ok "63 WOM60 AC6 after clone B's take-over the lander exits 1 fenced, the branch unmoved, where a plain push of the same write lands" ;;
      *) bad "63 WOM60 AC6 the take-over was not fenced, or the plain push did not show the case live: [$g63] $out63" ;;
    esac
  else
    bad "59-63 the fenced-push fixture with its dependent could not be made: ${fx_line//$'\n'/ · }"
  fi
fi

# 64-115 — TOOL-aQueuedLanding-1: THE LANDING TICKET. The fenced-push fixture once more, with the door's kits in
#      clone B too, the driver taken out of the tree so no arm reads a fence, and one stub hook in both
#      clones: on a push of main it writes down the ticket the remote holds, leaves the allow record, runs
#      `race-once` once where it stands, and exits 1 while `hook-red` does. The arms that a search for
#      `PATH=$tk_path` finds put a `git` first on the lander's PATH that sources `on-<verb>` before a call that names the ticket's ref and before a fetch of a place, and `on-place` before a push of one. Clone A lands build tOne from branch one, clone B build tTwo from
#      branch two. A ticket no arm waits out is planted with the expiry the arm needs. Arm 87 sleeps
#      through a life of 25 s, which its first read must fit in, and arm 90 through a wait of 60 s. Arms 94, 97 and 100
#      sleep through a life of 25 s, 60 s and 25 s, and 95, 98 and 102 through a wait of 20 s, 30 s and 5 s. Arms 104, 105,
#      107, 108, 109 and 114 sleep through waits of twice 20 s, twice 20 s, 5 s, 20 s, 45 s and 20 s. Arms 106 and 115 sleep
#      through three polls, inside a kill at 180 s, and 113 through three polls, inside a wait of 60 s. No other arm
#      depends on how fast this machine is.
#      Staged, each on a copy of the lander: 64 the take moved below `resolve_tip`; 65 the live rule always
#      false, then always true; 66 the upper bound taken out, then its 300 s; 67 and 68 TICKET_DROP never
#      set, then never cleared, and for 67 the host and git dir as the holder; 69 TICKET_DROP set before the push; 70 the take called for every flag;
#      71 a refused ref returning 1; 72 the ancestor test taken out; 73 the holder test taken out, then
#      the switch test, then a refused deletion exiting 0; 74 the signal defaults taken out; 75 the ticket
#      authored `gov-claim`; 76 a failed poll ending the wait; 77 and 78 no second read before the drop; 79
#      the merge's first parent as the breach's old tip; 80 the take writing no `base:`; 81 `--force` for the
#      lease, then a lost write returning 1; 82 and 83 the breach call of that race branch taken out; 84 the
#      read before `already held` taken out; 85 the digits test, then the zero test; 86 exit 1 for exit 3; 87 the
#      last holder's expiry not tested, then the place not removed; 88 the holder a lost write read not recorded; 89 a failed read inside
#      the write ending the take; 90 a second failed read ending the wait, then the hint taken out; 91 the
#      merge's first parent where the ticket holds no base; 92 the lander at 465b13c464, which has no places; 93 the
#      place ahead not tested, then tested for a renewal too, then the hint of a ticket; 94 a place always live, then its upper bound taken out;
#      95 the own place never found in the listing; 96 the place created above the test of the bound; 97 the bound on
#      refused writes taken out; 98 the renewal in the loop taken out, then a place removed at its expiry; 99 the
#      signal defaults taken out, then a TERM trap that removes the place and exits; 100 a place ahead not remembered, then its expiry not tested; 101 the second
#      read of the listing taken out; 102 a place authored `gov-claim`; 103 the place removed after a take alone; 104 the
#      blocker recorded after the second read, then an open turn ended by a failed read; 105 the open turn taken out, then a place created in it,
#      then the hint of a place ahead, then a hint that names no place;
#      106 the same listing read again without end; 107 the first listed place, the last, a comparison as text, the next number
#      off the last line, and the own place the first listed; 108 a lost creation counted as a refusal, then `--force` for the
#      lease; 109 the refused removal counted, then the `not removed` line taken out; 110 the names set before the removal; 111
#      the lander at 2f2e70435d; 112 the filter of the numbers behind the own place taken out; 113 the line that forgets a
#      blocker seen to be gone taken out; 114 its test of `$spot` taken out, then a filter that drops each lost number;
#      115 the test of `polls` on a failed read taken out.
#      WHAT THIS DOES NOT CHECK: two machines whose clocks differ, a remote over a network, three or more landings
#      that wait at once, an attended landing that waits, and the text of the operator page, which no arm compares
#      with the lander's lines.
# Prints the ticket on the fixture's remote.
read_ticket_line() { # -> `<sha> <holder>`, or nothing where the remote holds none
  local t; t=$(git --git-dir="$FX/o.git" for-each-ref --format='%(objectname) %(contents:lines=1)' refs/gov/landing-ticket/)
  echo "${t/holder: /}"
}
# Runs the lander in one clone of the fixture, its two streams joined.
run_ticket_land() { # a or b · the lander's arguments
  local c=$1; shift
  ( cd "$FX/$c" && bash "$lander" "$@" 2>&1 )
}
# Puts a ticket on the fixture's remote whatever it held, past every hook.
write_ticket_plant() { # holder · seconds from now to its expiry
  local g=(git --git-dir="$FX/o.git") c
  c=$(printf 'holder: %s\nuntil: %s\nsince: %s\n' "$1" $((EPOCHSECONDS + $2)) "$EPOCHSECONDS" | "${g[@]}" commit-tree "$("${g[@]}" mktree </dev/null)") \
    && "${g[@]}" update-ref refs/gov/landing-ticket/main "$c"
}
# Prints the places on the fixture's remote, lowest number first, or as another format names them.
read_place_lines() { # [for-each-ref format] -> `<n> <holder>;` a place on one line, or nothing where the remote holds none
  git --git-dir="$FX/o.git" for-each-ref --sort=v:refname --format="${1:-%(refname:lstrip=4) %(contents:lines=1)}" refs/gov/landing-place/ | sed 's/holder: //' | tr '\n' ';'
}
# Puts a place on the fixture's remote whatever it held, past every hook.
write_place_plant() { # number · holder · seconds from now to its expiry
  local g=(git --git-dir="$FX/o.git") c
  c=$(printf 'holder: %s\nuntil: %s\n' "$2" $((EPOCHSECONDS + $3)) | "${g[@]}" commit-tree "$("${g[@]}" mktree </dev/null)") \
    && "${g[@]}" update-ref "refs/gov/landing-place/main/$1" "$c"
}
# Takes the ticket and every place off the fixture's remote.
remove_place_refs() { # -> rc 0
  git --git-dir="$FX/o.git" for-each-ref --format='delete %(refname)' refs/gov/landing-place/ refs/gov/landing-ticket/ | git --git-dir="$FX/o.git" update-ref --stdin
}
# Waits until a background lander has printed that it waits for a ticket.
check_ticket_wait() { # output file -> 0 once the line is there; 1 after 180 s
  local i
  for ((i = 0; i < 360; i++)); do grep -q 'landing ticket — .* holds it until .*; waiting up to' "$1" 2>/dev/null && return 0; sleep 0.5; done
  return 1
}
# Waits until a background lander's place is on the remote.
check_place_wait() { # -> 0 once a place is there; 1 after 30 s, which a lander from before the places always takes
  local i
  for ((i = 0; i < 60; i++)); do [ -z "$(read_place_lines)" ] || return 0; sleep 0.5; done
  return 1
}
# Makes the fixture of 64 to 115.
write_ticket_fixture() { # -> rc 1 with the failed step's own line in fx_line
  write_fence_fixture || return 1
  fx_line="the landing ticket's clones could not be made ready under $FX"
  mkdir -p "$FX/b/.git/info" "$FX/tk-hooks" "$FX/o-refuse" "$FX/tk-bin" || return 1
  for _fn_s in memory-tree runtime loop; do
    cp -R "$FX/kit/$_fn_s" "$FX/b/${KIT_REL}$_fn_s" && printf '/%s%s/\n' "$KIT_REL" "$_fn_s" >> "$FX/b/.git/info/exclude" || return 1
  done
  printf '#!/usr/bin/env bash\ngd=$(git rev-parse --git-dir); rc=0\nwhile read -r _l s r _o; do\n  [ "$r" = refs/heads/main ] || continue\n  git ls-remote origin "refs/gov/landing-ticket/*" > "%s/seen"\n  printf "%%s\\tstub\\n" "$s" > "$gd/pre-push-allow"\n  [ ! -f "%s/hook-red" ] || rc=1\n  [ ! -f "%s/race-once" ] || { mv -f "%s/race-once" "%s/race-ran"; ( unset GIT_DIR GIT_WORK_TREE; bash "%s/race-ran" >&2 ); }\ndone\nexit $rc\n' \
    "$FX" "$FX" "$FX" "$FX" "$FX" "$FX" > "$FX/tk-hooks/pre-push"
  printf '#!/usr/bin/env bash\ncase " $* " in *refs/gov/landing-ticket/main*|" fetch "*refs/gov/landing-place/*) [ ! -f "%s/on-$1" ] || . "%s/on-$1" ;; " push "*refs/gov/landing-place/*) [ ! -f "%s/on-place" ] || . "%s/on-place" ;; esac\nexec "%s" "$@"\n' \
    "$FX" "$FX" "$FX" "$FX" "$(type -P git)" > "$FX/tk-bin/git"
  printf '#!/bin/sh\ncase "$1" in refs/gov/landing-ticket/*) exit 1 ;; esac\nexit 0\n' > "$FX/o-refuse/update"
  chmod +x "$FX/tk-hooks/pre-push" "$FX/o-refuse/update" "$FX/tk-bin/git"
  tk_path=$(cd "$FX/tk-bin" && pwd):$PATH   # as this shell spells it, since a drive letter's colon would split the entry
  ( cd "$FX/a" && git rm -rq "${KIT_REL}$_fn_k" && echo base > clash.txt && git add clash.txt && git commit -qm "TOOL-tOne-9: no driver" \
      && git push -q --no-verify origin main && set_trusted_hooks "$FX/tk-hooks" && git checkout -q -b one && git commit -q --allow-empty -m "TOOL-tOne-1: work" ) || return 1
  ( cd "$FX/b" && git pull -q && set_trusted_hooks "$FX/tk-hooks" && git checkout -q -b two && git commit -q --allow-empty -m "TOOL-tTwo-1: work" ) || return 1
}
if [ -z "$_fn_k" ] || [ -z "$_py_arms" ] || [ ! -f "$HERE/$_mt_rc/gov_record.py" ] || [ ! -d "$HERE/runtime" ]; then
  skipped=1; echo "  skip — 64-115 no unattended, memory-tree or runtime kit beside this lander, or no python launcher, so the landing-ticket arms did not run"
elif ! write_ticket_fixture; then
  bad "64-115 the landing-ticket fixture could not be made, so its arms did not run: ${fx_line//$'\n'/ · }"
else
  # 64 — AC1: B's --prepare waits for A's landing, naming its holder, then prepares onto what A landed.
  out64=$(run_ticket_land a --prepare --slug tOne); m64=$(git -C "$FX/a" rev-parse HEAD)
  GOV_LANDING_TICKET_WAIT=900 run_ticket_land b --prepare --slug tTwo > "$FX/b64" & p64=$!
  check_ticket_wait "$FX/b64"; w64=$?; e64=$(grep -c 'push-main: prepared' "$FX/b64")
  out64a=$(run_ticket_land a --land --slug tOne); g64="$? $w64 $e64"
  wait "$p64"; g64="$g64 $?"; n64=$(git -C "$FX/b" rev-parse HEAD)
  out64b=$(run_ticket_land b --land --slug tTwo); g64="$g64 $?"
  l64=$'\n'$(git --git-dir="$FX/o.git" rev-list --first-parent main)$'\n'
  [[ $l64 == *$'\n'"$m64"$'\n'* && $l64 == *$'\n'"$n64"$'\n'* ]] && g64="$g64 both"
  case "$g64$(read_ticket_line)|$(<"$FX/b64")|$out64b" in
    "0 0 0 0 0 both|"*"landing ticket — build:tOne holds it until"*"push-main: prepared ${n64:0:8}"*"|"*"(attempt 1/"*"landed main"*)
      ok "64 AQL1 AC1 a second --prepare waits for the landing that holds the ticket, both merges land on their first attempt, and the ticket is gone" ;;
    *) bad "64 AQL1 AC1 two builds did not land one after the other: [$g64 $(read_ticket_line)] $out64 | $out64a | $(<"$FX/b64") | $out64b" ;;
  esac
  # 65 — AC2: a live ticket stops B at exit 6, an expired one is taken, and the life is what A's take wrote.
  git -C "$FX/a" commit -q --allow-empty -m "TOOL-tOne-2: work"; git -C "$FX/b" commit -q --allow-empty -m "TOOL-tTwo-2: work"
  out65=$(GOV_LANDING_TICKET_LIFE=40 run_ticket_land a --prepare --slug tOne); g65=$?
  g65="$g65 $(git --git-dir="$FX/o.git" log -1 --format=%B refs/gov/landing-ticket/main | awk '/^until: /{u=$2} /^since: /{s=$2} END{print u - s}')"
  write_ticket_plant build:tOne 600; out65b=$(run_ticket_land b --prepare --slug tTwo); g65="$g65 $?"
  write_ticket_plant build:tOne -1; out65c=$(run_ticket_land b --prepare --slug tTwo); g65="$g65 $?"
  case "$g65 $(read_ticket_line)|$out65b" in
    "0 40 6 0 "*" build:tTwo|"*"landing ticket — build:tOne holds it until"*"(exit 6)"*"--release --slug tOne"*)
      ok "65 AQL1 AC2 a live ticket stops another build at exit 6 naming the holder and the release, and an expired one is taken" ;;
    *) bad "65 AQL1 AC2 the ticket's life was not kept: [$g65 $(read_ticket_line)] $out65 | $out65b | $out65c" ;;
  esac
  # 66 — AC3: an expiry one hour past the life reads as expired, and one 60 s past it as a drifting clock's.
  write_ticket_plant build:tOne 14400; out66=$(run_ticket_land b --prepare --slug tTwo); g66="$? $(read_ticket_line)"
  write_ticket_plant build:tOne 10860; out66b=$(run_ticket_land b --prepare --slug tTwo); g66="$g66 $? $(read_ticket_line)"
  [[ $g66 =~ ^0\ [0-9a-f]+\ build:tTwo\ 6\ [0-9a-f]+\ build:tOne$ ]] \
    && ok "66 AQL1 AC3 an expiry further ahead than the life and its 300 s is taken over, and one inside them holds" \
    || bad "66 AQL1 AC3 the bound on how far ahead a ticket may run did not hold: [$g66] $out66 | $out66b"
  # 67 — AC4: the attended landing holds the ticket through its push and drops it, landed or refused. The pushed
  #      message names neither the machine nor a path, which the lander's own terminal does (round 1, M1).
  git --git-dir="$FX/o.git" update-ref -d refs/gov/landing-ticket/main
  ( cd "$FX/a" && git checkout -q main && git fetch -q && git reset -q --hard origin/main && git commit -q --allow-empty -m "TOOL-tOne-3: attended" )
  out67=$(run_ticket_land a); g67=$?; msg67=$(git --git-dir="$FX/o.git" cat-file commit "$(cut -f1 "$FX/seen")" 2>/dev/null)
  d67=$(git -C "$FX/a" rev-parse --absolute-git-dir); h67=${HOSTNAME:-$(uname -n)}
  [[ ${msg67,,} == *"${h67,,}"* || ${msg67,,} == *"${d67,,}"* || ${msg67#*holder: } == *[/\\]* ]] && g67="$g67 leaked"
  [[ $msg67 =~ holder:\ attended:[0-9a-f]{12}$'\n' && $out67 == *"this clone is $h67:$d67"* ]] && g67="$g67 opaque"
  g67="$g67 $(read_ticket_line)"
  git -C "$FX/a" commit -q --allow-empty -m "TOOL-tOne-4: attended, refused"; m67=$(git --git-dir="$FX/o.git" rev-parse main); : > "$FX/hook-red"; rm -f "$FX/seen"
  out67b=$(run_ticket_land a); g67="$g67| $? $([ -s "$FX/seen" ] && echo seen) $([ "$(git --git-dir="$FX/o.git" rev-parse main)" = "$m67" ] && echo unmoved) $(read_ticket_line)"
  rm -f "$FX/hook-red"
  case "$g67" in
    "0 opaque | 1 seen unmoved ") ok "67 AQL1 AC4 the attended landing holds a ticket that names no machine and no path through the push, and drops it landed or refused" ;;
    *) bad "67 AQL1 AC4 the attended landing did not hold and drop its ticket, or published where it runs: [$g67] $msg67 | $out67 | $out67b" ;;
  esac
  # 68 — AC5: a --prepare that conflicts gives back the ticket it took, and keeps the one it found.
  ( cd "$FX/a" && git reset -q --hard origin/main && echo theirs > clash.txt && git commit -qam "TOOL-tOne-5: main's line" && git push -q --no-verify origin main \
      && git checkout -q -b clash HEAD~1 && echo ours > clash.txt && git commit -qam "TOOL-tOne-6: the branch's line" )
  out68=$(run_ticket_land a --prepare --slug tOne); g68="$? $(grep -c 'landing ticket — taken by build:tOne' <<<"$out68") $(read_ticket_line)"
  write_ticket_plant build:tOne 600; out68b=$(run_ticket_land a --prepare --slug tOne); g68="$g68| $? $(read_ticket_line)"
  [[ $g68 =~ ^1\ 1\ \|\ 1\ [0-9a-f]+\ build:tOne$ && $out68 == *CONFLICTS* && $out68b == *CONFLICTS* ]] \
    && ok "68 AQL1 AC5 a --prepare that conflicts gives back the ticket it took and keeps the one an earlier call took" \
    || bad "68 AQL1 AC5 a failed --prepare kept what it took, or dropped what it found: [$g68] $out68 | $out68b"
  # 68b — TOOL-aLapsedWaiver-2 AC14: a merge that a commit-msg hook refuses is no conflict. The lander says what the hook
  #      said, and leaves the branch where it was, checked out over a clean tree. Red with every failure read as a conflict.
  git -C "$FX/a" checkout -q one; m68=$(git -C "$FX/a" rev-parse one); h68=$(git -C "$FX/a" config core.hooksPath)/commit-msg
  printf '#!/usr/bin/env bash\necho "the stub: no unit id"\nexit 1\n' > "$h68"; chmod +x "$h68"
  out68c=$(run_ticket_land a --prepare --slug tOne); g68c="$? $(git -C "$FX/a" symbolic-ref --short HEAD) $(git -C "$FX/a" status --porcelain | grep -c .)"
  rm -f "$h68"
  [[ $g68c == "1 one 0" && $(git -C "$FX/a" rev-parse one) == "$m68" && $out68c == *"the stub: no unit id"*"was REFUSED"* && $out68c != *CONFLICTS* && $out68 != *"was REFUSED"* ]] \
    && ok "68b ALW2 AC14 a merge a hook refuses prints what the hook said and names no conflict, and the branch is unmoved" \
    || bad "68b ALW2 AC14 a merge a hook refused was not told from a conflict: [$g68c] $out68c"
  # 69 — AC6: a --land the hook refuses keeps the ticket for the retry.
  git -C "$FX/a" checkout -q one; run_ticket_land a --prepare --slug tOne >/dev/null; : > "$FX/hook-red"
  out69=$(run_ticket_land a --land --slug tOne); g69="$? $(read_ticket_line)"; rm -f "$FX/hook-red"
  [[ $g69 =~ ^1\ [0-9a-f]+\ build:tOne$ && $out69 == *"gating + pushing"* ]] \
    && ok "69 AQL1 AC6 a --land the hook refuses exits 1 and keeps the ticket" \
    || bad "69 AQL1 AC6 a refused --land did not keep its ticket: [$g69] $out69"
  # 70 — AC7: the two read-only flags meet A's live ticket and neither read nor write it.
  t70=$(read_ticket_line); out70=$(run_ticket_land b --prepared --slug tTwo); g70=$?; out70b=$(run_ticket_land b --carry --slug tTwo); g70="$g70 $?"
  case "$g70 $([ "$(read_ticket_line)" = "$t70" ] && echo same)|$out70$out70b" in
    *"landing ticket"*|*6*same*) bad "70 AQL1 AC7 a read-only flag met the ticket: [$g70] $out70 | $out70b" ;;
    *" same|"*) ok "70 AQL1 AC7 --prepared and --carry neither wait for the ticket nor move it" ;;
    *) bad "70 AQL1 AC7 a read-only flag moved the ticket: [$g70 $t70 $(read_ticket_line)] $out70 | $out70b" ;;
  esac
  # 71 — AC8: with RUN_CLAIMS off nothing is said or written; a remote that refuses the ref costs one line a run.
  git --git-dir="$FX/o.git" update-ref -d refs/gov/landing-ticket/main
  ( cd "$FX/b" && sed -i 's/^RUN_CLAIMS="on"/RUN_CLAIMS="off"/' .unattended.conf && git commit -qam "TOOL-tTwo-3: leases off" )
  out71=$(run_ticket_land b --prepare --slug tTwo); g71=$?; g71="$g71 $(read_ticket_line)"
  out71=$out71$(run_ticket_land b --land --slug tTwo); g71="$g71$? $(read_ticket_line)$(grep -c 'landing ticket' <<<"$out71")"
  ( cd "$FX/b" && sed -i 's/^RUN_CLAIMS="off"/RUN_CLAIMS="on"/' .unattended.conf && git commit -qam "TOOL-tTwo-4: leases on" )
  m71=$(git --git-dir="$FX/o.git" rev-parse main); git --git-dir="$FX/o.git" config core.hooksPath "$FX/o-refuse"
  out71b=$(run_ticket_land b --prepare --slug tTwo); g71="$g71| $? $(grep -c 'landing ticket — not taken: .*; landing without one' <<<"$out71b") $(grep -c 'landing ticket' <<<"$out71b")"
  out71c=$(run_ticket_land b --land --slug tTwo); g71="$g71 $? $(grep -c 'landing ticket — not taken: .*; landing without one' <<<"$out71c") $(grep -c 'landing ticket' <<<"$out71c")"
  git --git-dir="$FX/o.git" config --unset core.hooksPath
  [ "$(git --git-dir="$FX/o.git" rev-parse main)" != "$m71" ] && g71="$g71 moved"
  [ "$g71" = "0 0 0| 0 1 1 0 1 1 moved" ] \
    && ok "71 AQL1 AC8 with the switch off nothing is said or written, and a remote that refuses the ref costs one line and no landing" \
    || bad "71 AQL1 AC8 the ticket was not optional: [$g71] $out71 | $out71b | $out71c"
  # 72 — AC9: a push that ignored A's ticket is named by A's --land, and one of main's own merges names nothing.
  ( cd "$FX/a" && git fetch -q && git checkout -q -B one origin/main && git commit -q --allow-empty -m "TOOL-tOne-7: work" )
  run_ticket_land a --prepare --slug tOne >/dev/null
  ( cd "$FX/b" && git fetch -q && git checkout -q --detach origin/main && git commit -q --allow-empty -m "TOOL-tTwo-5: past the ticket" && git push -q --no-verify origin HEAD:refs/heads/main )
  s72=$(git --git-dir="$FX/o.git" rev-parse --short main); out72=$(run_ticket_land a --land --slug tOne); g72=$?
  ( cd "$FX/a" && git checkout -q -B one "$m64" && git commit -q --allow-empty -m "TOOL-tOne-8: an old base" )
  out72b=$(run_ticket_land a --land --slug tOne); g72="$g72 $?"
  case "$g72|$out72|$out72b" in
    *"|"*"did not wait for the ticket"*"|"*"did not wait for the ticket"*) bad "72 AQL1 AC9 one of main's own merges was read as this branch's: $out72b" ;;
    "1 1|"*"did not wait for the ticket"*"$s72 TOOL-tTwo-5: past the ticket"*"|"*"landing ticket — renewed by build:tOne"*)
      ok "72 AQL1 AC9 a --land names the commits that moved main under its ticket, and none where its nearest merge is main's own" ;;
    *) bad "72 AQL1 AC9 the push that ignored the ticket was not named: [$g72 $s72] $out72 | $out72b" ;;
  esac
  # 73 — AC10: --release drops its own build's ticket, and leaves it where it is another's, where the switch is off
  #      and where the remote refuses the deletion, each at exit 1 with its own line, as is a remote that holds none.
  t73=$(read_ticket_line); out73=$(run_ticket_land b --release --slug tTwo); g73="$? $([ -n "$t73" ] && [ "$(read_ticket_line)" = "$t73" ] && echo same)"
  sed -i 's/^RUN_CLAIMS="on"/RUN_CLAIMS="off"/' "$FX/a/.unattended.conf"
  out73d=$(run_ticket_land a --release --slug tOne); g73="$g73 $? $([ "$(read_ticket_line)" = "$t73" ] && echo same)"
  git -C "$FX/a" checkout -q -- .unattended.conf; git --git-dir="$FX/o.git" config core.hooksPath "$FX/o-refuse"
  out73e=$(run_ticket_land a --release --slug tOne); g73="$g73 $? $([ "$(read_ticket_line)" = "$t73" ] && echo same)"
  git --git-dir="$FX/o.git" config --unset core.hooksPath
  out73b=$(run_ticket_land a --release --slug tOne); g73="$g73 $? $(read_ticket_line)"
  out73c=$(run_ticket_land a --release --slug tOne); g73="$g73 $? $(read_ticket_line)"
  case "$g73|$out73|$out73d|$out73e|$out73b|$out73c" in
    "1 same 1 same 1 same 0  1 |push-main: landing ticket — held by 'build:tOne', not by build:tTwo"*"|push-main: landing ticket — none is taken here: RUN_CLAIMS reads 'off' in"*"|push-main: landing ticket — not released: origin, or"*"|push-main: landing ticket — released: build:tOne"*"|push-main: landing ticket — origin holds no "*", so there is nothing to release")
      ok "73 AQL1 AC10 --release drops its own build's ticket once, and refuses another build's, a switch that is off, a refused deletion and a remote with none" ;;
    *) bad "73 AQL1 AC10 --release did not hold to its build, or a refusal was not its own: [$g73] $out73 | $out73d | $out73e | $out73b | $out73c" ;;
  esac
  # 74 — AC11: a TERM ends a lander that is waiting, and the ticket it waited for is untouched.
  write_ticket_plant build:tOne 3600; t74=$(read_ticket_line); git -C "$FX/b" checkout -q two
  ( cd "$FX/b" && GOV_LANDING_TICKET_WAIT=900 exec bash "$lander" --prepare --slug tTwo ) > "$FX/b74" 2>&1 & p74=$!
  # Killed once its place is there, so no push of it is still on its way when 75 removes the places.
  check_ticket_wait "$FX/b74"; g74=$?; check_place_wait; kill -TERM "$p74" 2>/dev/null
  for ((i74 = 0; i74 < 70; i74++)); do kill -0 "$p74" 2>/dev/null || break; sleep 0.5; done
  if kill -0 "$p74" 2>/dev/null; then g74="$g74 alive"; kill -KILL "$p74" 2>/dev/null; else g74="$g74 ended"; fi
  wait "$p74" 2>/dev/null
  [ "$g74 $(read_ticket_line)" = "0 ended $t74" ] \
    && ok "74 AQL1 AC11 a TERM ends a waiting lander within one poll and leaves the ticket as it is" \
    || bad "74 AQL1 AC11 a waiting lander outlived its TERM or moved the ticket: [$g74 $(read_ticket_line)] $(<"$FX/b74")"
  # 75 — AC12: a clone that took, renewed, dropped and took again has a feed that checks clean.
  # The wait killed in 74 left B's place, and A would wait behind it.
  remove_place_refs; ( cd "$FX/a" && git fetch -q && git checkout -q -B one origin/main && git commit -q --allow-empty -m "TOOL-tOne-10: work" )
  out75=$(run_ticket_land a --prepare --slug tOne; run_ticket_land a --prepare --slug tOne; run_ticket_land a --release --slug tOne; run_ticket_land a --prepare --slug tOne)
  g75=$(grep -oE 'landing ticket — (taken|renewed|released)' <<<"$out75" | sed 's/.*— //' | tr '\n' ' ')
  f75=$(cd "$FX/a" && eval "$(sed -n '/^# >>> gov_feed_sh/,/^# <<< health_log_sh/p' "$lander")" && check_feed refs/gov/remote/ 2>&1); r75=$?
  [ "$g75$r75$f75" = "taken renewed released taken 0" ] \
    && ok "75 AQL1 AC12 a taken, renewed, dropped and retaken ticket leaves a change feed that checks clean" \
    || bad "75 AQL1 AC12 the feed does not check after a renewal, or a write was missed: [$g75$r75] $f75 | $out75"
  # 76 — M2: B waits for A's ticket and its second read fails. The wait goes on, and B takes the ticket at the third
  #      read, which finds it dropped. The polls are counted, never timed, so a slow machine reads the same. Arm 71
  #      landed all of branch two, so it gets a commit to prepare.
  write_ticket_plant build:tOne 3600; git -C "$FX/b" checkout -q two && git -C "$FX/b" commit -q --allow-empty -m "TOOL-tTwo-12: work"; rm -f "$FX/polls"
  printf 'echo x >> "%s/polls"\ncase $(wc -l < "%s/polls") in *2) exit 1 ;; *3) "%s" --git-dir="%s/o.git" update-ref -d refs/gov/landing-ticket/main ;; esac\n' \
    "$FX" "$FX" "$(type -P git)" "$FX" > "$FX/on-ls-remote"
  out76=$(PATH=$tk_path GOV_LANDING_TICKET_WAIT=900 run_ticket_land b --prepare --slug tTwo); g76="$? $(($(wc -l < "$FX/polls")))"; rm -f "$FX/on-ls-remote"
  case "$g76 $(read_ticket_line)|$out76" in
    *"landing without one"*) bad "76 AQL1 M2 a failed read ended the wait: [$g76] $out76" ;;
    "0 3 "*" build:tTwo|"*"build:tOne holds it until"*"waiting up to"*"landing ticket — taken by build:tTwo"*)
      ok "76 AQL1 M2 one failed read is one more poll of a wait for another build's ticket, never the end of it" ;;
    *) bad "76 AQL1 M2 the wait did not outlast its failed read: [$g76 $(read_ticket_line)] $out76" ;;
  esac
  # 77 — M3: every read of the ticket fails under a --land that lands, so its drop says the ticket is still there. Run
  #      again, that landing is already held, its first read fails, and the exit reads once more and drops it.
  git --git-dir="$FX/o.git" update-ref -d refs/gov/landing-ticket/main
  ( cd "$FX/a" && git fetch -q && git checkout -q -B one origin/main && git commit -q --allow-empty -m "TOOL-tOne-11: work" )
  out77=$(run_ticket_land a --prepare --slug tOne); g77=$?; t77=$(read_ticket_line); echo 'exit 1' > "$FX/on-ls-remote"
  out77b=$(PATH=$tk_path run_ticket_land a --land --slug tOne); g77="$g77 $?"; [ -n "$t77" ] && [ "$(read_ticket_line)" = "$t77" ] && g77="$g77 same"
  printf 'rm -f "%s/on-ls-remote"; exit 1\n' "$FX" > "$FX/on-ls-remote"
  out77c=$(PATH=$tk_path run_ticket_land a --land --slug tOne); g77="$g77 $? $(read_ticket_line)"; rm -f "$FX/on-ls-remote"
  case "$g77|$out77b|$out77c" in
    "0 0 same 0 |"*"landing ticket — not taken: "*"landed main"*"landing ticket — not dropped: origin did not answer the read"*"|"*"already held"*"landing ticket — dropped by build:tOne"*)
      ok "77 AQL1 M3 a landing whose reads of the ticket failed reads it once more at its exit, and drops it or says it did not" ;;
    *) bad "77 AQL1 M3 a finished landing left its ticket behind in silence: [$g77 $(read_ticket_line)] $out77 | $out77b | $out77c" ;;
  esac
  # 78 — M3 again, where the listing answers and the ticket's object does not come: the tip is known, its holder is not.
  ( cd "$FX/a" && git commit -q --allow-empty -m "TOOL-tOne-12: work" ); out78=$(run_ticket_land a --prepare --slug tOne); g78=$?
  write_ticket_plant build:tOne 3600; rm -f "$FX/polls"
  printf 'echo x >> "%s/polls"; [ "$(wc -l < "%s/polls")" -gt 2 ] || exit 1\n' "$FX" "$FX" > "$FX/on-fetch"
  out78b=$(PATH=$tk_path run_ticket_land a --land --slug tOne); g78="$g78 $? $(read_ticket_line)"; rm -f "$FX/on-fetch"
  case "$g78|$out78b" in
    "0 0 |"*"landing ticket — not taken: "*"landed main"*"landing ticket — dropped by build:tOne"*)
      ok "78 AQL1 M3 a ticket whose object could not be fetched is read once more at the exit, and dropped" ;;
    *) bad "78 AQL1 M3 a ticket whose object could not be fetched was left behind: [$g78] $out78 | $out78b" ;;
  esac
  # 79 — M4: A's ticket expires, B lands in its turn, and A runs --land twice. The second finds the ticket the first
  #      took, and B's commits came before it, so neither run names them.
  ( cd "$FX/a" && git commit -q --allow-empty -m "TOOL-tOne-13: work" ); out79=$(run_ticket_land a --prepare --slug tOne); g79=$?
  write_ticket_plant build:tOne -1; ( cd "$FX/b" && git fetch -q && git checkout -q -B two origin/main && git commit -q --allow-empty -m "TOOL-tTwo-6: in its turn" )
  out79=$out79$(run_ticket_land b --prepare --slug tTwo; run_ticket_land b --land --slug tTwo); g79="$g79 $?"
  out79b=$(run_ticket_land a --land --slug tOne); g79="$g79 $?"; out79c=$(run_ticket_land a --land --slug tOne); g79="$g79 $?"
  case "$g79|$out79b|$out79c" in
    *"did not wait for the ticket"*) bad "79 AQL1 M4 a landing that held the ticket in its turn was named as one that ignored it: $out79b | $out79c" ;;
    "0 0 1 1|"*"landing ticket — taken by build:tOne"*"not the advertised tip"*"|"*"landing ticket — renewed by build:tOne"*"not the advertised tip"*)
      ok "79 AQL1 M4 a landing made before the ticket was taken is not named as one that ignored it" ;;
    *) bad "79 AQL1 M4 the two runs did not take and then renew the ticket: [$g79] $out79 | $out79b | $out79c" ;;
  esac
  # 80 — M4: a ticket taken again over an older merge that is still valid, and then a push that ignores it: the push
  #      is named, though the merge is older than the ticket.
  out80=$(run_ticket_land a --prepare --slug tOne); g80=$?; write_ticket_plant build:tOne -1
  out80=$out80$(run_ticket_land a --prepare --slug tOne); g80="$g80 $?"
  ( cd "$FX/b" && git fetch -q && git checkout -q --detach origin/main && git commit -q --allow-empty -m "TOOL-tTwo-7: past the retaken ticket" && git push -q --no-verify origin HEAD:refs/heads/main )
  s80=$(git --git-dir="$FX/o.git" rev-parse --short main); out80b=$(run_ticket_land a --land --slug tOne); g80="$g80 $?"
  case "$g80|$out80b" in
    "0 0 1|"*"landing ticket — renewed by build:tOne"*"did not wait for the ticket"*"$s80 TOOL-tTwo-7: past the retaken ticket"*)
      ok "80 AQL1 M4 a push that ignored a ticket taken again over an older merge is named" ;;
    *) bad "80 AQL1 M4 a push that ignored the ticket was not named: [$g80 $s80] $out80 | $out80b" ;;
  esac
  # 81 — M6: A's ticket reaches the remote after B read the ref as free and before B's push connects, so the lease
  #      loses, and B stops at exit 6 with A's ticket as it is.
  git --git-dir="$FX/o.git" update-ref -d refs/gov/landing-ticket/main
  ( cd "$FX/b" && git checkout -q -B two origin/main && git commit -q --allow-empty -m "TOOL-tTwo-8: work" )
  write_ticket_plant build:tOne 3600; t81=$(read_ticket_line); git --git-dir="$FX/o.git" update-ref -d refs/gov/landing-ticket/main
  printf 'mv -f "%s/on-push" "%s/lost-once"; "%s" --git-dir="%s/o.git" update-ref refs/gov/landing-ticket/main %s\n' "$FX" "$FX" "$(type -P git)" "$FX" "${t81%% *}" > "$FX/on-push"
  out81=$(PATH=$tk_path run_ticket_land b --prepare --slug tTwo); g81=$?
  [ -f "$FX/lost-once" ] && g81="$g81 fired"; [ "$(read_ticket_line)" = "$t81" ] && g81="$g81 same"
  [[ $g81 == "6 fired same" && $out81 == *"landing ticket — build:tOne holds it until"*"(exit 6)"* ]] \
    && ok "81 AQL1 M6 a take that loses the write to another landing reads its ticket and stops at exit 6" \
    || bad "81 AQL1 M6 a lost write was not read as another landing's ticket: [$g81] $out81"
  # 82, 83 — M7: B pushes past the ticket while A's push is in its hook, once under --land and once attended. A names
  #      that push, takes its next attempt and lands, and no ticket is left.
  printf 'cd "%s/b" && git fetch -q && git checkout -q --detach origin/main && git commit -q --allow-empty -m "TOOL-tTwo-9: past the hook" && git push -q --no-verify origin HEAD:refs/heads/main && git rev-parse --short HEAD > "%s/raced"\n' "$FX" "$FX" > "$FX/race-body"
  git --git-dir="$FX/o.git" update-ref -d refs/gov/landing-ticket/main; out82=$(run_ticket_land a --prepare --slug tOne); g82=$?
  for a82 in 82 83; do
    rm -f "$FX/raced"; cp "$FX/race-body" "$FX/race-once"
    if [ "$a82" = 82 ]; then out82=$(run_ticket_land a --land --slug tOne); g82="$g82 $?"
    else
      ( cd "$FX/a" && git checkout -q main && git fetch -q && git reset -q --hard origin/main && git commit -q --allow-empty -m "TOOL-tOne-14: attended, raced" )
      out82=$(run_ticket_land a); g82="0 $?"
    fi
    case "$g82 $(read_ticket_line)|$out82" in
      "0 0 |"*"did not wait for the ticket"*"$(cat "$FX/raced" 2>/dev/null || echo no-race) TOOL-tTwo-9: past the hook"*"landing ticket — renewed by"*"(attempt 2/"*"landed main"*)
        ok "$a82 AQL1 M7 a push that raced a landing holding the ticket is named, and the landing lands on its second attempt" ;;
      *) bad "$a82 AQL1 M7 a race under the ticket was not named, or did not land: [$g82 $(read_ticket_line)] $out82" ;;
    esac
  done
  # 84 — M8: a --land whose commit the remote already holds drops the ticket a killed landing left, and no other's.
  ( cd "$FX/a" && git checkout -q -B one origin/main ); write_ticket_plant build:tOne 3600
  out84=$(run_ticket_land a --land --slug tOne); g84="$? $(read_ticket_line)"
  write_ticket_plant build:tTwo 3600; t84=$(read_ticket_line)
  out84b=$(run_ticket_land a --land --slug tOne); g84="$g84| $?"; [ "$(read_ticket_line)" = "$t84" ] && g84="$g84 same"
  [[ $g84 == "0 | 0 same" && $out84 == *"already held"* && $out84b == *"already held"* ]] \
    && ok "84 AQL1 M8 a landing run again drops the ticket its killed run left, and leaves another build's" \
    || bad "84 AQL1 M8 a landing already held did not settle its ticket: [$g84] $out84 | $out84b"
  # 85 — M9: a life or a wait that is no one to six digits, and a life of 0, are refused before anything is written.
  g85=""; out85=""
  for v85 in LIFE=0 LIFE=3h WAIT=1234567; do
    o85=$(export "GOV_LANDING_TICKET_$v85"; run_ticket_land a --prepare --slug tTwo); g85="$g85$? "
    [[ $o85 == *"are each one to six digits of seconds, and the life is above 0"* ]] && g85="${g85}said "; out85="$out85 | $o85"
  done
  [ "$(read_ticket_line)" = "$t84" ] && g85="${g85}same"
  [ "$g85" = "2 said 2 said 2 said same" ] \
    && ok "85 AQL1 M9 a life of 0, a value that is no number and one of seven digits each stop the lander at exit 2" \
    || bad "85 AQL1 M9 a value the ticket cannot use was taken: [$g85]$out85"
  # 86 — M9: --release over a remote that does not answer says so at exit 3, and never that there is nothing to release.
  git -C "$FX/a" remote set-url origin "$FX/gone.git"; out86=$(run_ticket_land a --release --slug tTwo); g86=$?
  git -C "$FX/a" remote set-url origin "$FX/o.git"; [ "$(read_ticket_line)" = "$t84" ] && g86="$g86 same"
  [[ $g86 == "3 same" && $out86 == *"landing ticket — not released: origin did not answer the read"* ]] \
    && ok "86 AQL1 M9 --release exits 3 where the remote did not answer" \
    || bad "86 AQL1 M9 --release did not say that the remote was never read: [$g86] $out86"
  # 87 to 91 answer the review's second round, whose items are numbered from one again.
  # 87 — round 2 M1: every read after the first fails. A's ticket counts until its own expiry, then B lands without
  #      one, and takes its place with it (TOOL-aNumberedPlace-1). The stub plants the ticket at B's first read, so a
  #      slow start does not use up its life.
  ( cd "$FX/b" && git fetch -q && git checkout -q -B two origin/main && git commit -q --allow-empty -m "TOOL-tTwo-10: work" )
  printf 'echo x >> "%s/polls"; [ "$(wc -l < "%s/polls")" -eq 1 ] || exit 1\n%s\nwrite_ticket_plant build:tOne 25\n' \
    "$FX" "$FX" "FX='$FX'; $(declare -f write_ticket_plant)" > "$FX/on-ls-remote"
  rm -f "$FX/polls"; out87=$(PATH=$tk_path GOV_LANDING_TICKET_WAIT=240 run_ticket_land b --prepare --slug tTwo); g87=$?; rm -f "$FX/on-ls-remote"
  case "$g87 $(read_ticket_line)|$(read_place_lines)|$out87" in
    "0 "*" build:tOne||"*"build:tOne holds it until"*"waiting up to"*"landing ticket — not taken: origin did not answer the read"*"landing without one"*)
      ok "87 AQL1 round 2 M1 reads that go on failing keep a ticket alive until its own expiry and no longer, and the landing that goes on leaves no place" ;;
    *) bad "87 AQL1 round 2 M1 failed reads kept an expired ticket alive, its holder was never seen, or a place was left: [$g87 $(read_ticket_line) $(read_place_lines)] $out87" ;;
  esac
  # 88 — round 2 M2: B's write loses to A's ticket, and the read after it fails. B has seen A, so it polls again, and
  #      takes the ticket at the fourth read, which finds it dropped.
  git --git-dir="$FX/o.git" update-ref -d refs/gov/landing-ticket/main; rm -f "$FX/polls" "$FX/lost-once"
  write_ticket_plant build:tOne 3600; t88=$(read_ticket_line); git --git-dir="$FX/o.git" update-ref -d refs/gov/landing-ticket/main
  printf 'mv -f "%s/on-push" "%s/lost-once"; "%s" --git-dir="%s/o.git" update-ref refs/gov/landing-ticket/main %s\n' "$FX" "$FX" "$(type -P git)" "$FX" "${t88%% *}" > "$FX/push-body"
  cp "$FX/push-body" "$FX/on-push"
  printf 'echo x >> "%s/polls"\ncase $(wc -l < "%s/polls") in *3) exit 1 ;; *4) "%s" --git-dir="%s/o.git" update-ref -d refs/gov/landing-ticket/main ;; esac\n' \
    "$FX" "$FX" "$(type -P git)" "$FX" > "$FX/on-ls-remote"
  out88=$(PATH=$tk_path GOV_LANDING_TICKET_WAIT=900 run_ticket_land b --prepare --slug tTwo); g88="$? $(($(wc -l < "$FX/polls")))"; rm -f "$FX/on-ls-remote" "$FX/on-push"
  [ -f "$FX/lost-once" ] && g88="$g88 fired"
  case "$g88 $(read_ticket_line)|$out88" in
    *"landing without one"*) bad "88 AQL1 round 2 M2 a failed read after a lost write ended the wait: [$g88] $out88" ;;
    "0 4 fired "*" build:tTwo|"*"build:tOne holds it until"*"waiting up to"*"landing ticket — taken by build:tTwo"*)
      ok "88 AQL1 round 2 M2 a holder met by a lost write is a holder seen, so a failed read after it is one more poll" ;;
    *) bad "88 AQL1 round 2 M2 the write was not lost, or the wait did not go on: [$g88 $(read_ticket_line)] $out88" ;;
  esac
  # 89 — round 2 M2: B waits for A, A drops its ticket and takes it again before B's push connects, and the read
  #      inside B's lost write fails. It is one more poll too, and the next read finds the ticket dropped.
  write_ticket_plant build:tOne 3600; rm -f "$FX/polls" "$FX/lost-once"; cp "$FX/push-body" "$FX/on-push"
  printf 'echo x >> "%s/polls"\ncase $(wc -l < "%s/polls") in *3) exit 1 ;; *[24]) "%s" --git-dir="%s/o.git" update-ref -d refs/gov/landing-ticket/main ;; esac\n' \
    "$FX" "$FX" "$(type -P git)" "$FX" > "$FX/on-ls-remote"
  out89=$(PATH=$tk_path GOV_LANDING_TICKET_WAIT=900 run_ticket_land b --prepare --slug tTwo); g89="$? $(($(wc -l < "$FX/polls")))"; rm -f "$FX/on-ls-remote" "$FX/on-push"
  [ -f "$FX/lost-once" ] && g89="$g89 fired"
  case "$g89 $(read_ticket_line)|$out89" in
    *"landing without one"*) bad "89 AQL1 round 2 M2 a failed read inside a lost write ended the wait: [$g89] $out89" ;;
    "0 4 fired "*" build:tTwo|"*"build:tOne holds it until"*"waiting up to"*"landing ticket — taken by build:tTwo"*)
      ok "89 AQL1 round 2 M2 a read that fails inside a lost write is one more poll where a holder was seen" ;;
    *) bad "89 AQL1 round 2 M2 the write was not lost, or the wait did not go on: [$g89 $(read_ticket_line)] $out89" ;;
  esac
  # 90 — round 2 L1: every read after the first fails, and A's ticket outlives the wait. At least two failed reads in
  #      a row end nothing, and the line at the end of the wait says that the last read failed.
  write_ticket_plant build:tOne 3600; t90=$(read_ticket_line); rm -f "$FX/polls"
  printf 'echo x >> "%s/polls"; [ "$(wc -l < "%s/polls")" -eq 1 ] || exit 1\n' "$FX" "$FX" > "$FX/on-ls-remote"
  out90=$(PATH=$tk_path GOV_LANDING_TICKET_WAIT=60 run_ticket_land b --prepare --slug tTwo); g90=$?; rm -f "$FX/on-ls-remote"
  [ "$(wc -l < "$FX/polls")" -ge 3 ] && g90="$g90 polled"; [ "$(read_ticket_line)" = "$t90" ] && g90="$g90 same"
  [[ $g90 == "6 polled same" && $out90 == *"(exit 6)"*"The last read failed: origin did not answer the read"* && $out90 != *"landing without one"* ]] \
    && ok "90 AQL1 round 2 L1 reads that fail until the wait is over end it at exit 6, and its line says so" \
    || bad "90 AQL1 round 2 L1 a wait whose reads went on failing did not end at exit 6, or hid why: [$g90] $out90"
  # 91 — round 2 L2: A renews a ticket that holds no base, as a lander from before the base wrote it. Main moved under
  #      it, and nothing says since when A held it, so no commit is named. B's exit 6 in 90 left a place, removed first.
  remove_place_refs
  ( cd "$FX/a" && git fetch -q && git checkout -q -B one origin/main && git commit -q --allow-empty -m "TOOL-tOne-15: work" )
  out91=$(run_ticket_land a --prepare --slug tOne); g91=$?; write_ticket_plant build:tOne 3600
  ( cd "$FX/b" && git fetch -q && git checkout -q --detach origin/main && git commit -q --allow-empty -m "TOOL-tTwo-11: under a ticket with no base" && git push -q --no-verify origin HEAD:refs/heads/main ); g91="$g91 $?"
  out91b=$(run_ticket_land a --land --slug tOne); g91="$g91 $?"
  case "$g91|$out91b" in
    *"did not wait for the ticket"*) bad "91 AQL1 round 2 L2 a ticket with no base was read as held since the merge: $out91b" ;;
    "0 0 1|"*"landing ticket — renewed by build:tOne"*"not the advertised tip"*)
      ok "91 AQL1 round 2 L2 a renewed ticket that holds no base names no commit" ;;
    *) bad "91 AQL1 round 2 L2 the ticket was not renewed, or main did not move under it: [$g91] $out91 | $out91b" ;;
  esac
  # 92 to 102 — TOOL-aNumberedPlace-1: the numbered places of the landings that wait.
  # 92 — AC1: B waits for a planted ticket and holds place 1, then A waits too, and A's own second read drops the
  #      ticket, so the later waiter always asks first after the drop. B gets it, and A gets it after B's release.
  remove_place_refs
  ( cd "$FX/a" && git fetch -q && git checkout -q -B one origin/main && git commit -q --allow-empty -m "TOOL-tOne-16: work" )
  ( cd "$FX/b" && git fetch -q && git checkout -q -B two origin/main && git commit -q --allow-empty -m "TOOL-tTwo-13: work" )
  write_ticket_plant build:tThree 3600; rm -f "$FX/polls"
  GOV_LANDING_TICKET_WAIT=600 run_ticket_land b --prepare --slug tTwo > "$FX/b92" & p92=$!
  check_ticket_wait "$FX/b92"; g92=$?; check_place_wait
  printf 'echo x >> "%s/polls"; [ "$(wc -l < "%s/polls")" -ne 2 ] || "%s" --git-dir="%s/o.git" update-ref -d refs/gov/landing-ticket/main\n' \
    "$FX" "$FX" "$(type -P git)" "$FX" > "$FX/on-ls-remote"
  PATH=$tk_path GOV_LANDING_TICKET_WAIT=600 run_ticket_land a --prepare --slug tOne > "$FX/a92" & q92=$!
  for ((i92 = 0; i92 < 360; i92++)); do grep -qs 'landing ticket — taken by' "$FX/a92" "$FX/b92" && break; sleep 0.5; done
  t92=$(read_ticket_line); t92=${t92#* }; c92=b; [ "$t92" = build:tTwo ] || c92=a
  wait "$([ "$c92" = b ] && echo "$p92" || echo "$q92")"; g92="$g92 $?"
  out92=$(run_ticket_land "$c92" --release --slug "${t92#build:}"); g92="$g92 $?"
  wait "$p92"; g92="$g92 $?"; wait "$q92"; g92="$g92 $?"; rm -f "$FX/on-ls-remote"; u92=$(read_ticket_line)
  [[ "$g92 $t92 ${u92#* } $(read_place_lines)" == "0 0 0 0 0 build:tTwo build:tOne " && $(<"$FX/a92") == *"it is free, and build:tTwo waits ahead at place 1, live until"* ]] \
    && ok "92 ANP1 AC1 the landing that waited first gets the ticket before the one that asks first after the drop, and no place is left" \
    || bad "92 ANP1 AC1 a waiting landing was overtaken, or a place was left: [$g92 $t92 ${u92#* } $(read_place_lines)] $(<"$FX/b92") | $(<"$FX/a92")"
  # 93 — AC2: a free ticket is not taken past a live place of another holder, by a landing with no place or by one
  #      whose own ticket expired. A ticket that is live and this holder's is renewed past that place.
  remove_place_refs; write_place_plant 1 build:tOne 600
  out93=$(run_ticket_land b --prepare --slug tTwo); g93="$? [$(read_ticket_line)]"
  write_ticket_plant build:tTwo -1; t93=$(read_ticket_line); out93b=$(run_ticket_land b --prepare --slug tTwo); g93="$g93 $?"
  [ "$(read_ticket_line)" = "$t93" ] && g93="$g93 same"
  write_ticket_plant build:tTwo 600; out93c=$(run_ticket_land b --prepare --slug tTwo); g93="$g93 $? $(read_place_lines)"
  case "$g93|$out93|$out93b|$out93c" in
    *"--release --slug tOne"*) bad "93 ANP1 AC2 exit 6 names a release for a place, which has none: $out93" ;;
    "6 [] 6 same 0 1 build:tOne;|"*"it is free, and build:tOne waits ahead at place 1, live until"*"(exit 6)"*"A place has no release verb; it expires"*"|"*"build:tOne waits ahead at place 1"*"(exit 6)"*"|"*"landing ticket — renewed by build:tTwo"*)
      ok "93 ANP1 AC2 a free ticket waits for the landing ahead at exit 6, for the holder of an expired ticket too, and a renewal waits for nobody" ;;
    *) bad "93 ANP1 AC2 a landing passed the place ahead of it, or a renewal waited for one: [$g93] $out93 | $out93b | $out93c" ;;
  esac
  # 94 — AC3: a place is passed at its own expiry with no other command, one 1300 s ahead stops nobody and one
  #      1100 s ahead does. B's first read plants the first place, so a slow start does not use up its life.
  remove_place_refs
  printf 'rm -f "%s/on-ls-remote"\n%s\nwrite_place_plant 1 build:tOne 25\n' "$FX" "FX='$FX'; $(declare -f write_place_plant)" > "$FX/on-ls-remote"
  out94=$(PATH=$tk_path GOV_LANDING_TICKET_WAIT=200 run_ticket_land b --prepare --slug tTwo); g94="$? $(read_ticket_line | cut -d' ' -f2)"; rm -f "$FX/on-ls-remote"
  remove_place_refs; write_place_plant 1 build:tOne 1300; out94b=$(run_ticket_land b --prepare --slug tTwo); g94="$g94 $?"
  remove_place_refs; write_place_plant 1 build:tOne 1100; out94c=$(run_ticket_land b --prepare --slug tTwo); g94="$g94 $?"
  [[ $g94 == "0 build:tTwo 0 6" && $out94 == *"build:tOne waits ahead at place 1"*"landing ticket — taken by build:tTwo"* ]] \
    && ok "94 ANP1 AC3 a place is passed once it expires, and one further ahead than its life and 300 s stops nobody" \
    || bad "94 ANP1 AC3 a place's expiry was not kept: [$g94] $out94 | $out94b | $out94c"
  # 95 — AC4: exit 6 leaves B's place and says until when it keeps its number, and the same command run again finds
  #      that place and gets the ticket before a landing that came after it.
  remove_place_refs; write_ticket_plant build:tOne 3600
  out95=$(GOV_LANDING_TICKET_WAIT=20 run_ticket_land b --prepare --slug tTwo); g95="$? $(read_place_lines)"
  u95=$(read_place_lines '%(contents:lines=2)' | sed 's/.*until: \([0-9]*\).*/\1/'); u95=$(TZ=UTC printf '%(%Y-%m-%dT%H:%M:%SZ)T' "${u95:-0}")
  write_place_plant 2 build:tOne 600; git --git-dir="$FX/o.git" update-ref -d refs/gov/landing-ticket/main
  out95b=$(GOV_LANDING_TICKET_WAIT=20 run_ticket_land b --prepare --slug tTwo); g95="$g95 $? $(read_ticket_line | cut -d' ' -f2) $(read_place_lines)"
  [[ $g95 == "6 1 build:tTwo; 0 build:tTwo 2 build:tOne;" && $out95 == *"(exit 6)"*"Run by $u95, it keeps place 1."* ]] \
    && ok "95 ANP1 AC4 exit 6 leaves the place and says until when, and the same command run again keeps the number and takes the ticket" \
    || bad "95 ANP1 AC4 the number was lost between two runs, or the line gave another expiry than $u95: [$g95] $out95 | $out95b"
  # 96 — AC5: a landing that does not wait writes no place: with nothing in its way, and with a wait of 0. The remote's
  #      update hook logs each ref it is asked to move, and refuses the places only once row 97 says so.
  remove_place_refs; mkdir -p "$FX/o-log"
  printf '#!/bin/sh\necho "$1" >> "%s/refs"\ncase "$1" in refs/gov/landing-place/*) [ ! -f "%s/no-place" ] ;; esac\n' "$FX" "$FX" > "$FX/o-log/update"
  chmod +x "$FX/o-log/update"; git --git-dir="$FX/o.git" config core.hooksPath "$FX/o-log"; : > "$FX/refs"
  out96=$(run_ticket_land b --prepare --slug tTwo); g96="$? $(sort -u "$FX/refs" | tr '\n' ' ')"
  write_ticket_plant build:tOne 600; out96b=$(run_ticket_land b --prepare --slug tTwo); g96="$g96$? [$(read_place_lines)] $(grep -c landing-place "$FX/refs")"
  [ "$g96" = "0 refs/gov/landing-ticket/main 6 [] 0" ] \
    && ok "96 ANP1 AC5 a landing with no rival, and one that may not wait, write no place" \
    || bad "96 ANP1 AC5 a place was written by a landing that did not wait: [$g96] $out96 | $out96b"
  # 97 — AC6: with the switch off a live place says nothing and stops nothing. With it on, a remote that refuses the
  #      places costs three tries and one line, and B gets the ticket once the planted one expires.
  remove_place_refs; write_place_plant 1 build:tOne 600
  ( cd "$FX/b" && git fetch -q && git checkout -q -B two origin/main && sed -i 's/^RUN_CLAIMS="on"/RUN_CLAIMS="off"/' .unattended.conf && git commit -qam "TOOL-tTwo-14: leases off" )
  out97=$(run_ticket_land b --prepare --slug tTwo); g97=$?; out97=$out97$(run_ticket_land b --land --slug tTwo); g97="$g97 $? $(grep -c 'landing ticket' <<<"$out97")"
  ( cd "$FX/b" && sed -i 's/^RUN_CLAIMS="off"/RUN_CLAIMS="on"/' .unattended.conf && git commit -qam "TOOL-tTwo-15: leases on" )
  remove_place_refs; : > "$FX/refs"; : > "$FX/no-place"; write_ticket_plant build:tOne 60
  out97b=$(GOV_LANDING_TICKET_WAIT=600 run_ticket_land b --prepare --slug tTwo); g97="$g97 $? $(read_ticket_line | cut -d' ' -f2) $(grep -c landing-place "$FX/refs") $(grep -c 'landing ticket — no place kept: .*; waiting on without one' <<<"$out97b")"
  rm -f "$FX/no-place"
  [ "$g97" = "0 0 0 0 build:tTwo 3 1" ] \
    && ok "97 ANP1 AC6 with the switch off a place is not read, and a remote that refuses the places costs one line and not the wait" \
    || bad "97 ANP1 AC6 the places were not optional: [$g97] $out97 | $out97b"
  # 98 — AC7: a waiter renews its own place with under half its life left, removes the place that is long dead and
  #      leaves the one that just expired. The hook's log names place 3 twice: the renewal in the loop, then the exit's.
  remove_place_refs; : > "$FX/refs"; write_ticket_plant build:tOne 3600
  write_place_plant 3 build:tTwo 200; write_place_plant 1 build:tOne -1000; write_place_plant 2 build:tOne -100
  out98=$(GOV_LANDING_TICKET_WAIT=30 run_ticket_land b --prepare --slug tTwo); g98="$? $(read_place_lines) $(grep -c 'landing-place/main/3$' "$FX/refs")"
  u98=$(git --git-dir="$FX/o.git" log -1 --format=%B refs/gov/landing-place/main/3 | sed -n 's/^until: //p'); [ $((u98 - EPOCHSECONDS)) -gt 800 ] && g98="$g98 fresh"
  [ "$g98" = "6 2 build:tOne;3 build:tTwo; 2 fresh" ] \
    && ok "98 ANP1 AC7 a waiter renews its place inside the wait and removes a long-dead one, and no place that only just expired" \
    || bad "98 ANP1 AC7 the places were not kept up: [$g98] $(tr '\n' ' ' < "$FX/refs") | $out98"
  # 99 — AC8: a TERM ends B's wait within one poll and leaves the ticket and B's place as they are.
  remove_place_refs; write_ticket_plant build:tOne 3600; t99=$(read_ticket_line)
  ( cd "$FX/b" && GOV_LANDING_TICKET_WAIT=900 exec bash "$lander" --prepare --slug tTwo ) > "$FX/b99" 2>&1 & p99=$!
  for ((i99 = 0; i99 < 360; i99++)); do grep -q 'this landing waits at place 1' "$FX/b99" 2>/dev/null && break; sleep 0.5; done
  kill -TERM "$p99" 2>/dev/null
  for ((i99 = 0; i99 < 70; i99++)); do kill -0 "$p99" 2>/dev/null || break; sleep 0.5; done
  if kill -0 "$p99" 2>/dev/null; then g99=alive; kill -KILL "$p99" 2>/dev/null; else g99=ended; fi
  wait "$p99" 2>/dev/null
  [ "$g99 $(read_ticket_line) $(read_place_lines)" = "ended $t99 1 build:tTwo;" ] \
    && ok "99 ANP1 AC8 a TERM ends a wait within one poll and leaves the place to its expiry" \
    || bad "99 ANP1 AC8 a waiting lander outlived its TERM, or took its place with it: [$g99 $(read_ticket_line) $(read_place_lines)] $(<"$FX/b99")"
  # 100 — AC9: B's first read finds the ticket free and a place ahead with 25 s left, and every later read fails. B
  #       waits for that place and lands without a ticket only past its expiry, which the time of each line shows.
  remove_place_refs; rm -f "$FX/polls"
  printf 'echo x >> "%s/polls"; [ "$(wc -l < "%s/polls")" -eq 1 ] || exit 1\n%s\nwrite_place_plant 1 build:tOne 25\n' \
    "$FX" "$FX" "FX='$FX'; $(declare -f write_place_plant)" > "$FX/on-ls-remote"
  PATH=$tk_path GOV_LANDING_TICKET_WAIT=240 run_ticket_land b --prepare --slug tTwo | while IFS= read -r l100; do printf '%s %s\n' "$EPOCHSECONDS" "$l100"; done > "$FX/b100"
  g100=${PIPESTATUS[0]}; rm -f "$FX/on-ls-remote"; u100=$(git --git-dir="$FX/o.git" log -1 --format=%B refs/gov/landing-place/main/1 | sed -n 's/^until: //p')
  s100=$(sed -n 's/ push-main: landing ticket — not taken: .*landing without one$//p' "$FX/b100"); [ "${s100:-0}" -ge "$u100" ] && g100="$g100 late"
  [[ $g100 == "0 late" && $(<"$FX/b100") == *"build:tOne waits ahead at place 1"* ]] \
    && ok "100 ANP1 AC9 a place seen ahead counts through failed reads until its own expiry and no longer" \
    || bad "100 ANP1 AC9 a failed read ended the wait, or kept an expired place alive: [$g100, said ${s100:-nothing}, expiry $u100] $(<"$FX/b100")"
  # 101 — AC10: place 1 is replaced between B's listing and its fetch, so the listed object never comes. B reads again
  #       and stops at exit 6 behind it.
  remove_place_refs; write_place_plant 1 build:tOne 600; rm -f "$FX/moved-once"
  printf 'mv -f "%s/on-fetch" "%s/moved-once"\n%s\nwrite_place_plant 1 build:tOne 700\n' "$FX" "$FX" "FX='$FX'; $(declare -f write_place_plant)" > "$FX/on-fetch"
  out101=$(PATH=$tk_path run_ticket_land b --prepare --slug tTwo); g101="$? [$(read_ticket_line)]"; [ -f "$FX/moved-once" ] && g101="$g101 fired"; rm -f "$FX/on-fetch"
  [[ $g101 == "6 [] fired" && $out101 == *"build:tOne waits ahead at place 1"*"(exit 6)"* ]] \
    && ok "101 ANP1 AC10 a place that moved between the listing and its fetch is read again and still counts" \
    || bad "101 ANP1 AC10 a place whose object did not come counted for nobody: [$g101] $out101"
  # 102 — AC11: a place created, renewed and removed leaves B's change feed clean, read once while the renewed place is
  #       held, since the check judges a held ref alone, and once after. The feed starts empty here, since the waits
  #       killed above may each have written a ref and not its event.
  remove_place_refs; write_ticket_plant build:tOne 3600; rm -f "$FX/b/.git/gov-feed.log"
  git -C "$FX/b" for-each-ref --format='delete %(refname)' refs/gov/remote/ | git -C "$FX/b" update-ref --stdin
  out102=$(GOV_LANDING_TICKET_WAIT=5 run_ticket_land b --prepare --slug tTwo); g102=$?; git --git-dir="$FX/o.git" update-ref -d refs/gov/landing-ticket/main
  f102=$(cd "$FX/b" && eval "$(sed -n '/^# >>> gov_feed_sh/,/^# <<< health_log_sh/p' "$lander")" && check_feed refs/gov/remote/ 2>&1); g102="$g102 $?$f102"
  out102=$out102$(run_ticket_land b --prepare --slug tTwo); g102="$g102 $? [$(read_place_lines)] $(grep -c refs/gov/landing-place/main/1 "$FX/b/.git/gov-feed.log")"
  f102=$(cd "$FX/b" && eval "$(sed -n '/^# >>> gov_feed_sh/,/^# <<< health_log_sh/p' "$lander")" && check_feed refs/gov/remote/ 2>&1); g102="$g102 $?$f102"
  [ "$g102" = "6 0 0 [] 3 0" ] \
    && ok "102 ANP1 AC11 a place created, renewed and removed leaves a change feed that checks clean" \
    || bad "102 ANP1 AC11 the feed does not check over a place, or missed one of its writes: [$g102] $out102"
  # 103 to 111 answer the unit's closing review, and 112 to 115 its second round.
  # 103 — M1: B waits at place 1, its second read finds the ticket dropped, and its take lands with the answer lost and
  #       the read after it failed. The next read finds B's own ticket, a renewal, and B's place goes all the same.
  remove_place_refs; write_ticket_plant build:tOne 3600; rm -f "$FX/polls" "$FX/lost-once"; _r_git=$(type -P git)
  printf 'mv -f "%s/on-push" "%s/lost-once"; "%s" "$@"; exit 1\n' "$FX" "$FX" "$_r_git" > "$FX/on-push"
  printf 'echo x >> "%s/polls"\ncase $(wc -l < "%s/polls") in *2) "%s" --git-dir="%s/o.git" update-ref -d refs/gov/landing-ticket/main ;; *3) exit 1 ;; esac\n' "$FX" "$FX" "$_r_git" "$FX" > "$FX/on-ls-remote"
  out103=$(PATH=$tk_path GOV_LANDING_TICKET_WAIT=600 run_ticket_land b --prepare --slug tTwo); g103="$? $(read_ticket_line | cut -d' ' -f2) [$(read_place_lines)]"; rm -f "$FX/on-ls-remote" "$FX/on-push"
  [ -f "$FX/lost-once" ] && g103="$g103 fired"
  [[ $g103 == "0 build:tTwo [] fired" && $out103 == *"this landing waits at place 1"*"landing ticket — renewed by build:tTwo"* ]] \
    && ok "103 ANP1 M1 a take whose answer was lost still removes the place the landing waited at" \
    || bad "103 ANP1 M1 a landing that waits no more left its place: [$g103] $out103"
  # 104 — M2: place 1 is replaced before its fetch, and the read that follows at once fails. The wait goes on behind the
  #       live ticket the first read saw, and, where the ticket is free, for the place that did not come.
  g104=""
  for t104 in held free; do
    remove_place_refs; write_place_plant 1 build:tThree 600; [ "$t104" = free ] || write_ticket_plant build:tOne 3600; rm -f "$FX/polls" "$FX/moved-once"
    printf 'case "$*" in *landing-place*) mv -f "%s/on-fetch" "%s/moved-once"\n%s\nwrite_place_plant 1 build:tThree 700 ;; esac\n' "$FX" "$FX" "FX='$FX'; $(declare -f write_place_plant)" > "$FX/on-fetch"
    printf 'echo x >> "%s/polls"; [ "$(wc -l < "%s/polls")" -ne 2 ] || exit 1\n' "$FX" "$FX" > "$FX/on-ls-remote"
    out104=$(PATH=$tk_path GOV_LANDING_TICKET_WAIT=20 run_ticket_land b --prepare --slug tTwo); g104="$g104$? "; [ -f "$FX/moved-once" ] && g104="${g104}fired "; rm -f "$FX/on-ls-remote" "$FX/on-fetch"
    [ "$t104" = free ] || out104h=$out104
  done
  [[ $g104 == "6 fired 6 fired " && $out104h == *"build:tOne holds it until"*"(exit 6)"* && $out104h != *"it is free"* && $out104 == *"it is free, but place 1 could not be read; waiting up to"*"build:tThree waits ahead at place 1"*"(exit 6)"* ]] \
    && ok "104 ANP1 M2 one failed read after a place that did not come ends no wait, behind a live ticket or that place" \
    || bad "104 ANP1 M2 a failed read ended the wait, or hid the ticket's holder: [$g104] $out104h | $out104"
  # 105 — M3: the first three fetches of place 1 fail. A free ticket is not taken past it, and with a wait of 0 that is
  #       exit 6, whose hint names the wait that passes the place and no expiry. Where the place is B's own, under another build's live ticket, B creates no second one.
  #       Where B has place 2 of its own, the hint still names place 1 as the one that did not come (round 3 L1).
  printf 'case "$*" in *landing-place*) echo x >> "%s/polls"; [ "$(wc -l < "%s/polls")" -gt 3 ] || exit 1 ;; esac\n' "$FX" "$FX" > "$FX/on-fetch"
  remove_place_refs; write_place_plant 1 build:tOne 600; rm -f "$FX/polls"
  out105=$(PATH=$tk_path GOV_LANDING_TICKET_WAIT=20 run_ticket_land b --prepare --slug tTwo); g105="$? [$(read_ticket_line)]"
  remove_place_refs; write_place_plant 1 build:tOne 600; rm -f "$FX/polls"
  out105b=$(PATH=$tk_path run_ticket_land b --prepare --slug tTwo); g105="$g105 $? [$(read_ticket_line)]"
  remove_place_refs; write_place_plant 1 build:tTwo 600; write_ticket_plant build:tOne 3600; rm -f "$FX/polls"
  out105c=$(PATH=$tk_path GOV_LANDING_TICKET_WAIT=20 run_ticket_land b --prepare --slug tTwo); g105="$g105 $? $(read_place_lines)"
  remove_place_refs; write_place_plant 1 build:tOne 600; write_place_plant 2 build:tTwo 600; echo 'case "$*" in *landing-place/main/1*) exit 1 ;; esac' > "$FX/on-fetch"
  out105d=$(PATH=$tk_path run_ticket_land b --prepare --slug tTwo); g105="$g105 $? [$(read_ticket_line)]"; rm -f "$FX/on-fetch"
  [[ $out105b == *"A place has no release verb"* ]] && g105="$g105 expiry"
  case "$g105|$out105|$out105b|$out105c|$out105d" in
    "6 [] 6 [] 6 1 build:tTwo; 6 []|"*"place 1 could not be read; waiting up to"*"build:tOne waits ahead at place 1"*"|"*"place 1 could not be read, and the wait of 0s is over"*"The object of place 1 did not come from origin; a wait of 30 s or more goes on without it."*"|"*"it keeps place 1."*"|"*"it keeps place 2. The object of place 1 did not come from origin;"*)
      ok "105 ANP1 M3 a place whose fetch fails holds a free ticket back, gets its own landing no second place, and is the one the hint names" ;;
    *) bad "105 ANP1 M3 a place that could not be read counted for nobody at once, or the hint did not name it: [$g105] $out105 | $out105b | $out105c | $out105d" ;;
  esac
  # 106 — M6: no fetch of place 1 ever succeeds. B reads it once more at once, then sleeps through three polls, says that
  #       it is left out and takes the ticket: five reads. The timeout kills, since the lander outlives a TERM until it waits, so a lost bound is a red and no hang.
  remove_place_refs; write_place_plant 1 build:tOne 600; rm -f "$FX/polls"
  echo 'case "$*" in *landing-place*) exit 1 ;; esac' > "$FX/on-fetch"; printf 'echo x >> "%s/polls"\n' "$FX" > "$FX/on-ls-remote"
  out106=$(cd "$FX/b" && PATH=$tk_path GOV_LANDING_TICKET_WAIT=600 timeout -s KILL 180 bash "$lander" --prepare --slug tTwo 2>&1); g106="$? $(read_ticket_line | cut -d' ' -f2) $(($(wc -l < "$FX/polls"))) $(grep -c 'landing ticket — place 1 could not be read; going on without it' <<<"$out106")"
  rm -f "$FX/on-fetch" "$FX/on-ls-remote"
  [ "$g106" = "0 build:tTwo 5 1" ] \
    && ok "106 ANP1 M6 a place that never comes is passed after a bounded number of polls, and one line names it" \
    || bad "106 ANP1 M6 a place that never came was passed in silence, or never: [$g106] $(tail -c 2000 <<<"$out106")"
  # 107 — M4: the listing sorts 10 before 2 and 3. The lowest live number is the one ahead, a new place is one more than
  #       the highest, and B's own place is the lowest that names it.
  remove_place_refs; write_place_plant 10 build:tThree 600; write_place_plant 2 build:tOne 600; write_place_plant 3 build:tThree 600
  out107=$(run_ticket_land b --prepare --slug tTwo); g107=$?; write_ticket_plant build:tOne 3600
  out107b=$(GOV_LANDING_TICKET_WAIT=5 run_ticket_land b --prepare --slug tTwo); g107="$g107 $? $(read_place_lines)"
  remove_place_refs; write_ticket_plant build:tOne 3600; write_place_plant 10 build:tTwo 600; write_place_plant 2 build:tTwo 600
  out107c=$(run_ticket_land b --prepare --slug tTwo); g107="$g107 $?"
  case "$g107|$out107|$out107b|$out107c" in
    "6 6 2 build:tOne;3 build:tThree;10 build:tThree;11 build:tTwo; 6|"*"build:tOne waits ahead at place 2,"*"|"*"it keeps place 11."*"|"*"it keeps place 2."*)
      ok "107 ANP1 M4 places are compared as numbers: the lowest is ahead, the next is past the highest, and the own is the lowest" ;;
    *) bad "107 ANP1 M4 places were not compared as numbers: [$g107] $out107 | $out107b | $out107c" ;;
  esac
  # 108 — M5: another landing writes places 1, 2 and 3 just before B's creation of each. B takes the next number each
  #       time, overwrites none and counts none as a refusal.
  remove_place_refs; write_ticket_plant build:tThree 3600; rm -f "$FX/polls"
  printf 'echo x >> "%s/polls"; n=$(($(wc -l < "%s/polls")))\n%s\n[ "$n" -gt 3 ] || write_place_plant "$n" build:tOne 600\n' "$FX" "$FX" "FX='$FX'; $(declare -f write_place_plant)" > "$FX/on-place"
  out108=$(PATH=$tk_path GOV_LANDING_TICKET_WAIT=20 run_ticket_land b --prepare --slug tTwo); g108="$? $(read_place_lines)"; rm -f "$FX/on-place"
  [[ $g108 == "6 1 build:tOne;2 build:tOne;3 build:tOne;4 build:tTwo;" && $out108 != *"no place kept"* ]] \
    && ok "108 ANP1 M5 a creation that loses to another landing takes the next number, and three in a row cost no place" \
    || bad "108 ANP1 M5 a lost creation overwrote a place, or cost this landing its own: [$g108] $out108"
  # 109 — M5: a remote that refuses to delete a place. The removal of the long-dead place 1 is tried once and costs B
  #       nothing, and B's own place after the take is left with one line that says so.
  remove_place_refs; mkdir -p "$FX/o-nodel"; : > "$FX/refs"
  printf '#!/bin/sh\ncase "$3" in *[!0]*) exit 0 ;; esac\ncase "$1" in refs/gov/landing-place/*) echo "$1" >> "%s/refs"; exit 1 ;; esac\n' "$FX" > "$FX/o-nodel/update"
  chmod +x "$FX/o-nodel/update"; git --git-dir="$FX/o.git" config core.hooksPath "$FX/o-nodel"
  write_ticket_plant build:tOne 3600; write_place_plant 1 build:tOne -1000
  out109=$(GOV_LANDING_TICKET_WAIT=45 run_ticket_land b --prepare --slug tTwo); g109="$? $(read_place_lines) $(grep -c 'main/1$' "$FX/refs")"
  u109=$(git --git-dir="$FX/o.git" log -1 --format=%B refs/gov/landing-place/main/2 | sed -n 's/^until: //p'); [ $((u109 - EPOCHSECONDS)) -gt 800 ] && g109="$g109 fresh"
  git --git-dir="$FX/o.git" update-ref -d refs/gov/landing-ticket/main
  out109b=$(run_ticket_land b --prepare --slug tTwo); g109="$g109 $? $(read_ticket_line | cut -d' ' -f2) $(grep -c 'landing ticket — place 2 not removed: .*; it expires' <<<"$out109b")"
  [[ $g109 == "6 1 build:tOne;2 build:tTwo; 1 fresh 0 build:tTwo 1" && $out109 == *"it keeps place 2."* && $out109 != *"no place kept"* ]] \
    && ok "109 ANP1 M5 a remote that refuses to delete a place costs a landing neither its own place nor the ticket" \
    || bad "109 ANP1 M5 a refused deletion was counted, or passed in silence: [$g109] $out109 | $out109b"
  # 110 — M5: the same remote, and each read fails from B's take to its end. The landing still knows the ticket it wrote,
  #       so its exit drops it with no read.
  git --git-dir="$FX/o.git" update-ref -d refs/gov/landing-ticket/main
  printf 'case "$("%s" --git-dir="%s/o.git" log -1 --format=%%B refs/gov/landing-ticket/main 2>/dev/null)" in *build:tTwo*) exit 1 ;; esac\n' "$_r_git" "$FX" > "$FX/on-ls-remote"
  out110=$(PATH=$tk_path run_ticket_land b --land --slug tTwo); g110="$? [$(read_ticket_line)]"; rm -f "$FX/on-ls-remote"; git --git-dir="$FX/o.git" config --unset core.hooksPath
  [[ $g110 == "0 []" && $out110 == *"landing ticket — taken by build:tTwo"*"place 2 not removed: "*"landed main"*"landing ticket — dropped by build:tTwo"* ]] \
    && ok "110 ANP1 M5 a removal whose second read fails leaves the landing knowing its own ticket, so its exit drops it" \
    || bad "110 ANP1 M5 a failed removal lost the ticket the landing had just written: [$g110] $out110"
  # 111 — L1: the header, the take and --prepare give exit 6 the same meaning.
  c111=$(grep -cE '^(# 6|run_ticket_take\(\).* 6|cmd_prepare\(\).* 6) another landing holds the ticket, or waits ahead for it' "$FX/b/$lander")
  [ "$c111" = 3 ] && ok "111 ANP1 L1 the three statements of exit 6 agree" || bad "111 ANP1 L1 $c111 of 3 statements of exit 6 name the waiter ahead"
  # 112 — round 2 M1: B has place 1 and no fetch of A's place 2 succeeds. The first in line takes the free ticket at
  #       once, with a wait of 0 too, and says nothing of the place behind it.
  ( cd "$FX/b" && git fetch -q && git checkout -q -B two origin/main && git commit -q --allow-empty -m "TOOL-tTwo-16: work" )
  remove_place_refs; write_place_plant 1 build:tTwo 600; write_place_plant 2 build:tOne 600; rm -f "$FX/lost112"
  printf 'case "$*" in *landing-place/main/2*) : > "%s/lost112"; exit 1 ;; esac\n' "$FX" > "$FX/on-fetch"
  out112=$(PATH=$tk_path run_ticket_land b --prepare --slug tTwo); g112="$? $(read_ticket_line | cut -d' ' -f2) $(read_place_lines)"; rm -f "$FX/on-fetch"
  [ -f "$FX/lost112" ] && g112="$g112 fired"
  [[ $g112 == "0 build:tTwo 2 build:tOne; fired" && $out112 != *"could not be read"* ]] \
    && ok "112 ANP1 round 2 M1 a place that cannot be read holds back no landing ahead of it" \
    || bad "112 ANP1 round 2 M1 a place behind this landing held it back from a free ticket: [$g112] $out112"
  # 113 — round 2 M3: B waits behind A's ticket and no fetch of place 1 succeeds. The third read finds the ticket dropped,
  #       and each later read fails. A is gone, so B spends the three polls of the lost place and goes on.
  remove_place_refs; write_ticket_plant build:tOne 3600; write_place_plant 1 build:tThree 600; rm -f "$FX/polls"
  echo 'case "$*" in *landing-place*) exit 1 ;; esac' > "$FX/on-fetch"
  printf 'echo x >> "%s/polls"; n=$(($(wc -l < "%s/polls")))\n[ "$n" -ne 3 ] || "%s" --git-dir="%s/o.git" update-ref -d refs/gov/landing-ticket/main\n[ "$n" -le 3 ] || exit 1\n' "$FX" "$FX" "$_r_git" "$FX" > "$FX/on-ls-remote"
  out113=$(PATH=$tk_path GOV_LANDING_TICKET_WAIT=60 run_ticket_land b --prepare --slug tTwo); g113="$? [$(read_ticket_line)]"; rm -f "$FX/on-fetch" "$FX/on-ls-remote"
  [[ $g113 == "0 []" && $out113 == *"build:tOne holds it until"*"it is free, but place 1 could not be read; waiting up to"*"landing ticket — not taken: origin did not answer the read"*"landing without one"* && $out113 != *"(exit 6)"* ]] \
    && ok "113 ANP1 round 2 M3 a holder that a read saw gone does not come back when the next read fails" \
    || bad "113 ANP1 round 2 M3 failed reads brought back a holder that had dropped its ticket: [$g113] $out113"
  # 114 — round 2 M3: its twin. B, at place 2, has seen place 1 ahead. The second read lists it replaced by an object that
  #       does not come, and each later read fails. Nothing saw that landing go, so B waits for it until the wait is over.
  remove_place_refs; write_place_plant 1 build:tThree 600; rm -f "$FX/polls"
  printf 'case "$*" in *landing-place*) [ "$(wc -l < "%s/polls")" -lt 2 ] || { : > "%s/lost114"; exit 1; } ;; esac\n' "$FX" "$FX" > "$FX/on-fetch"; rm -f "$FX/lost114"
  printf 'echo x >> "%s/polls"; n=$(($(wc -l < "%s/polls")))\n%s\n[ "$n" -ne 2 ] || write_place_plant 1 build:tThree 700\n[ "$n" -le 2 ] || exit 1\n' "$FX" "$FX" "FX='$FX'; $(declare -f write_place_plant)" > "$FX/on-ls-remote"
  out114=$(PATH=$tk_path GOV_LANDING_TICKET_WAIT=20 run_ticket_land b --prepare --slug tTwo); g114="$? [$(read_ticket_line)]"; rm -f "$FX/on-fetch" "$FX/on-ls-remote"
  [ -f "$FX/lost114" ] && g114="$g114 fired"
  [[ $g114 == "6 [] fired" && $out114 == *"this landing waits at place 2"*"build:tThree waits ahead at place 1, live until"*"and the wait of 20s is over"*"The last read failed"* && $out114 != *"could not be read"* ]] \
    && ok "114 ANP1 round 2 M3 a waiter ahead whose place was replaced is still waited for when the next read fails" \
    || bad "114 ANP1 round 2 M3 a waiter ahead was forgotten though no read saw it gone: [$g114] $out114"
  # 115 — round 2 M4: the ticket is free, no fetch of place 1 succeeds and each read after the first fails. The failed reads
  #       are the three polls of the lost place, so the fifth read ends the wait. The kill makes a lost bound a red.
  remove_place_refs; write_place_plant 1 build:tOne 600; rm -f "$FX/polls"
  echo 'case "$*" in *landing-place*) exit 1 ;; esac' > "$FX/on-fetch"
  printf 'echo x >> "%s/polls"; [ "$(wc -l < "%s/polls")" -eq 1 ] || exit 1\n' "$FX" "$FX" > "$FX/on-ls-remote"
  out115=$(cd "$FX/b" && PATH=$tk_path GOV_LANDING_TICKET_WAIT=600 timeout -s KILL 180 bash "$lander" --prepare --slug tTwo 2>&1); g115="$? [$(read_ticket_line)] $(($(wc -l < "$FX/polls")))"
  rm -f "$FX/on-fetch" "$FX/on-ls-remote"
  [[ $g115 == "0 [] 5" && $out115 == *"landing ticket — not taken: origin did not answer the read"*"landing without one"* ]] \
    && ok "115 ANP1 round 2 M4 reads that go on failing after a lost place end the wait after three polls" \
    || bad "115 ANP1 round 2 M4 failed reads held an open turn past its three polls: [$g115] $(tail -c 2000 <<<"$out115")"
fi
# 92-97 — DEPL-dShippedRelease-12: THE LANDING QUEUE AND THE FENCED TURN. Each row is one plant of the loop kit's
#      `deploy_items.py --fixture`, which runs THIS lander in two clones of one bare remote and checks what the
#      remote then holds: 92 (AC5) a second clone landing inside the first's push; 93 (AC6) landings refused at the
#      carry check, raced and ungated through `deploy_items.py land`, and an INT inside a push; 94 (AC7) the ticket
#      passed to another build inside the hook of a fenced push; 95 and 96 (AC8) leases off, and no loop kit beside
#      the lander; 97 (S6) a queue whose head is another build, exit 5, the ticket given back.
#      Staged: 92 the live rule of `run_ticket_take` always false, so two landings hold one turn; 93 the `--release`
#      taken out of `run_deploy_land`; 94 the ticket's lease and refspec taken out of `write_effect_push`; 95 and 96
#      the `no landing turn` line taken out; 97 TICKET_DROP not set on the queue's exit 3.
# 98 — DEPL-dShippedRelease-72: ONLY AN ADMISSION EXIT 0 LANDS. The plant stubs `deploy_items.py` beside the lander to
#      exit 1, 2, 7, 4 and 3 under `--land` and the attended landing, each stopping with nothing pushed and its class
#      recorded, then 0, which lands. Staged: every exit but 3 read as `no landing turn`, exit 5 on 3 alone.
# 99 and 100 — DEPL-dShippedRelease-72's fix pass. 99: where no launcher the lander tries runs, both landings stop with
#      exit 1, `admission-error`, nothing pushed. Staged: that stop read as `no landing turn`. 100 (DEPL-dShippedRelease-150):
#      an attended landing over a default green bar records `landed-gated` with its run id, a commit made on the
#      branch inside the push included. Staged: LAND_TRIED, then LAND_SHA, not set around the attended push.
# 101 to 103 — DEPL-dShippedRelease-93: A LANDED BUILD LEAVES THE QUEUE FROM THE LANDER, two cases of the loop kit's
#      `deploy_fixture.py`. 101 (AC1): a landing typed by hand, its tree none that was queued, writes the exit row and the
#      build behind is admitted. 102 (AC3): the verb failing moves neither the landing nor the exit, and a re-run writes
#      the row. Staged: `write_queue_leave` out of the EXIT trap; its failure exiting 1. 103 (DEPL-dShippedRelease-151):
#      the remote gone inside the push reads `unreachable`. Staged: LAND_LOST not set after the attended push.
# 104 — DEPL-dShippedRelease-68 and DEPL-dShippedRelease-94: THE FENCE IS PASSED ONLY FOR A LANDED BUILD'S RECORDS.
#      `--land --records-after-close` over a prepared merge: no lease and a live one of a build whose landing deferred
#      nothing, a lease not read, an answer the lander does not know, one handed over at the first ask and this session's at
#      the second, a product file in the range under a released lease (DEPL-dShippedRelease-94 AC3) and no loop kit each exit
#      1 with the remote's tip unmoved, and a call of another shape exits 2, each line asserted whole. Staged: the records
#      test cut out, so the product file lands.
# 125 — DEPL-dShippedRelease-106 AC5: A LANDING TYPED BY HAND THAT IS REFUSED LEAVES THE QUEUE. The plant lands by this lander's own
#      `--land --slug`: over an `admit` that exits 2 the class is `admission-error` and the queue gains no commit; over a red bar
#      each tree of the build leaves and the build behind it is admitted. Staged: `refused` taken out of `write_queue_leave`, which
#      reds the second half; LAND_UNASKED not set on an exit of `admit` nobody knows, which reds the first.
# 126 and 127 — THE CLOSING REVIEW OF dShippedRelease, M2 and M7: A LANDING THAT PUSHED NOTHING TAKES NO BUILD OUT OF THE QUEUE THAT IT
#      DOES NOT HOLD. 126: an attended landing from a main equal to the remote's, two builds queued, `--slug` of the second: exit 5, the
#      class `held`, the queue as it was; held by the ticket, exit 6, the same; and admitted, its build keeps its place. 127: `--land` run
#      again on a landed commit still the tip takes out the entry that commit holds, and the next run's stands. The same over a landing of
#      records alone is the loop kit's `deploy_fixture.py --case queue-records-landing`. Staged: the test of the prior tip and the tried
#      push out of `write_landing_outcome`, which reds 126; `nothing-pushed` writing the row `landed`, which reds both.
#      WHAT THIS DOES NOT CHECK: a remote over a network, or two machines whose clocks differ.
_dq_k=$(cd "$HERE" && for d in */; do [ -f "$d/deploy_items.py" ] && { printf '%s' "${d%/}"; break; }; done)
if [ -z "$_dq_k" ] || [ -z "$_fn_k" ] || [ -z "$_py_arms" ] || [ ! -f "$HERE/$_mt_rc/gov_record.py" ] || [ ! -d "$HERE/runtime" ] || [ ! -d "$HERE/policy" ]; then
  skipped=1; echo "  skip — 92-104 no loop, unattended, memory-tree, runtime or policy kit beside this lander, or no python launcher, so the landing-queue arms, 125 to 127 among them, did not run"
else
  for a92 in "92 AC5 two-nodes-one-turn" "93 AC6 turn-released-on-failure" "94 AC7 stale-holder" "95 AC8 no-turn-claims-off" \
             "96 AC8 no-turn-no-kit" "97 S6 class-queue" "98 AC1 AC3 admission-exits" "99 S1 admission-no-python" \
             "100 class-attended" "101 AC1 engine-land-direct" "102 AC3 engine-queue-exit-fails" "103 class-attended-lost" \
             "104 AC2 AC3 records-after-close" "125 AC5 refused-direct" "126 M2 attended-held" "127 M7 landed-again"; do
    u92=DEPL12; [ "${a92%% *}" -lt 98 ] || u92=DEPL72; [ "${a92%% *}" -lt 101 ] || u92=DEPL93; [ "${a92%% *}" -lt 104 ] || u92=DEPL68; [ "${a92%% *}" -lt 125 ] || u92=DEPL106; [ "${a92%% *}" -lt 126 ] || u92=DEPL125
    p92=(deploy_items.py --fixture --plant); case "$a92" in *" engine-"*) p92=(deploy_fixture.py --case) ;; esac
    out92=$("$_py_arms" "$HERE/$_dq_k/${p92[0]}" "${p92[@]:1}" "${a92##* }" 2>&1); rc92=$?
    [ "$rc92" = 0 ] && [[ $out92 == *"deploy: fixture · ${a92##* } · held"* ]] \
      && ok "${a92% *} $u92 the plant ${a92##* } holds" \
      || bad "${a92% *} $u92 the plant ${a92##* } exited $rc92: $(printf '%s\n' "$out92" | grep -E 'MISSED|Error' | tr '\n' ' ')$(printf '%s\n' "$out92" | tail -n 3)"
  done
fi
unset GOV_RUNLOG; export USERNAME="$_fn_u" CLAUDE_CODE_SESSION_ID="$_fn_sid"
[ -z "$_fn_gct" ] || export GOV_GATE_CMD_TEST="$_fn_gct"

# 43 — TOOL-dSettledStage-1 AC2: the prepared merge's fold over a stage line endings left equal to
#      HEAD leaves the merge where it is, and over a real change rewrites it with the same parents.
#      `write_staged_change` and `write_merge_fold` are cut from the lander, as arm 38 cuts its
#      stages, and run on a detached merge in a fresh repository. The dates are pinned years before
#      the fixture, so a rewrite of the merge cannot reproduce its sha in the same second. The real
#      change is the control: a helper that never stages fails it. Red at the base lander 12764ec2,
#      whose fold commits a new merge over HEAD's own tree. The liveness echoes, arm 42's spelling,
#      prove this git builds the shape (TOOL-dSettledStage-4): `eol-empty=1` when staging the
#      line-ending rewrite leaves the stage empty, after which the shape is rebuilt, and `eol-dirty=1`
#      when status names f.txt right before the fold. With no CRLF checkout the arm reds.
out43=$(
  for f in write_staged_change write_merge_fold; do
    eval "$(sed -n "/^$f() {/,/^}/p" "$lander")"
  done
  git init -q "$tmp/fold43" && cd "$tmp/fold43" || exit 1
  git symbolic-ref HEAD refs/heads/main
  printf 'one\ntwo\n' > f.txt; git add f.txt; git commit -q --no-verify -m "f"
  git checkout -q -b side
  printf 'side\n' > g.txt; git add g.txt; git commit -q --no-verify -m "g"
  git checkout -q --detach main
  git merge -q --no-ff --no-verify side -m "merge" || exit 1
  P1=$(git rev-parse HEAD^1) P2=$(git rev-parse HEAD^2) M=$(git rev-parse HEAD)
  export GIT_CONFIG_VALUE_0=true
  rm f.txt; git checkout -q -- f.txt
  printf 'one\ntwo\n' > f.txt
  git add -A 2>/dev/null; git diff --cached --quiet && echo eol-empty=1; git reset -q
  rm f.txt; git checkout -q -- f.txt
  printf 'one\ntwo\n' > f.txt
  export GIT_COMMITTER_DATE='2001-01-01T00:00:00Z' GIT_AUTHOR_DATE='2001-01-01T00:00:00Z'
  [ -n "$(git status --porcelain -- f.txt)" ] && echo eol-dirty=1
  t=$M; write_merge_fold "$P1" "$P2" "msg" 2>/dev/null; echo "eol-rc=$?"
  [ "$(git rev-parse HEAD)" = "$M" ] && echo eol-head=same
  printf 'changed\n' > f.txt
  write_merge_fold "$P1" "$P2" "msg" 2>/dev/null; echo "real-rc=$?"
  [ "$(git rev-parse HEAD)" != "$M" ] && [ "$(git rev-parse HEAD^1)" = "$P1" ] \
    && [ "$(git rev-parse HEAD^2)" = "$P2" ] && [ "$(git show HEAD:f.txt)" = changed ] && echo real-moved=1
)
_l43=0
for w43 in eol-dirty=1 eol-empty=1 eol-rc=0 eol-head=same real-rc=0 real-moved=1; do
  [[ $'\n'$out43$'\n' == *$'\n'"$w43"$'\n'* ]] || _l43=1
done
[ "$_l43" = 0 ] \
  && ok "43 the fold leaves the prepared merge in place over a stage line endings left empty, and rewrites it over a real change" \
  || bad "43 the fold rewrote the merge over an empty stage, or did not fold a real change onto the same parents: $out43"

# 45 — TOOL-dSettledStage-3 AC2: a stage the index lock refuses answers 2, and the fold refuses on it
#      with HEAD left on the merge. `write_staged_change` and `write_merge_fold` are cut from the
#      lander as arm 43 cuts them, and run on arm 43's detached merge with a real change in f.txt and
#      an empty index.lock in the git dir. The liveness echoes prove this git refuses a stage under
#      the lock; the unlocked fold is the control, so a helper answering 2 on every call fails it.
#      Red at the lander of 41e57fca5, whose helper answers 1 and whose fold answers 0 under the lock.
out45=$(
  for f in write_staged_change write_merge_fold; do
    eval "$(sed -n "/^$f() {/,/^}/p" "$lander")"
  done
  git init -q "$tmp/fold45" && cd "$tmp/fold45" || exit 1
  git symbolic-ref HEAD refs/heads/main
  printf 'one\ntwo\n' > f.txt; git add f.txt; git commit -q --no-verify -m "f"
  git checkout -q -b side
  printf 'side\n' > g.txt; git add g.txt; git commit -q --no-verify -m "g"
  git checkout -q --detach main
  git merge -q --no-ff --no-verify side -m "merge" || exit 1
  P1=$(git rev-parse HEAD^1) P2=$(git rev-parse HEAD^2) M=$(git rev-parse HEAD)
  printf 'changed\n' > f.txt
  gd45=$(git rev-parse --git-dir)
  : > "$gd45/index.lock"
  [ -n "$(git status --porcelain -- f.txt)" ] && echo lock-dirty=1
  git add -A 2>/dev/null || echo lock-refuses=1
  write_staged_change 2>/dev/null; echo "stage-rc=$?"
  t=$M; write_merge_fold "$P1" "$P2" "msg" 2>/dev/null; echo "fold-rc=$?"
  [ "$(git rev-parse HEAD)" = "$M" ] && echo head=same
  rm -f "$gd45/index.lock"
  write_merge_fold "$P1" "$P2" "msg" 2>/dev/null; echo "free-rc=$?"
  [ "$(git rev-parse HEAD)" != "$M" ] && [ "$(git rev-parse HEAD^1)" = "$P1" ] \
    && [ "$(git rev-parse HEAD^2)" = "$P2" ] && [ "$(git show HEAD:f.txt)" = changed ] && echo free-moved=1
)
_l45=0
for w45 in lock-dirty=1 lock-refuses=1 stage-rc=2 fold-rc=1 head=same free-rc=0 free-moved=1; do
  [[ $'\n'$out45$'\n' == *$'\n'"$w45"$'\n'* ]] || _l45=1
done
[ "$_l45" = 0 ] \
  && ok "45 a stage the index lock refuses answers 2 and the fold refuses on it with HEAD unmoved, and the unlocked fold folds" \
  || bad "45 a stage the index lock refused read as nothing staged, the fold reported success, or the unlocked control did not fold: $out45"

# 57 — TOOL-aTetheredBrood-5 AC1 AC5 AC6: THE LANDER IS AN OWNER. A fixture holding a conf and a stub
#      `tether.py`, which logs its arguments and prints the inherited chain with one element more, lands
#      from a hooks directory whose pre-push writes the PROCMON_OWNERS it read, and `live` when the pid
#      is the Windows pid of a process running this lander. The landed tip declares the local post-merge
#      bar, a stub that writes its arguments and its chain. The read-only modes register nothing, with
#      `--prepare` the control; a stub that exits 3 lands with one line and the hook's environment as it
#      was; no conf calls the stub not at all. Red with the call taken out, made for `--carry`, given the
#      shell's own pid, or with the lander's chain handed to the post-merge bar.
#      WHAT THIS DOES NOT CHECK: the real kit's record, or a watcher.
if [ -n "$_py_arms" ]; then
  unset PROCMON_OWNERS
  git init -q --bare "$tmp/remote57.git"
  setup_repo "$tmp/work57" origin "$tmp/remote57.git"
  lo_kit="./${KIT_REL}process-monitor"; lo_pm="./${KIT_REL}run-gates"; mkdir -p "$lo_kit" "$lo_pm" "$tmp/lo-hook"
  export LO_LOG="$tmp/lo-log" LO_ENV="$tmp/lo-env" LO_PM="$tmp/lo-pm"
  printf '%s\n' 'import os' \
    'import sys' \
    'argv = sys.argv[1:]' \
    'with open(os.environ["LO_LOG"], "a", encoding="utf-8") as fh:' \
    '    fh.write(" ".join(argv) + "\n")' \
    'fail = os.environ.get("LO_FAIL", "")' \
    'if fail == "hang":' \
    '    import time' \
    '    time.sleep(60)' \
    'if fail in ("shape", "other"):' \
    '    print("x:y" if fail == "shape" else "call:4:5")' \
    '    sys.exit(0)' \
    'if fail:' \
    '    sys.exit(3)' \
    'had = os.environ.get("PROCMON_OWNERS", "")' \
    'print((had + ";" if had else "") + "%s:%s:7" % (argv[argv.index("--launcher") + 1], argv[argv.index("--pid") + 1]))' > "$lo_kit/tether.py"
  cat > "$tmp/lo-hook/pre-push" <<'LOHOOK'
#!/usr/bin/env bash
p=${PROCMON_OWNERS-}; p=${p##*;}; p=${p#*:}; p=${p%%:*}; live=""
[ -d /proc/self ] || live=${p:+live}
for d in /proc/[0-9]*; do
  w=${d#/proc/}; { read -r w <"$d/winpid"; } 2>/dev/null
  [ "$w" = "$p" ] && [[ $(tr '\0' ' ' <"$d/cmdline" 2>/dev/null) == *push-main.sh* ]] && live=live
done
printf '%s %s\n' "${PROCMON_OWNERS-unset}" "$live" > "$LO_ENV"
while read -r _ sha _ _; do printf '%s\tstub\n' "$sha" > "$(git rev-parse --git-dir)/pre-push-allow"; done
LOHOOK
  chmod +x "$tmp/lo-hook/pre-push"; set_trusted_hooks "$tmp/lo-hook"
  printf '#!/usr/bin/env bash\nprintf "%%s|%%s\\n" "$*" "${PROCMON_OWNERS-}" > "$LO_PM.x" && mv "$LO_PM.x" "$LO_PM"\n' > "$lo_pm/post-merge.sh"
  : > .process-monitor.conf; printf 'GATE_POST_MERGE=local\n' > .githooks/gate-env.sh
  git add -A; git commit -q --no-verify -m "a kit, a conf and a declared bar"
  git push -q --no-verify origin main; git -C "$tmp/remote57.git" symbolic-ref HEAD refs/heads/main
  run_lo_land() { # [env assignments] -> lo_out lo_rc lo_n, the stub's calls, and lo_env and lo_bar, what the hook and the bar wrote
    local i; rm -f "$LO_ENV" "$LO_PM"; : > "$LO_LOG"; git commit -q --no-verify --allow-empty -m "lo $RANDOM"
    lo_out=$(env "$@" bash "$lander" 2>&1); lo_rc=$?
    for ((i = 0; i < 40; i++)); do [ -f "$LO_PM" ] && break; sleep 0.25; done
    lo_n=$(grep -c . "$LO_LOG"); lo_env=""; lo_bar=""; { read -r lo_bar <"$LO_PM"; IFS= read -r lo_env <"$LO_ENV"; } 2>/dev/null
  }
  run_lo_land A=1
  lo_re='^push-main:[0-9]+:7 live$'
  [ "$lo_rc" = 0 ] && [[ $lo_env =~ $lo_re ]] && [[ $lo_n == 1 && $(<"$LO_LOG") == register\ --root\ *\ --launcher\ push-main\ --pid\ * && $(<"$LO_LOG") != *--detached* ]] \
    && ok "57 a landing registers the lander once, and the hook inherits a chain of its own Windows pid" \
    || bad "57 rc=$lo_rc the hook read '$lo_env' over $lo_n call(s) '$(<"$LO_LOG")': $lo_out"
  run_lo_land PROCMON_OWNERS=call:4:5
  lo_re="^call:4:5;push-main:[0-9]+:7 live\$"; lo_rb="^$(git rev-parse HEAD) --remote origin --owner [^|]+ [^|]*/tether\.py\|call:4:5\$"
  [[ $lo_env =~ $lo_re && $lo_bar =~ $lo_rb ]] \
    && ok "57 the hook inherits the outer chain and the lander, and the post-merge bar takes --owner and the outer chain alone" \
    || bad "57 the hook read '$lo_env' and the post-merge bar '$lo_bar': $lo_out"
  : > "$LO_LOG"
  bash "$lander" --carry --slug tLo >/dev/null 2>&1; bash "$lander" --prepared --slug tLo >/dev/null 2>&1
  lo_ro=$(grep -c . "$LO_LOG"); git checkout -q -b lo-feat; git commit -q --no-verify --allow-empty -m "TOOL-tFix-57: a unit"
  bash "$lander" --prepare --slug tLo >/dev/null 2>&1; git checkout -q main
  [ "$lo_ro" = 0 ] && [ "$(grep -c . "$LO_LOG")" = 1 ] \
    && ok "57 --carry and --prepared register nothing, and --prepare registers" \
    || bad "57 the read-only modes made $lo_ro call(s), and --prepare brought them to $(grep -c . "$LO_LOG")"
  run_lo_land LO_FAIL=1
  [ "$lo_rc" = 0 ] && [ "$lo_n" = 1 ] && [ "$lo_env" = "unset " ] && [ "$(grep -c 'this push-main is not registered as an owner' <<<"$lo_out")" = 1 ] \
    && ok "57 a registration that exits 3 lands, says so once and leaves the hook's environment as it was" \
    || bad "57 a refused registration: rc=$lo_rc calls=$lo_n hook='$lo_env': $lo_out"
  # TOOL-aTetheredBrood-10 AC4 AC5: an answer of another shape, a valid chain naming no lander, and a
  # hang. The hang's `timeout` is a stub first on PATH that records its bound and runs the real one at
  # 2 s, so the 30 s the shim passes is read without waiting it out; under 50 s is PINNED as a choice,
  # below the stub's 60 s sleep. Red with the shim's test `[ -n "$out" ]`, or `timeout 30` taken out.
  for lo_mode in shape other; do
    run_lo_land LO_FAIL=$lo_mode
    [ "$lo_rc" = 0 ] && [ "$lo_n" = 1 ] && [ "$lo_env" = "unset " ] && [ "$(grep -c 'this push-main is not registered as an owner' <<<"$lo_out")" = 1 ] \
      && ok "57 a registration answering '$lo_mode' lands, says so once and leaves the hook's environment as it was" \
      || bad "57 a registration answering '$lo_mode': rc=$lo_rc calls=$lo_n hook='$lo_env': $lo_out"
  done
  lo_to=$(type -P timeout)
  if [ -n "$lo_to" ]; then
    mkdir -p "$tmp/lo-to"; rm -f "$tmp/lo-bound"
    printf '#!/usr/bin/env bash\nprintf "%%s\\n" "$1" > "%s"\nshift\nexec "%s" 2 "$@"\n' "$tmp/lo-bound" "$lo_to" > "$tmp/lo-to/timeout"
    chmod +x "$tmp/lo-to/timeout"; lo_t0=$SECONDS
    run_lo_land LO_FAIL=hang "PATH=$tmp/lo-to:$PATH"
    lo_took=$((SECONDS - lo_t0)); lo_bound=""; { read -r lo_bound <"$tmp/lo-bound"; } 2>/dev/null
    [ "$lo_bound" = 30 ] && [ "$lo_took" -lt 50 ] && [ "$lo_rc" = 0 ] && [ "$lo_n" = 1 ] && [ "$lo_env" = "unset " ] \
      && [ "$(grep -c 'this push-main is not registered as an owner' <<<"$lo_out")" = 1 ] \
      && ok "57 a registration that hangs is bounded at 30 s, lands in ${lo_took} s and leaves the hook's environment as it was" \
      || bad "57 a hung registration: bound='$lo_bound' took=${lo_took}s rc=$lo_rc calls=$lo_n hook='$lo_env': $lo_out"
  else
    bad "57 no timeout on this host, so a hung registration cannot be bounded"
  fi
  git rm -q .process-monitor.conf; git commit -q --no-verify -m "no conf"; run_lo_land A=1
  [ "$lo_rc" = 0 ] && [ "$lo_n" = 0 ] && [ "$lo_env" = "unset " ] && [[ $lo_out != *process-monitor* && $lo_bar == *" --remote origin|" ]] \
    && ok "57 with no conf the lander calls nothing, says nothing and hands on no --owner" \
    || bad "57 an unadopted repository: rc=$lo_rc calls=$lo_n hook='$lo_env' bar='$lo_bar': $lo_out"
  cd "$SRC" || exit 2
else
  skipped=1; echo "  skip — 57 no usable python, so the lander's registration arms did not run"
fi

# AC14 (TOOL-dWellOiledMachine-10 S14) — a landing under a core.hooksPath that is not the trusted copy is
#      refused, exit 2, naming both paths, and the branch is unmoved; the lander before S14 prepared it.
git init -q --template= --bare "$tmp/remote14.git"
setup_repo "$tmp/work14" origin "$tmp/remote14.git"
git push -q --no-verify origin main
git checkout -q -b feat14 && echo u14 > u14.txt && git add u14.txt && git commit -q -m "TOOL-tFix-14: unit fourteen"
h14=$(git rev-parse HEAD)
git config core.hooksPath .githooks
out14=$(bash "$lander" --prepare --slug tFix 2>&1); rc14=$?
case "$rc14|$(git rev-parse HEAD)|$out14" in
  "2|$h14|"*"'.githooks'"*"/gov/hooks"*) ok "AC14 --prepare under the tracked .githooks exits 2 naming both paths, the branch unmoved" ;;
  *) bad "AC14 expected exit 2 naming .githooks and the trusted copy with HEAD at ${h14:0:8}, got rc $rc14: $out14" ;;
esac
# ...and a clone not yet moved, with no trusted copy at all (§8 F11), is told so in one line and goes on.
rm -rf "$(git rev-parse --path-format=absolute --git-common-dir)/gov/hooks"
out14b=$(bash "$lander" --prepare --slug tFix 2>&1); rc14b=$?
case "$rc14b|$out14b" in
  *"REFUSING — core.hooksPath"*) bad "AC14 a clone with no trusted copy was refused, rc $rc14b: $out14b" ;;
  *"hooks-path — no trusted copy yet · run check-wiring.sh --fix in the primary tree"*) ok "AC14 with no trusted copy the lander prints no trusted copy yet and goes on (rc $rc14b)" ;;
  *) bad "AC14 expected the no trusted copy yet line, got rc $rc14b: $out14b" ;;
esac
cd "$SRC" || exit 2

# 58 — TOOL-dWellOiledMachine-33 AC2: THE LANDER WRITES THE Gov-* TRAILERS from the binding it runs under. Each
#      arm is a clone of this repository at its committed HEAD, pushed to a bare remote as main. Under the
#      owner's session binding, `session_binding.py set <sid> owner yes` with CLAUDE_CODE_SESSION_ID naming it,
#      --prepare's merge carries `Gov-Session: <sid>` and no `Gov-Act:` in its trailer paragraph; the attended
#      landing with a reconcile (the remote moved by a second clone), a mint (a kit file moved), a gov-first step
#      (a planted passing step) and a regeneration (a stale index row) owed writes the same into the reconcile
#      merge's trailer paragraph and into the `Pass: none` paragraph of its `mint:`, `steps:` and `regen:`
#      commits. Run again under an act's pending record, GOV_ACT and the act's committer, each carries
#      `Gov-Act: <act>` too. Staged red against the base lander, which writes `Pass: none` alone and merges
#      with a subject only.
_rt_ck=$(cd "$HERE" && for d in */; do [ -f "$d/commit_keys.py" ] && { printf '%s' "${d%/}"; break; }; done)
read_keys_para() { # a commit -> its last paragraph, its lines joined by '|'
  git log -1 --format=%B "$1" | awk 'BEGIN { RS = "" } { p = $0 } END { print p }' | tr -d '\r' | tr '\n' '|'
}
run_keys_landing() { # remote dir · work dir · act id or "" -> `<site>=<trailer paragraph>`, one line per commit the landing made
  local R c s sid=5b1e0c7d-0000-4000-8000-00000000003a k v
  build_regen_fixture "$1" "$2" || return 1
  export CLAUDE_CODE_SESSION_ID=$sid
  if [ -n "$3" ]; then
    "$_py_arms" -c 'import sys; sys.path.insert(0, sys.argv[1]); import act
a, s = sys.argv[2], sys.argv[3]
act.write_act_pending({"act": a, "item": "item.fx.unit", "work-order": "k", "harness": "claude-code", "session": s,
                       "node": "a", "cause": "item.fx.unit@TOOL-tFix-58#0a1b2c3d", "epoch": "1",
                       "transcript": "claude-code:" + s, "state": "running"}, ".")' "${KIT_REL}$_rt_ck" "$3" "$sid" || return 1
    while IFS='=' read -r k v; do export "$k=${v%$'\r'}"; done < <(bash "${KIT_REL}$_rt_ck/bindings.sh" derive_act_identity "$3")
    export GOV_ACT=$3
  else
    "$_py_arms" "${KIT_REL}$_rt_ck/session_binding.py" set "$sid" owner yes >/dev/null || return 1
  fi
  R=$(git rev-parse HEAD)
  git checkout -q -b feat58
  git commit -q --no-verify --allow-empty -m "TOOL-tFix-58: a branch to land"
  unset GATE_PUSH_BASE; bash "$lander" --prepare --slug tGovKeys >/dev/null 2>&1 || echo "prepare-rc=$?"
  echo "prepared=$(read_keys_para HEAD)"
  git checkout -q main
  write_unit_spec TOOL-tFix-58 || return 1
  printf '# a comment line, push-main.test case 58\n' >> "${KIT_REL}$_mt_rl/extract.py"
  add_planted_step planted-keys pass
  write_stale_index 58 || return 1   # its commit takes the moved kit file and the planted row too
  git clone -q "$1" "$2-o" && git -C "$2-o" -c user.email=t@e -c user.name=t commit -q --no-verify --allow-empty \
    -m "TOOL-tFix-58: the remote moves" && git -C "$2-o" push -q --no-verify origin main || return 1
  bash "$lander" >/dev/null 2>&1 || echo "land-rc=$?"
  for c in $(git log --format=%H "$R..HEAD"); do
    s=$(git log -1 --format=%s "$c")
    case "$s" in
      "Merge origin/main into main (push-main reconcile)") echo "reconcile=$(read_keys_para "$c")" ;;
      mint:*|steps:*|regen:*) echo "${s%%:*}=$(read_keys_para "$c")" ;;
    esac
  done
}
check_keys_landing() { # output · the Gov-* lines every site must hold, '|'-joined -> 0 where every site holds them
  local site line
  case "$1" in *-rc=*) return 1 ;; esac
  for site in prepared reconcile mint steps regen; do
    line=$(printf '%s\n' "$1" | sed -n "s/^$site=//p" | head -n 1)
    case "$site|$line" in
      prepared\|*|reconcile\|*) [ "$line" = "$2|" ] || return 1 ;;
      *) [ "$line" = "Pass: none|$2|" ] || return 1 ;;
    esac
  done
}
if [ -n "$_rt_ck" ] && [ -n "$_mt_gk" ] && [ -n "$_mt_rl" ] && [ -n "$_rg_k" ] && [ -n "$_py_arms" ]; then
  sid58=5b1e0c7d-0000-4000-8000-00000000003a act58=act-0a1b2c3d4e5f
  out58=$(run_keys_landing "$tmp/remote58.git" "$tmp/work58" "")
  check_keys_landing "$out58" "Gov-Session: $sid58" \
    && ok "58 the owner's landing writes Gov-Session and no Gov-Act into the prepared merge, the reconcile merge and the mint, steps and regen commits" \
    || bad "58 a site of the owner's landing lacks its Gov-Session paragraph or carries a Gov-Act: $out58"
  out58b=$(run_keys_landing "$tmp/remote58b.git" "$tmp/work58b" "$act58")
  check_keys_landing "$out58b" "Gov-Act: $act58|Gov-Unit: TOOL-tFix-58|Gov-Item: item.fx.unit@TOOL-tFix-58#0a1b2c3d|Gov-Session: $sid58" \
    && ok "58 an act's landing writes Gov-Act, Gov-Unit, Gov-Item and Gov-Session into every site" \
    || bad "58 a site of the act's landing lacks its Gov-* paragraph: $out58b"
  cd "$SRC" || exit 2
else
  skipped=1; echo "  skip — 58 no runtime kit, govkit deployer, runlog kit, regen.py or python beside this lander, so the Gov-* trailer arms did not run"
fi

# 59 — DEPL-dShippedRelease-27 S4: the lander's `check_squash_landing` alone, cut out of the lander, over a stub in the place of
#      python that answers `policy.py get commits.squash` with SQ_VALUE and `deploy_items.py check-squash` with SQ_LINE and SQ_RC,
#      each message asserted whole. Only `refuse` refuses, and there an answer nobody read refuses too. A real squash through both
#      landings is `deploy_fixture.py --case squash-refuse`. Red with the `refuse` test ahead of the last line taken out.
sq_fn=$(awk '/^check_squash_landing\(\)/,/^}/' "$HERE/push-main.sh")
printf '#!/usr/bin/env bash\ncase "$2" in\n  get) [ -n "$SQ_VALUE" ] && echo "$SQ_VALUE" ;;\n  check-squash) echo "$3 $4 $5 $6" > "$SQ_SEEN"; printf "%%b\\n" "$SQ_LINE"; exit "$SQ_RC" ;;\nesac\n' > "$tmp/sq-py"
chmod +x "$tmp/sq-py"
run_squash_check() { # the kits that resolve · commits.squash's answer · the loop kit's exit · its lines -> the exit, then every line
  ( top=$tmp; export SQ_VALUE=$2 SQ_RC=$3 SQ_LINE=$4 SQ_SEEN="$tmp/sq-seen"
    resolve_lander_kit() { case " $sq_kits " in *" $1 "*) printf '%s\t%s\n' "$tmp/sq-py" "$1" ;; *) echo "no $1 kit"; return 2 ;; esac; }
    sq_kits=$1; eval "$sq_fn"
    check_squash_landing aaa bbb 2>&1; echo "exit $?" )
}
sq_ref="push-main: REFUSING — commits.squash is refuse, and"
while IFS='|' read -r sq_kits sq_val sq_rc sq_line sq_want; do
  sq_got=$(run_squash_check "$sq_kits" "$sq_val" "$sq_rc" "$sq_line")
  printf -v sq_text '%b' "$sq_want"
  [ "$sq_got" = "$sq_text" ] && ok "59 commits.squash '$sq_val', kits '$sq_kits', check-squash exit $sq_rc: ${sq_got##*$'\n'}" \
    || bad "59 commits.squash '$sq_val', kits '$sq_kits', check-squash exit $sq_rc: expected '$sq_want', got '$sq_got'"
done <<SQ
policy loop|re-emit-union|0|a note\nsquash — bbb · lossy · 1 commit(s) · ccc|push-main: squash — bbb · lossy · 1 commit(s) · ccc\nexit 0
policy loop|refuse|1|squash — bbb · refused · 1 commit(s) · ccc|push-main: squash — bbb · refused · 1 commit(s) · ccc\n$sq_ref this landing holds a squash (named above). Land its commits as they were made, or set commits.squash to another value.\nexit 1
policy loop|refuse|0|squash — bbb · none|push-main: squash — bbb · none\nexit 0
policy loop|refuse|1|Traceback: planted|$sq_ref whether this landing holds a squash was not read: deploy_items.py check-squash exited 1: Traceback: planted.\nexit 1
policy|refuse|0||$sq_ref whether this landing holds a squash was not read: no loop kit.\nexit 1
policy loop|accept-loss|2|squash — refused · no range|push-main: the squash check did not run, and commits.squash accept-loss lands either way — deploy_items.py check-squash exited 2: squash — refused · no range.\nexit 0
policy loop||0|squash — bbb · none|push-main: commits.squash reads its catalogue default, re-emit-union: the reader, policy.py get, answered 'nothing'\npush-main: squash — bbb · none\nexit 0
loop|refuse|0|squash — bbb · none|push-main: commits.squash reads its catalogue default, re-emit-union: no policy kit\npush-main: squash — bbb · none\nexit 0
|refuse|0||push-main: commits.squash reads its catalogue default, re-emit-union: no policy kit\npush-main: the squash check did not run, and commits.squash re-emit-union lands either way — no loop kit.\nexit 0
SQ
run_squash_check "policy loop" accept-loss 0 "squash — bbb · none" >/dev/null
[ "$(<"$tmp/sq-seen")" = "aaa bbb --mode accept-loss" ] && ok "59 the loop kit is asked over the range about to be pushed, under the value the lander read" \
  || bad "59 the loop kit was asked: $(<"$tmp/sq-seen")"
[ "$(grep -cE '^ *(\[ -z "\$was" \] \|\| )?check_squash_landing "' "$HERE/push-main.sh")" = 2 ] && ok "59 both landings ask" \
  || bad "59 a landing does not call check_squash_landing"
# 117 to 124 — THE LANDING BRANCH IS ASKED AGAIN AFTER THE FETCH (TOOL-aNamedLanding-1). The lander picks its branch from
#      this clone's copy of the remote's main, and its own fetch can bring in the commit that declares another one. The
#      hook asks after that fetch, so the push would be no landing to it and would land with no bar. RED over a lander
#      that asks once: 117, 119, 120 and 121 land and 118 prepares. 122 and 123 are the controls, green on both: a
#      declaration that has not moved lands, and with none there is one fetch and no line of the check. 124: the first
#      attempt merges, a declaration pushed while its gate runs makes its push lose the race, and the second attempt
#      stops with that merge on the branch. RED over a stop that says nothing was merged, which each row refuses.
build_declared() { # <case> <the branch main declares, or -> -> in the clone, main and land fetched and its pointer on main; dr the remote, dp the person's clone
  dr="$tmp/remote$1.git"; dp="$tmp/person$1"
  git init -q --template= --bare -b main "$dr"; setup_repo "$tmp/work$1" origin "$dr"
  [ "$2" = - ] || { mkdir .governance; echo "$2" > .governance/landing-branch; git add -A; git commit -q -m "names $2"; }
  git branch land; git push -q --no-verify origin main land; git fetch -q origin; git remote set-head origin main
  git clone -q --template= "$dr" "$dp"
}
write_declared() { # <printf format of the file, or empty to remove it> -> the person's commit on the remote's main
  mkdir -p "$dp/.governance"; printf "$1" > "$dp/.governance/landing-branch"; [ -n "$1" ] || rm "$dp/.governance/landing-branch"
  git -C "$dp" add -A; git -C "$dp" commit -q -m "a person's edit"; git -C "$dp" push -q --no-verify origin main
}
run_declared() { # [lander argument…] -> DO DC, its output and exit; DM DL, the remote's main and land; DH, HEAD
  DO=$(unset GOV_DEFAULT_BRANCH; bash "$lander" "$@" 2>&1); DC=$?
  DM=$(git -C "$dr" rev-parse -q --verify refs/heads/main); DL=$(git -C "$dr" rev-parse -q --verify refs/heads/land); DH=$(git rev-parse HEAD)
}
check_declared() { # <case and what it shows> <exit> <text> <main> <land> <HEAD> -> one row over the last run
  case "$DC|$DM|$DL|$DH|$DO" in
    *"Nothing was merged"*) bad "$1: the lander claims that nothing was merged, which it cannot know of an earlier attempt: $DO" ;;
    "$2|$4|$5|$6|"*"$3"*) ok "$1" ;;
    *) bad "$1: expected rc $2, '$3', main ${4:0:8} land ${5:0:8} HEAD ${6:0:8}, got rc $DC main ${DM:0:8} land ${DL:0:8} HEAD ${DH:0:8}: $DO" ;;
  esac
}
for dn in 117 118; do
  build_declared $dn -; dl=$(git rev-parse land); [ $dn = 117 ] || git checkout -q -b run
  git commit -q --allow-empty -m "TOOL-tFix-$dn: work"; dh=$(git rev-parse HEAD)
  write_declared 'land\n'; dm=$(git -C "$dr" rev-parse main)
  case $dn in
    117) run_declared; check_declared "117 a declaration the fetch brings in stops the attended landing before its merge" 2 "origin now names 'land', and this landing was for 'main'" "$dm" "$dl" "$dh" ;;
    *) run_declared --prepare --slug tFix; check_declared "118 the same stops --prepare, the run branch unmoved" 3 "origin now names 'land', and this landing was for 'main'" "$dm" "$dl" "$dh" ;;
  esac
done
for dn in 119 120 121 122; do
  build_declared $dn land; git checkout -q land; dl=$(git rev-parse HEAD)
  git commit -q --allow-empty -m "TOOL-tFix-$dn: work"; dh=$(git rev-parse HEAD)
  case $dn in
    119) write_declared ''; dw="origin now names 'main', and this landing was for 'land'"; dt="a declaration removed on the remote stops a landing on the branch it named" ;;
    120) write_declared 'land\nmain\n'; dw=".governance/landing-branch at refs/remotes/origin/main does not hold one line"; dt="one nobody can follow stops it too, with the ladder's reason" ;;
    121) git -C "$dr" update-ref -d refs/heads/main; dw="'git fetch origin main' failed, so whether land is still the branch builds land on is unknown"; dt="so does a remote that gives this clone no copy of the branch that declares it" ;;
    *) dw="landed land on origin"; dt="one that has not moved lands on the branch it names"; dl=$dh ;;
  esac
  dm=$(git -C "$dr" rev-parse -q --verify refs/heads/main); run_declared
  check_declared "$dn $dt" "$([ $dn = 122 ] && echo 0 || echo 2)" "$dw" "$dm" "$dl" "$dh"
done
build_declared 123 -; dl=$(git rev-parse land); git commit -q --allow-empty -m "TOOL-tFix-123: work"; dh=$(git rev-parse HEAD)
export GIT_TRACE="$tmp/trace123"; run_declared; unset GIT_TRACE
check_declared "123 with no declaration the landing goes through" 0 "landed main on origin" "$dh" "$dl" "$dh"
[ "$(grep -c 'built-in: git fetch' "$tmp/trace123")" = 1 ] && ok "123b ...after one fetch" || bad "123b expected one fetch, got: $(grep 'built-in: git fetch' "$tmp/trace123")"
build_declared 124 -; dl=$(git rev-parse land); git commit -q --allow-empty -m "TOOL-tFix-124: work"; dh=$(git rev-parse HEAD)
git -C "$dp" commit -q --allow-empty -m "a person's work"; git -C "$dp" push -q --no-verify origin main
{ declare -f write_declared; printf 'dp=%q\nwrite_declared "land\\n"\n' "$dp"; } > "$tmp/declare124.sh"
GOV_GATE_CMD="bash $tmp/declare124.sh" run_declared
check_declared "124 a stop on the second attempt says the first one's merge is still on the branch" 2 "Nothing was pushed; any merge an earlier attempt of this run made is still on the checked-out branch" "$(git -C "$dp" rev-parse HEAD)" "$dl" "$(git rev-list --merges -1 "$dh..HEAD")"
cd "$SRC" || exit 2

# THE FLOOR (TOOL-dPlacedRequest-98), compared only where no dependency skip fired: an adopter whose
# install lacks a sibling kit runs fewer rows on a healthy lander, and takes its verdict from `fail`.
if [ "$skipped" = 0 ]; then
  [ "$n" -ge "$FLOOR_ASSERTIONS" ] || bad "the suite ran $n assertions, below its floor of $FLOOR_ASSERTIONS with every block running, so a block's arms stopped running"
else
  echo "push-main.test: floor not compared — a dependency skip fired"
fi
[ "$fail" = 0 ] && echo "PASS ($n assertions)"
[ "$fail" = 0 ] && { echo "push-main.test: all cases ok"; exit 0; } || { echo "push-main.test: FAILURES"; exit 1; }
