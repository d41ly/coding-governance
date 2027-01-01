#!/usr/bin/env bash
# check-pass-order.sh - the merge-bar leg that refuses a unit BUILT BEFORE IT WAS SPECCED.
# TOOL-dBriefedPass-3. Contract: memory/guides/UNATTENDED-PROTOCOL.md. Project layer: .unattended.conf.
#
#   bash <prefix>/unattended/check-pass-order.sh
#
# Exit 0 = clean. Exit 1 = a violation. Exit 2 = misconfigured.
#
# WHAT THIS CHECKS, in one sentence: for every unit a build README carries as CLOSED, the commit that
# BUILT that unit had a conforming, non-THIN spec for it at its first parent.
#
# WHY IT IS A HISTORY CHECK AND NOT A STATE CHECK. `--dispatch` refuses a build pass on a MISSING or
# THIN unit at the moment of the act, and on one in any further state the verbs guide's `--dispatch` entry
# lists, and that refusal is bypassable by simply not calling the verb.
# `--close`'s `build-complete` term grades the spec at CLOSE time, by which point a run that built
# first and specced afterwards has a spec that is neither missing nor thin. Only the commit graph
# remembers the ORDER, so only a history check can tell the two apart.
#
# WHAT THIS DOES NOT CHECK, stated in the header because a structural check reads as a semantic one to
# everybody who did not write it:
#   - whether the spec was GOOD, whether it was reviewed, or whether the code followed it.
#     `specs-audited` measures that a pre-code audit left evidence, when the build declared one; this measures ORDER and nothing else.
#   - whether a build pass was DISPATCHED. That is a different join over the same range.
#   - anything about a unit that is not CLOSED. An OPEN unit legitimately has no build commit yet, so
#     grading one would red mid-build on every run including the one that must land it.
#   - in RANGE mode, a unit whose build commit is already on the tip the remote advertises
#     (TOOL-dUnstuckLanding-17). It was graded when it landed, and WHOLE mode, which remote CI runs
#     after every landing because its HEAD is the tip, still grades it. The summary names the mode.
#   - whether the WAIVER REGISTRY's rows deserve their waivers. It grades that each waived unit is
#     still a violation (a stale row REDS) and never why the waiver was granted.
#   - whether a build's COMMITTED `opened:` is honest. EVERY read in this file now comes from the
#     graded commit — the records, the waiver registry, and the SELECTOR that decides which builds
#     are read at all — which closes the edit-and-run bypass and NOT the class: the
#     graded run still authors the value it commits. Narrowing, not removal, and it is said here
#     because a gate's header states what it does not check.
#   - a unit the history verdict store answers (TOOL-dQuietDisk-2). Its build commit, its spec at the
#     parent and its pre-anchor probe are not re-read: the stored outcome is keyed by every input they
#     read (the id, the folder, the base, the range mode and window tip, the conf values, the unit's
#     candidate commits) and by the bytes of this leg, its library, the driver and the trailer
#     reader. `tests.history-verdicts = "regraded"` turns it off and every unit is regraded.
#     RESIDUAL: the walk lists commits in committer-date order, so a history whose dates run
#     backwards along ancestry can order two candidates unlike the run that stored them; only
#     candidates sharing a second are kept out of the store.
#
# TOOL-aStagedLane-1 WIDENED THE POPULATION to builds with no run-state file. The range for those is
# derived from the build FOLDER's own first commit instead of a run's pinned BASE; see THE RANGE
# below. `--preview` grades the live tree and prints violations without setting exit status, which is
# how a candidate predicate gets run over the real tree before it is wired.
set -u
KIT_UNATTENDED_VERSION=1.172 # gov:kit unattended@1.172 — must match unattended.sh; check-kit-versions.sh pairs them

# The dereference pin, identical to this kit's other two readers and for the identical reason: a graft
# file rewrites the commit GRAPH, so every ancestry answer below could be honest about a sha and wrong
# about what that sha means.
export GIT_GRAFT_FILE=/dev/null
# EVERY SHA DEREFERENCE BELOW GOES THROUGH `GIT`, the library's pinned wrapper, never bare `git`.
# A `git replace` ref rewrites what a sha MEANS for every read, so this leg could resolve an honest
# commit and grade forged bytes — and it grades whether a spec existed at a PARENT, which is exactly
# the kind of answer a substituted object would flip. The kit's own check 28 enforces it; the first
# cut of this file used bare `git` at nine sites and the gate named all nine.

_LIB_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
[ -f "$_LIB_DIR/lib-unattended.sh" ] || {
  echo "pass-order: the kit library is missing beside this script, so the predicates it shares with the driver are unavailable and no answer here would be trustworthy: $_LIB_DIR/lib-unattended.sh" >&2
  exit 2
}
# shellcheck source=lib-unattended.sh
. "$_LIB_DIR/lib-unattended.sh"
# The python launcher, INLINED byte-identically from the canonical copy named on its marker line
# (this kit is copy-installed and has no shared lib to source). ONE caller spawns one: the library's
# `read_attribution_tokens`, which runs the kit's one trailer reader with it (TOOL-dDeclaredLoop-23
# S5) and refuses by name, status 2, where no launcher resolves, since an empty answer would read
# every unit as unbuilt.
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

# S2f - `--preview` grades the live tree and prints everything it finds WITHOUT setting exit status.
# The charter's `[class]` practice requires a candidate gate predicate to be run over the real tree before it is
# wired, printing hits AND near-misses; without a mode that does not red, doing so means editing the
# script or reading a failing bar. The blocker this leg's own build met at round 3 - two units
# already on the default branch that the widened predicate reds - was found exactly this way.
PREVIEW=0
case "${1:-}" in --preview) PREVIEW=1 ;; "") ;; *) echo "pass-order: unknown argument: $1" >&2; exit 2 ;; esac

ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || { echo "pass-order: not a git repo"; exit 2; }
cd "$ROOT" || exit 2
HERE="$(cd "$(dirname "$0")" && pwd)"
DRIVER="$HERE/unattended.sh"
CONF="$ROOT/.unattended.conf"

[ -f "$CONF" ] || { echo "pass-order: no .unattended.conf at the repo root, and every value this leg needs is a declaration"; exit 2; }
[ -f "$DRIVER" ] || { echo "pass-order: no driver beside this script, and the classifier below is sliced out of it"; exit 2; }

MEMORY_ROOT=""; PASS_ORDER_CUTOFF=""; GENERATED_INDEXES=""; SHARED_RECORDS=""
PASS_ORDER_PREANCHOR_CAP=""; PASS_ORDER_WAIVER=""
# ---- THE CONF IS IMPORTED, NEVER SOURCED INTO THIS SHELL, and this block is `check-unattended.sh`'s
# ---- verbatim rather than a third hand-written reader. `$CONF` is a TRACKED file the graded run
# ---- commits, so sourcing it here executes it, and both siblings hardened this one recorded
# ---- incident at a time. Reproduced against THIS leg before the fix, on a fixture that reds
# ---- honestly: an appended `exit 0` gave rc 0 with zero bytes of output, byte-indistinguishable
# ---- from a clean tree; `trap 'exit 0' EXIT` was worse — the leg PRINTED its own FAILED line and
# ---- still exited 0. The conf loads AFTER the library here, so it could also redefine the pinned
# ---- `GIT` wrapper this file's header spends nine lines insisting on.
# ----
# ---- PROTOCOL §1 cost 2 concedes that a leg reading this conf reads its subject's ANSWER. It does
# ---- not concede code execution that suppresses the leg's own return code and output.
# ----
# ---- So nothing from that file executes in this shell. It is sourced inside a SUBSHELL and the
# ---- declared keys come back as a NUL-delimited name/value stream terminated by a sentinel; a trap,
# ---- a redefined function or an `exit` cannot cross that boundary, and the worst a hostile conf can
# ---- do is fail to deliver the sentinel, which is a refusal. Only `[A-Z][A-Z0-9_]*` names are
# ---- assignable, so the stream cannot introduce a name this leg does not expect.
_conf_names=$(sed -n 's/^[[:space:]]*\(export[[:space:]][[:space:]]*\)\{0,1\}\([A-Z][A-Z0-9_]*\)=.*/\2/p' "$CONF" | sort -u)
_conf_ok=0
while IFS= read -r -d '' _ck; do
  IFS= read -r -d '' _cv || break
  case "$_ck" in
    __CONF_IMPORT_OK__) _conf_ok=1 ;;
    # AN ALLOW-LIST, NOT A GLOB, and this is where the spliced block had to be adapted rather than
    # copied. `check-unattended.sh` CARRIED the same open glob and had to stop for the same reason:
    # it sets HERE, DRIVER, CONF and SCOPE above its own import, and two exploits were reproduced
    # through exactly that gap before it took a declared key list of its own. Both legs now carry
    # one. The sentence here used to say the glob was safe THERE, which described neither the code
    # nor the risk and is the reasoning that produced the hole. This one sets DRIVER at :51 — the path it
    # eval's the classifier out of — so one tracked conf line `DRIVER="<prefix>/unattended/evil.sh"`
    # made the leg eval an attacker-chosen file and exit 0 with its own FAILED line printed.
    # Reproduced end to end before this line existed. Only the keys this leg DECLARES are assignable,
    # so the stream cannot reach a name the leg did not ask for.
    MEMORY_ROOT|PASS_ORDER_CUTOFF|GENERATED_INDEXES|SHARED_RECORDS|PASS_ORDER_PREANCHOR_CAP|PASS_ORDER_WAIVER) eval "$_ck=\$_cv" ;;
  esac
done < <( . "$CONF" >/dev/null 2>&1 || exit 9
          for _n in $_conf_names; do eval "_cval=\${$_n:-}"; printf '%s\0%s\0' "$_n" "$_cval"; done
          printf '__CONF_IMPORT_OK__\0\0' )
# THE SENTINEL IS THE WHOLE VERDICT. `|| exit 9` catches a parse error and a `return 0`, both of which
# abort the file and RETURN rather than ending the subshell - round 9's high 2, where the probe's
# missing `|| exit 9` let a malformed `if` load only the lines above the break and hand back an empty
# `LANDED_ANCHOR_CUTOFF`, which this leg reads as "grandfather every anchor". Its absence catches the
# `exit` and `set -u` shapes, which end the subshell before the sentinel is written.
if [ "$_conf_ok" != 1 ]; then
  echo "pass-order: the project conf does not source cleanly, so this leg cannot read a declared value - and sourcing it in this shell would let that file end or take over the leg rather than be graded by it: $CONF"
  exit 2
fi
MEMORY_ROOT="${MEMORY_ROOT:-memory}"
# THE EFFECTIVE GENERATED OUTPUTS - TOOL-aWindowedPass-4: the kits' `[[generated]]` rows, then the
# conf's additions, through the ONE resolver every reader of this key calls.
GENERATED_INDEXES=$(resolve_generated_indexes "$ROOT" "$GENERATED_INDEXES" "$MEMORY_ROOT")

# ------------------------------------------------------------------------------- THE CLASSIFIER
# SLICED OUT OF THE DRIVER'S SHIPPED BYTES, never re-implemented. `plan_state` is the M2 classifier
# and a second copy here would be two answers to one question about what THIN means - which is the
# exact class this kit's own marker-contract harness exists to forbid across its two readers.
# The end line is DERIVED from the closing brace, never counted: a magic span over a live function
# silently truncates as the function grows, and a truncated body still defines the function, so the
# liveness probe below would pass while every verdict came back empty.
_ps_start=$(grep -n '^plan_state()' "$DRIVER" | cut -d: -f1)
_ps_end=$(awk -v s="${_ps_start:-0}" 'NR>s && /^}/ {print NR; exit}' "$DRIVER")
if [ -z "$_ps_start" ] || [ -z "$_ps_end" ] || [ "$_ps_end" -le "$_ps_start" ]; then
  echo "pass-order: cannot slice plan_state out of the driver, so every unit below would be graded by nothing: $DRIVER"; exit 2
fi
eval "$(sed -n "${_ps_start},${_ps_end}p" "$DRIVER")"
declare -F plan_state >/dev/null || { echo "pass-order: plan_state did not survive the slice, so this leg would grade nothing and report clean"; exit 2; }
# TOOL-dDerivedDocket-31 S5 - the classifier's second argument, the memory kit's FORK_ITEM_CUTOFF,
# read as TEXT through the library reader the driver uses, never by sourcing that kit's conf. This leg
# acts on MISSING and THIN alone, which the cutoff never changes; it passes it anyway, so the sliced
# classifier grades exactly what the driver grades and a later FORKED branch here cannot inherit a
# silent blank. An unreadable value refuses like every other conf value this leg cannot read.
if ! FORK_CUTOFF=$(read_fork_cutoff "$ROOT/.memory-tree.conf"); then
  echo "pass-order: the memory tree's FORK_ITEM_CUTOFF cannot be read as text, so the sliced classifier would grade section 8 under a cutoff the hygiene gate does not use: $FORK_CUTOFF"
  exit 2
fi
# TOOL-dBoundRoles-11 S3 - the classifier's fourth argument, the fork record's FORK_RECORD_CUTOFF, read by
# the same library reader given the key's name, for the same reason: what the driver grades, this grades.
if ! FORK_RECORD_CUTOFF=$(read_fork_cutoff "$ROOT/.memory-tree.conf" FORK_RECORD_CUTOFF); then
  echo "pass-order: the memory tree's FORK_RECORD_CUTOFF cannot be read as text, so the sliced classifier would grade section 8's fork records under a cutoff the hygiene gate does not use: $FORK_RECORD_CUTOFF"
  exit 2
fi

# ------------------------------------------------------------------------------- THE LIVENESS PROBE
# A PROBE THAT CANNOT MOVE SAYS SO. The classifier must return a real token on a real spec before a
# single verdict is trusted; without this the whole leg reports a clean bill when the slice breaks,
# which is indistinguishable from a clean run and is how a green bar stops meaning anything.
# FROM THE GRADED COMMIT, like every other read in this file. `git ls-files` enumerates the INDEX,
# so a staged-but-uncommitted `git rm --cached` of the spec tree emptied this probe and the DEAD
# PROBE guard — the one whose job is to say the leg graded nothing — skipped silently.
_probe=$(GIT ls-tree -r --name-only HEAD -- "$MEMORY_ROOT/builds" 2>/dev/null | grep -E "/spec/.*\.md$" | head -1)
if [ -n "$_probe" ]; then
  case "$(plan_state "$_probe" "$FORK_CUTOFF" "" "$FORK_RECORD_CUTOFF")" in
    MISSING|THIN|FORKED|READY) ;;
    *) echo "pass-order: DEAD PROBE — the sliced classifier returned no known state on $_probe, so no verdict below would mean anything"; exit 2 ;;
  esac
fi

# ------------------------------------------------------------------------------------ THE CUTOFF
# DATE-GATED on the build README's `opened:` date, the same idiom UNITS_REGION_CUTOFF and
# SPEC_THIN_CUTOFF use and for the same reason: every build that landed before this check existed
# cannot be rewritten, and a term that reds them is unlandable by any run. BLANK turns the term OFF
# and the leg ANNOUNCES that rather than passing silently, because a check grading nothing and a
# check finding nothing print the same thing otherwise.
if [ -z "$PASS_ORDER_CUTOFF" ]; then
  echo "pass-order: the project declares no PASS_ORDER_CUTOFF, so the ORDER term is OFF and no unit is graded on whether its spec predated its build commit"
  exit 0
fi
case "$PASS_ORDER_CUTOFF" in
  [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]) ;;
  *) echo "pass-order: PASS_ORDER_CUTOFF is not an ISO date, and a cutoff nothing can compare grades every build or none: $PASS_ORDER_CUTOFF"; exit 2 ;;
esac

# ------------------------------------------------------------------------- THE WAIVER REGISTRY
# S2e. The widening reds two units already landed on the default branch, and history is append-only,
# so the leg could not otherwise be wired at all. The registry is a DECLARED population: one row per
# waived unit, `<unit-id><TAB><reason>`, comments and blanks ignored.
#
# AN ABSENT FILE MEANS AN EMPTY WAIVER SET, never a blanket one. An exemption list that exempts
# everything when it goes missing is the vacuous-selector class on the one path this leg reports a
# hard violation, so the default direction is the one that REDS.
#
# AND A STALE ROW REDS. A waiver naming a unit this leg no longer reports is an exemption that has
# outlived its reason, and leaving it silently widens the surface it was written to narrow - the same
# posture every other declared population in this repo takes.
#
# THE PATH IS DECLARABLE (TOOL-dMuffledSentinel-2): `PASS_ORDER_WAIVER`, repo-relative, for an adopter
# whose memory tree has no `project/` directory. Blank keeps the path below. A DECLARED path must
# resolve at HEAD, because the only reason to declare one is to use it, and one that does not resolve
# reads exactly like having nothing waived. The default may still be absent, which is how a tree with
# nothing to waive starts.
WAIVER_FILE="$MEMORY_ROOT/project/pass-order-waiver.txt"
if [ -n "$PASS_ORDER_WAIVER" ]; then
  case "/$PASS_ORDER_WAIVER/" in
    //*|*/../*) echo "pass-order: PASS_ORDER_WAIVER is not a repo-relative path inside the tree: $PASS_ORDER_WAIVER"; exit 2 ;;
  esac
  WAIVER_FILE="$PASS_ORDER_WAIVER"
  if ! GIT cat-file -e "HEAD:$WAIVER_FILE" 2>/dev/null; then
    echo "pass-order: PASS_ORDER_WAIVER names $WAIVER_FILE, which is not tracked at HEAD, so nothing it would waive is waived"
    exit 2
  fi
fi
waived_ids=""
# READ FROM THE GRADED COMMIT, not the working tree. A registry read from disk waives on an
# UNCOMMITTED file — and then its stale-row red cannot fire for anybody else, because the file is
# not in the pushed tree. An absent blob is an empty waiver set, which is the direction this file
# already declares.
if GIT cat-file -e "HEAD:$WAIVER_FILE" 2>/dev/null; then
  # FLATTENED TO ONE SPACE-SEPARATED LINE, and the unquoted expansion doing it is load-bearing rather
  # than sloppy. The membership tests below are `case " $waived_ids " in *" $id "*`, which needs a
  # SPACE on both sides of every id. Left as grep's newline-separated output, the first row matches
  # only if it is also the last — so a ONE-ROW registry works and a two-row one silently waives
  # nothing. Found by running the wired leg over the real tree, which has two rows, AFTER a self-test
  # arm carrying one row had passed: the instance was covered and the class was not.
  # Read through the ledger factory (TOOL-dWitnessedBar-16): one `<unit> TAB <count> TAB <sha> TAB <disposition>`
  # row per waived unit, its reason in the conversion record and never on the row.
  waived_ids=$(read_record_keys HEAD "$WAIVER_FILE") || exit 2
  load_slug_class || exit 2   # the id, the slug grammar's (TOOL-dTotalRecall-5 S7)
  waived_ids=$(grep -E "^$UNIT_ID_ERE\$" <<<"$waived_ids" || true)
  waived_ids=$(echo $waived_ids)
fi

# VALIDATED BEFORE IT REACHES `$(( ))`, beside the cutoff check and for the same two reasons. This
# value is admitted from a TRACKED conf the graded run commits, and it flowed into arithmetic
# evaluation unchecked — which is code execution in this leg's own shell. A non-numeric value also
# disabled the whole pre-anchor violation class while reporting zero truncations, which is a silent
# green rather than a refusal. `PASS_ORDER_CUTOFF` has had this treatment since it existed; the new
# key was added to the allow-list and not to the validation.
PREANCHOR_CAP="${PASS_ORDER_PREANCHOR_CAP:-400}"
case "$PREANCHOR_CAP" in
  ''|*[!0-9]*) echo "pass-order: PASS_ORDER_PREANCHOR_CAP must be a non-negative integer, and a cap nothing can compare disables the pre-anchor probe silently: $PASS_ORDER_PREANCHOR_CAP"; exit 2 ;;
esac
# AND IT MUST BE IN RANGE, not merely all-digits. `99999999999999999999` passes a character-class
# test, and then `git rev-list --max-count=<huge>` answers `fatal: not an integer` into the
# 2>/dev/null, `[ 0 -ge <huge> ]` errors and evaluates false, and the leg exits 0 with both
# counters at zero — verbatim the silent green the character-class check was added to close. A
# validator that admits a value the consumer refuses has moved the failure, not removed it.
[ "${#PREANCHOR_CAP}" -le 9 ] && [ "$PREANCHOR_CAP" -le 100000 ] || {
  echo "pass-order: PASS_ORDER_PREANCHOR_CAP is out of range (max 100000), and git refuses a --max-count it cannot parse, which turns this probe off while reporting nothing: $PREANCHOR_CAP"
  exit 2
}

# ------------------------------------------------------------------- THE SUBJECT CACHE
# ONE PASS OVER HISTORY, then no process inside any per-commit loop. This is a performance change
# with no verdict in it, and it is written here rather than left to be rediscovered because the
# shape it replaces cost 10184 s — 2.8 hours — against a declared ceiling this leg had already been
# re-declared once to clear, which reds the whole bar on COST while passing on CONTENT.
# `_find_build_commit` ran TWO processes per commit walked: `git log -1 --format=%s` for the subject
# and a `printf | tr` subshell to tokenise it. Each unit walks its own `base..HEAD` window and, when
# that finds nothing, a capped pre-anchor window, so the spawn count is the walked depth times the
# graded population — and BOTH of those only grow. Measured on node `a`, 2026-09-06: that pair of
# spawns costs 751 ms per commit walked under this Cygwin bash, which is the whole leg. The git work
# itself was always trivial; the SPAWNS were the leg. Do not read a commit COUNT out of this
# paragraph — the walk short-circuits at the first build commit, so the depth is not the range size.
#
# THE TOKENISATION IS DONE HERE, BY THE SAME `tr` SET, so the cached value is byte-identical to what
# the per-commit substitution produced — including its leading and trailing space, which is what the
# `*" $id "*` membership test needs on both sides. `tr` is per-character, so one invocation over the
# whole stream and one per subject cannot differ. `\n` joins the preserved set (a subject never
# contains one, but the stream's line structure must survive) and the literal `-` moves to the END of
# the set, because `9-\n` would parse as a reversed range rather than as two members.
#
# THE COUNT IS ASSERTED, not assumed. A read loop that truncates leaves a cache that answers "no such
# commit" for every id, every unit grades unbuilt-in-range, and the leg exits 0 — a silent green of
# exactly the shape this file's own liveness doctrine exists to refuse. Equality is exact because
# shas are unique, so this cannot pass on a partial cache.
declare -A _SUBJ=()
# THE CANDIDATE MAP (TOOL-dQuietDisk-2 S4), filled from the same stream: id-shaped token -> the
# commits carrying it, which is what a stored outcome is keyed by. `[A-Z]*-*[0-9]` admits every id
# the CLOSED-row match below can print, and `build_commit` reads it under this name and visits only
# these commits (TOOL-aForeignRunner-3 S1). `_po_top` is the stream's first line, the tip it was read at.
declare -A _BC_CANDS=()
_po_top=""
while IFS= read -r _cl; do
  _SUBJ[${_cl%% *}]=" ${_cl#* } "
  [ -n "$_po_top" ] || _po_top=${_cl%% *}
  for _t in ${_cl#* }; do
    case $_t in
      [A-Z]*-*[0-9])
        case "${_BC_CANDS[$_t]-} " in *" ${_cl%% *} "*) ;; *) _BC_CANDS[$_t]="${_BC_CANDS[$_t]-} ${_cl%% *}" ;; esac ;;
    esac
  done
done < <(read_attribution_tokens HEAD)
_n_hist=$(GIT rev-list --count HEAD 2>/dev/null)
case "$_n_hist" in ''|*[!0-9]*) _n_hist=-1 ;; esac
if [ "${#_SUBJ[@]}" -ne "$_n_hist" ]; then
  echo "pass-order: the subject cache holds ${#_SUBJ[@]} commit(s) where history has $_n_hist, so the build-commit walk below would miss commits and report every unit unbuilt-in-range — which is a clean bill this leg has not earned"
  exit 2
fi
# THE WALK MEMO (TOOL-aSparedSpawn-11 S5). Every unit id of a build walks one range, and HEAD does not
# move during this check, so `build_commit` answers each repeated range from here instead of a fresh
# `rev-list`. It is filled by calls made in THIS shell, which is why they read `_BC_OUT` rather than
# a `$(…)`: a memo written inside a command substitution dies with the subshell.
declare -A _BC_MEMO=()
# THE FILE LISTS of the commits it visits, which `read_commit_paths` fills in one read below.
declare -A _BC_FILES=()

graded=0; skipped_cutoff=0; norun_graded=0; unbuilt=0; preanchor_hits=0; waived_n=0; truncated=0
violations=""; waived_seen=""; previews=""; inrange_ids=""; not_judged=0

# ------------------------------------------------------------------------------- THE RUN'S RANGE
# TOOL-dUnstuckLanding-17 S2/S3. A violation already on the default branch was graded when it landed,
# or landed past a bypass the charter names, and re-grading it on every later closing run stopped more
# closes in the adopters than any other class. So when the tip the REMOTE advertises resolves and HEAD
# carries commits it lacks, both `build_commit` walks below exclude that tip's history (`^<tip>`), and
# a unit whose build commit is on the tip lands in `unbuilt-in-range`. Otherwise the leg grades the
# whole history exactly as it always did, and the summary line says which mode ran and why: a tip
# that does not resolve WIDENS to the whole history and never narrows to nothing, because an empty
# range is a probe reading zero. The observation is the kit library's, bounded by the driver's own
# constants, and never a local ref or an environment variable the graded run controls.
read_history_range "$DRIVER"
PS_DIR=$(mktemp -d) || { echo "pass-order: cannot make a scratch directory for the historical spec blobs, so no unit could be classified"; exit 2; }
trap 'remove_bh; rm -rf "$PS_DIR"' EXIT

# ------------------------------------------------------------------- THE UNWITNESSED PASS COMMITS
# TOOL-dWitnessedBar-2 S7. The driver's commit check writes `Commit-Checked: unattended@<version>` onto
# every pass commit it admits, so a commit whose `Pass:` trailer names a unit and that lacks one was
# made past the hooks. Each build range below is walked through the `unchecked` verb of this kit's copy
# of the one trailer reader, and every such commit is listed once. `hooks.bypass`, read through the
# policy kit's reader AT THE GRADED COMMIT (`--rev HEAD`), decides what a listing does: under `refused`
# the leg exits 1, under `allowed`, or where the reader does not answer, it is a note and exit 0, and
# `--preview` lists it under either. Run inside the bar an off-node backend runs, this is the refusal no
# local bypass reaches.
# THE ANCHOR (F8): pass commits landed before the trailer existed carry none, so a range is graded only
# when its BASE descends from the earliest commit of HEAD's history that adds `Commit-Checked` to the
# driver beside this leg, found by one `git log -S`. A history with no such commit grades no range and
# says so on the summary line. WHAT THIS DOES NOT CHECK: that a trailer was written by the hook rather
# than typed, since it is text; a range the cutoff above skips.
BYPASS_POLICY=allowed; BYPASS_ANCHOR=""; BYPASS_PY=""
bypass_graded=0; unw_n=0; unwitnessed=""; unwitnessed_seen=" "
_drv_rel=$(derive_self_rel "$HERE") || _drv_rel=""
IFS= read -r BYPASS_ANCHOR < <(GIT log --reverse --format=%H -S Commit-Checked HEAD -- "${_drv_rel:+$_drv_rel/}unattended.sh" 2>/dev/null) || :
if [ -n "$BYPASS_ANCHOR" ]; then
  BYPASS_PY=$(resolve_python 2>/dev/null) || BYPASS_PY=""
  _bp_val=""
  if [ -n "$BYPASS_PY" ] && _bp_kit=$(resolve_kit_dir "$BYPASS_PY" policy policy.py "$HERE" 2>/dev/null) && [ -n "$_bp_kit" ]; then
    _bp_val=$("$BYPASS_PY" "${_bp_kit%$'\r'}/policy.py" get hooks.bypass --rev HEAD 2>/dev/null) || _bp_val=""
    _bp_val=${_bp_val%$'\r'}
  fi
  case "$_bp_val" in
    allowed|refused) BYPASS_POLICY=$_bp_val ;;
    *) echo "pass-order: hooks.bypass reads its catalogue default, allowed: the policy kit's reader answered '${_bp_val:-nothing}' at HEAD" ;;
  esac
fi

# ------------------------------------------------------------------- THE HISTORY VERDICT STORE
# TOOL-dQuietDisk-2. A unit is graded only where its stored outcome is absent or its key moved: the
# store is TOOL-dQuietDisk-1's, through the library's bash face, and it is keyed by the bytes of the
# four files below. The per-build reads go through one `cat-file --batch` coprocess, pinned against
# replace refs as `GIT` is. Any failure here leaves PO_ON at 0, so every read misses and the leg
# grades as it did before the store; nothing about the store is printed, and its stderr is dropped.
# G is the graded commit, L the tip this worktree last graded, PO_LIN whether L's folder anchors
# carry to G (L is G, or `L..G` is a single-parent chain ending at L).
PO_ON=0; G=""; L=""; PO_LIN=0; PO_M=$'\001'; PO_Q=""; PO_W=""; PO_SHAS=""; PO_NA=0; PO_ANC_W=""; PO_CTL=0
T=$'\t'; N=$'\n'
declare -A PO_HIT=() PO_ANC=() PO_OUT=() PO_CT=()
GIT_NO_REPLACE_OBJECTS=1 init_bh 2>/dev/null || :
if init_hs pass-order "$HERE/${BASH_SOURCE[0]##*/}" "$_LIB_DIR/lib-unattended.sh" "$DRIVER" "$HERE/commit_trailers.py" 2>/dev/null \
   && read_bh_info HEAD && [ "$BH_TYPE" = commit ] && [ "$BH_OID" = "$_po_top" ] \
   && L=$(read_hs_tip 2>/dev/null); then
  G=$BH_OID; L=${L%$'\r'}; PO_ON=1
  [[ $L =~ ^[0-9a-f]{40}([0-9a-f]{24})?$ ]] || L=""
  # THE KEYS' FIELDS ARE TAB-FRAMED, and a body is space-separated cells, so a value holding a tab, a
  # newline or a backslash, or a space where its grammar has none, is never looked up or stored.
  case "$MEMORY_ROOT$FORK_CUTOFF$FORK_RECORD_CUTOFF" in *[[:space:]\\]*) PO_ON=0 ;; esac
  case "$GENERATED_INDEXES$SHARED_RECORDS" in *[$'\t\n\r\\']*) PO_ON=0 ;; esac
  if [ "$L" = "$G" ]; then
    PO_LIN=1
  elif [ -n "$L" ]; then
    _po_next=$G; PO_LIN=1
    while read -r _c _p _x; do
      if [ "$_c" = "$_po_next" ] && [ -n "$_p" ] && [ -z "$_x" ]; then _po_next=$_p; else PO_LIN=0; break; fi
    done < <(GIT rev-list --parents "$L..$G" 2>/dev/null)
    [ "$_po_next" = "$L" ] || PO_LIN=0
  fi
  # S3 - L's folder anchors, one `<build>=<base or none>` cell per build with no run-state file.
  if [ "$PO_ON" = 1 ] && [ "$PO_LIN" = 1 ]; then
    printf 'a\tanchors\t%s\t%s\n' "$MEMORY_ROOT" "$L" > "$PS_DIR/hs-a"
    if read_hs_items "$PS_DIR/hs-a" > "$PS_DIR/hs-b" 2>/dev/null; then
      while IFS=$'\t' read -r _lid _lhm _lb; do
        [ "$_lid:$_lhm" = a:hit ] || continue
        for _cell in ${_lb%$'\r'}; do
          [[ $_cell =~ ^[^=]+=(none|[0-9a-f]{40}([0-9a-f]{24})?)$ ]] && PO_ANC[${_cell%%=*}]=${_cell#*=}
        done
      done < "$PS_DIR/hs-b"
    else
      PO_ON=0
    fi
  fi
  # A RANGE run keys a unit by its candidates outside the advertised tip's history, read once.
  if [ "$PO_ON" = 1 ] && [ "$HR_MODE" = range ]; then
    while IFS= read -r _c; do PO_OUT[$_c]=1; done < <(GIT rev-list "$HR_TIP..HEAD" 2>/dev/null)
  fi
fi

# THE POPULATION COMES FROM THE GRADED COMMIT TOO, and this line was the last one left behind.
# The fold moved four record READS to `HEAD:` and left the SELECTOR that decides which builds are
# read at all on `git ls-files`, which enumerates the INDEX. So one `git rm --cached` of a build
# README — staged, nothing committed — dropped that whole build from grading, and doing it across
# the tree silenced the leg entirely while it reported a clean bill. That is the same
# sibling-left-behind shape the fold existed to close, one level earlier and strictly wider: the
# earlier fix protected what is read, this protects WHETHER IT IS READ.
#
# The self-test arms could not see it either. They mutate file CONTENT with `sed -i`, which leaves
# the path in the index; only an INDEX mutation reaches this line, so the arm below uses
# `git rm --cached`.
# THE WALK RUNS TWICE (TOOL-dQuietDisk-2 S2). The first pass reads each build's records and derives
# every item key, so ONE store lookup answers them all; the second grades, in the same order, each
# unit the lookup did not answer. `nb` counts the builds the first pass keeps and `nu` their units.
nb=0; nu=0
declare -a B_DIR=() B_BASE=() B_BK=() B_NORUN=() B_IDS=() B_KOK=() U_KEY=()
for readme in $(GIT ls-tree -r --name-only HEAD -- "$MEMORY_ROOT/builds" 2>/dev/null | grep -E "/README\.md$"); do
  bdir=${readme%/README.md}
  slug=${bdir##*/}
  # S6 - THE CUTOFF IS READ FROM THE COMMIT BEING GRADED, not the working tree. Reading it from disk
  # let one uncommitted character exempt a build from this leg, and the widening multiplies the
  # population that field governs. One object read per build, none per unit. The residual - the run
  # still authors the value it COMMITS - is in this file's header rather than left to be discovered.
  # THROUGH THE COPROCESS, once for both this field and the CLOSED ids below; status 2 or 3 (no
  # coprocess, or a blob bash cannot hold) falls back to the one read this was before.
  read_bh_blob "HEAD:$readme"
  case $? in 0) _rd=$BH_TEXT ;; 1) _rd="" ;; *) _rd=$(GIT show "HEAD:$readme" 2>/dev/null) ;; esac
  opened=$(printf '%s\n' "$_rd" | sed -n 's/^opened:[[:space:]]*//p' | head -1)
  case "$opened" in [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]) ;; *) skipped_cutoff=$((skipped_cutoff+1)); continue ;; esac
  # Both values passed an ISO-date shape check, so a bash string compare is their date order and
  # spawns nothing per README (TOOL-aMeasuredDrag-8); a build opened BEFORE the cutoff is skipped.
  if [[ "$opened" < "$PASS_ORDER_CUTOFF" ]]; then
    skipped_cutoff=$((skipped_cutoff+1)); continue
  fi

  # ------------------------------------------------------------------------------- THE RANGE
  # S1/S2/S2b. A run's pinned BASE where one is readable; otherwise the build FOLDER's own first
  # commit. `norun` marks which, because the pre-anchor probe below is scoped to the derived-range
  # population - an unattended build's BASE is pinned before its run starts and has no such hole.
  #
  # THE ANCHOR IS `<first>^`, so the range INCLUDES `<first>` itself: `rev-list A..HEAD` excludes A,
  # and a commit that creates the build folder and writes product code in one act is precisely the
  # violation this widening exists to catch. A root commit has no parent, so the walk starts there.
  #
  # S2b - AN UNUSABLE `base:` FALLS BACK rather than skipping. Otherwise a build with a garbage
  # RUN.md would be MORE exempt than a build with none, which is one committed line away from any
  # run that wants out of this leg.
  # FROM THE GRADED COMMIT, exactly as `opened:` above. S6 hardened that read and left these two
  # siblings on the filesystem, which is the bypass it exists to close, still open one line below
  # where it was closed. An UNTRACKED `RUN.md` carrying `base: <HEAD sha>` makes the range empty, so
  # no build commit is ever found, every unit lands in `unbuilt-in-range` and the leg exits 0.
  # Reproduced on this suite's own fixture. `gate the CLASS, not the instance`, applied to the unit
  # that cites the rule.
  run="$bdir/RUN.md"
  base=""; norun=1
  # `_bk` is the base as the item keys spell it, a full sha; `_kok` 0 keeps this build out of the store.
  _bk=""; _kok=1
  case "$bdir" in *[[:space:]\\=]*) _kok=0 ;; esac
  read_bh_blob "HEAD:$run"
  case $? in 0) _runblob=$BH_TEXT ;; 1) _runblob="" ;; *) _runblob=$(GIT show "HEAD:$run" 2>/dev/null || true) ;; esac
  if [ -n "$_runblob" ]; then
    base=$(printf '%s\n' "$_runblob" | extract_run_facts | sed -n 's/^base:[[:space:]]*//p' | head -1)
    case "$base" in
      [0-9a-f][0-9a-f][0-9a-f][0-9a-f]*)
        read_bh_info "$base^{commit}"
        case $? in
          0) norun=0; _bk=$BH_OID ;;
          1) base="" ;;
          *) _kok=0; GIT cat-file -e "$base^{commit}" 2>/dev/null && norun=0 || base="" ;;
        esac ;;
      *) base="" ;;
    esac
  fi
  first=""
  if [ "$norun" = 1 ]; then
    # S3 - CARRIED from L's anchors item where the chain allows, else computed as before.
    _bn=${bdir#"$MEMORY_ROOT/builds/"}
    if [ "$_kok" = 1 ] && [ -n "${PO_ANC[$_bn]-}" ]; then
      base=${PO_ANC[$_bn]}; [ "$base" != none ] || base=""
    else
      first=$(GIT rev-list --reverse HEAD -- "$bdir" 2>/dev/null | head -1)
      [ -n "$first" ] || { skipped_cutoff=$((skipped_cutoff+1)); continue; }
      base=$(GIT rev-parse "$first^" 2>/dev/null) || base=""
      [ "$_kok" = 0 ] || PO_NA=1
    fi
    _bk=$base
    [ "$_kok" = 0 ] || PO_ANC_W="$PO_ANC_W $_bn=${base:-none}"
    norun_graded=$((norun_graded+1))
  fi

  # The CLOSED units, from the generated region. A row's id is spelled twice, so `match` takes the
  # first occurrence per row rather than a `grep -o` that would emit each unit twice.
  # ALSO FROM THE GRADED COMMIT. This read selects the POPULATION, so an uncommitted deletion of a
  # ` CLOSED ` row dropped that unit from grading entirely — the same class as the `base:` read
  # above and strictly earlier in the pipeline.
  ids=$(printf '%s\n' "$_rd" | awk -v s="$slug" '
      /<!-- gen:build-units -->/ { inr=1; next }
      /<!-- \/gen:build-units -->/ { inr=0 }
      inr && / CLOSED / { if (match($0, "[A-Z]+-" s "-[0-9]+")) print substr($0, RSTART, RLENGTH) }' | sort -u)

  # THE ITEM KEYS (TOOL-dQuietDisk-2 S4, S5), each as its own line of the one lookup below. The
  # window tip is `-` unless a RANGE run grades a folder-anchored build whose base the tip lacks.
  if [ "$PO_ON" = 1 ] && [ "$_kok" = 1 ]; then
    if [ -n "$BYPASS_ANCHOR" ] && [ -n "$base" ]; then
      PO_Q+="r$nb${T}bypass-range$T$BYPASS_ANCHOR$T$_bk$N"
      PO_Q+="c$nb${T}unchecked$T$_bk$T$G$N"
    fi
    _wt=-
    if [ "$HR_MODE" = range ] && [ "$norun" = 1 ]; then
      [ -n "$_bk" ] && [ -n "${_SUBJ[$_bk]+set}" ] && [ -z "${PO_OUT[$_bk]+set}" ] || _wt=$HR_TIP
    fi
  fi
  for id in $ids; do
    U_KEY[nu]=""
    if [ "$PO_ON" = 1 ] && [ "$_kok" = 1 ]; then
      # The candidates, sorted in place: a key is one spelling of a set, whatever order history lists it.
      _po_cl=()
      for _c in ${_BC_CANDS[$id]-}; do
        [ "$HR_MODE" != range ] || [ -n "${PO_OUT[$_c]+set}" ] || continue
        _i=${#_po_cl[@]}
        while [ "$_i" -gt 0 ] && [[ ${_po_cl[_i-1]} > $_c ]]; do _po_cl[_i]=${_po_cl[_i-1]}; _i=$((_i-1)); done
        _po_cl[_i]=$_c
      done
      _c="${_po_cl[*]}"
      U_KEY[nu]="unit$T$id$T$bdir$T${_bk:--}$T$norun$T$HR_MODE$T$_wt$T${FORK_CUTOFF:--}$T${FORK_RECORD_CUTOFF:--}"
      U_KEY[nu]+="$T$GENERATED_INDEXES$T$SHARED_RECORDS$T$PREANCHOR_CAP$T${_c:--}"
      PO_Q+="u$nu$T${U_KEY[nu]}$N"
    fi
    nu=$((nu+1))
  done
  B_DIR[nb]=$bdir; B_BASE[nb]=$base; B_BK[nb]=$_bk; B_NORUN[nb]=$norun; B_IDS[nb]=$ids; B_KOK[nb]=$_kok
  nb=$((nb+1))
done

# ONE LOOKUP for every unit, bypass-range and unchecked item; a store verb that fails reads as all miss.
if [ "$PO_ON" = 1 ] && [ -n "$PO_Q" ]; then
  printf '%s' "$PO_Q" > "$PS_DIR/hs-q"
  if read_hs_items "$PS_DIR/hs-q" > "$PS_DIR/hs-r" 2>/dev/null; then
    while IFS=$'\t' read -r _lid _lhm _lb; do
      [ "$_lhm" = hit ] && PO_HIT[$_lid]=${_lb%$'\r'}
    done < "$PS_DIR/hs-r"
  else
    PO_ON=0; PO_HIT=()
  fi
fi

# ONE READ OF THE FILE LISTS of every candidate commit of the units the lookup did not answer
# (TOOL-aForeignRunner-3 S6). A commit it leaves out is read alone by `build_commit`.
nu=0; _po_ask=()
for ((_b = 0; _b < nb; _b++)); do
  for id in ${B_IDS[_b]}; do
    [ -n "${PO_HIT[u$nu]+set}" ] || _po_ask+=(${_BC_CANDS[$id]-})
    nu=$((nu+1))
  done
done
read_commit_paths "${_po_ask[@]}"

PO_SHA='^[0-9a-f]{40}([0-9a-f]{24})?$'
nu=0
for ((_b = 0; _b < nb; _b++)); do
  bdir=${B_DIR[_b]}; slug=${bdir##*/}; base=${B_BASE[_b]}; _bk=${B_BK[_b]}; norun=${B_NORUN[_b]}; _kok=${B_KOK[_b]}
  [ "$PO_ON" = 1 ] || _kok=0
  # S7 - THE UNWITNESSED PASS COMMITS of this build's range, graded only past the anchor (above).
  # S5 - both answers are items: the ancestry under `bypass-range`, the reader's lines under `unchecked`.
  _brc=1
  if [ -n "$BYPASS_ANCHOR" ] && [ -n "$base" ]; then
    case "${PO_HIT[r$_b]-}" in
      graded) _brc=0 ;;
      skipped) _brc=1 ;;
      *) GIT merge-base --is-ancestor "$BYPASS_ANCHOR" "$base" 2>/dev/null; _brc=$?
         if [ "$_kok" = 1 ]; then
           case $_brc in
             0) PO_W+="r$_b${T}bypass-range$T$BYPASS_ANCHOR$T$_bk${T}graded$N" ;;
             1) PO_W+="r$_b${T}bypass-range$T$BYPASS_ANCHOR$T$_bk${T}skipped$N" ;;
           esac
         fi ;;
    esac
  fi
  if [ "$_brc" = 0 ]; then
    bypass_graded=$((bypass_graded+1))
    _uc_out=""; _po_ok=0
    if [ -n "${PO_HIT[c$_b]+set}" ]; then
      _po_ok=1
      for _cell in ${PO_HIT[c$_b]}; do
        [[ $_cell =~ ^[0-9a-f]{40}([0-9a-f]{24})?:[A-Za-z0-9,-]*$ ]] || { _po_ok=0; break; }
        _c=${_cell#*:}; _uc_out+="${_cell%%:*} ${_c//,/ }"$'\n'
      done
    fi
    if [ "$_po_ok" = 0 ]; then
      if [ -z "$BYPASS_PY" ] || ! _uc_out=$("$BYPASS_PY" "$HERE/commit_trailers.py" unchecked "$base..HEAD" 2>&1); then
        echo "pass-order: the unwitnessed pass commits of $slug cannot be read, so this leg would grade the hook bypass by nothing: ${_uc_out:-no python launcher resolved}"
        exit 2
      fi
      # Stored as one `<sha>:<id>,<id>` cell per sha line, only where every line reads back the same.
      _po_ok=$_kok; _po_b=""
      while read -r _uc _uids; do
        case "${#_uc}:$_uc" in 40:*[!0-9a-f]*|64:*[!0-9a-f]*) continue ;; 40:*|64:*) ;; *) continue ;; esac
        [[ $_uids =~ ^([A-Za-z0-9-]+( [A-Za-z0-9-]+)*)?$ ]] || _po_ok=0
        _po_b+=" $_uc:${_uids// /,}"
      done <<< "${_uc_out//$'\r'/}"
      [ "$_po_ok" = 0 ] || PO_W+="c$_b${T}unchecked$T$_bk$T$G$T${_po_b# }$N"
    fi
    while read -r _uc _uids; do
      # A SHA LINE ONLY: the reader's own stderr note, merged into this capture, is no commit.
      case "${#_uc}:$_uc" in 40:*[!0-9a-f]*|64:*[!0-9a-f]*) continue ;; 40:*|64:*) ;; *) continue ;; esac
      case "$unwitnessed_seen" in *" $_uc "*) continue ;; esac
      unwitnessed_seen="$unwitnessed_seen$_uc "; unw_n=$((unw_n+1))
      unwitnessed="$unwitnessed
  ${_uc:0:12} — a pass commit naming $_uids, in $slug's range, with no Commit-Checked: trailer, so the commit check never saw it"
    done <<< "${_uc_out//$'\r'/}"
  fi

  for id in ${B_IDS[_b]}; do
    # EVERY VIOLATION ROUTES THROUGH THE WAIVER, and one helper does it so a future violation class
    # cannot be added on a path that forgets to consult the registry. A report row names each sha as
    # `PO_M<sha>PO_M`, and one `log --no-walk=unsorted --format=%h` after the walk spells them all (S6).
    _report() {
      previews="$previews
$1"
      case " $waived_ids " in
        *" $id "*) waived_n=$((waived_n+1)); waived_seen="$waived_seen $id" ;;
        *) violations="$violations
$1" ;;
      esac
    }
    graded=$((graded+1))
    _po_k=$nu; nu=$((nu+1))
    # S4 - A STORED OUTCOME, read back only in the shape this leg writes; any other body regrades.
    _po_kind=""; _po_c1=""; _po_c2=""; _po_st=""; _po_sp=""
    if [ "$_kok" = 1 ] && [ -n "${PO_HIT[u$_po_k]+set}" ]; then
      read -r -a _po_f <<< "${PO_HIT[u$_po_k]}"
      case "${#_po_f[@]}:${_po_f[0]-}" in
        1:unbuilt|1:truncated) _po_kind=${_po_f[0]} ;;
        2:preanchor) [[ ${_po_f[1]} =~ $PO_SHA ]] && _po_kind=preanchor ;;
        3:nospec) [[ ${_po_f[1]} =~ $PO_SHA && ${_po_f[2]} =~ $PO_SHA ]] && _po_kind=nospec ;;
        5:spec) [[ ${_po_f[1]} =~ $PO_SHA && ${_po_f[2]} =~ $PO_SHA && ${_po_f[3]} =~ ^([A-Z]+|-)$ ]] && _po_kind=spec ;;
      esac
      _po_c1=${_po_f[1]-}; _po_c2=${_po_f[2]-}; _po_st=${_po_f[3]-}; _po_sp=${_po_f[4]-}
      [ "$_po_st" != - ] || _po_st=""
    fi
    if [ -z "$_po_kind" ]; then
    # STEP 1 - the BUILD commit: the earliest commit in BASE..HEAD whose SUBJECT carries this id as a
    # WHOLE TOKEN and which touched a path outside the RECORD SURFACE below. The whole-token match is
    # `memory/gotchas/id-matched-as-a-substring`: every id ending in a 1-up sequence is a prefix of
    # nine others, so an unanchored `TOOL-x-1` matches `TOOL-x-19`'s commit.
    #
    # THE EXCLUSION SET AND THE SELECTION BOTH LIVE IN `build_commit`, in the kit library, since
    # TOOL-aHoistedPass-7. What used to sit here — the `_gen_ex` assembly and the whole
    # `_find_build_commit` body — was INDENTED inside this loop, so it existed only while this block
    # ran and no sibling script could source this file and reuse it. The rationale comments moved
    # with the code rather than being left behind as prose about somewhere else.
    # A MISS GRADES AS BEFORE, to an outcome in `_po_kind` and its cells, applied below with a hit's.
    # THE IN-RANGE WINDOW, which is `build_commit`'s default: unbounded, `--reverse`, so the
    # EARLIEST qualifying commit wins.
    build_commit "${base:+$base..}HEAD $HR_EXCL" "$id" "$bdir" "$GENERATED_INDEXES" "$SHARED_RECORDS" >/dev/null
    build_c=$_BC_OUT
    _po_kind=unbuilt; _po_c1=""; _po_c2=""; _po_st=""; _po_sp=""
    if [ -z "$build_c" ]; then
      # S2c - THE PRE-ANCHOR PROBE, and it runs ONLY for the derived-range population. A commit that
      # writes product code for a unit touches nothing under the build folder, so it sits STRICTLY
      # EARLIER than that folder's first commit and outside the derived range entirely - the most
      # flagrant instance of the violation, landing in a tally this file's own liveness block warns
      # must not be read as benign. The window is INCLUSIVE of the anchor `<first>^`, which the range
      # above excludes, so `rev-list <anchor>` and never `<anchor>^`.
      #
      # SAME PREDICATE, exclusion included. Without it a `backlog(<id>): open the row` commit - which
      # ordinarily lands before the build folder exists - reads as a violation and reds a conforming
      # build. This script's own comment above records that dropping the exclusion once made a
      # conforming run unlandable.
      #
      # S2d - BOUNDED BY CONSTRUCTION, because the miss rate over the widened population could not be
      # measured before this landed. A probe that gives up is COUNTED, never reported as a miss.
      if [ "$norun" = 1 ] && [ -n "$base" ]; then
        build_commit "$base $HR_EXCL" "$id" "$bdir" "$GENERATED_INDEXES" "$SHARED_RECORDS" "$PREANCHOR_CAP" "" >/dev/null
        pre_c=$_BC_OUT
        if [ "$pre_c" = TRUNCATED ]; then
          _po_kind=truncated
        elif [ -n "$pre_c" ]; then
          _po_kind=preanchor; _po_c1=$pre_c
        fi
      fi
    # STEP 2 - at the build commit's FIRST PARENT, a tracked spec under this build must carry the id
    # in a conforming status header and must not grade MISSING or THIN. The first parent and not the
    # BASE: the build method REQUIRES a run to author a missing spec, so a BASE-anchored test would
    # refuse the shape the method mandates. What this anchor refuses is authoring it AFTERWARDS.
    # A ROOT build commit has no parent: in range and unbuilt, as before, and never stored.
    elif ! parent=$(GIT rev-parse "$build_c^" 2>/dev/null); then
      _po_kind=rootbuilt
    else
    found=""; state=""
    # THE CANDIDATE FILTER, and it is a filter rather than the selection itself. Reading every spec
    # blob under the build to find the one naming the id is quadratic in a build's own size: a
    # 29-unit build reads 29 blobs 29 times, and each read is a `git show` plus a `head | tr`
    # subshell, so the two largest builds alone owed over a thousand of this leg's process spawns.
    # One `git grep` answers the same question for the whole build in one process.
    #
    # `-n` AND NOT `-l`, and the difference is the whole reason this is exact. `-l` names every spec
    # that mentions the id ANYWHERE, and in this corpus every sibling spec cross-references its
    # neighbours — measured on the 29-unit build, `-l` returned 30 of 30 files and filtered nothing.
    # `-n` carries the LINE NUMBER, so the `<= 5` test below reproduces the `head -5` window the
    # predicate under it actually grades.
    #
    # IT CANNOT CHANGE THE VERDICT. The pattern is the library's own whole-token join, the same one
    # the tokenised test below applies, so the two agree on which lines carry the id; restricting to
    # lines 1-5 makes the candidate set equal to — not merely a superset of — what the test accepts.
    # A token cannot straddle a line break under either reading, because `tr` turns the newline into
    # a delimiter exactly as `grep` treats the line end as one. The ORDER stays `ls-tree`'s rather
    # than `git grep`'s, so first-match-wins picks the same spec it always did. And the ORIGINAL test
    # still decides: this only skips blobs it was going to reject, so a filter that broke would red
    # every unit loudly rather than green one quietly.
    _cands=" "
    while IFS= read -r _g; do
      _g=${_g#*:}; _gp=${_g%%:*}; _g=${_g#*:}; _gl=${_g%%:*}
      case "$_gl" in ''|*[!0-9]*) continue ;; esac
      [ "$_gl" -le 5 ] || continue
      case "$_cands" in *" $_gp "*) ;; *) _cands="$_cands$_gp " ;; esac
    done < <(GIT grep -n -E "(^|[^A-Za-z0-9-])$id([^A-Za-z0-9-]|\$)" "$parent" -- "$bdir/spec/" 2>/dev/null)
    for sp in $(GIT ls-tree -r --name-only "$parent" -- "$bdir/spec/" 2>/dev/null); do
      case "$_cands" in *" $sp "*) ;; *) continue ;; esac
      blob=$(GIT show "$parent:$sp" 2>/dev/null) || continue
      case " $(printf '%s' "$blob" | head -5 | tr -c 'A-Za-z0-9-' ' ') " in *" $id "*) ;; *) continue ;; esac
      # UNDER ITS OWN BASENAME, in the one scratch directory made before the walk: `plan_state` reads
      # the spec's FILENAME date to decide whether the F-item reading applies, and a bare temp name
      # carries none. One directory for the whole walk also costs one spawn fewer per unit.
      tmp="$PS_DIR/${sp##*/}"
      printf '%s\n' "$blob" > "$tmp"
      state=$(plan_state "$tmp" "$FORK_CUTOFF" "" "$FORK_RECORD_CUTOFF"); rm -f "$tmp"
      found="$sp"; break
    done
    _po_c1=$build_c; _po_c2=$parent; _po_st=$state; _po_sp=$found
    if [ -z "$found" ]; then _po_kind=nospec; else _po_kind=spec; fi
    fi
    # S4 - WHAT A MISS STORES: its outcome, where the key was derived, every cell is one the key's
    # grammar admits, and a chosen commit is one of the key's candidates. A build commit whose
    # in-range candidates share a committer second is not stored, because the walk's order between
    # them is then git's queue order rather than their dates (section 4's date-order residual).
    _po_body=""
    case $_po_kind in
      unbuilt|truncated) _po_body=$_po_kind ;;
      preanchor) _po_body="preanchor $_po_c1" ;;
      nospec) _po_body="nospec $_po_c1 $_po_c2" ;;
      spec) [[ $_po_st =~ ^([A-Z]+)?$ && $_po_sp =~ ^[^[:space:]\\]+$ ]] && _po_body="spec $_po_c1 $_po_c2 ${_po_st:--} $_po_sp" ;;
    esac
    _po_cs=" ${U_KEY[_po_k]##*$T} "
    if [ -z "${U_KEY[_po_k]}" ]; then
      _po_body=""
    elif [ -n "$_po_c1" ] && { ! [[ $_po_c1 =~ $PO_SHA ]] || [[ $_po_cs != *" $_po_c1 "* ]]; }; then
      _po_body=""
    elif [ "$_po_kind" = nospec ] || [ "$_po_kind" = spec ]; then
      [[ $_po_c2 =~ $PO_SHA ]] || _po_body=""
      read -r -a _po_f <<< "$_po_cs"
      if [ -n "$_po_body" ] && [ "${#_po_f[@]}" -ge 2 ]; then
        if [ "$PO_CTL" = 0 ]; then
          while read -r _c _i; do PO_CT[$_c]=$_i; done < <(GIT log --format='%H %ct' HEAD 2>/dev/null)
          PO_CTL=1
        fi
        # A second shared by two candidates is a tie only where both are in this unit's range.
        declare -A _po_tn=() _po_ti=()
        for _c in "${_po_f[@]}"; do
          _i=${PO_CT[$_c]-x}; _po_tn[$_i]=$(( ${_po_tn[$_i]-0} + 1 ))
        done
        [ -z "${_po_tn[x]-}" ] || _po_body=""
        _po_rl="--reverse||${base:+$base..}HEAD $HR_EXCL"
        [ -n "${_BC_MEMO[$_po_rl]+set}" ] || _po_body=""
        _po_rl=${_BC_MEMO[$_po_rl]-}
        for _c in "${_po_f[@]}"; do
          _i=${PO_CT[$_c]-x}
          [ "${_po_tn[$_i]}" -ge 2 ] || continue
          case "$N$_po_rl$N" in *"$N$_c$N"*) _po_ti[$_i]=$(( ${_po_ti[$_i]-0} + 1 )) ;; esac
          [ "${_po_ti[$_i]-0}" -lt 2 ] || _po_body=""
        done
      fi
    fi
    [ -z "$_po_body" ] || PO_W+="u$_po_k$T${U_KEY[_po_k]}$T$_po_body$N"
    fi
    # THE OUTCOME, a hit's or a miss's, applied with today's counters. EVERY VIOLATION ROUTES THROUGH
    # `_report`: the pre-anchor path once duplicated the waiver bookkeeping inline, beside a helper
    # that exists so a new violation class cannot be added on a path that forgets the registry.
    case $_po_kind in
      unbuilt) unbuilt=$((unbuilt+1)) ;;
      truncated) truncated=$((truncated+1)); unbuilt=$((unbuilt+1)) ;;
      rootbuilt) inrange_ids="$inrange_ids $id"; unbuilt=$((unbuilt+1)) ;;
      preanchor)
        preanchor_hits=$((preanchor_hits+1)); inrange_ids="$inrange_ids $id"; PO_SHAS+=" $_po_c1"
        _report "  $id — BUILT at $PO_M$_po_c1$PO_M BEFORE this build's folder existed, so no spec for it can have existed either" ;;
      nospec)
        inrange_ids="$inrange_ids $id"; PO_SHAS+=" $_po_c1 $_po_c2"
        _report "  $id — BUILT at $PO_M$_po_c1$PO_M with NO tracked spec at that commit's parent $PO_M$_po_c2$PO_M; the spec was written after the code, which is the same act with the record written last" ;;
      spec)
        inrange_ids="$inrange_ids $id"
        case "$_po_st" in
          MISSING|THIN)
            PO_SHAS+=" $_po_c1 $_po_c2"
            _report "  $id — BUILT at $PO_M$_po_c1$PO_M against a spec that graded $_po_st at the parent $PO_M$_po_c2$PO_M ($_po_sp); nothing stated what done meant for it before it was built" ;;
        esac ;;
    esac
  done
done

# S6 - THE SHORT SHAS, all of them by one `log --no-walk=unsorted --format=%h`, in argument order;
# `rev-parse --short` takes one revision. The log prints a repeated sha once, so each distinct sha is
# passed once and every row is filled from the sha-to-short map. A batch that does not answer one
# line per sha falls back to one `rev-parse --short` per sha, as before.
if [ -n "${PO_SHAS// /}" ]; then
  declare -A _po_seen=(); _po_u=(); _po_sh=()
  for _c in $PO_SHAS; do [ -n "${_po_seen[$_c]-}" ] || { _po_seen[$_c]=1; _po_u+=("$_c"); }; done
  mapfile -t _po_sh < <(GIT log --no-walk=unsorted --format=%h "${_po_u[@]}" -- 2>/dev/null)
  if [ "${#_po_sh[@]}" -ne "${#_po_u[@]}" ]; then
    _po_sh=(); for _c in "${_po_u[@]}"; do _po_sh+=("$(GIT rev-parse --short "$_c")"); done
  fi
  for _i in "${!_po_u[@]}"; do
    previews=${previews//"$PO_M${_po_u[_i]}$PO_M"/"${_po_sh[_i]%$'\r'}"}
    violations=${violations//"$PO_M${_po_u[_i]}$PO_M"/"${_po_sh[_i]%$'\r'}"}
  done
fi

# ------------------------------------------------------------------------------- THE LIVENESS LINE
# ONE COUNT PER POPULATION THIS LEG WALKS, because a liveness line naming fewer populations than the
# check walks is a partial probe reporting as a whole one. This comment said "THREE COUNTS" while the
# line below printed four, from before `skipped_norun` existed; TOOL-aStagedLane-1's S3 read the
# comment rather than the line and inherited the miscount into its own scope item. Do not write the
# number here again — the line is two inches below and cannot go stale.
# `unbuilt` is the population step 1 drops: a unit whose build commit is outside its own range.
#
# DO NOT READ A NON-ZERO `unbuilt` AS BENIGN. It is the ordinary shape for a RESUMED build, and it is
# ALSO what a widened exclusion set looks like — every commit falls inside the excluded surface, no
# build commit is found, and the leg reports a clean bill with a count a reader has been taught to
# ignore. An earlier revision of this comment said only the benign half, which is why the exclusion
# set is now printed beside it.
# THE EXCLUSION SET IS PRINTED, and that is not decoration. It is composed from two conf keys the
# GRADED RUN can commit, so widening `GENERATED_INDEXES` to something like `tools:g memory:g` turns a
# real violation green — and the only trace was the `unbuilt-in-range` count, which this file's own
# comment teaches a reader is the ordinary shape for a resumed build. Naming the set makes a widened
# one visible in the one line an operator actually reads. It does not PREVENT the widening: the conf
# is inside the run's reach and protocol section 1 cost 2 concedes exactly that, so what this buys is
# a trace, not a guard, and saying which is the point.
# SIX COUNTS, one per population this leg walks, and `skipped_norun` is GONE rather than pinned at
# zero: S1 grades those builds and S2b routes an unusable base to the folder anchor, so every path
# that once incremented it is closed. A field that can only ever print 0 is a dead probe whatever
# value it shows, and this file's own doctrine is that a probe which cannot move says so.
# A STALE WAIVER REDS. A row naming a unit this leg no longer reports has outlived its reason, and an
# exemption nobody re-checks silently widens the surface it was written to narrow.
# IN RANGE MODE A ROW NAMING A UNIT OUTSIDE THE RANGE IS NOT JUDGED (TOOL-dUnstuckLanding-17 S3). That
# unit's build commit is on the advertised tip, so this run never graded it and cannot say whether
# its waiver still describes a violation; calling the row stale would red every closing run on a
# registry it did not write. It is COUNTED on the summary line instead. WHOLE mode judges as before.
stale=""
for _w in $waived_ids; do
  case " $waived_seen " in *" $_w "*) continue ;; esac
  if [ "$HR_MODE" = range ]; then
    case " $inrange_ids " in *" $_w "*) ;; *) not_judged=$((not_judged+1)); continue ;; esac
  fi
  stale="$stale $_w"
done
if [ -n "$BYPASS_ANCHOR" ]; then
  _unw_field="$unw_n unwitnessed pass commit(s) in $bypass_graded build range(s) past the Commit-Checked anchor ${BYPASS_ANCHOR:0:8}, hooks.bypass $BYPASS_POLICY at HEAD"
else
  _unw_field="no Commit-Checked anchor in HEAD's history, so no build range is graded for unwitnessed pass commits"
fi
echo "pass-order: graded $graded closed unit(s) · $skipped_cutoff build(s) skipped by the $PASS_ORDER_CUTOFF cutoff · $norun_graded build(s) graded with no run-state file · $unbuilt unit(s) unbuilt-in-range · $preanchor_hits pre-anchor violation(s) · $waived_n waived by $WAIVER_FILE · $truncated probe(s) truncated at the $PREANCHOR_CAP-commit cap · $HR_FIELD · $not_judged waivers not judged · $_unw_field"
echo "pass-order: the record surface excluded from build-commit selection was: <build folder> <every build's BACKLOG.md and README.md> $(printf '%s ' $GENERATED_INDEXES $SHARED_RECORDS)"

if [ "$PREVIEW" = 1 ]; then
  echo "pass-order --preview: every violation the predicate finds, waived or not:${previews:-
  (none)}"
  [ -n "$stale" ] && echo "pass-order --preview: waiver rows matching nothing:$stale"
  [ -n "$unwitnessed" ] && echo "pass-order --preview: unwitnessed pass commits, under hooks.bypass $BYPASS_POLICY:$unwitnessed"
  echo "pass-order --preview: exit status is NOT set in this mode"
  exit 0
fi

# S7 - THE ONE WRITE, past every refusal and `--preview`, and only while HEAD still reads G: every
# item this run computed that was not a hit, the anchors at G, then G as this worktree's tip.
if [ "$PO_ON" = 1 ]; then
  if [ -n "$PO_ANC_W" ] && { [ "$L" != "$G" ] || [ "$PO_NA" = 1 ]; }; then
    PO_W+="a${T}anchors$T$MEMORY_ROOT$T$G$T${PO_ANC_W# }$N"
  fi
  if { [ -n "$PO_W" ] || [ "$L" != "$G" ]; } && read_bh_info HEAD && [ "$BH_OID" = "$G" ]; then
    printf '%s' "$PO_W" > "$PS_DIR/hs-w"
    write_hs_items "$PS_DIR/hs-w" "$G" >/dev/null 2>&1 || :
  fi
fi

if [ -n "$unwitnessed" ] && [ "$BYPASS_POLICY" != refused ]; then
  echo "pass-order: note — hooks.bypass is $BYPASS_POLICY at HEAD, so these pass commits made past the commit check are listed and not refused:$unwitnessed"
fi

if [ -n "$stale" ]; then
  echo "pass-order FAILED — $WAIVER_FILE waives unit(s) this leg no longer reports as a violation, and a stale exemption widens the surface it was written to narrow:$stale"
  exit 1
fi

if [ -n "$violations" ]; then
  echo "pass-order FAILED — a unit was BUILT before a conforming spec for it existed:$violations"
  exit 1
fi

if [ -n "$unwitnessed" ] && [ "$BYPASS_POLICY" = refused ]; then
  echo "pass-order FAILED — hooks.bypass is refused at HEAD, and these pass commits carry no Commit-Checked: trailer, so each was made past the commit check:$unwitnessed"
  exit 1
fi
exit 0
