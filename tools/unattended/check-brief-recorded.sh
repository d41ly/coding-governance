#!/usr/bin/env bash
# check-brief-recorded.sh - the merge-bar leg that refuses a CLOSED unit whose build commit records
# no brief. TOOL-aHoistedPass-7. Contract: memory/guides/UNATTENDED-PROTOCOL.md. Project layer:
# .unattended.conf.
#
#   bash <prefix>/unattended/check-brief-recorded.sh
#
# Exit 0 = clean. Exit 1 = a violation. Exit 2 = misconfigured.
#
# WHAT THIS CHECKS, in one sentence: for every unit a build README carries as CLOSED after the
# declared cutoff and BUILT WHILE A RUN WAS LIVE, the commit that BUILT that unit carries a
# `brief · item <id>` row in the run-state file whose twelve-hex hash still joins to a tracked file
# at that same commit, or history holds a row that answers for it.
#
# HISTORY ANSWERS A VIOLATION BEFORE THE EXCEPTION LIST DOES (TOOL-aPunctualBrief-3). Every violation goes to
# one `settle` call of `brief_row.py`, whose header is its contract, and two kinds of unit leave there:
#   - LATE. The unit's newest row stamped at or before the build commit, in the record at HEAD or a
#     retired one, joins at that commit: written in time and committed afterwards. They are named on one line.
#   - MISREAD. The pick was a records commit, with no `Pass:` value and nothing written outside the memory
#     root, and the unit is good at the first later commit that carries its `Pass:` trailer.
# Both are counted on the summary line. A settled unit the list still names is a STALE ROW and reds, and the
# message says to delete it. The answer is read from HEAD on each run and never stored, because a later
# commit can add the late row. A call that fails, or leaves a violation out, is exit 2.
#
# WHY THE BUILD COMMIT AND NOT ITS FIRST PARENT, which is where the sibling `pass-order` leg anchors.
# `--brief` STAGES its row rather than committing it, so the row lands in the same commit as the
# pass. MEASURED 2026-09-04 at `c4fcf5ad` over the three tracked builds that carried brief rows:
# twenty-six units carried a row at their build commit and exactly ONE of those also carried one at
# the first parent, so a first-parent anchor redded 25 of 26 CONFORMING units - including
# `TOOL-dBriefedPass-2`, the unit that built the verb. That is a dated snapshot of a population that
# GROWS, which is why it is stated here, once, with its commit, and nowhere else.
#
# THE TWO LEGS ARE JOINTLY SATISFIABLE, which a reader meeting them together will want to know before
# concluding otherwise: `pass-order` wants a conforming spec at the build commit's PARENT and this one
# wants a brief row AT the build commit, and one conforming pass satisfies both by writing the spec in
# an earlier commit and the brief row alongside the code. Two guards asking one question two ways is a
# recorded class in this tree; these ask two questions.
#
# ONLY A UNIT BUILT DURING A RUN IS GRADED, by the owner's ruling of 2026-09-13, recorded in build
# `dPolishedVitrine`. A brief is what a run hands the agent that builds a unit, so a unit built after
# its build's run had already finished was built outside any run and was owed none. The first
# adopter to meet this built a unit by hand the day after its run landed, and this leg redded it for
# a row no run was there to write.
#
# THE PREDICATE IS THE PHASE OF THE RUN-STATE FILE AT THE BUILD COMMIT, the commit this leg already
# reads the brief row from. That file names the record that was live, or had last finished, at that
# commit: `--preflight` retires a finished record by renaming it and scaffolds the next run's record
# in the SAME commit, so the path never names a stale run. A phase in the driver's PHASES_TERMINAL
# means the run had finished; anything else, an absent file or phase included, is graded exactly as it
# was before this unit. The terminal set is READ from the driver and spelled nowhere in this file.
#
# THE BOUNDARY IS THE COMMIT THAT WRITES THE TERMINAL PHASE. A unit whose code rides in that commit is
# outside the run, because `--landed`'s witness is a commit already on the remote and so the code in
# the commit recording it is not in what landed. The last live phase, LANDING, is still graded.
#
# A WRONGLY PICKED BUILD COMMIT MAY NOT BUY A SKIP. `build_commit` returns the EARLIEST in-range commit
# that names the id and touches a path outside the record surface, and a hand commit made between two
# runs qualifies. At that commit the record still reads the first run's terminal phase, and the second
# run's preflight retires the record only afterwards, so HEAD still bears the claim out. Round 3 of the
# closing review of build `dPolishedVitrine` reproduced a unit built during the second, live run being
# skipped exactly that way. So before a skip is honoured, every later commit that the same predicate
# accepts for the id is asked the same phase question, and the first one made while a run was live is
# where the unit is graded, announced by id with both commits and counted. This fails CLOSED: a later
# commit that names the id while a run is live grades the unit even if it only touched a file the conf
# forgot to exclude. The library is not changed, so `pass-order` keeps the pick it always had.
#
# THE CLAIM MUST STILL STAND AT HEAD, because the run authors the phase it commits. A record reading
# LANDED at one commit and BUILDING at the next would otherwise buy a unit out of this leg with two
# hand edits that leave nothing at HEAD. So the skip is honoured only while HEAD carries a record
# making the SAME claim - its base, phase and witness - at the run-state path, or in a retired
# `RUN.<phase>.<8hex>.md` that did not exist yet at the build commit. The absence test is what stops a
# run copying the claim of a record retired BEFORE the unit was built. A claim HEAD does not bear out
# is ANNOUNCED and the unit is graded as though the run were live.
#
# THE TRIPLE AND NOT THE BYTES. Finished records ARE edited after they finish: a kit migration added a
# halt code to six aborted records, two of them already retired, and a later merge fix did the same to
# a seventh. None of those edits moved the triple. MEASURED 2026-09-13 at `f1e58789` over every build
# with a pinned BASE, cutoff ignored: 25 units were built under a finished record, HEAD bears out all
# 25, and a byte comparison would have borne out 8. No unit in that tree needs the retired-record half,
# which is why a staged arm carries it. A dated snapshot of a population that grows.
#
# REACHABILITY FROM THE TERMINAL WITNESS WAS THE REJECTED PREDICATE. It needs the phase at the build
# commit anyway, to know which record's witness to read; it has no answer for an aborted run whose
# witness is not a sha, which the protocol permits; and against the two-edit forgery it adds nothing,
# because the witness at the build commit is written in the same edit as the phase.
#
# WHAT THIS DOES NOT CHECK, stated in the header because a structural check reads as a semantic one
# to everybody who did not write it:
#   - WHETHER THE BRIEF SAID ANYTHING. This leg reads a path and a hash. Whether the prose was useful,
#     accurate or even about this unit is outside it.
#   - WHETHER THE BRIEF PRECEDED THE CODE. It cannot: both land in one commit, and recovering the
#     order needs `--brief` to commit its own row, which breaks the one-commit-per-pass discipline
#     `stage_or_fail` exists to keep. Rejected in the spec's section 3 and not revisited.
#   - WHETHER A HARNESS PRODUCED THE BRIEF. An agent boundary leaves no artifact inside this repo's
#     reach: `dRetiredFork` ran without the harness and wrote 28 rows byte-identical to a harnessed
#     run's. A term claiming to see the harness would reproduce `passes-harnessed`'s exact failure.
#   - ANYTHING ABOUT a unit that is not CLOSED, a build with no pinned run BASE, or a build opened
#     before the cutoff. Those three are COUNTED on the liveness line, never silently skipped.
#   - WHETHER THE COMMITTED `opened:` OR THE COMMITTED CONF ARE HONEST. Every read below comes from
#     the graded commit, which closes the edit-and-run bypass and NOT the class: the graded run still
#     authors the values it commits, and protocol section 1 cost 2 concedes exactly that.
#   - WHETHER A FINISHED RECORD THAT STANDS AT HEAD IS HONEST. The skip above trusts a terminal claim
#     HEAD still carries. A run that forges one AND keeps it, or commits a retired record to carry it,
#     leaves that record at HEAD, where the kit gate grades it - check 15 judges a LANDED witness. This
#     leg buys the trace, not the verdict.
#   - in RANGE mode, a unit whose build commit is already on the tip the remote advertises
#     (TOOL-dUnstuckLanding-17). It was graded when it landed, and WHOLE mode, which remote CI runs
#     after every landing because its HEAD is the tip, still grades it. The summary names the mode.
#   - A UNIT WITH AN EARLIER COMMIT NAMING IT, behind the run's base, is NOT GRADED even if its
#     real build is in the run (TOOL-aRepatriatedFork-56). Its line names both commits.
#   - WHETHER A ROW'S STAMP IS TRUE. The run writes its own record, so a row typed afterwards with an
#     earlier stamp settles its unit, and the diff that added it is the trace.
#   - WHETHER A WAIVER ROW WAS DESERVED. The registry below grades only that each waived unit is
#     still a violation (a stale row REDS), never why the waiver was granted.
#   - ANYTHING ABOUT A UNIT BUILT AFTER ITS RUN FINISHED. It is announced by id and reason and graded by
#     nothing here. Whether its spec came first is still `pass-order`'s, which grades it unchanged.
#   - a unit the history verdict store answers (TOOL-dQuietDisk-3). Its build commit, the run-state
#     records at it and after it, its brief row and its pre-run probe are not re-read: the stored
#     outcome is keyed by every input they read (the id, the folder, the full base, the unit's
#     candidate commits and those the advertised tip excludes, HEAD's claim, the retired records' blobs,
#     the conf values) and by the bytes of this leg, its library, the driver and the trailer reader.
#     `tests.history-verdicts = "regraded"` turns it off and every unit is regraded. RESIDUAL: the walks
#     list commits in committer-date order, so a history whose dates run backwards along ancestry can
#     order two candidates unlike the run that stored them; only candidates sharing a second are kept
#     out of the store.
#
# THE COUNT THAT PROVES TERM 1 RAN IS `graded` MINUS `unbuilt-in-range` MINUS `built after their run
# finished`, not `graded`. `graded` increments before the build-commit selection, exactly as the
# sibling's does, so a unit graded by nothing still counts as graded. That is copied deliberately and
# it is a hole; naming it here is the whole remedy, and the arms assert on the difference. The
# post-run subset joined it rather than moving the increment, which would change what the sibling's
# identically named count means.
set -u
KIT_UNATTENDED_VERSION=1.172 # gov:kit unattended@1.172 — must match unattended.sh; check-kit-versions.sh pairs them

# The dereference pin, identical to this kit's other readers and for the identical reason: a graft
# file rewrites the commit GRAPH, so every ancestry answer below could be honest about a sha and
# wrong about what that sha means.
export GIT_GRAFT_FILE=/dev/null
# EVERY SHA DEREFERENCE BELOW GOES THROUGH `GIT`, the library's pinned wrapper, never bare `git`.
# A `git replace` ref rewrites what a sha MEANS for every read, so this leg could resolve an honest
# commit and grade forged bytes - and it grades a blob id against a twelve-hex prefix, which is
# exactly the kind of answer a substituted object would flip. The kit's own check 28c enforces it,
# and this script joins that population by being a non-test `*.sh` in this directory.

_LIB_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
[ -f "$_LIB_DIR/lib-unattended.sh" ] || {
  echo "brief-recorded: the kit library is missing beside this script, so the build-commit predicate it shares with the sibling leg is unavailable and no answer here would be trustworthy: $_LIB_DIR/lib-unattended.sh" >&2
  exit 2
}
# shellcheck source=lib-unattended.sh
. "$_LIB_DIR/lib-unattended.sh"
# The python launcher, INLINED byte-identically from the canonical copy named on its marker line
# (this kit is copy-installed and has no shared lib to source). `resolve_violations` below spawns one for the
# violations of a run that has any. The library's `read_attribution_tokens` spawns one in every run: it runs
# the kit's one trailer reader with it (TOOL-dDeclaredLoop-23 S5) and refuses by name, status 2, where no
# launcher resolves, since an empty answer would read every unit as unbuilt.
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

case "${1:-}" in "") ;; *) echo "brief-recorded: unknown argument: $1" >&2; exit 2 ;; esac

ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || { echo "brief-recorded: not a git repo"; exit 2; }
cd "$ROOT" || exit 2
HERE="$(cd "$(dirname "$0")" && pwd)"
DRIVER="$HERE/unattended.sh"
CONF="$ROOT/.unattended.conf"

[ -f "$CONF" ] || { echo "brief-recorded: no .unattended.conf at the repo root, and every value this leg needs is a declaration"; exit 2; }
[ -f "$HERE/brief_row.py" ] || { echo "brief-recorded: no brief_row.py beside this script, and it is what says whether history settles a violation, so none could be told from one that stands: $HERE/brief_row.py"; exit 2; }
[ -f "$DRIVER" ] || { echo "brief-recorded: no driver beside this script, and the row grammar this leg matches is written by exactly one function in that file, so there would be nothing to assert the grammar against"; exit 2; }

MEMORY_ROOT=""; BRIEF_RECORDED_CUTOFF=""; GENERATED_INDEXES=""; SHARED_RECORDS=""; PASS_ORDER_PREANCHOR_CAP=""
# ---- THE CONF IS IMPORTED, NEVER SOURCED INTO THIS SHELL, and this block is `check-pass-order.sh`'s
# ---- rather than a third hand-written reader. `$CONF` is a TRACKED file the graded run commits, so
# ---- sourcing it here executes it. Both siblings hardened this one recorded incident at a time: an
# ---- appended `exit 0` gives rc 0 with zero bytes of output, byte-indistinguishable from a clean
# ---- tree, and `trap 'exit 0' EXIT` is worse - the leg PRINTS its own FAILED line and still exits 0.
# ---- The conf loads AFTER the library here, so it could also redefine the pinned `GIT` wrapper this
# ---- file's header spends six lines insisting on.
# ----
# ---- PROTOCOL section 1 cost 2 concedes that a leg reading this conf reads its subject's ANSWER. It
# ---- does not concede code execution that suppresses the leg's own return code and output.
# ----
# ---- So nothing from that file executes in this shell. It is sourced inside a SUBSHELL and the
# ---- declared keys come back as a NUL-delimited name/value stream terminated by a sentinel; a trap,
# ---- a redefined function or an `exit` cannot cross that boundary, and the worst a hostile conf can
# ---- do is fail to deliver the sentinel, which is a refusal.
_conf_names=$(sed -n 's/^[[:space:]]*\(export[[:space:]][[:space:]]*\)\{0,1\}\([A-Z][A-Z0-9_]*\)=.*/\2/p' "$CONF" | sort -u)
_conf_ok=0
while IFS= read -r -d '' _ck; do
  IFS= read -r -d '' _cv || break
  case "$_ck" in
    __CONF_IMPORT_OK__) _conf_ok=1 ;;
    # AN ALLOW-LIST, NOT A GLOB, and it is THIS leg's own declared four rather than the sibling's
    # five. The sibling assigns every uppercase key it sees and had to stop: it sets `DRIVER` above
    # its import - the path it eval's a classifier out of - so one tracked conf line
    # `DRIVER="<prefix>/unattended/evil.sh"` made that leg eval an attacker-chosen file and exit 0 with
    # its own FAILED line printed. This leg sets `DRIVER` and `CONF` above its import too. Only the
    # keys declared on the line above are assignable, so the stream cannot reach a name this leg did
    # not ask for.
    MEMORY_ROOT|BRIEF_RECORDED_CUTOFF|GENERATED_INDEXES|SHARED_RECORDS|PASS_ORDER_PREANCHOR_CAP) eval "$_ck=\$_cv" ;;
  esac
done < <( . "$CONF" >/dev/null 2>&1 || exit 9
          for _n in $_conf_names; do eval "_cval=\${$_n:-}"; printf '%s\0%s\0' "$_n" "$_cval"; done
          printf '__CONF_IMPORT_OK__\0\0' )
# THE SENTINEL IS THE WHOLE VERDICT. `|| exit 9` catches a parse error and a `return 0`, both of
# which abort the file and RETURN rather than ending the subshell; its absence catches the `exit` and
# `set -u` shapes, which end the subshell before the sentinel is written.
if [ "$_conf_ok" != 1 ]; then
  echo "brief-recorded: the project conf does not source cleanly, so this leg cannot read a declared value - and sourcing it in this shell would let that file end or take over the leg rather than be graded by it: $CONF"
  exit 2
fi
MEMORY_ROOT="${MEMORY_ROOT:-memory}"
# THE EFFECTIVE GENERATED OUTPUTS - TOOL-aWindowedPass-4: the kits' `[[generated]]` rows, then the
# conf's additions, through the ONE resolver every reader of this key calls.
GENERATED_INDEXES=$(resolve_generated_indexes "$ROOT" "$GENERATED_INDEXES" "$MEMORY_ROOT")
# THE PRE-ANCHOR CAP is pass-order's key and default, validated as that leg validates it: a value git
# cannot parse would turn the built-before-its-run probe off while reporting nothing.
PREANCHOR_CAP="${PASS_ORDER_PREANCHOR_CAP:-400}"
case "$PREANCHOR_CAP" in
  ''|*[!0-9]*) echo "brief-recorded: PASS_ORDER_PREANCHOR_CAP must be a non-negative integer: $PASS_ORDER_PREANCHOR_CAP"; exit 2 ;;
esac
[ "${#PREANCHOR_CAP}" -le 9 ] && [ "$PREANCHOR_CAP" -le 100000 ] || {
  echo "brief-recorded: PASS_ORDER_PREANCHOR_CAP is out of range (max 100000): $PREANCHOR_CAP"; exit 2; }

# --------------------------------------------------------------------------- THE GRAMMAR PROBE
# A PROBE THAT CANNOT MOVE SAYS SO. The sibling leg's DEAD PROBE guards a classifier it slices out of
# the driver by line span; this leg slices nothing, so that probe has no counterpart here. What it
# has instead is a GRAMMAR coupling, and it is exactly as load-bearing.
#
# The row this leg matches is written by ONE function in ONE file - `verb_brief`, through `park()`,
# whose own header pins the reason field as LINE-FINAL because two other readers depend on it. If the
# driver stops spelling that grammar, every graded unit reds with "no brief row" and the leg reports a
# corpus of false accusations wearing a finding's clothes. Two greps convert all of them into one
# honest refusal.
#
# TWO LITERALS AND NOT ONE, which is a correction to the spec. ` brief · item ` with a LEADING space
# appears in the driver only as an argument to its own `grep -F`, so asserting that alone couples this
# leg to the driver's READER and not to its writer. `brief · item ` glued is `verb_brief`'s own
# spelling of the row it is about to write, and ` · reason ` is `park()`'s line-final reason field -
# the one the hash and the path ride on. Both halves of what this leg parses, and both from the
# writing side.
#
# GRADED BEFORE THE CUTOFF, deliberately: a probe that cannot move must say so whether or not the term
# it guards is switched on, and a blank cutoff below exits 0 with an announcement that would otherwise
# be indistinguishable from a leg whose grammar had rotted away.
if ! grep -qF -- 'brief · item ' "$DRIVER" || ! grep -qF -- ' · reason ' "$DRIVER"; then
  echo "brief-recorded: DEAD PROBE — the driver no longer spells the 'brief · item ' / ' · reason ' row grammar this leg matches, so every unit below would red for a row nothing can write any more, which is a corpus of false accusations rather than a finding: $DRIVER"
  exit 2
fi

# ----------------------------------------------------------------------------- THE TERMINAL SET
# WHICH PHASES MEAN "THIS RUN HAS FINISHED" IS THE DRIVER'S `PHASES_TERMINAL`, and this file does not
# spell it a second time. It is PARSED, never sourced, with the kit gate's grammar for a core
# declaration: the first line that is exactly `PHASES_TERMINAL="…"`, trailing whitespace allowed.
#
# A SET THIS LEG CANNOT READ IS A DEAD PROBE, never an empty set. An empty set grades every unit as
# though every run were still live, which is the verdict this unit exists to correct, delivered
# silently. Checked before the cutoff for the grammar probe's reason.
TERMINAL_PHASES=""
while IFS= read -r _dl || [ -n "$_dl" ]; do
  _dl=${_dl%$'\r'}
  while :; do case "$_dl" in *' '|*$'\t') _dl=${_dl%?} ;; *) break ;; esac; done
  case "$_dl" in
    'PHASES_TERMINAL="'*'"') _dl=${_dl#'PHASES_TERMINAL="'}; TERMINAL_PHASES=${_dl%'"'}; break ;;
  esac
done < "$DRIVER"
_tp_ok=0
for _tp in $TERMINAL_PHASES; do
  case "$_tp" in *[!A-Z]*) _tp_ok=0; break ;; *) _tp_ok=1 ;; esac
done
if [ "$_tp_ok" != 1 ]; then
  echo "brief-recorded: DEAD PROBE — the driver's PHASES_TERMINAL cannot be read as a set of phase tokens, so this leg cannot tell a unit built after its run finished from one built during it, and an empty set would grade them all as though the run were live: [$TERMINAL_PHASES] in $DRIVER"
  exit 2
fi

# ONE AWK PROGRAM READS A RECORD'S CLAIM, so the build commit's record and HEAD's are read the same way.
# The claim is the record's base, phase and witness, one per line and in that order: each value is one
# line of the record, so a newline cannot occur inside one and the joined claim cannot be ambiguous.
# The field grammar is the driver's `fact`: the FIRST line opening with the key and a colon, a trailing
# CR dropped, leading SPACES dropped and nothing else touched - and, since closing review round 2 M1,
# its SCOPE too: only the `## Run facts` section, heading to next `## `, so a `phase: LANDED` above
# the heading is not the claim the driver would read. `sec &&` on each key rule is that scope.
#
# A DOT CLOSES THE CLAIM, and it is load-bearing. Command substitution strips trailing newlines, so
# without a terminator a record carrying a base and nothing else collapses to one line, and the phase
# read below returns the BASE: a record reading `base: LANDED` would be a finished run. The first
# draft had exactly that shape and an arm now pins it.
#
# THE RULES ARE ONE AWK FUNCTION, `CLAIM_FN`, spelled once for the program below, which reads one record,
# and for `UNIT_AWK`, which reads a batch of them.
CLAIM_FN='
  function read_claim(l) {
    sub(/\r$/, "", l)
    if (l ~ /^## /) { sec = (index(l, "## Run facts") == 1); return }
    if (!sec) return
    if (!hb && l ~ /^base:/)         { sub(/^base: */, "", l);    b = l; hb = 1 }
    else if (!hp && l ~ /^phase:/)   { sub(/^phase: */, "", l);   p = l; hp = 1 }
    else if (!hw && l ~ /^witness:/) { sub(/^witness: */, "", l); w = l; hw = 1 }
  }'
CLAIM_AWK="$CLAIM_FN"'
  { read_claim($0) }
  END { printf "%s\n%s\n%s\n.", b, p, w }'

# ------------------------------------------------------------------------------------ THE CUTOFF
# DATE-GATED on the build README's `opened:` date, the idiom PASS_ORDER_CUTOFF, SPEC_THIN_CUTOFF,
# UNITS_REGION_CUTOFF, LANDED_ANCHOR_CUTOFF and DISPOSITION_CUTOFF already share. BLANK turns the term
# OFF and the leg ANNOUNCES that rather than passing silently, because a check grading nothing and a
# check finding nothing print the same thing otherwise.
#
# ITS VALUE IS THE LANDING DATE AND THE CONSEQUENCE IS STATED RATHER THAN BURIED: this leg grades ZERO
# units on the day it lands. All three builds carrying brief rows opened on 2026-09-01, -02 and -03,
# and five units among them carry no row at all, so any cutoff old enough to grade the conforming ones
# is old enough to make the leg unlandable, and a per-build cutoff cannot admit one unit without its
# siblings. The evidential weight therefore sits in the staged arms of check-brief-recorded.test.sh,
# observed RED before this landed - not in a waiver registry, because an exemption is not coverage.
if [ -z "$BRIEF_RECORDED_CUTOFF" ]; then
  echo "brief-recorded: the project declares no BRIEF_RECORDED_CUTOFF, so the BRIEF term is OFF and no unit is graded on whether its build commit recorded the brief it was built from"
  exit 0
fi
case "$BRIEF_RECORDED_CUTOFF" in
  [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]) ;;
  *) echo "brief-recorded: BRIEF_RECORDED_CUTOFF is not an ISO date, and a cutoff nothing can compare grades every build or none: $BRIEF_RECORDED_CUTOFF"; exit 2 ;;
esac

# ------------------------------------------------------------------- THE HISTORY VERDICT STORE
# TOOL-dQuietDisk-3 S1. Each CLOSED unit's outcome is a `unit` item in TOOL-dQuietDisk-1's store,
# through the library's bash face, keyed by the working bytes of the four files below; they are named
# relative to the repository root where this kit sits in the graded repository, so every worktree
# shares the items, and absolutely otherwise. The per-build reads go through one `cat-file --batch`
# coprocess, pinned against replace refs as `GIT` is. Any failure here leaves BR_ON at 0, so every
# read misses and the leg grades as it did before the store; nothing about the store is printed, and
# its stderr is dropped. G is HEAD as this run read it, the commit the one write is guarded by.
BR_ON=0; G=""; BR_T=$'\t'; BR_N=$'\n'; BR_M=$'\001'
trap 'remove_bh' EXIT
_br_p=$HERE/
if _br_rel=$(derive_self_rel "$HERE") && [ "$(cd "$ROOT/$_br_rel" 2>/dev/null && pwd)" = "$HERE" ]; then
  _br_p=${_br_rel:+$_br_rel/}
fi
init_hs brief-recorded "$_br_p${0##*/}" "${_br_p}lib-unattended.sh" "${_br_p}unattended.sh" "${_br_p}commit_trailers.py" 2>/dev/null && BR_ON=1
GIT_NO_REPLACE_OBJECTS=1 init_bh 2>/dev/null || :
if [ "$BR_ON" = 1 ] && read_bh_info HEAD && [ "$BH_TYPE" = commit ]; then G=$BH_OID; else BR_ON=0; fi
# THE KEYS' FIELDS ARE TAB-FRAMED, so a value holding a tab, a newline or a backslash is never looked
# up or stored (section 8 F4); these two are the same for every unit.
case "$GENERATED_INDEXES$SHARED_RECORDS" in *[$'\t\n\\']*) BR_ON=0 ;; esac

# ---- THE SUBJECT CACHE, which this leg was built WITHOUT. TOOL-aQuenchedHarness-13.
#
# `build_commit` walks the whole in-range history ONCE PER UNIT, and for every commit it needs that
# commit's subject. Its own header says the cache is not an optimisation a caller may drop, and
# prices the sibling leg at 591 s cached against 3977-5401 s uncached. This leg declared no `_SUBJ`
# at all - `grep -c _SUBJ` returned ZERO - so every unit paid a `git log -1` plus a `tr` on every
# commit in range. Measured at main tip d499258d: 1760 s against a 900 s ceiling, ALREADY RED before
# this build merged anything, and rising with each landed unit.
#
# This is the sibling's block, ported rather than re-derived, INCLUDING its size assertion. That
# assertion is the load-bearing half: a read loop that truncates leaves a cache answering "no such
# commit" for every id, every unit grades unbuilt-in-range, and the leg exits 0 - a silent green of
# exactly the shape this kit refuses. Equality is exact because shas are unique.
declare -A _SUBJ=()
# THE CANDIDATE MAP (TOOL-dQuietDisk-3 S2), filled from the same stream: id-shaped token -> the
# commits carrying it, in stream order, which is what a stored outcome is keyed by. `[A-Z]*-*[0-9]`
# admits every id the CLOSED-row match below can print, and a token a line repeats is kept once.
# `build_commit` reads it under this name and visits only these commits (TOOL-aForeignRunner-3 S1).
declare -A _BC_CANDS=()
while IFS= read -r _cl; do
  _SUBJ[${_cl%% *}]=" ${_cl#* } "
  for _t in ${_cl#* }; do
    case $_t in
      [A-Z]*-*[0-9]) case "${_BC_CANDS[$_t]-}" in *" ${_cl%% *}") ;; *) _BC_CANDS[$_t]+=" ${_cl%% *}" ;; esac ;;
    esac
  done
done < <(read_attribution_tokens HEAD)
_n_hist=$(GIT rev-list --count HEAD 2>/dev/null)
case "$_n_hist" in ''|*[!0-9]*) _n_hist=-1 ;; esac
if [ "${#_SUBJ[@]}" -ne "$_n_hist" ]; then
  echo "brief-recorded: the subject cache holds ${#_SUBJ[@]} commit(s) where history has $_n_hist, so the build-commit walk below would miss commits and report every unit unbuilt-in-range - which is a clean bill this leg has not earned"
  exit 2
fi
# THE WALK MEMO (TOOL-aSparedSpawn-11 S5), the sibling leg's declaration. Every unit id of a build
# walks one range, and HEAD does not move during this check, so `build_commit` answers a repeated
# range from here instead of a fresh `rev-list`. The two calls that share a range run in THIS shell
# and read `_BC_OUT`, because a memo written inside a `$(...)` dies with the subshell.
declare -A _BC_MEMO=()
# THE FILE LISTS of the commits it visits, which `read_commit_paths` fills in one read.
declare -A _BC_FILES=()

graded=0; skipped_cutoff=0; nobase=0; unbuilt=0; postrun=0; unborne=0; regraded=0; prebuilt=0
violations=""; announced=""; inrange_ids=""; not_judged=0; late_n=0; late_ids=""; misread_n=0

# ------------------------------------------------------------------------------- THE RUN'S RANGE
# TOOL-dUnstuckLanding-17 S2/S4, the sibling `pass-order` leg's rule through the same library call. When
# the tip the REMOTE advertises resolves and HEAD carries commits it lacks, every `build_commit` walk
# that takes a RANGE below also takes `^<tip>`, so a unit built on the tip is never graded again and
# lands in `unbuilt-in-range`. The single-commit `<sha>^!` probe is unchanged: it reads a commit the
# ranged search already selected. Otherwise the leg grades the whole history as it always did, and
# the summary line names the mode and why. A tip that does not resolve widens, never narrows.
read_history_range "$DRIVER"
# A RANGE run keys a unit by which of its candidates sit in the advertised tip's history, read once.
declare -A BR_OUT=()
if [ "$BR_ON" = 1 ] && [ "$HR_MODE" = range ]; then
  if _br_l=$(GIT rev-list HEAD "^$HR_TIP" 2>/dev/null); then
    for _c in $_br_l; do BR_OUT[$_c]=1; done
  else
    BR_ON=0
  fi
fi

# ------------------------------------------------------------------------- THE WAIVER REGISTRY
# TOOL-aRepatriatedFork-51. The sibling `pass-order` leg's registry, ported with its two properties
# and its read, because history is append-only: a unit built without a recorded brief, or one this
# leg's shared build-commit pick misreads, cannot be fixed, and without a declared exemption the run
# that carries it can never land. One row per waived unit, `<unit-id><TAB><reason>`.
#   - AN ABSENT FILE WAIVES NOTHING, so the default direction is the one that reds.
#   - A STALE ROW REDS: a waiver naming a unit this leg no longer reports has outlived its reason.
# READ FROM THE GRADED COMMIT, never the working tree, for the sibling's reason: an uncommitted row
# would waive a violation the pushed tree still carries. What this does NOT buy: the graded run can
# commit a row, exactly as it can commit the conf, and nothing here asks whether a waiver was deserved.
# ponytail: the path is fixed; pass-order's declarable-path key is added when an adopter needs one.
WAIVER_FILE="$MEMORY_ROOT/project/brief-recorded-waiver.txt"
waived_ids=""; waived_n=0; waived_seen=""
if GIT cat-file -e "HEAD:$WAIVER_FILE" 2>/dev/null; then
  # Read through the ledger factory (TOOL-dWitnessedBar-16): one `<unit> TAB <count> TAB <sha> TAB <disposition>`
  # row per waived unit, its reason in the conversion record and never on the row.
  waived_ids=$(read_record_keys HEAD "$WAIVER_FILE") || exit 2
  load_slug_class || exit 2   # the id, the slug grammar's (TOOL-dTotalRecall-5 S7)
  waived_ids=$(grep -E "^$UNIT_ID_ERE\$" <<<"$waived_ids" || true)
  waived_ids=$(echo $waived_ids)   # one space-separated line: the membership test needs a space on both sides
fi
# Every violation routes through here, and nothing is decided until the walk has named them all.
declare -a V_ID=() V_MSG=() V_DIR=() V_BASE=() V_C=()
add_violation() { # unit-id · message line · build folder · full base · build commit
  V_ID+=("$1"); V_MSG+=("$2"); V_DIR+=("$3"); V_BASE+=("$4"); V_C+=("$5")
}
# THE VIOLATIONS, ANSWERED IN ONE CALL, and then the exception list for each that stands, so a waived unit is
# counted rather than silently dropped. With no violation nothing starts. An answer that is not one known word
# for each violation, in order, decides nothing and ends the leg.
resolve_violations() { # -> the counters, `announced` and `violations` set; exits 2 where history gave no whole answer
  local _py _in="" _out _l _a _id _good _i=0 _n=${#V_ID[@]} _rc=0 _said=()
  [ "$_n" -gt 0 ] || return 0
  _py=$(resolve_python) || { echo "brief-recorded: no python launcher resolves, so brief_row.py was not asked whether history settles $_n violation(s), and none is judged"; exit 2; }
  for ((_i = 0; _i < _n; _i++)); do _in+="$BR_N${V_ID[_i]}$BR_T${V_DIR[_i]}$BR_T${V_BASE[_i]}$BR_T${V_C[_i]}"; done
  _out=$("$_py" "$HERE/brief_row.py" settle <<<"${_in#?}") || _rc=$?
  [ "$_rc" = 0 ] || { echo "brief-recorded: brief_row.py settle exited $_rc, so whether history settles $_n violation(s) is not known, and none is judged"; exit 2; }
  _i=0; mapfile -t _said <<<"$_out"
  for _l in "${_said[@]}"; do
    _id=${V_ID[_i]-}; _a="$BR_T$_id$BR_T${V_C[_i]-}"; _good=${_l##*"$BR_T"}
    if [ "$_l" = "late$_a" ]; then
      late_n=$((late_n+1)); late_ids+=" $_id"
    elif [ "$_l" = "misread$_a$BR_T$_good" ] && [[ $_good =~ $BR_SHA ]]; then
      misread_n=$((misread_n+1)); BR_SHAS+=" $_good"
      announced="$announced
brief-recorded: GRADED AT ITS PASS COMMIT — $_id: the earliest commit naming it, $BR_M${V_C[_i]}$BR_M, carries no Pass: trailer and wrote only under the memory root; $BR_M$_good$BR_M carries Pass: $_id and a usable row"
    elif [ "$_l" = "stands$_a" ]; then
      case " $waived_ids " in
        *" $_id "*) waived_n=$((waived_n+1)); waived_seen="$waived_seen $_id" ;;
        *) violations="$violations
  ${V_MSG[_i]}" ;;
      esac
    else
      _i=-1; break
    fi
    _i=$((_i+1))
  done
  [ "$_i" = "$_n" ] || { echo "brief-recorded: brief_row.py settle did not answer the $_n violation(s) it was handed, one line for each in their order, so none is judged"; exit 2; }
}

# THE POPULATION COMES FROM THE GRADED COMMIT, selector included. `git ls-files` enumerates the INDEX,
# so one `git rm --cached` of a build README - staged, nothing committed - would drop that whole build
# from grading, and doing it across the tree would silence the leg while it reported a clean bill.
# The sibling met that as a closing-review blocker; this leg is written past it rather than into it.
# ONE `ls-tree -r` LISTS EVERY PATH UNDER THE BUILDS WITH ITS BLOB ID (TOOL-dQuietDisk-3 S3), so each
# build's retired `RUN.<phase>.<8hex>.md` records, shape-checked against the one grammar the driver
# writes, are known in-process with their blobs: the names the finished-run branch below walks, and
# the blobs a unit's key holds. The README paths come from the same listing, split as before.
_br_names=""; declare -A BR_RETN=() BR_RETK=()
while IFS= read -r _l; do
  _p=${_l#*"$BR_T"}
  case "$_p" in
    */README.md) _br_names+="$_p$BR_N"; continue ;;
    */RUN.*.md) ;;
    *) continue ;;
  esac
  _am=${_p##*/}; _am=${_am#RUN.}; _am=${_am%.md}
  case "${_am%.*}" in ''|*[!A-Z]*) continue ;; esac
  case "${_am##*.}" in [0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f]) ;; *) continue ;; esac
  _o=${_l%%"$BR_T"*}
  BR_RETN[${_p%/*}]+=" $_p"; BR_RETK[${_p%/*}]+=" ${_p##*/}:${_o##* }"
done < <(GIT ls-tree -r HEAD -- "$MEMORY_ROOT/builds" 2>/dev/null)

# THE WALK RUNS TWICE (TOOL-dQuietDisk-3 S4). The first pass reads each build's records, counts the
# cutoff and no-base builds, and derives every CLOSED unit's key, so ONE store lookup answers them all;
# the second grades, in the same order, each unit the lookup did not answer. The loop printed nothing
# before the summary, so the split moves no line. `nb` counts the builds the first pass keeps and
# `nu` their units.
nb=0; nu=0; BR_Q=""
declare -a B_DIR=() B_BASE=() B_FULL=() B_HC=() B_IDS=() U_KEY=()
for readme in $_br_names; do
  bdir=${readme%/README.md}
  slug=${bdir##*/}
  # THROUGH THE COPROCESS, once for both `opened:` and the CLOSED ids below; status 2 or 3 (no
  # coprocess, or a blob bash cannot hold) falls back to the one read this was before. The text drops
  # its trailing newlines, as the command substitution it replaces dropped them.
  read_bh_blob "HEAD:$readme"
  case $? in 0) _rd=$BH_TEXT ;; 1) _rd="" ;; *) _rd=$(GIT show "HEAD:$readme" 2>/dev/null) ;; esac
  while [ "${_rd%"$BR_N"}" != "$_rd" ]; do _rd=${_rd%"$BR_N"}; done
  # The first line opening with `opened:`, its leading blanks dropped, read in bash because it is asked
  # of every README. A value ending in a CR takes the pipeline this replaced: `sed` drops that CR on
  # Windows and keeps it elsewhere, and each platform keeps the answer it had.
  opened=""; _t=$BR_N$_rd
  case $_t in *"${BR_N}opened:"*)
    opened=${_t#*"${BR_N}opened:"}; opened=${opened%%"$BR_N"*}; opened=${opened#"${opened%%[![:space:]]*}"}
    case $opened in *$'\r') opened=$(printf '%s\n' "$_rd" | sed -n 's/^opened:[[:space:]]*//p' | head -1) ;; esac ;;
  esac
  case "$opened" in [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]) ;; *) skipped_cutoff=$((skipped_cutoff+1)); continue ;; esac
  # Both values passed an ISO-date shape check, so a bash string compare is their date order and
  # spawns nothing per README (TOOL-aMeasuredDrag-8); a build opened BEFORE the cutoff is skipped.
  if [[ "$opened" < "$BRIEF_RECORDED_CUTOFF" ]]; then
    skipped_cutoff=$((skipped_cutoff+1)); continue
  fi

  # THE RANGE IS THE RUN'S PINNED BASE, and a build without one is COUNTED rather than graded. The
  # sibling leg falls back to the build folder's own first commit; this leg deliberately does not,
  # because the brief row lives in the run-state file and a build with no readable run-state file has
  # no run-state file to carry one. Announcing that population is the whole of the answer: a build
  # that cannot be graded and a build that graded clean must not print the same thing.
  # The run-state file and the base check go through the coprocess too; `_bk` is the base as the
  # item keys spell it, the full commit, and stays empty where the check fell back.
  run="$bdir/RUN.md"
  base=""; _bk=""
  read_bh_blob "HEAD:$run"
  case $? in 0) _runblob=$BH_TEXT ;; 1) _runblob="" ;; *) _runblob=$(GIT show "HEAD:$run" 2>/dev/null || true) ;; esac
  while [ "${_runblob%"$BR_N"}" != "$_runblob" ]; do _runblob=${_runblob%"$BR_N"}; done
  if [ -n "$_runblob" ]; then
    base=$(printf '%s\n' "$_runblob" | extract_run_facts | sed -n 's/^base:[[:space:]]*//p' | head -1)
    case "$base" in
      [0-9a-f][0-9a-f][0-9a-f][0-9a-f]*)
        read_bh_info "$base^{commit}"
        case $? in
          0) _bk=$BH_OID ;;
          1) base="" ;;
          *) GIT cat-file -e "$base^{commit}" 2>/dev/null || base="" ;;
        esac ;;
      *) base="" ;;
    esac
  fi
  if [ -z "$base" ]; then nobase=$((nobase+1)); continue; fi
  # The claim HEAD's own record makes, read once per build from the blob already in hand.
  _head_claim=$(printf '%s\n' "$_runblob" | awk "$CLAIM_AWK")

  # The CLOSED units, from the generated region at the graded commit. A row's id is spelled twice, so
  # `match` takes the first occurrence per row rather than a `grep -o` that would emit each unit twice.
  ids=$(printf '%s\n' "$_rd" | awk -v s="$slug" '
      /<!-- gen:build-units -->/ { inr=1; next }
      /<!-- \/gen:build-units -->/ { inr=0 }
      inr && / CLOSED / { if (match($0, "[A-Z]+-" s "-[0-9]+")) print substr($0, RSTART, RLENGTH) }' | sort -u)

  # THE ITEM KEYS (TOOL-dQuietDisk-3 S4, section 4's key table), each its own line of the one lookup
  # below: the id and folder, the full base, the unit's candidates in stream order, those a RANGE run's
  # advertised tip excludes, HEAD's claim as its three values, the retired records with their blobs,
  # and the conf values every pick reads. A field holding a tab, a newline or a backslash keys nothing.
  _kok=$BR_ON; _hc=""; _ret=""
  [ -n "$_bk" ] || _kok=0
  case "$bdir$_head_claim" in *[$'\t\\']*) _kok=0 ;; esac
  case "$bdir" in *"$BR_N"*) _kok=0 ;; esac
  if [ "$_kok" = 1 ]; then
    _hcr=${_head_claim%.}; _hc=${_hcr%%"$BR_N"*}; _hcr=${_hcr#*"$BR_N"}
    _hc+="$BR_T${_hcr%%"$BR_N"*}"; _hcr=${_hcr#*"$BR_N"}; _hc+="$BR_T${_hcr%%"$BR_N"*}"
    _ret=${BR_RETK[$bdir]-}; _ret=${_ret# }
  fi
  for id in $ids; do
    U_KEY[nu]=""
    if [ "$_kok" = 1 ]; then
      _cs=${_BC_CANDS[$id]-}; _cs=${_cs# }; _ex=""
      if [ "$HR_MODE" = range ]; then
        for _c in $_cs; do [ -n "${BR_OUT[$_c]+set}" ] || _ex+=" $_c"; done
        _ex=${_ex# }
      fi
      U_KEY[nu]="unit$BR_T$id$BR_T$bdir$BR_T$_bk$BR_T${_cs:--}$BR_T${_ex:--}$BR_T$_hc$BR_T${_ret:--}"
      U_KEY[nu]+="$BR_T$GENERATED_INDEXES$BR_T$SHARED_RECORDS$BR_T$PREANCHOR_CAP"
      BR_Q+="u$nu$BR_T${U_KEY[nu]}$BR_N"
    fi
    nu=$((nu+1))
  done
  # `settle` is handed the base as a full sha, which a record may abbreviate and a fallback above leaves unread.
  [ -n "$_bk" ] || _bk=$(GIT rev-parse --verify --quiet "$base^{commit}")
  B_DIR[nb]=$bdir; B_BASE[nb]=$base; B_FULL[nb]=$_bk; B_HC[nb]=$_head_claim; B_IDS[nb]=$ids
  nb=$((nb+1))
done

# ONE LOOKUP for every keyed unit, its request through a process substitution so no temp entry is
# made; a store verb that fails reads as all miss.
declare -A BR_HIT=()
if [ "$BR_ON" = 1 ] && [ -n "$BR_Q" ]; then
  if _br_l=$(read_hs_items <(printf '%s' "$BR_Q") 2>/dev/null); then
    while IFS= read -r _l; do
      _lid=${_l%%"$BR_T"*}; _l=${_l#*"$BR_T"}
      [ "${_l%%"$BR_T"*}" != hit ] || BR_HIT[$_lid]=${_l#*"$BR_T"}
    done < <(printf '%s\n' "$_br_l")
  else
    BR_ON=0
  fi
fi

# ------------------------------------------------------------------ THE UNITS NO STORE ANSWERED
# TOOL-aForeignRunner-3 S4. A runner's clone holds no store, so every unit is a miss there, and one read
# per unit put the leg past its ceiling. Every read a miss makes on the common path is asked here for
# all misses at once, and the grading loop below takes each answer kept, by unit number:
#   U_PICK the build commit, set and empty where the range holds none · U_CLAIM the claim of the record
#   at the pick · U_ROW its last brief row, set and empty where it has none · U_BLOB the blob of the path
#   that row names.
# AN ANSWER IS KEPT ONLY WHERE A BATCH GAVE ONE. A batch that fails, that leaves a unit out or is cut
# short sets nothing for that unit, and the loop makes the one read it always made. With no miss,
# nothing below starts a process.
declare -a U_PICK=() U_CLAIM=() U_ROW=() U_BLOB=()

# THE BATCH'S PROGRAM. Each header line is asked for as `<object> <type> <size> <unit number> <id>`, so
# an answer names its own unit, and objects are framed by their size in bytes, which is why it runs under
# `LC_ALL=C` and with `BINMODE=3`: GNU awk on Windows otherwise drops the CR of a CRLF line and the
# count runs into the next object. A unit's six lines are printed only once its object is whole, and the
# last is `e<unit number>`, which the reader waits for: a filter that dies mid-write leaves a line cut
# short, and a row cut in its path or its hash reads as a whole one. An absent object is skipped, and any
# other line where a header is due ends the program. Every printed line opens with a letter, so none is
# empty and the reader can split on newlines.
UNIT_AWK="$CLAIM_FN"'
  !left {
    if ($0 ~ / missing$/) next
    if ($0 !~ /^[0-9a-f]+ [a-z]+ [0-9]+ [0-9]+ [^ ]+$/) exit
    type = $2; left = $3 + 1; k = $4; need = " brief · item " $5 " · reason "; row = ""
    sec = hb = hp = hw = 0; b = p = w = ""
    next
  }
  {
    left -= length($0) + 1
    if (left < 0) exit
    read_claim($0)
    if (index($0, need)) row = $0
    if (!left && type == "blob") printf "u%s\nb%s\np%s\nw%s\nr%s\ne%s\n", k, b, p, w, row, k
  }'

read_unit_batches() { # -> the four arrays above filled for every unit the store did not answer
  local _k=0 _b _i _id _l _p _q="" _c="" _r=""
  local -a _uk=() _ub=() _ui=() _uc=()
  for ((_b = 0; _b < nb; _b++)); do
    for _id in ${B_IDS[_b]}; do
      if [ -z "${BR_HIT[u$_k]+set}" ]; then
        _uk+=("$_k"); _ub+=("$_b"); _ui+=("$_id"); _uc+=(${_BC_CANDS[$_id]-})
      fi
      _k=$((_k+1))
    done
  done
  [ "${#_uk[@]}" -gt 0 ] || return 0
  read_commit_paths "${_uc[@]}"
  for _i in "${!_uk[@]}"; do
    _b=${_ub[_i]}; _k=${_uk[_i]}
    build_commit "${B_BASE[_b]}..HEAD $HR_EXCL" "${_ui[_i]}" "${B_DIR[_b]}" "$GENERATED_INDEXES" "$SHARED_RECORDS" >/dev/null
    U_PICK[_k]=$_BC_OUT
    [ -z "$_BC_OUT" ] || _q+="$_BC_OUT:${B_DIR[_b]}/RUN.md $_k ${_ui[_i]}$BR_N"
  done
  [ -n "$_q" ] || return 0
  # The names go in on stdin, where no shell rewrites `<commit>:<path>`. The last filter is the `grep`
  # the one-unit read passes its row through: on Windows it drops a line's trailing CR and elsewhere it
  # keeps it, so a CRLF record reads the same way from both.
  _l=$(printf '%s' "$_q" | GIT cat-file --batch='%(objectname) %(objecttype) %(objectsize) %(rest)' 2>/dev/null \
    | LC_ALL=C awk -v BINMODE=3 "$UNIT_AWK" | LC_ALL=C grep '^[ubpwre]')
  _q=""; _k=""
  local - IFS=$'\n'; set -f
  for _l in $_l; do
    case $_l in
      u*) _k=${_l#u}; _c="" ;;
      b*) _c=${_l#b} ;;
      p*|w*) _c+=$BR_N${_l#?} ;;
      r*) _r=${_l#r} ;;
      e*)
        # Nothing is set before this line, and its number is held whole against the unit's.
        [ "$_l" = "e$_k" ] || continue
        U_CLAIM[_k]="$_c$BR_N."; U_ROW[_k]=$_r
        # Only a path both readers spell one way is asked for: one holding a blank would be cut by
        # `%(rest)`, and one opening with a dot, ending in a slash or holding a backslash is `ls-tree`'s.
        [ -n "$_r" ] || continue
        _p=${_r#* · reason }; _p=${_p#* }
        case $_p in ''|.*|*/|*[[:space:]\\]*) ;; *) _q+="${U_PICK[_k]}:$_p $_k$BR_N" ;; esac ;;
    esac
  done
  [ -n "$_q" ] || return 0
  for _l in $(printf '%s' "$_q" | GIT cat-file --batch-check='%(rest) %(objecttype) %(objectname)' 2>/dev/null); do
    # A blob's whole object id and nothing else: an answer cut short has fewer digits than the pick.
    [[ $_l =~ ^([0-9]+)\ blob\ ([0-9a-f]+)$ ]] || continue
    _k=${BASH_REMATCH[1]}
    [ "${#BASH_REMATCH[2]}" -ne "${#U_PICK[_k]}" ] || U_BLOB[_k]=${BASH_REMATCH[2]}
  done
}
read_unit_batches

# THE BODY GRAMMAR (section 4), one pattern per form a body may take; a hit matching none regrades.
BR_SHA='^[0-9a-f]{40}([0-9a-f]{24})?$'
BR_RE_LATER='^later ([^ ]+) ([^ ]+) ([A-Z]+) ([A-Z]+|-) (.*)$'
BR_RE_UNBORNE='^unborne ([^ ]+) ([A-Z]+) (.*)$'
BR_RE_POSTRUN='^postrun ([^ ]+) ([A-Z]+) (.*)$'
BR_RE_ONE='^(ok|norow) ([^ ]+)$'
BR_RE_PREBUILT='^prebuilt ([^ ]+) ([^ ]+)$'
BR_RE_LAST='^(badhash|nopath) ([^ ]+) (.*)$'
BR_RE_MOVED='^moved ([^ ]+) ([0-9a-f]{12}) ([^ ]+) (.*)$'
BR_W=""; BR_SHAS=""
nu=0
for ((_b = 0; _b < nb; _b++)); do
  bdir=${B_DIR[_b]}; base=${B_BASE[_b]}; _head_claim=${B_HC[_b]}; run="$bdir/RUN.md"
  for id in ${B_IDS[_b]}; do
    graded=$((graded+1))
    _k=$nu; nu=$((nu+1))
    # S5 - A STORED OUTCOME: the word `_w`, an optional `later` or `unborne` prefix `_pf`, and their
    # cells, read back only in the grammar this leg writes and only where every commit cell is a full
    # sha and a prefix names the build commit its result names. Any other body regrades.
    _pf=""; _w=""; _c0=""; _c=""; _ph=""; _lph=""; _pre=""; _hash=""; _blob=""; _last=""
    if [ -n "${U_KEY[_k]}" ] && [ -n "${BR_HIT[u$_k]+set}" ]; then
      _r=${BR_HIT[u$_k]}; _rc=""
      if [[ $_r =~ $BR_RE_LATER ]]; then
        _pf=later; _c0=${BASH_REMATCH[1]}; _rc=${BASH_REMATCH[2]}; _ph=${BASH_REMATCH[3]}; _lph=${BASH_REMATCH[4]}; _r=${BASH_REMATCH[5]}
      elif [[ $_r =~ $BR_RE_UNBORNE ]]; then
        _pf=unborne; _rc=${BASH_REMATCH[1]}; _ph=${BASH_REMATCH[2]}; _r=${BASH_REMATCH[3]}
      fi
      if [ "$_r" = unbuilt ]; then _w=unbuilt
      elif [[ $_r =~ $BR_RE_POSTRUN ]]; then _w=postrun; _c=${BASH_REMATCH[1]}; _ph=${BASH_REMATCH[2]}; _last=${BASH_REMATCH[3]}
      elif [[ $_r =~ $BR_RE_ONE ]]; then _w=${BASH_REMATCH[1]}; _c=${BASH_REMATCH[2]}
      elif [[ $_r =~ $BR_RE_PREBUILT ]]; then _w=prebuilt; _pre=${BASH_REMATCH[1]}; _c=${BASH_REMATCH[2]}
      elif [[ $_r =~ $BR_RE_LAST ]]; then _w=${BASH_REMATCH[1]}; _c=${BASH_REMATCH[2]}; _last=${BASH_REMATCH[3]}
      elif [[ $_r =~ $BR_RE_MOVED ]]; then _w=moved; _c=${BASH_REMATCH[1]}; _hash=${BASH_REMATCH[2]}; _blob=${BASH_REMATCH[3]}; _last=${BASH_REMATCH[4]}
      fi
      case $_w in
        unbuilt|postrun) [ -z "$_pf" ] || _w="" ;;
        ?*) [ "$_rc" = "${_pf:+$_c}" ] || _w="" ;;
      esac
      for _x in $_c0 $_c $_pre $_blob; do [[ $_x =~ $BR_SHA ]] || _w=""; done
      case "${BR_HIT[u$_k]}" in *[$'\t\\']*) _w="" ;; esac
      [ "$_lph" != - ] || _lph=""
      [ -n "$_w" ] || { _pf=""; _c0=""; _c=""; _ph=""; _lph=""; _pre=""; _hash=""; _blob=""; _last=""; }
    fi
    if [ -z "$_w" ]; then
    # A MISS GRADES AS BEFORE, to an outcome in `_w`, `_pf` and their cells, applied below with a hit's.
    # STEP 1 - the BUILD commit, through the kit library's `build_commit`, which is the sibling leg's
    # own selection rather than a second copy of it. A copy would be two answers to one question, and
    # this half is the one that has already been wrong twice: its exclusion set made a CONFORMING run
    # unlandable, twice over. The default window is the in-range `--reverse` walk. `read_unit_batches`
    # has asked it for every miss already, a stored body that does not parse apart.
    if [ -n "${U_PICK[_k]+set}" ]; then
      build_c=${U_PICK[_k]}
    else
      build_commit "$base..HEAD $HR_EXCL" "$id" "$bdir" "$GENERATED_INDEXES" "$SHARED_RECORDS" >/dev/null
      build_c=$_BC_OUT
    fi
    if [ -z "$build_c" ]; then
      _w=unbuilt
    else

    # TERM 1 - the run-state blob AT THAT COMMIT carries a row for this unit. Matched on the whole
    # field including both separators, which makes the id a whole token by construction: without the
    # trailing ` · reason ` an id is a prefix of nine others every build with ten units will mint.
    # `_kept` says the batch answered for the record at THIS commit; the record is read here otherwise.
    _kept=${U_CLAIM[_k]+set}; _sb=""
    [ -n "$_kept" ] || _sb=$(GIT show "$build_c:$run" 2>/dev/null || true)

    # TERM 0 - WAS A RUN LIVE WHEN THIS UNIT WAS BUILT. The header's section on units built during a
    # run is the argument; this is the mechanism. The phase is one token or it is not terminal, so a
    # value carrying a space cannot match two members of the set at once.
    if [ -n "$_kept" ]; then _claim=${U_CLAIM[_k]}; else _claim=$(printf '%s\n' "$_sb" | awk "$CLAIM_AWK"); fi
    _ph=${_claim#*$'\n'}; _ph=${_ph%%$'\n'*}
    _fin=0
    case "$_ph" in
      ''|*[!A-Z]*) ;;
      *) case " $TERMINAL_PHASES " in *" $_ph "*) _fin=1 ;; esac ;;
    esac
    # THE PICK IS CHECKED BEFORE IT BUYS A SKIP. The header's section on a wrongly picked build commit
    # is the argument. Every later commit that `build_commit`'s own predicate accepts for this id is
    # asked the same phase question, the subject cache filtering first so the predicate runs only on a
    # commit that names the id. The first one made while a run was live is where the unit is graded.
    if [ "$_fin" = 1 ]; then
      _live_c=""; _live_ph=""
      for _lc in $(GIT rev-list --reverse "$build_c..HEAD" 2>/dev/null); do
        case "${_SUBJ[$_lc]-}" in ''|*" $id "*) ;; *) continue ;; esac
        [ -n "$(build_commit "$_lc^!" "$id" "$bdir" "$GENERATED_INDEXES" "$SHARED_RECORDS")" ] || continue
        _lph=$(GIT show "$_lc:$run" 2>/dev/null | awk "$CLAIM_AWK")
        _lph=${_lph#*$'\n'}; _lph=${_lph%%$'\n'*}
        case "$_lph" in ''|*[!A-Z]*) ;; *) case " $TERMINAL_PHASES " in *" $_lph "*) continue ;; esac ;; esac
        _live_c=$_lc; _live_ph=$_lph; break
      done
      _lph=""
      if [ -n "$_live_c" ]; then
        _pf=later; _c0=$build_c; _lph=$_live_ph
        build_c=$_live_c; _kept=""
        _sb=$(GIT show "$build_c:$run" 2>/dev/null || true)
        _fin=0
      fi
    fi
    if [ "$_fin" = 1 ]; then
      # WHO STILL MAKES THIS CLAIM AT HEAD: the run-state file itself, or a retired record that was
      # not yet retired at the build commit. The name was shape-checked against the one grammar the
      # driver writes, `RUN.<phase>.<8hex>.md`, when the builds were listed, and never against its own
      # blob: a migrated retired record keeps its name and changes its bytes, so that equality is
      # already false in this tree.
      _stands=""
      if [ "$_claim" = "$_head_claim" ]; then
        _stands="$run"
      else
        for _ar in ${BR_RETN[$bdir]-}; do
          [ -z "$(GIT ls-tree "$build_c" -- "$_ar" 2>/dev/null)" ] || continue
          [ "$(GIT show "HEAD:$_ar" 2>/dev/null | awk "$CLAIM_AWK")" = "$_claim" ] || continue
          _stands="$_ar"; break
        done
      fi
      if [ -n "$_stands" ]; then
        _w=postrun; _c=$build_c; _last=$_stands
      else
        _pf=unborne
      fi
    fi

    if [ -z "$_w" ]; then
    _c=$build_c
    # The LAST row, for TERM 2 below.
    if [ -n "$_kept" ]; then _row=${U_ROW[_k]}; else _row=$(printf '%s\n' "$_sb" | grep -F " brief · item $id · reason " | tail -1); fi
    if [ -z "$_row" ]; then
      # BUILT BEFORE ITS RUN (TOOL-aRepatriatedFork-56). A unit an earlier run built has its build
      # commit behind the base, so a later repair naming it is the earliest in-range match. Asked
      # through pass-order's own pre-anchor probe, newest first and capped; TRUNCATED answers
      # nothing, and the unit is graded.
      # NO `$HR_EXCL` HERE, in either mode (TOOL-dUnstuckLanding-27 S1). This probe EXEMPTS, it does
      # not detect: it looks BEHIND the base, and everything behind the base is on the advertised tip
      # by construction, so `^<tip>` emptied it in RANGE mode and redded every repair of a unit an
      # earlier landed run built. Narrowing an exemption widens what fails. The in-range walk above
      # keeps the token; pass-order's pre-anchor probe keeps it too, because that one detects.
      build_commit "$base" "$id" "$bdir" "$GENERATED_INDEXES" "$SHARED_RECORDS" "$PREANCHOR_CAP" "" >/dev/null
      _pre=$_BC_OUT
      if [ -n "$_pre" ] && [ "$_pre" != TRUNCATED ]; then _w=prebuilt; else _w=norow; _pre=""; fi
    else
    # TERM 2 - the LAST row wins, and the writer is why it can. A unit can be re-briefed and the
    # corpus does it: three units carry two or three rows each, naming ONE path with different hashes.
    # A universal reading over rows reds all three, because the earlier hashes no longer describe the
    # file; a bare existential lets a stale row satisfy this term forever after an edit. `verb_brief`
    # compares the WHOLE line before writing and returns without writing when it is unchanged, so a
    # new row exists only when the hash CHANGED - which makes the last row the newest hash, which is
    # the file the builder was handed.
    _rest=${_row#* · reason }
    _hash=${_rest%% *}
    _path=${_rest#* }
    # THE HASH IS SHAPE-CHECKED BEFORE IT IS COMPARED, because the comparison below is a PREFIX
    # match and an EMPTY hash is a prefix of every blob in the repository. What stops that today is
    # NOT this leg: `git ls-tree <commit> -- ""` REFUSES an empty pathspec — measured, it prints
    # `fatal: empty string is not a valid pathspec` — so the empty row currently reds one branch
    # further down, on the path rather than on the hash. That is protection this file does not own
    # and did not ask for. Stated rather than claimed: this guard did not close an open green, it
    # moved the refusal onto the term that is actually wrong and off a neighbouring tool's error
    # message. The arm for it in `check-brief-recorded.test.sh` says the same thing.
    case "$_hash" in
      [0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f]) ;;
      *) _w=badhash; _hash=""; _last=$_rest ;;
    esac
    if [ -z "$_w" ]; then
    # `ls-tree` AND NOT `rev-parse <commit>:<path>`: the latter is mangled by POSIX-emulation shells
    # on Windows for a path with a leading dot segment and reports ABSENT rather than failing, which
    # is a wrong verdict wearing a clean one's clothes (memory/gotchas/msys-mangles-rev-colon-dotpath).
    # The batch asks by `<commit>:<path>` on stdin, where no shell reads it, and only a blob is taken
    # from it: anything else it answers is asked of `ls-tree`, which reads some spellings its own way.
    if [ -n "$_kept" ] && [ -n "${U_BLOB[_k]+set}" ]; then
      _blob=${U_BLOB[_k]}
    else
      _blob=$(GIT ls-tree "$build_c" -- "$_path" 2>/dev/null | awk '$2 == "blob" { print $3 }' | head -1)
    fi
    if [ -z "$_blob" ]; then
      _w=nopath; _hash=""; _last=$_path
    else
      case "$_blob" in
        "$_hash"*) _w=ok; _hash=""; _blob="" ;;
        *) _w=moved; _last=$_path ;;
      esac
    fi
    fi
    fi
    fi
    fi
    # S5 - WHAT A MISS STORES: its outcome as a body in section 4's grammar, where the key was derived
    # and every cell is one that grammar admits, so the body escapes to itself and reads back as
    # printed; and only where no two of the unit's candidates share a committer second, read from
    # their commit objects through the coprocess, because the walks' order between two such commits
    # is git's queue order rather than their dates (the header's date-order residual).
    if [ "$BR_ON" = 1 ] && [ -n "${U_KEY[_k]}" ]; then
      _bd=""
      case $_pf in
        later) _bd="later $_c0 $_c $_ph ${_lph:--} " ;;
        unborne) _bd="unborne $_c $_ph " ;;
      esac
      case $_w in
        unbuilt) _bd=unbuilt ;;
        postrun) _bd="postrun $_c $_ph $_last" ;;
        ok|norow) _bd+="$_w $_c" ;;
        prebuilt) _bd+="prebuilt $_pre $_c" ;;
        badhash|nopath) _bd+="$_w $_c $_last" ;;
        moved) _bd+="moved $_c $_hash $_blob $_last" ;;
      esac
      case "$_bd" in *[$'\t\n\\']*) _bd="" ;; esac
      [ -z "$_lph" ] || [[ $_lph =~ ^[A-Z]+$ ]] || _bd=""
      [ -z "$_pf$_ph" ] || [[ $_ph =~ ^[A-Z]+$ ]] || _bd=""
      for _x in $_c0 $_c $_pre $_blob; do [[ $_x =~ $BR_SHA ]] || _bd=""; done
      _cs=${_BC_CANDS[$id]-}
      if [ -n "$_bd" ] && [ "${_cs#* * }" != "$_cs" ]; then
        declare -A _br_ts=()
        for _x in $_cs; do
          read_bh_blob "$_x" && [ "$BH_TYPE" = commit ] || { _bd=""; break; }
          _e=${BH_TEXT#*"$BR_N"committer }
          [ "$_e" != "$BH_TEXT" ] || { _bd=""; break; }
          _e=${_e%%"$BR_N"*}; _e=${_e% *}; _e=${_e##* }
          [[ $_e =~ ^[0-9]+$ ]] && [ -z "${_br_ts[$_e]+set}" ] || { _bd=""; break; }
          _br_ts[$_e]=1
        done
      fi
      [ -z "$_bd" ] || BR_W+="u$_k$BR_T${U_KEY[_k]}$BR_T$_bd$BR_N"
    fi
    fi
    # THE OUTCOME, a hit's or a miss's, applied with the counters, the announced lines and the
    # waiver bookkeeping in today's order. A line names each commit as `BR_M<sha>BR_M`, and one
    # batched read after the walk spells them all (S6).
    [ "$_w" = unbuilt ] || inrange_ids="$inrange_ids $id"
    case $_pf in
      later)
        regraded=$((regraded+1)); BR_SHAS+=" $_c0 $_c"
        announced="$announced
brief-recorded: GRADED AT A LATER COMMIT — $id: the earliest commit naming it, $BR_M$_c0$BR_M, was made while $run read $_ph, but $BR_M$_c$BR_M also names it and touches a path outside the record surface while $run read ${_lph:-no phase}, so the unit was worked on during a live run and is graded there" ;;
      unborne)
        unborne=$((unborne+1)); BR_SHAS+=" $_c"
        announced="$announced
brief-recorded: GRADED ANYWAY — $id was BUILT at $BR_M$_c$BR_M while $run read $_ph, but no record at HEAD still makes that claim, neither $run nor one retired after that commit, so the finished run is not taken on its word" ;;
    esac
    case $_w in
      unbuilt) unbuilt=$((unbuilt+1)) ;;
      postrun)
        postrun=$((postrun+1)); BR_SHAS+=" $_c"
        announced="$announced
brief-recorded: NOT GRADED — $id was BUILT at $BR_M$_c$BR_M while $run read $_ph, so its run had already finished and the unit was built outside any run; $_last still makes that claim at HEAD" ;;
      prebuilt)
        prebuilt=$((prebuilt+1)); BR_SHAS+=" $_pre $_c"
        announced="$announced
brief-recorded: NOT GRADED — $id was built before its run, at $BR_M$_pre$BR_M behind the run's base; $BR_M$_c$BR_M is a later commit naming it" ;;
      norow)
        BR_SHAS+=" $_c"
        add_violation "$id" "$id — BUILT at $BR_M$_c$BR_M with NO brief row in $run at that commit; nothing on disk records what the agent that built it was handed" "$bdir" "${B_FULL[_b]}" "$_c" ;;
      badhash)
        BR_SHAS+=" $_c"
        add_violation "$id" "$id — its brief row at $BR_M$_c$BR_M carries no twelve-hex hash in its reason field, so the join it claims to record cannot be made and a prefix comparison against it would match every blob in the repository: [$_last]" "$bdir" "${B_FULL[_b]}" "$_c" ;;
      nopath)
        BR_SHAS+=" $_c"
        add_violation "$id" "$id — its brief row at $BR_M$_c$BR_M names $_last, which is not a tracked file at that commit, so the row records that a brief existed and joins to nothing" "$bdir" "${B_FULL[_b]}" "$_c" ;;
      moved)
        BR_SHAS+=" $_c"
        add_violation "$id" "$id — its brief row at $BR_M$_c$BR_M carries hash $_hash for $_last, but that path's blob at the same commit is $_blob; the file moved under the row and no re-brief recorded it" "$bdir" "${B_FULL[_b]}" "$_c" ;;
    esac
  done
done

resolve_violations
[ "$late_n" = 0 ] || announced="$announced
brief-recorded: SETTLED BY A LATE ROW — written by the build commit and committed after it:$late_ids"

# S6 - THE SHORT SHAS, all of them by one `log --no-walk=unsorted --format=%h`, its revisions on
# stdin and so in input order and past any argument-length limit, each distinct sha once; never
# stored, because a short sha's length grows with the object count. A batch that does not answer one
# line per sha falls back to one `rev-parse --short` per sha, the read each line made before.
if [ -n "${BR_SHAS// /}" ]; then
  declare -A _br_seen=(); _br_u=(); _br_sh=()
  for _c in $BR_SHAS; do [ -n "${_br_seen[$_c]-}" ] || { _br_seen[$_c]=1; _br_u+=("$_c"); }; done
  mapfile -t _br_sh < <(printf '%s\n' "${_br_u[@]}" | GIT log --no-walk=unsorted --format=%h --stdin 2>/dev/null)
  if [ "${#_br_sh[@]}" -ne "${#_br_u[@]}" ]; then
    _br_sh=(); for _c in "${_br_u[@]}"; do _br_sh+=("$(GIT rev-parse --short "$_c")"); done
  fi
  for _i in "${!_br_u[@]}"; do
    announced=${announced//"$BR_M${_br_u[_i]}$BR_M"/"${_br_sh[_i]%$'\r'}"}
    violations=${violations//"$BR_M${_br_u[_i]}$BR_M"/"${_br_sh[_i]%$'\r'}"}
  done
fi

# S7 - THE ONE WRITE, after the walk and only while HEAD still reads G, so a run whose HEAD moved
# stores nothing: every outcome this run graded that S5 lets it store, and no tip. Its request goes
# through a process substitution, as the lookup's did.
if [ "$BR_ON" = 1 ] && [ -n "$BR_W" ]; then
  _br_l=$(GIT rev-parse HEAD 2>/dev/null)
  [ "${_br_l%$'\r'}" != "$G" ] || write_hs_items <(printf '%s' "$BR_W") >/dev/null 2>&1 || :
fi

# ------------------------------------------------------------------------------- THE LIVENESS LINE
# ONE COUNT PER POPULATION THIS LEG WALKS. Do not write the number of them here: the line is two
# inches below and cannot go stale, and the sibling's comment saying "THREE COUNTS" above a line
# printing four is what taught this file not to.
#
# DO NOT READ A NON-ZERO `unbuilt-in-range` AS BENIGN. It is the ordinary shape for a resumed build,
# and it is ALSO what a widened exclusion set looks like - every commit falls inside the excluded
# surface, no build commit is found, and the leg reports a clean bill with a count a reader has been
# taught to ignore. `graded` minus `unbuilt-in-range` is the count that proves term 1 ran at all.
#
# THE EXCLUSION SET IS PRINTED, and that is not decoration. It is composed from two conf keys the
# GRADED RUN can commit, so widening `GENERATED_INDEXES` turns a real violation green and the only
# other trace is the count above. Naming the set makes a widened one visible in the one line an
# operator actually reads. It does not PREVENT the widening - the conf is inside the run's reach and
# protocol section 1 cost 2 concedes that - so what this buys is a trace, not a guard, and saying
# which is the point.
#
# THE THREE POST-RUN COUNTS ARE SUBSETS OF `graded`, like `unbuilt-in-range`. The first is the population
# this leg does NOT grade, and a skip must announce itself: every such unit also gets its own line below
# naming it, the commit and the phase. The second is graded as though its run were live, and it is
# counted because a terminal claim HEAD does not bear out is either a hand edit or a forgery, and both
# are worth a reader's eye whether or not the unit also carries a brief. The third is graded at a later
# commit than the one `build_commit` picked, and it is counted because each is a pick the library got
# wrong, which the sibling leg still trusts.
# IN RANGE MODE A WAIVER ROW NAMING A UNIT OUTSIDE THE RANGE IS NOT JUDGED, the sibling leg's rule
# (TOOL-dUnstuckLanding-17 rev-2): that unit's build commit is on the advertised tip, so this run never
# graded it and cannot say whether the row still describes a violation. Counted, never silent.
stale=""
for _w in $waived_ids; do
  case " $waived_seen " in *" $_w "*) continue ;; esac
  if [ "$HR_MODE" = range ]; then
    case " $inrange_ids " in *" $_w "*) ;; *) not_judged=$((not_judged+1)); continue ;; esac
  fi
  stale="$stale $_w"
done
echo "brief-recorded: graded $graded closed unit(s) · $skipped_cutoff build(s) skipped by the $BRIEF_RECORDED_CUTOFF cutoff · $nobase build(s) with no pinned run BASE · $unbuilt unit(s) unbuilt-in-range · $postrun unit(s) built after their run finished, not graded · $unborne unit(s) built under a finished claim HEAD does not bear out, graded · $regraded unit(s) whose earliest commit fell after their run finished and a later one inside a live run, graded at the later · $prebuilt unit(s) built before their run, not graded · $late_n unit(s) settled by a late row · $misread_n unit(s) graded at their own pass commit · $HR_FIELD · $not_judged waivers not judged"
echo "brief-recorded: the record surface excluded from build-commit selection was: <build folder> <every build's BACKLOG.md and README.md> $(printf '%s ' $GENERATED_INDEXES $SHARED_RECORDS)"
if [ -n "$announced" ]; then
  printf '%s\n' "${announced#?}"
fi
echo "brief-recorded: $waived_n violation(s) waived by $WAIVER_FILE:${waived_seen:- none}"

rc=0
if [ -n "$violations" ]; then
  echo "brief-recorded FAILED — a CLOSED unit's build commit records no usable brief:$violations"
  rc=1
fi
if [ -n "$stale" ]; then
  echo "brief-recorded FAILED — $WAIVER_FILE waives unit(s) this leg no longer reports as a violation, and a stale exemption widens the surface it was written to narrow:$stale
  delete each named row from $WAIVER_FILE, which is shrink-only, and nothing else is owed"
  rc=1
fi
exit "$rc"
