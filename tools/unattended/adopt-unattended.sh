#!/usr/bin/env bash
# adopt-unattended.sh — install the unattended-run kit's project-facing surface.
#
#   <prefix>/unattended/adopt-unattended.sh            # render {skill_home}/unattended/SKILL.md ($GOV_SKILL_HOME, default .claude/skills)
#   <prefix>/unattended/adopt-unattended.sh --check    # verify the rendered Skill still matches the kit + conf
#
# Exit 0 = rendered / in sync · 1 = drift or a missing prerequisite · 2 = misconfigured.
#
# `--check` is the merge-bar arm. It renders to a temp file and DIFFS, so a hand-edited Skill reds
# instead of being quietly accepted. Both sides are CR-normalised, because a byte-comparing gate
# needs both halves: the `eol=lf` pin so the committed bytes are right, AND normalisation in the
# comparison so a Windows checkout does not report every line of an untouched file as drift.
#
# NO `fail()` HELPER, deliberately. `check-arms.py` discovers any tracked `*.sh` that defines one and
# calls `fail <n> "` as a GATE needing an armed sibling test, and an adopter is not a gate. The two
# existing adopters use plain `echo` + `exit` for the same reason; this is the third instance of a
# shape, not a new one.
set -u
MODE="${1-}"
case "$MODE" in
  ""|--check) ;;
  *) echo "usage: $0 [--check]"; exit 2 ;;
esac

# THE KIT DIR IS RESOLVED FIRST, BEFORE ANY `cd`. The walk below starts here, and the `cd "$ROOT"`
# further down re-anchors the cwd — which is precisely what used to make this derivation depend on
# how the adopter was INVOKED. See the strip note below.
KIT_DIR="$(cd "$(dirname "$0")" && pwd)"

ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || { echo "unattended: not a git repo"; exit 2; }
ROOT="$(cd "$ROOT" && pwd)"

# WHICH TREE AM I ALLOWED TO TOUCH — asked FIRST, before anything else is read. The ordering is
# load-bearing: running this from a repo that does not own the kit used to reach the conf check
# first, whose message ("no .unattended.conf at the repo root") sends the operator to create a conf
# in the very repo the adopter must not adopt. Measured by the e2e's foreign-repo arm.
#
# THIS USED TO BE `KIT_REL=${KIT_DIR#"$ROOT"/}` AND THAT WAS A DEFECT, not a shortcut. The two
# operands are two spellings of one directory whenever the adopter is invoked by ABSOLUTE path:
# `ROOT` carries git's flavor (`/c/Users/…/Temp/x`) and `KIT_DIR` the caller's (`/tmp/x`), `/tmp`
# being an MSYS MOUNT POINT rather than a symlink, so the strip no-ops, `KIT_REL` comes out absolute,
# and the refusal below fires for a kit that is perfectly well inside the repo. Invoked RELATIVELY it
# worked, because the old `cd "$ROOT"` ran first and re-anchored `dirname "$0"` — so the bug was
# invisible to the documented invocation and visible to the e2e's two absolute-path arms. The old
# comment here claimed the shared `cd … && pwd` chain made both sides comparable; it does not, and
# claiming sufficiency is what kept this alive.
#
# So: NOTHING IS COMPARED AS A PATH STRING ANY MORE. Two different questions, two mechanisms.
#
# (1) WHAT PATH DO WE RENDER — a purely LOGICAL upward walk from the kit dir, building the relative
# path from basenames and stopping at the first `.git`. It compares nothing, so no pair of spellings
# can disagree. `-e` and not `-d`, because a linked worktree's `.git` is a FILE and this fleet nests
# worktrees inside the repository.
#
# THE WALK IS LOGICAL, NOT PHYSICAL, and that is the junction contract. `pwd` without `-P` keeps the
# path the caller traversed, so a kit dir that is a JUNCTION inside the adopting repo anchors to the
# ADOPTING repo — which is the install shape this fleet uses, and the codebase-map adopter's e2e
# scores a refusal of it as a FAILURE. Resolving physically would follow the link to the target and
# adopt the wrong tree, silently. Asking git instead is NOT an option and was measured: both
# `git rev-parse --show-prefix` after a `cd` and `git -C <junction> rev-parse --show-prefix` answer
# with the junction's TARGET.
KIT_ROOT=""; KIT_REL=""; _p="$KIT_DIR"
while : ; do
  _parent="$(dirname "$_p")"
  [ "$_parent" = "$_p" ] && break                     # filesystem root; no boundary found
  KIT_REL="$(basename "$_p")${KIT_REL:+/$KIT_REL}"
  if [ -e "$_parent/.git" ]; then KIT_ROOT="$_parent"; break; fi
  _p="$_parent"
done
if [ -z "$KIT_ROOT" ]; then
  echo "unattended: the kit at $KIT_DIR is not inside any git repository — refusing to touch anything."
  echo "  The walk up from the kit dir reached the filesystem root without finding a .git, so there"
  echo "  is no repo whose declarations this kit could install."
  exit 2
fi

# (2) IS THE KIT IN THE REPO WE ARE ADOPTING — repository IDENTITY, asked of git on BOTH sides so one
# speller answers both. `--path-format=absolute` is the load-bearing half, not decoration: bare
# `--git-common-dir` prints the RELATIVE `.git` from any toplevel, so two unrelated repositories both
# answer `.git` and compare EQUAL — the refusal would never fire — while a linked worktree answers an
# absolute path and would compare UNEQUAL to its own primary tree. Measured both ways on this fleet.
# `--absolute-git-dir` is NOT a substitute: in a linked worktree it names that worktree's private git
# dir, not the common one, so it would refuse the very install shape this fleet uses.
_kit_id="$(git -C "$KIT_ROOT" rev-parse --path-format=absolute --git-common-dir 2>/dev/null)" || _kit_id=""
_root_id="$(git -C "$ROOT" rev-parse --path-format=absolute --git-common-dir 2>/dev/null)" || _root_id=""
if [ -z "$_kit_id" ] || [ "$_kit_id" != "$_root_id" ]; then
  echo "unattended: the kit at $KIT_DIR belongs to another repository — refusing to touch either tree."
  echo "  You are standing in $ROOT. A kit outside the adopting repo would render a Skill whose"
  echo "  commands point at another checkout, and would install this repo's declarations into"
  echo "  somebody else's."
  exit 2
fi

# EVERY WRITE GOES TO $ROOT, THE OPERATOR'S TREE — never to $KIT_ROOT. The two are the same directory
# for an ordinary install and DIFFERENT working trees of one repository when the operator runs from a
# linked worktree, which the identity test above deliberately admits. `$KIT_ROOT` fed the walk and the
# comparison and has no further business here: writing there would put the rendered Skill and the
# committed protocol copy into a tree the operator is not standing in, at exit 0.
cd "$ROOT" || exit 2
# An UNSUPPORTED PREFIX. The kit path is interpolated into shell commands in the rendered Skill, so
# whitespace in it does not merely look wrong — it renders `bash my kit/unattended.sh --status`,
# which runs `bash my` with three arguments. Refuse rather than emit a Skill that misfires.
case "$KIT_REL" in
  *[[:space:]]*)
    echo "unattended: the kit path contains whitespace and is interpolated into shell commands: $KIT_REL"
    echo "  The rendered Skill would emit a command that word-splits. Install the kit at a path"
    echo "  with no spaces, or quote-harden the template first."
    exit 2 ;;
esac

# THE TOOL ROOT, derived exactly as `adopt-memory-tree.sh` derives it, and for the same reason: the
# Skill names the harness scripts, which live BESIDE this kit rather than inside it. Spelled as a
# literal they were gov's prefix plus `workflows/…` in every render, which resolves to nothing in a root install
# and disagreed with the build-method carrier that already spelled the same two paths through this
# placeholder. Two carriers, one route, two answers. Closing-review F6. That carrier now renders those
# citations through `derive_kit_paths`, the install receipt first, so this render does too
# (TOOL-dRenderedAnchor-6): `render_kit_cites` applies every citation the install holds, and the
# value below answers only a citation nothing holds. One route again, one answer.
TOOL_ROOT=${KIT_REL%/*}; [ "$TOOL_ROOT" = "$KIT_REL" ] && TOOL_ROOT=""   # "tools" at a prefix, "" at the root
[ -z "$TOOL_ROOT" ] || TOOL_ROOT="$TOOL_ROOT/"                          # trailing slash so a root install renders clean

TEMPLATE="$KIT_DIR/SKILL.template.md"
[ -f "$TEMPLATE" ] || { echo "unattended: SKILL.template.md is missing from the kit at $KIT_DIR"; exit 1; }

CONF="$ROOT/.unattended.conf"
[ -f "$CONF" ] || { echo "unattended: no .unattended.conf at the repo root — render it after adopting the project layer"; exit 1; }
# An interpolated key left UNSET keeps its own placeholder, so an undeclared value reds on the
# placeholder arm instead of rendering a clean sentence with a hole in it. Absence-of-placeholder is
# not presence-of-value, and "" made every such key invisible to the only check looking for it.
MEMORY_ROOT=memory; LANDER="{{LANDER}}"; KEEPALIVE_CREATE="{{KEEPALIVE_CREATE}}"
KEEPALIVE_DELETE="{{KEEPALIVE_DELETE}}"; KEEPALIVE_INTERVAL="{{KEEPALIVE_INTERVAL}}"
# TOOL-dDerivedDocket-5 - the DURABLE restart carrier keeps its placeholders on exactly the
# keepalive pair's terms, and that standing placeholder is the whole rollout: an adopter who
# upgrades with an existing conf takes the kit default `on`, declares no carrier, and reds THIS
# check rather than learning at its first hold that nothing will restart it. The switch itself
# is pre-set EMPTY, for ANCHOR_SCOPE's reason - it is not interpolated, it SELECTS.
RESUME_SCHEDULE=""; RESUME_SCHEDULE_CREATE="{{RESUME_SCHEDULE_CREATE}}"
RESUME_SCHEDULE_DELETE="{{RESUME_SCHEDULE_DELETE}}"
# TOOL-aPromptedMandate-5 - ANCHOR_SCOPE is the ONE interpolated key that must NOT keep its
# placeholder when undeclared. An adopter that declares it blank is the common case, which is
# legal and means the strict anchor; a placeholder there would red the placeholder arm for it.
ANCHOR_SCOPE=""
# TOOL-aNamedGesture-1 - AUTH_PARAM is the SECOND such key, and for the reason ANCHOR_SCOPE gives:
# an adopter that declares nothing is the ordinary case, so keeping the placeholder would red the
# placeholder arm for every such adopter. Pre-set EMPTY rather than to the default, because the default is written once, below,
# in the derivation - a pre-set default plus a blank-normalisation writes the same literal twice.
AUTH_PARAM=""
# MEMORY_TREE_DIR's override is read from the ENVIRONMENT, captured before the conf is sourced so a
# conf line cannot set it by accident: it is not a conf key, and check 22 of the kit gate reds a conf
# that sets an undocumented one. The probe that uses it runs further down, after every refusal the
# conf itself can cause.
_MTD_OVERRIDE=${MEMORY_TREE_DIR:-}
# shellcheck disable=SC1090
. "$CONF"
# THE EFFECTIVE CARRIER PAIR. With the switch OFF the render writes one FIXED literal in place of
# both tool names, so the Skill of a project that opted out says so in the sentence where a tool
# name would otherwise stand - rather than carrying a placeholder that reds the arm below, which
# is the one outcome an opt-out must not produce. Blank and absent both resolve to `on`, exactly
# as the driver resolves them, because the two readings disagreeing is how an adopter gets a
# green render for a switch the driver refuses.
RS_OFF_LITERAL="not scheduled: RESUME_SCHEDULE is off"
if [ "$RESUME_SCHEDULE" = off ]; then
  RESUME_SCHEDULE_CREATE="$RS_OFF_LITERAL"; RESUME_SCHEDULE_DELETE="$RS_OFF_LITERAL"
fi
# The EFFECTIVE scope, not the raw declaration. Absent, blank and misspelled all keep the strict
# anchor - the driver's own value guard falls through exactly this way - and the Skill has to state
# what the run will DO rather than what the file happens to say. Deriving it here also means the
# rendered sentence can never be a hole: there is no value of the key that produces an empty cell.
case "$ANCHOR_SCOPE" in
  published) ANCHOR_EFFECTIVE=published ;;
  local)     ANCHOR_EFFECTIVE=local ;;   # TOOL-aHomedAnchor-1 S6
  *)         ANCHOR_EFFECTIVE=default-branch ;;
esac
# TOOL-aNamedGesture-1 - the EFFECTIVE authorizing parameter, derived on the same terms and in the
# same place. THE KIT DEFAULT IS WRITTEN HERE AND NOWHERE ELSE IN THE REPOSITORY: both shipped confs
# declare the key BLANK, which is this layer's idiom for kit-owned, and the rendered Skill is where a
# reader learns the value. Absent and blank are the same answer deliberately - an adopter who has
# never heard of this key must receive a working Skill, not a hole in the sentence that authorizes
# every prompt-mode run.
case "$AUTH_PARAM" in
  "") AUTH_EFFECTIVE="--prompt" ;;
  *)  AUTH_EFFECTIVE="$AUTH_PARAM" ;;
esac
# A MALFORMED TOKEN, refused rather than rendered. Same shape as the kit-path refusal above and for
# the same reason: the value is interpolated into prose an agent acts on, so a value that breaks the
# prose breaks the authorization gesture. Four conditions, each with its own reason:
#
#   no leading hyphen  the token is an argv flag an owner types and an agent tests the invocation
#                      for. A bare word reads as a positional argument and re-opens the inference
#                      from prose that the prompt path's own non-goal forbids. NOTE it is NOT
#                      justified by check 24 of check-unattended.sh, which binds its template path
#                      and therefore never sees a rendered value - that reason was written once in a
#                      draft of this unit and was false.
#   whitespace         the token is one argv word; two words render a fence naming two things
#   a pipe             the token renders inside a markdown table row, which a pipe closes
#   a backtick         the token renders inside a code span, which a backtick closes
#
# `echo` and `exit`, never a `fail()`: this file deliberately defines no such helper, per the note at
# its head, and defining one would put it in check-arms.py's population.
case "$AUTH_EFFECTIVE" in
  -*) ;;
  *)  echo "unattended: AUTH_PARAM does not begin with a hyphen and so is not a flag: $AUTH_EFFECTIVE"
      echo "  The rendered Skill would tell an agent to look for a positional argument, which is"
      echo "  indistinguishable from ordinary prose. Declare a flag-shaped token."
      exit 2 ;;
esac
case "$AUTH_EFFECTIVE" in
  *[[:space:]]*|*"|"*|*'`'*)
      echo "unattended: AUTH_PARAM contains whitespace, a pipe or a backtick: $AUTH_EFFECTIVE"
      echo "  It is interpolated into a markdown table row and a code span in the rendered Skill,"
      echo "  and each of those three characters ends one of them early."
      exit 2 ;;
esac

# MEMORY_TREE_DIR — the directory holding the memory-tree kit's `gotchas.py`, which the Skill's
# bug-class checklist names by path. PROBED, never derived from TOOL_ROOT: an adopter may install
# that kit FLAT in its tool root, and both adopters measured when this was written do, so TOOL_ROOT
# plus `memory-tree/` named a file neither of them had and the Skill told every run to execute it.
# The first TRACKED of the nested and the flat spelling wins. Neither is a REFUSAL that names the
# override, and nothing is written, because a guessed path renders a command that runs nothing and
# reads exactly like a clean checklist. The review-harness kit's parity script probes the same way
# for the same line in the build harness, so the two carriers of one command cannot disagree.
#
# The override is asserted exactly as a probe answer is. It is an ENVIRONMENT variable and a
# hand-install channel only: `--check` re-derives on every run, so a tree whose bar needs the
# override has to export it for the gate as well.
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
# THE CITATION RESOLVER AND ITS APPLY STEP (TOOL-dRenderedAnchor-6 S5), INLINED byte-identically from
# the canonical copies named on their marker lines and gated by the resolve-python self-test's parity
# table. `derive_kit_paths` prints one `<cite><TAB><path>` line per `{{TOOL_ROOT}}<home>/<file>`
# citation of the Skill's template that this install HOLDS, its receipt row first; `render_kit_cites`
# applies those lines alone to `render`'s buffer, so the Skill names the harness paths govkit wrote.
# `check_kit_cites` (TOOL-dRenderedAnchor-7 S4) refuses, before anything is written, a line of those
# whose path holds a character outside the path set this file refuses for its own values.
# >>> derive_kit_paths — canonical copy: render-doc.sh in gov's lib dir (byte-identical; gated)
# `derive_kit_paths <python> <kit dir> <template>...` prints the KIT_PATHS `render_doc` applies: one
# `{{TOOL_ROOT}}<home>/<file><TAB><path>` line per such citation in the templates that this install
# RESOLVES through `resolve_kit_dir`, receipt row first, so a per-entry `prefix` or `kit` override
# is honoured where govkit records it, per row. Then one bare `{{TOOL_ROOT}}<TAB><prefix>/` line when
# the receipt carries a top-level `prefix`, read as JSON and never grepped, because a FLAT install's
# kit directory has an empty parent (TOOL-aRepatriatedFork-10 S6). A citation nothing resolves gets
# no line and falls through to that prefix, or to the caller's parent-derived `TOOL_ROOT`.
# TOOL-aRepatriatedFork-42: between the two, one line per ADOPTER-DECLARED placeholder the templates
# cite. Its value is the answer the playbook-render engine gives through `--answers`, reached through
# `resolve_kit_dir`, so the render and the charter state one answer and nothing here re-reads
# deploy.toml. A kit the tree did not select, a tree with no deploy.toml and an install with no
# engine each render the placeholder's stated phrase, which names no path; a selected kickoff kit
# with no answer, and every refusal of the engine's, is a named refusal.
# rev-3, the closing review. Every printed value is ONE line or a named refusal (C1). An engine
# below 1.11, whose `--answers` cannot speak the keys asked here, counts as no engine (C2, I1). Both
# pipes are UTF-8 whatever the code page (C3, I2). The kickoff answers take govkit's per-entry
# overlay, and a memory root declared apart from the conf must equal it (C4). A repo-relative skill
# renders only where git tracks it (I3). The two protocols render the path of their kit's
# `rendered` receipt row, the destination govkit wrote, or a phrase (C5, I4). The source repo, with
# no row to answer, renders the review protocol at the memory root's guides/REVIEW-PROTOCOL.md.
derive_kit_paths() {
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
  MT_MEMORY_ROOT="${MEMORY_ROOT:-}" "$1" -c "${_rkd%$'\n'}"'
import json
import os
import pathlib
import re
import subprocess
import sys
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")


def emit(p, v):
    if re.search(r"[\t\r\n]", v):
        sys.exit("memory-tree render: REFUSED, the value for %s carries a tab, CR or newline (%r), "
                 "and a render line holds one line, so it would cut every doc it reaches. Answer "
                 "it on one line" % (p, v))
    print("%s\t%s" % (p, v))


kit = pathlib.Path(sys.argv[1]).absolute()
root = next((p for p in (kit, *kit.parents) if (p / ".git").exists()), kit)
cites = []
seen = ""
for t in sys.argv[2:]:
    try:
        text = pathlib.Path(t).read_text(encoding="utf-8")
    except OSError:
        continue
    seen += text
    for m in re.finditer(r"\{\{TOOL_ROOT\}\}([\w.-]+)/([\w.-]+)", text):
        if m.group(0) not in cites:
            cites.append(m.group(0))
for cite in cites:
    home, anchor = cite[len("{{TOOL_ROOT}}"):].split("/")
    try:
        path = (resolve_kit_dir(home, anchor, kit) / anchor).relative_to(root)
    except (LookupError, ValueError):
        continue
    emit(cite, path.as_posix())
try:
    receipt = json.loads((root / ".governance" / "install.json").read_text(encoding="utf-8"))
    # A source-mode receipt records the plan of gov over its own tree and installs nothing, so it
    # reads as absent: the source repo renders as it does with no receipt (TOOL-dSafePassage-26 S27).
    if receipt.get("mode") == "source":
        receipt = {}
    rows, pfx = list(receipt.get("files") or []), receipt.get("prefix")
except (OSError, ValueError, AttributeError, TypeError):
    rows, pfx = [], None


def rendered_at(eid, template):
    for row in rows:
        if not isinstance(row, dict) or row.get("kit") != eid or row.get("role") != "rendered":
            continue
        if str(row.get("source") or "").split("/")[-1] != template:
            continue
        dest = pathlib.PurePosixPath(str(row.get("path") or ""))
        if dest.parts and not dest.is_absolute() and ".." not in dest.parts and ":" not in str(dest):
            return dest.as_posix()
    return None


said = {
    "{{GATE_RUNNER}}": "the merge bar of this repo",
    "{{MANIFEST_PATH}}": "the kickoff manifest of this repo",
    "{{KICKOFF_SKILL}}": "the session-kickoff skill",
    "{{REVIEW_PROTOCOL}}": "the review protocol of this repo",
    "{{UNATTENDED_PROTOCOL}}": "the unattended-run protocol of this repo",
    "{{SPEC_TOKEN_CHECKER}}": "The spec-token checker of the shipping repo, not installed here,",
}
floor = (1, 11)
need = [p for p in said if p in seen]
got = {
    "{{REVIEW_PROTOCOL}}": rendered_at("review-harness", "REVIEW-PROTOCOL.template.md"),
    "{{UNATTENDED_PROTOCOL}}": rendered_at("unattended", "PROTOCOL.template.md"),
}
eng = None
if need and (root / ".governance" / "deploy.toml").is_file():
    try:
        eng = resolve_kit_dir("playbook", "render_playbook.py", kit) / "render_playbook.py"
    except LookupError as e:
        sys.stderr.write("memory-tree render: %s, so each adopter path states its phrase\n" % e)
if eng is not None:
    m = re.search(r"^KIT_PLAYBOOK_RENDER_VERSION = \"([0-9.]+)\"",
                  eng.read_text(encoding="utf-8", errors="replace"), re.M)
    if not m or tuple(int(x) for x in m.group(1).split(".") if x) < floor:
        sys.stderr.write("memory-tree render: the playbook-render engine at %s is %s, below the %s "
                         "whose --answers this render asks, so each adopter path states its phrase. "
                         "Update it: govkit update --kits playbook-render\n"
                         % (eng.as_posix(), m.group(1) if m else "unversioned",
                            ".".join(str(x) for x in floor)))
        eng = None
if eng is not None:
    ek = "kit.kickoff-manifest."
    r = subprocess.run([sys.executable, str(eng), "--target", str(root), "--answers", "GATE_RUNNER",
                        "MEMORY_ROOT", "kit.memory-tree.memory_root", "kits", "gov_source",
                        ek + "manifest_path", ek + "user_skills"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env=dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8"))
    if r.returncode:
        sys.exit("memory-tree render: REFUSED, the playbook-render engine gave no answers: %s"
                 % ((r.stderr or "").strip() or (r.stdout or "").strip() or "exit %d" % r.returncode))
    ans = json.loads(r.stdout)
    kits = set(ans["kits"])
    conf = os.environ.get("MT_MEMORY_ROOT", "")
    for key in ("MEMORY_ROOT", "kit.memory-tree.memory_root"):
        if conf and ans[key] and ans[key] != conf:
            sys.exit("memory-tree render: REFUSED, the memory root has two values: .memory-tree.conf "
                     "says MEMORY_ROOT=%s and the playbook engine answers %s = %s from "
                     ".governance/deploy.toml. These docs land under the conf root, so make the two "
                     "one value" % (conf, key, ans[key]))
    if "kickoff-manifest" in kits:
        for key, p in ((ek + "manifest_path", "{{MANIFEST_PATH}}"), (ek + "user_skills", "{{KICKOFF_SKILL}}")):
            if p in need and not ans[key]:
                sys.exit("memory-tree render: REFUSED, kickoff-manifest is selected and "
                         ".governance/deploy.toml answers no %s, under [answers] or "
                         "[kit.kickoff-manifest], so %s has no declared path. Answer it there; this "
                         "render does not guess one" % (key[len(ek):], p))
    skill = None
    if "kickoff-manifest" in kits and ans[ek + "user_skills"]:
        skill = "%s/session-kickoff/SKILL.md" % ans[ek + "user_skills"]
        if not re.match(r"~|/|[A-Za-z]:[/\\]", skill):
            tracked = subprocess.run(["git", "-C", str(root), "ls-files", "--", skill],
                                     capture_output=True, text=True, encoding="utf-8", errors="replace")
            skill = skill if (tracked.stdout or "").strip() else None
    got.update({
        "{{GATE_RUNNER}}": ans["GATE_RUNNER"],
        "{{MANIFEST_PATH}}": "kickoff-manifest" in kits and ans[ek + "manifest_path"],
        "{{KICKOFF_SKILL}}": skill,
        "{{SPEC_TOKEN_CHECKER}}": ans["gov_source"] == "." and "{{TOOL_ROOT}}check-spec-tokens.py",
        "{{REVIEW_PROTOCOL}}": got["{{REVIEW_PROTOCOL}}"] or (ans["gov_source"] == "." and "{{MEMORY_ROOT}}/guides/REVIEW-PROTOCOL.md"),
    })
for p in need:
    emit(p, "`%s`" % got[p] if got.get(p) else said[p])
pfx = str(pfx or "").strip("/")
if pfx and pfx != ".":
    emit("{{TOOL_ROOT}}", "%s/" % pfx)
' "$2" "${@:3}"
}
# <<< derive_kit_paths
# >>> render_kit_cites — canonical copy: render-doc.sh in gov's lib dir (byte-identical; gated)
# `render_kit_cites` rewrites the CALLER's `out`, by dynamic scope as `render_doc` reads the caller's
# KIT_REL, with every `{{TOOL_ROOT}}<home>/<file><TAB><path>` line of KIT_PATHS, each cite replaced
# whole. A bare `{{TOOL_ROOT}}` line and an adopter-placeholder line are left unapplied: the caller
# derives its tool root from its own location, and a receipt prefix beside it is a second answer.
render_kit_cites() {
  local kp kv
  while IFS=$'\t' read -r kp kv; do
    case "$kp" in '{{TOOL_ROOT}}'?*) out=${out//"$kp"/"$kv"} ;; esac
  done <<<"${KIT_PATHS//$'\r'/}"
}
# <<< render_kit_cites
# >>> check_kit_cites — canonical copy: render-doc.sh in gov's lib dir (byte-identical; gated)
# `check_kit_cites <label> <kit paths>` returns 2 at the first `{{TOOL_ROOT}}<home>/<file>` line
# whose path is empty or holds a character outside [A-Za-z0-9._/+@-], printing one line naming the
# cite and the path, and 0 otherwise. It reads exactly the lines `render_kit_cites` applies: a bare
# `{{TOOL_ROOT}}` line and an adopter-placeholder line carry phrases with spaces, never applied here.
check_kit_cites() {
  local kp kv
  while IFS=$'\t' read -r kp kv; do
    case "$kp" in '{{TOOL_ROOT}}'?*) ;; *) continue ;; esac
    case "$kv" in
      ''|*[!A-Za-z0-9._/+@-]*)
        echo "$1: the citation $kp resolves to '$kv', which is empty or holds a character outside [A-Za-z0-9._/+@-]. A citation lands in a JS string literal and in commands an agent runs, where a quote ends the string and a space splits the command. Fix the install receipt row that places it."
        return 2 ;;
    esac
  done <<<"${2//$'\r'/}"
  return 0
}
# <<< check_kit_cites
check_tracked() { git ls-files --error-unmatch -- ":(literal)$1" >/dev/null 2>&1; }
MEMORY_TREE_DIR=""
if [ -n "$_MTD_OVERRIDE" ]; then
  _mtd=${_MTD_OVERRIDE%/}
  case "$_mtd" in
    *[!A-Za-z0-9._/+@-]*)
      echo "unattended: MEMORY_TREE_DIR holds a character outside [A-Za-z0-9._/+@-]: $_mtd"
      echo "  It is interpolated into a shell command in the rendered Skill, where a space splits it."
      exit 2 ;;
  esac
  if check_tracked "$_mtd/gotchas.py"; then MEMORY_TREE_DIR="$_mtd"
  else
    echo "unattended: MEMORY_TREE_DIR is set to '$_MTD_OVERRIDE', and '$_mtd/gotchas.py' is not tracked"
    echo "  in this repo. The Skill would tell every run to execute a checklist that does not exist."
    exit 2
  fi
else
  # TOOL-aRepatriatedFork-46: the memory-tree kit is found through the sibling-kit resolver, which
  # reads the install receipt before it probes beside this kit, rather than by typing its name.
  _mt_dir=""
  _mt_py=$(resolve_python 2>/dev/null) && _mt_dir=$(resolve_kit_dir "$_mt_py" memory-tree gotchas.py "$KIT_DIR" 2>/dev/null)
  for _c in ${_mt_dir:+"$_mt_dir/gotchas.py"} "${TOOL_ROOT}gotchas.py"; do
    if check_tracked "$_c"; then MEMORY_TREE_DIR=$(dirname "$_c"); break; fi
  done
  if [ -z "$MEMORY_TREE_DIR" ]; then
    echo "unattended: cannot derive MEMORY_TREE_DIR — neither the memory-tree kit's gotchas.py (install receipt, or beside this kit) nor"
    echo "  ${TOOL_ROOT}gotchas.py is tracked in this repo. The Skill names the memory-tree kit's"
    echo "  bug-class checklist by path, and a guessed path is a command that runs nothing."
    echo "  If that kit is installed somewhere else, set MEMORY_TREE_DIR=<the directory holding"
    echo "  gotchas.py> and re-run. Nothing was written."
    exit 2
  fi
fi

# THE SKILL'S HARNESS CITATIONS (TOOL-dRenderedAnchor-6 S5), derived over the Skill's template alone:
# it is the one template this adopter renders that takes `TOOL_ROOT`, the fixture templates carry
# `{{KIT_DIR}}` only and the copied ones no placeholder. Derived here, before both modes, so
# `--check` grades exactly what a render writes. No python, or a derivation that fails, is exit 2,
# the misconfigured code; the resolver or the derivation prints the reason. So is a citation whose
# receipt-held path leaves [A-Za-z0-9._/+@-], which `check_kit_cites` names: the Skill tells an agent
# to run it, where a space splits the command (TOOL-dRenderedAnchor-7 S4).
_cite_py=$(resolve_python) || exit 2
KIT_PATHS=$(derive_kit_paths "$_cite_py" "$KIT_DIR" "$TEMPLATE") || exit 2
check_kit_cites unattended "$KIT_PATHS" || exit 2

# THE STAMP — TOOL-aRepatriatedFork-24 S3. The shipped example spells `{{TOOL_ROOT}}` in LANDER,
# GATE_CMD and WIRING_CHECK, and `{{MEMORY_TREE_DIR}}` for the generator in GENERATED_INDEXES. It
# used to spell the authoring repo's own paths, which resolved to nothing at any other prefix, and
# the driver EXECUTES three of the four values while the fourth keys a refusal. This adopter knows
# both values, derived above, so it writes them into the conf the operator copied, as the
# codebase-map adopter stamps MAP_DIFF_CMD. Only a line of one of those four keys that still carries
# a token is rewritten, so a conf the project already owns is never touched. NO `sed`, for the reason
# that adopter gives: a replacement grammar turns a path into a different path. Nothing is claimed
# until it is read back. `--check` NEVER writes: it refuses a conf that still carries a token, which
# is a driver that would run a brace.
STAMP_RE='^(LANDER|GATE_CMD|WIRING_CHECK|GENERATED_INDEXES)=.*[{][{](TOOL_ROOT|MEMORY_TREE_DIR)[}][}]'
if _stamp=$(grep -nE "$STAMP_RE" "$CONF") && [ -n "$_stamp" ]; then
  if [ "$MODE" = "--check" ]; then
    echo "unattended: .unattended.conf still carries a path token this adopter stamps — run $0 to write this install's paths:"
    printf '%s\n' "$_stamp" | tr -d '\r' | sed 's/^/    /'
    exit 1
  fi
  case "$TOOL_ROOT$MEMORY_TREE_DIR" in
    *[!A-Za-z0-9._/+@-]*)
      echo "unattended: cannot stamp .unattended.conf — the tool root '$TOOL_ROOT' or MEMORY_TREE_DIR '$MEMORY_TREE_DIR'"
      echo "  holds a character outside [A-Za-z0-9._/+@-], and the stamped values are shell commands."
      exit 2 ;;
  esac
  while IFS= read -r _line || [ -n "$_line" ]; do
    case "$_line" in
      LANDER=*|GATE_CMD=*|WIRING_CHECK=*|GENERATED_INDEXES=*)
        _line=${_line//\{\{TOOL_ROOT\}\}/"$TOOL_ROOT"}
        _line=${_line//\{\{MEMORY_TREE_DIR\}\}/"$MEMORY_TREE_DIR"} ;;
    esac
    printf '%s\n' "$_line"
  done < "$CONF" > "$CONF.new" && mv "$CONF.new" "$CONF" \
    || { rm -f "$CONF.new"; echo "unattended: could not write the stamp into $CONF"; exit 1; }
  if grep -qE "$STAMP_RE" "$CONF"; then
    echo "unattended: the stamp did not land — .unattended.conf still carries a path token after the rewrite"; exit 1
  fi
  # The render below reads LANDER from memory, sourced before the stamp: the same substitution.
  LANDER=${LANDER//\{\{TOOL_ROOT\}\}/"$TOOL_ROOT"}
  echo "unattended: stamped this install's paths into .unattended.conf (tool root '${TOOL_ROOT:-the repo root}', memory-tree '$MEMORY_TREE_DIR')"
fi

SKILL_REL="${GOV_SKILL_HOME:-.claude/skills}/unattended/SKILL.md"
SKILL_OUT="$ROOT/$SKILL_REL"
SKILL_DIR="${SKILL_OUT%/SKILL.md}"
PROTO_SHIP="$KIT_DIR/PROTOCOL.template.md"
PROTO_REL="$MEMORY_ROOT/guides/UNATTENDED-PROTOCOL.md"
PROTO_OUT="$ROOT/$PROTO_REL"
# the THIRD artifact. COPIED rather than rendered, for the reason the
# protocol is: it carries no placeholder, so a render step would be a second spelling of `cat`.
PBT_SHIP="$KIT_DIR/PLAYBOOK-TEMPLATE.template.md"
PBT_REL="$MEMORY_ROOT/guides/PLAYBOOK-TEMPLATE.md"
PBT_OUT="$ROOT/$PBT_REL"
# the FOURTH artifact (TOOL-dFoldedVerdict-5). The protocol's section 7 moved here so a contract
# sitting at its byte cap EXACTLY could be amended again. Copied like the two above it and for the
# same reason: it carries no placeholder, so rendering would be a second spelling of `cat`.
VERBS_SHIP="$KIT_DIR/VERBS.template.md"
VERBS_REL="$MEMORY_ROOT/guides/UNATTENDED-VERBS.md"
VERBS_OUT="$ROOT/$VERBS_REL"
# the SIXTH artifact, and the verb carrier's twin. The protocol stood 1,116 bytes under its cap
# with the stop contract still to write, so the codes, the release conditions, the lease and the
# resume matrix go here and the protocol keeps two pointers. Copied rather than rendered, for the
# reason the three above it are: it carries no placeholder, so a render step would be a second
# spelling of `cat`.
STOPS_SHIP="$KIT_DIR/STOPS.template.md"
STOPS_REL="$MEMORY_ROOT/guides/UNATTENDED-STOPS.md"
STOPS_OUT="$ROOT/$STOPS_REL"
# the SEVENTH artifact, the ask guide (TOOL-dDerivedDocket-20 S4). The ask contract - routes,
# orientation, owner-call parking, discovery filing and the asks-disposed terms - did not fit in a
# protocol a kilobyte under its cap. Copied rather than rendered, for the reason the four above it
# are: it carries no placeholder, so a render step would be a second spelling of `cat`.
ASKS_SHIP="$KIT_DIR/ASKS.template.md"
ASKS_REL="$MEMORY_ROOT/guides/UNATTENDED-ASKS.md"
ASKS_OUT="$ROOT/$ASKS_REL"
# the FIFTH artifact (TOOL-dRetiredFork-12), and the only one besides the Skill that is RENDERED
# rather than copied: it carries `{{KIT_DIR}}` five times. It also lands inside the kit directory
# rather than under the memory root, because it is a fixture the kit's own validity gate reads.
FIXTURE_SHIP="$KIT_DIR/playbook.fixture.template.md"
FIXTURE_REL="$KIT_REL/playbook.fixture.md"
FIXTURE_OUT="$KIT_DIR/playbook.fixture.md"

# NON-ZERO on a failed substitution. A conf value carrying the s||| delimiter makes sed exit 1 while
# the trailing `tr` still exits 0, so the adopter wrote a ZERO-BYTE Skill and --check then diffed
# empty against empty and certified it. pipefail plus the emptiness refusal below turn that silent
# truncation into a loud one. Escaping the values themselves is tracked separately.
render() { # [template] -> stdout; LF only (the render is pinned eol=lf in .gitattributes)
  # The template is an ARGUMENT now, defaulting to the Skill's so every existing caller is
  # unchanged. Two artifacts carry placeholders, and a second copy of this function is the last
  # thing this file needs -- the escaping commentary below is the reason why.
  local TEMPLATE=${1:-$TEMPLATE}
  # NO `sed`. Conf values are FREE PROSE, and unescaped they landed in `s|…|…|` where a `|` closes
  # the delimiter (sed exits 1, the trailing `tr` exits 0, so a ZERO-BYTE Skill was written and
  # `--check` certified it) and an `&` re-inserts the whole match. Two attempts to escape around that
  # were wrong — one replaced `| & \` with a bare `&` and corrupted values worse than no escaping —
  # because the count of backslash-consuming layers between the source and the regex engine was not
  # knowable. So the engine that needs them is gone.
  #
  # THE REPLACEMENT MUST BE QUOTED. Bash 5.1 gave pattern substitution a sed-like `&` meaning "the
  # matched text"; quoting any part of the replacement inhibits it. Measured on 5.3.9 with V='a&b':
  # unquoted `${t//\{\{K\}\}/$V}` yields `a{{K}}b`, quoted yields `a&b`. A backslash is likewise
  # eaten unquoted and preserved quoted. The quotes are the fix, not decoration.
  local out
  # The `X` sentinel exists because `$( )` strips ALL trailing newlines: without it a template
  # ending in two blank lines renders with one, and the parity diff blames the author for it. `cat`
  # gets its own subshell and an explicit `exit 1`, because a substitution reports the LAST command's
  # status — printf's, always 0 — so the guard below was unreachable without it.
  out=$( cat "$TEMPLATE" || exit 1; printf X ) || return 1
  out=${out%X}
  out=${out//$'\r'/}
  out=${out//\{\{KIT_DIR\}\}/"$KIT_REL"}
  render_kit_cites
  out=${out//\{\{TOOL_ROOT\}\}/"$TOOL_ROOT"}
  out=${out//\{\{MEMORY_TREE_DIR\}\}/"$MEMORY_TREE_DIR"}
  out=${out//\{\{MEMORY_ROOT\}\}/"$MEMORY_ROOT"}
  out=${out//\{\{LANDER\}\}/"$LANDER"}
  out=${out//\{\{KEEPALIVE_CREATE\}\}/"$KEEPALIVE_CREATE"}
  out=${out//\{\{KEEPALIVE_DELETE\}\}/"$KEEPALIVE_DELETE"}
  out=${out//\{\{KEEPALIVE_INTERVAL\}\}/"$KEEPALIVE_INTERVAL"}
  out=${out//\{\{RESUME_SCHEDULE_CREATE\}\}/"$RESUME_SCHEDULE_CREATE"}
  out=${out//\{\{RESUME_SCHEDULE_DELETE\}\}/"$RESUME_SCHEDULE_DELETE"}
  out=${out//\{\{ANCHOR_SCOPE\}\}/"$ANCHOR_EFFECTIVE"}
  # LAST, deliberately. Substitutions run in sequence over one string, so a value carrying another
  # key's placeholder text would be re-substituted by any pass that followed it. Appended here, such
  # a value survives into the output as a brace shape, where the surviving-placeholder arm below reds
  # it. The order is the fail-closed direction, not a preference.
  out=${out//\{\{AUTH_PARAM\}\}/"$AUTH_EFFECTIVE"}
  printf '%s' "$out"
}

# THE PROTOCOL AGAINST THE TARGET'S GUIDE CAP (TOOL-aRepatriatedFork-11 S7), in BOTH modes. The
# protocol grows with the kit, and an adopter that declared a guide cap below it learned so from its
# own hygiene gate after the pull. This ANNOUNCES and never refuses: the render is correct, the cap is
# the adopter's decision, and the hygiene gate is the grader. Only a DECLARED cap is compared; an
# undeclared one is the memory-tree kit's default, which is that kit's to spell and not this file's.
_gc=$( [ -f "$ROOT/.memory-tree.conf" ] && . "$ROOT/.memory-tree.conf" >/dev/null 2>&1
       printf '%s %s' "${GUIDE_CAP_BYTES:-}" "${GUIDE_CAP_LINES:-}" )
_gc_b=${_gc% *}; _gc_l=${_gc#* }
_gc_hb=$(tr -d '\r' < "$PROTO_SHIP" | wc -c | tr -d ' '); _gc_hl=$(tr -d '\r' < "$PROTO_SHIP" | wc -l | tr -d ' ')
_gc_over=""
case "$_gc_b" in ''|*[!0-9]*) ;; *) [ "$_gc_hb" -le "$_gc_b" ] || _gc_over="$_gc_over GUIDE_CAP_BYTES=$_gc_b against $_gc_hb bytes;" ;; esac
case "$_gc_l" in ''|*[!0-9]*) ;; *) [ "$_gc_hl" -le "$_gc_l" ] || _gc_over="$_gc_over GUIDE_CAP_LINES=$_gc_l against $_gc_hl lines;" ;; esac
[ -z "$_gc_over" ] || echo "unattended: NOTE — $PROTO_REL renders over the guide cap .memory-tree.conf declares:$_gc_over the hygiene gate will red it until the cap is raised there; the render itself is correct"

if [ "$MODE" = "--check" ]; then
  # An UNRENDERED Skill is a named refusal, never a skip. "The file is not there" and "the file
  # matches" are different answers, and only one of them means the kit is installed.
  [ -f "$SKILL_OUT" ] || { echo "unattended: $SKILL_OUT is not rendered — run $0"; exit 1; }
  TMP=$(mktemp) || exit 2
  trap 'rm -f "$TMP"' EXIT
  render > "$TMP" || { echo "unattended: the render FAILED — the template could not be read; refusing to compare"; exit 1; }
  [ -s "$TMP" ] || { echo "unattended: the render produced an EMPTY file — comparing it to an equally empty Skill is the green-by-absence shape this kit refuses"; exit 1; }
  # TOOL-dDerivedDocket-5 - THE PLACEHOLDER ARM RUNS OVER THE FRESH RENDER TOO, and before the diff.
  # The arm further down grades the INSTALLED file, which the install path refuses to write with a
  # placeholder in it - so for a tree whose TEMPLATE grew a key its conf does not declare, the only
  # thing that fired was "out of sync", which sends the reader to re-render and says nothing about
  # the key. That is the upgrade shape: an adopter taking a kit version with a new conf key meets
  # this before it meets a hold that files nothing.
  if grep -qE '\{\{[A-Z_]+\}\}' "$TMP"; then
    echo "unattended: the render this check just made carries an unfilled placeholder — .unattended.conf declares no value for it, so re-rendering would refuse and the installed Skill cannot be brought into sync"
    grep -nE '\{\{[A-Z_]+\}\}' "$TMP" | head -5 | sed 's/^/    /'
    exit 1
  fi
  if ! diff -q <(tr -d '\r' < "$SKILL_OUT") "$TMP" >/dev/null 2>&1; then
    echo "unattended: $SKILL_OUT is out of sync with SKILL.template.md + .unattended.conf"
    echo "  re-render with: $0"
    diff <(tr -d '\r' < "$SKILL_OUT") "$TMP" | head -20 | sed 's/^/    /'
    exit 1
  fi
  # A surviving placeholder means the conf declared nothing for it, which renders a Skill telling the
  # agent to call `{{KEEPALIVE_CREATE}}`. In sync with the template and useless.
  if grep -qE '\{\{[A-Z_]+\}\}' "$SKILL_OUT"; then
    echo "unattended: $SKILL_OUT still carries an unfilled placeholder — .unattended.conf declares no value for it"
    grep -nE '\{\{[A-Z_]+\}\}' "$SKILL_OUT" | head -5 | sed 's/^/    /'
    exit 1
  fi
  # The adopter installs THREE artifacts, so --check verifies three. Checking only the one it renders
  # reported "in sync" over a protocol half that had been deleted or hand-edited — and check 10 of
  # the gate fails HARD when that half is missing, so the drift would surface as an unexplained gate
  # failure somewhere else entirely. The count is stated here and in the arm below it; both move
  # together or neither does.
  if [ ! -f "$PROTO_OUT" ]; then
    echo "unattended: $PROTO_REL is missing — run $0 to install the protocol's live half"; exit 1
  fi
  if ! diff -q <(tr -d '' < "$PROTO_OUT") "$PROTO_SHIP" >/dev/null 2>&1; then
    echo "unattended: $PROTO_REL has drifted from the shipped protocol; re-run $0"; exit 1
  fi
  # the third artifact, with its own TWO refusals. NOT-INSTALLED and
  # DRIFTED are separate messages: one sends the reader to run the adopter and the other to read a
  # diff, and one message would send half of them to the wrong place.
  if [ ! -f "$PBT_OUT" ]; then
    echo "unattended: $PBT_REL is missing — run $0 to install the playbook template"; exit 1
  fi
  if ! diff -q <(tr -d '' < "$PBT_OUT") "$PBT_SHIP" >/dev/null 2>&1; then
    echo "unattended: $PBT_REL has drifted from the shipped playbook template; re-run $0"; exit 1
  fi
  # the fourth artifact, with the same two refusals for the same reason: a reader sent to run the
  # adopter and a reader sent to read a diff need different sentences.
  if [ ! -f "$VERBS_OUT" ]; then
    echo "unattended: $VERBS_REL is missing — run $0 to install the verb carrier"; exit 1
  fi
  if ! diff -q <(tr -d '' < "$VERBS_OUT") "$VERBS_SHIP" >/dev/null 2>&1; then
    echo "unattended: $VERBS_REL has drifted from the shipped verb carrier; re-run $0"; exit 1
  fi
  # the SIXTH artifact, with the same two refusals and for the same reason: a reader sent to run
  # the adopter and a reader sent to read a diff need different sentences.
  if [ ! -f "$STOPS_OUT" ]; then
    echo "unattended: $STOPS_REL is missing — run $0 to install the stop contract"; exit 1
  fi
  if ! diff -q <(tr -d '' < "$STOPS_OUT") "$STOPS_SHIP" >/dev/null 2>&1; then
    echo "unattended: $STOPS_REL has drifted from the shipped stop contract; re-run $0"; exit 1
  fi
  # the SEVENTH artifact, the same two refusals for the same reason.
  if [ ! -f "$ASKS_OUT" ]; then
    echo "unattended: $ASKS_REL is missing — run $0 to install the ask guide"; exit 1
  fi
  if ! diff -q <(tr -d '' < "$ASKS_OUT") "$ASKS_SHIP" >/dev/null 2>&1; then
    echo "unattended: $ASKS_REL has drifted from the shipped ask guide; re-run $0"; exit 1
  fi
  # the FIFTH artifact. RENDERED, so it is compared the way the Skill is and not the way the three
  # copied ones are: re-render from the template and diff. This is the parity assertion that makes
  # the role change safe -- at the default prefix the render must reproduce the committed bytes
  # exactly. This leg is ON THE BAR, so a drifted fixture reds here rather than waiting for a kit
  # self-test that no boundary runs.
  if [ ! -f "$FIXTURE_OUT" ]; then
    echo "unattended: $FIXTURE_REL is not rendered — run $0"; exit 1
  fi
  FTMP=$(mktemp) || exit 2
  render "$FIXTURE_SHIP" > "$FTMP" || { echo "unattended: the fixture render FAILED — refusing to compare"; rm -f "$FTMP"; exit 1; }
  [ -s "$FTMP" ] || { echo "unattended: the fixture render produced an EMPTY file — comparing it to an equally empty fixture is the green-by-absence shape this kit refuses"; rm -f "$FTMP"; exit 1; }
  if ! diff -q <(tr -d '' < "$FIXTURE_OUT") "$FTMP" >/dev/null 2>&1; then
    echo "unattended: $FIXTURE_REL is out of sync with playbook.fixture.template.md"
    echo "  re-render with: $0"
    diff <(tr -d '' < "$FIXTURE_OUT") "$FTMP" | head -20 | sed 's/^/    /'
    rm -f "$FTMP"; exit 1
  fi
  rm -f "$FTMP"
  # An UNRESOLVED token is a REFUSAL, never an emitted brace. Same rule as the Skill's, and it is
  # asserted separately because a fixture in sync with its template can still carry a placeholder
  # the conf declared nothing for -- in sync and useless, which is the whole value of the channel.
  if grep -qE '[{][{][A-Z_]+[}][}]' "$FIXTURE_OUT"; then
    echo "unattended: $FIXTURE_REL still carries an unfilled placeholder"
    grep -nE '[{][{][A-Z_]+[}][}]' "$FIXTURE_OUT" | head -5 | sed 's/^/    /'
    exit 1
  fi
  # the SIXTH artifact (TOOL-aDeferredBar-3): every hook the kit ships is WIRED. A hook ships with
  # the kit and is live only through an entry in .claude/settings.json; nothing else on the bar
  # reads that file for its marker, so an adopter with the file and no entry has a guard that never
  # fires and a --check that said "in sync". Each marker is read from the kit's own fragment, never
  # spelled here, and the remedy is the one merge command that writes the entry idempotently.
  # The fragments are SHIPPED SURFACE (closing review F11): KIT_DIR is this script's own directory
  # and the `**` engine rule ships each fragment beside it, so a copy that lost EVERY fragment is a
  # broken copy and a refusal naming the kit dir, like the five artifacts above — not the silent
  # `in sync` it was.
  #
  # GENERALISED FROM ONE NAMED FRAGMENT TO THE POPULATION (TOOL-aWokenSentinel-3): the kit ships a
  # second hook, and a hand list of fragment names is the class the kit's `**` rule exists to
  # avoid. WHAT THIS LOOP CANNOT SEE, said here because a glob loop reads as a complete check to
  # everybody who did not write it: a fragment DELETED from a copy that still holds another is not
  # detected per file — the old per-name check saw one file, this one sees the population, and the
  # population floor is the zero guard. The fragment-to-hook join below catches the other half of a
  # partial copy (a fragment naming a hook the kit does not carry), and the printed count lets a
  # reader see one where two are expected (spec §8 F5).
  # THE SETTINGS FILE IS RESOLVED THE WAY check-wiring.sh RESOLVES IT (closing review F5): a
  # declared GOV_SETTINGS_JSON first, else the repo's own — an out-of-tree layout is a legitimate
  # per-machine choice that resolver documents, and grepping the in-tree path alone redded it
  # UNWIRED while the printed remedy would have created the in-tree decoy check-wiring warns about.
  # And the marker must sit in a group under the fragment's EVENT with the fragment's MATCHER:
  # an entry parked under PostToolUse, or under another matcher, passed the bare grep and never
  # fired. Read without a JSON parser, as check-wiring's `matchers_of` reads it: flattened, each
  # `{"matcher":` opens a group and its hooks array ends at the first `]`; the group's event is the
  # last `"<Event>":[` key OTHER THAN `hooks` seen before it (closing round 2, R9: keeping only the
  # last key of the lead and skipping when it was `hooks` let a matcherless first group hide its
  # event, so a marker misfiled under `SessionStart` behind one read as wired under `PreToolUse`).
  # A DECLARED settings file that is not a file is a REFUSAL in check-wiring's own words (R10),
  # never UNWIRED: silently reading a different file than the operator named is the decoy class.
  SJ=${GOV_SETTINGS_JSON:-$ROOT/.claude/settings.json}
  if [ -n "${GOV_SETTINGS_JSON:-}" ] && [ ! -f "$GOV_SETTINGS_JSON" ]; then
    echo "unattended: REFUSED — GOV_SETTINGS_JSON names $GOV_SETTINGS_JSON, which is not a file, so the gate-guard wiring cannot be read from the file the operator declared"
    exit 1
  fi
  # The settings file is FLATTENED ONCE and each fragment's group reader runs over that. THE PACK TABLE
  # beside it joins the view (TOOL-dWellOiledMachine-10 S18, §8 F10): settings-merge renders a fragment as
  # a row of `hook-packs.json` under its event, behind one dispatcher entry, so a row's `{"name":…,` is
  # dropped and it reads as a settings group does; a hook wired in the settings file alone still counts.
  SJ_PACKS="$(dirname -- "$SJ")/hook-packs.json"
  SJ_FLAT=$( { [ ! -f "$SJ" ] || tr -d ' \t\r\n' < "$SJ"; echo; [ ! -f "$SJ_PACKS" ] || tr -d ' \t\r\n' < "$SJ_PACKS"; } \
    | sed -e 's/{"name":"[^"]*",/{/g' -e 's/{"matcher":/\n{"matcher":/g')
  N_FRAG=0
  for GG_FRAG in "$KIT_DIR"/*.fragment.json; do
    [ -f "$GG_FRAG" ] || continue
    N_FRAG=$((N_FRAG + 1))
    GG_BASE=${GG_FRAG##*/}
    GG_NAME=$(sed -n 's/^[[:space:]]*"name":[[:space:]]*"\([^"]*\)".*/\1/p' "$GG_FRAG" | head -1)
    GG_MARK=$(sed -n 's/^[[:space:]]*"marker":[[:space:]]*"\([^"]*\)".*/\1/p' "$GG_FRAG" | head -1)
    [ -n "$GG_NAME" ] && [ -n "$GG_MARK" ] || { echo "unattended: $KIT_REL/$GG_BASE declares no name or no marker, so the wiring arm has nothing to look for"; exit 1; }
    GG_EVENT=$(sed -n 's/^[[:space:]]*"event":[[:space:]]*"\([^"]*\)".*/\1/p' "$GG_FRAG" | head -1)
    GG_MATCHER=$(sed -n 's/^[[:space:]]*"matcher":[[:space:]]*"\([^"]*\)".*/\1/p' "$GG_FRAG" | head -1)
    [ -n "$GG_EVENT" ] && [ -n "$GG_MATCHER" ] || { echo "unattended: $KIT_REL/$GG_BASE declares no event or no matcher, so the wiring arm cannot say which group the marker must sit in"; exit 1; }
    # A fragment naming a hook the kit dir does not carry is the other half of a partial copy: the
    # entry would point at nothing and the harness would report a hook error on every event.
    [ -f "$KIT_DIR/$GG_MARK" ] || { echo "unattended: $KIT_REL/$GG_BASE names the hook $GG_MARK, which is not a file in $KIT_REL, so the wired entry would point at nothing — re-copy the kit"; exit 1; }
    # An event key is capitalised (PreToolUse, Stop); a pack row's own lists ("hooks", "refusal")
    # are lowercase and must not read as the event the next row sits under.
    GG_WIRED=$( printf '%s\n' "$SJ_FLAT" \
      | awk -v M="$GG_MARK" -v W="$GG_MATCHER" -v E="$GG_EVENT" '
          { lead = prev; prev = $0
            s = lead
            while (match(s, /"[A-Za-z]+":\[/)) { key = substr(s, RSTART + 1, RLENGTH - 4); s = substr(s, RSTART + RLENGTH); if (key ~ /^[A-Z]/) ev = key }
            g = $0; sub(/\].*$/, "", g)
            if (index(g, M) && ev == E && match(g, /^{"matcher":"[^"]*"/) && substr(g, 13, RLENGTH - 13) == W) print "wired"
          }' | head -1 )
    if [ "$GG_WIRED" != wired ]; then
      echo "unattended: the $GG_NAME hook is UNWIRED — ${SJ#"$ROOT"/} carries no $GG_EVENT entry under matcher $GG_MATCHER naming $GG_MARK, so the hook never fires"
      # The remedy names the file the check READ (R10): settings-merge.py takes it as a positional
      # defaulting to the in-tree path, so an out-of-tree layout handed the bare remedy wrote the
      # in-tree decoy check-wiring warns about while this arm kept reading the declared file.
      if [ "$SJ" = "$ROOT/.claude/settings.json" ]; then
        echo "  wire it with: python $ROOT/${TOOL_ROOT}settings-merge.py --fragment $KIT_REL/$GG_BASE"
      else
        echo "  wire it with: python $ROOT/${TOOL_ROOT}settings-merge.py --fragment $KIT_REL/$GG_BASE $SJ"
      fi
      exit 1
    fi
  done
  # ZERO is a refusal, never a loop over nothing that prints `in sync`: the kit ships its hooks as
  # fragments, so a kit dir with none is a copy that lost them.
  [ "$N_FRAG" -gt 0 ] || { echo "unattended: no *.fragment.json in $KIT_REL, so no hook wiring can be checked and nothing else on the bar asserts the files — re-copy the kit"; exit 1; }
  echo "unattended: hooks: $N_FRAG fragment(s) wired"
  # THE RESUME TICK'S REGISTRATION, reported and never graded (TOOL-aWokenSentinel-5 S9). Registering
  # `gov-resume-tick` is the OWNER's act, once per node, and an adopter who has not done it has a
  # working kit, not a broken one — so the exit code does not move on any answer. The probe is the
  # kit library's one spelling (TOOL-aMendedFleet-61 S6), sourced HERE, after every other use of this
  # script's own functions, because the library carries a byte-identical `resolve_kit_dir` too. An
  # unregistered tick is a WARNING, not INFO: a run that stalls here waits for a human.
  # shellcheck source=lib-unattended.sh
  . "$KIT_DIR/lib-unattended.sh"
  read_tick_registration; RT_REG=$?
  if [ "$RT_REG" = 0 ]; then
    echo "unattended: INFO — the resume tick is registered as gov-resume-tick"
  elif [ "$RT_REG" = 1 ]; then
    echo "unattended: WARNING — no scheduled task named gov-resume-tick on this node; the resume tick is unregistered (the kit README has the line)"
  else
    echo "unattended: WARNING — whether gov-resume-tick is registered on this node is UNKNOWN: $TR_WHY"
  fi
  echo "unattended: in sync (skill rendered from template + .unattended.conf)"
  exit 0
fi

# THE PROTOCOL PAIR. check 10 compares the SHIPPED protocol against the installed copy, and fails
# hard when either half is missing — "a parity check with one file is a check that cannot fail".
# Nothing installed the live half, so that check was UNPASSABLE in every adopter: the kit shipped
# a gate its own adopter could not satisfy. Copied, not rendered — the protocol carries no
# placeholder, so a render step would be a second spelling of `cat`.
mkdir -p "$ROOT/$MEMORY_ROOT/guides"
if [ ! -f "$PROTO_OUT" ] || ! diff -q <(tr -d '' < "$PROTO_OUT") "$PROTO_SHIP" >/dev/null 2>&1; then
  tr -d '' < "$PROTO_SHIP" > "$PROTO_OUT"
  echo "unattended: installed $PROTO_REL"
fi
# the playbook template, the same shape as the protocol above it.
if [ ! -f "$PBT_OUT" ] || ! diff -q <(tr -d '' < "$PBT_OUT") "$PBT_SHIP" >/dev/null 2>&1; then
  tr -d '' < "$PBT_SHIP" > "$PBT_OUT"
  echo "unattended: installed $PBT_REL"
fi
# the verb carrier, the same shape again. Without this the kit would ship a gate its own adopter
# could not satisfy, which is the defect the protocol block above records having had.
if [ ! -f "$VERBS_OUT" ] || ! diff -q <(tr -d '' < "$VERBS_OUT") "$VERBS_SHIP" >/dev/null 2>&1; then
  tr -d '' < "$VERBS_SHIP" > "$VERBS_OUT"
  echo "unattended: installed $VERBS_REL"
fi
# the stop contract, the same shape again. Without this the kit would ship a gate its own adopter
# could not satisfy, which is the defect the protocol block above records having had.
if [ ! -f "$STOPS_OUT" ] || ! diff -q <(tr -d '' < "$STOPS_OUT") "$STOPS_SHIP" >/dev/null 2>&1; then
  tr -d '' < "$STOPS_SHIP" > "$STOPS_OUT"
  echo "unattended: installed $STOPS_REL"
fi
# the ask guide, the same shape again. Without this the kit would ship a gate its own adopter could
# not satisfy, which is the defect the protocol block above records having had.
if [ ! -f "$ASKS_OUT" ] || ! diff -q <(tr -d '' < "$ASKS_OUT") "$ASKS_SHIP" >/dev/null 2>&1; then
  tr -d '' < "$ASKS_SHIP" > "$ASKS_OUT"
  echo "unattended: installed $ASKS_REL"
fi
# the fifth artifact, RENDERED rather than copied. It is written into the kit directory itself, so
# an adopter installed at any prefix gets a fixture whose paths name THEIR prefix -- which is the
# entire point of the role change, and what lets check-playbook.sh run anywhere.
FTMP=$(mktemp) || exit 2
if render "$FIXTURE_SHIP" > "$FTMP" && [ -s "$FTMP" ]; then
  # AN UNRESOLVED TOKEN EMITS NO FILE. Catching it at --check time would still leave a rendered
  # artifact on disk carrying a literal brace, and something downstream reads that file before
  # anything runs --check. Refusing here means the bad render never lands.
  if grep -qE '[{][{][A-Z_]+[}][}]' "$FTMP"; then
    echo "unattended: the fixture render left an unfilled placeholder — refusing to write $FIXTURE_REL" >&2
    grep -nE '[{][{][A-Z_]+[}][}]' "$FTMP" | head -5 | sed 's/^/    /' >&2
    rm -f "$FTMP"; exit 1
  fi
  if [ ! -f "$FIXTURE_OUT" ] || ! diff -q <(tr -d '' < "$FIXTURE_OUT") "$FTMP" >/dev/null 2>&1; then
    cp "$FTMP" "$FIXTURE_OUT"
    echo "unattended: rendered $FIXTURE_REL"
  fi
else
  echo "unattended: the fixture render FAILED or was empty — refusing to write $FIXTURE_REL" >&2
  rm -f "$FTMP"; exit 1
fi
rm -f "$FTMP"

# THE FIXTURE RECORDS CARRY THE PREFIX IN THEIR FILENAMES as well as in their bodies. Each is named
# for the piece it describes with `/` written as `~`, so the name this install needs is derived from
# `KIT_REL` exactly as the body is -- and both come out of the SAME render, from templates that
# carry the token and nothing else. A record whose body names a piece this tree does not hold is an
# ORPHAN RECORD to `check-playbook.sh`, coverage nobody has, so the pair is written together.
#
# THIS USED TO BE A RENAME LOOP over the copies gov shipped, and the rename is what made it a DATA
# LOSS: gov's descriptor landed its own spelling at every prefix, the loop moved that file over the
# target's own copy, and the next `update` restored gov's spelling so the move ran again. The
# descriptor now declares the rendered destination and ships gov's spelling to nobody, so there is
# nothing left to move. DEPL-cMendedVintage-6.
_fx_want=$(printf '%s' "$KIT_REL" | tr '/' '~')
mkdir -p "$KIT_DIR/fixture-records"
for _fx_n in one two; do
  _fx_tpl="$KIT_DIR/fixture-record-$_fx_n.template.md"
  _fx_rel="$KIT_REL/fixture-records/${_fx_want}~fixture-pieces~${_fx_n}~piece.md.md"
  _fx_out="$KIT_DIR/fixture-records/${_fx_want}~fixture-pieces~${_fx_n}~piece.md.md"
  # A MISSING TEMPLATE IS A REFUSAL, not a skip: the records are the fixture playbook's only
  # coverage, and a silently unwritten one reads downstream as a piece nobody ever checked.
  [ -f "$_fx_tpl" ] || { echo "unattended: $KIT_REL/fixture-record-$_fx_n.template.md is missing from the kit, so the fixture record it renders cannot be written -- re-copy the kit" >&2; exit 1; }
  RTMP=$(mktemp) || exit 2
  if render "$_fx_tpl" > "$RTMP" && [ -s "$RTMP" ]; then
    # The same refusal the fixture render above makes, and for its reason: an unresolved token must
    # never reach disk, because `check-playbook.sh` reads these files before anything runs --check.
    if grep -qE '[{][{][A-Z_]+[}][}]' "$RTMP"; then
      echo "unattended: the fixture-record render left an unfilled placeholder -- refusing to write $_fx_rel" >&2
      grep -nE '[{][{][A-Z_]+[}][}]' "$RTMP" | head -5 | sed 's/^/    /' >&2
      rm -f "$RTMP"; exit 1
    fi
    if [ ! -f "$_fx_out" ] || ! diff -q <(tr -d '\r' < "$_fx_out") "$RTMP" >/dev/null 2>&1; then
      cp "$RTMP" "$_fx_out"
      echo "unattended: rendered $_fx_rel"
    fi
  else
    echo "unattended: the fixture-record render FAILED or was empty -- refusing to write $_fx_rel" >&2
    rm -f "$RTMP"; exit 1
  fi
  rm -f "$RTMP"
done
mkdir -p "$SKILL_DIR"
TMPW=$(mktemp) || exit 2
render > "$TMPW" || { rm -f "$TMPW"; echo "unattended: the render FAILED — the template could not be read; the Skill is unchanged"; exit 1; }
# Write through a temp file and refuse an EMPTY one. Redirecting straight into the target truncated it
# to zero bytes the instant sed failed, and then reported success.
[ -s "$TMPW" ] || { rm -f "$TMPW"; echo "unattended: the render produced an EMPTY file — refusing to install it over the Skill"; exit 1; }
# ...and refuse a HOLED one, on the WRITE path and not only under --check. TOOL-aNamedGesture-1 round 1,
# L1. The identical grep lived only inside the --check branch, so the write path installed a Skill with
# a surviving placeholder at exit 0 and the operator learned about it on the NEXT run, from a --check
# message that blames an undeclared conf key rather than the value that carried the token. Reproducible
# with a conf declaring a value that contains another key's placeholder text, which is exactly the case
# the {{AUTH_PARAM}}-last substitution order was chosen to make fail closed - it produced the brace
# shape correctly and then nothing on this path looked for it.
if grep -qE '\{\{[A-Z_]+\}\}' "$TMPW"; then
  echo "unattended: the render carries an unfilled placeholder — refusing to install it over the Skill"
  grep -noE '\{\{[A-Z_]+\}\}' "$TMPW" | sort -u -t: -k2 | head -5 | sed 's/^/    /'
  rm -f "$TMPW"; exit 1
fi
mv "$TMPW" "$SKILL_OUT"
echo "unattended: rendered $SKILL_OUT"
cat <<EOF
unattended: next
  1. Pin the render LF in .gitattributes:  $SKILL_REL text eol=lf
     (without it a checkout can land CRLF while git status stays clean, and the --check leg
      reports every line of an untouched file as drift)
  2. git add the render and the pin, then run: $0 --check
  3. Wire '$0 --check' and 'bash $KIT_REL/check-unattended.sh' into your gate manifest.
EOF
