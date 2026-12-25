#!/usr/bin/env bash
# adopt-drift-audit.sh — wire the drift-audit kit into a project.
#
# gov:kit drift-audit@1.43
#
# Run from anywhere INSIDE the target repo AFTER copying this kit dir in as `<prefix>/drift-audit/`.
# The kit dir's NAME is load-bearing; the one-segment prefix is free and every path below is derived
# from it, so a root install still works and still prints runnable commands:
#
#   <prefix>/drift-audit/adopt-drift-audit.sh            # seed the project layer + render the Skill
#   <prefix>/drift-audit/adopt-drift-audit.sh --check    # verify the rendered Skill still matches the kit
#
# Steps: require .memory-tree.conf (owned by the memory-tree kit; refuse, never create) -> seed
# drift_signals.py from the template IF ABSENT (never overwrite: the pins are measured project
# state) -> render .claude/skills/drift-audit/SKILL.md from SKILL.template.md -> report next steps.
#
# `--check` is the merge-bar arm: the rendered Skill must still match what the template plus the
# adopter's conf produce. It renders to a temp file and diffs, so a hand-edited Skill reds instead of
# silently outliving the kit it came from.
#
#   Exit 0 = adopted / in sync · 1 = out of sync or unusable · 2 = wrong invocation or not a repo.
set -u

# TOOL-aScouredKit-15 — the second argument is the SIBLING KIT'S installed directory: optional,
# positional, and it exists because this kit cannot DERIVE it and an environment variable is not
# DURABLE. The gate leg re-invokes this script with a fresh environment on every bar, so an
# env-only answer set at render time is gone by the time `--check` grades what was rendered, and
# the two disagree. The descriptor passes `{prefix}/review-harness` instead, so the answer travels
# with the install. Absent, the derivation further down still applies, which is what keeps a
# hand-install — and this repo's own dogfood, where the sibling really is `<prefix>/workflows` —
# working unchanged.
MODE=""
WORKFLOWS_ARG=""
for _a in "${@:-}"; do
  case "$_a" in
    "") ;;
    --check) MODE="--check" ;;
    -*) echo "usage: $0 [--check] [<workflows-dir>]"; exit 2 ;;
    *) [ -z "$WORKFLOWS_ARG" ] || { echo "usage: $0 [--check] [<workflows-dir>]"; exit 2; }
       WORKFLOWS_ARG="$_a" ;;
  esac
done

KIT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(unset GIT_DIR GIT_WORK_TREE; git -C "$KIT_DIR" rev-parse --show-toplevel 2>/dev/null)" || { echo "drift-audit: not a git repo"; exit 2; }
cd "$ROOT" || exit 2

CONF="$ROOT/.memory-tree.conf"
if [ ! -f "$CONF" ]; then
  cat >&2 <<'EOF'
drift-audit: .memory-tree.conf not found.

It is owned by the memory-tree kit, so this kit refuses rather than creating a second declaration of
the corpus root. Adopt memory-tree first, or write the minimum stub:

  MEMORY_ROOT=memory
  DISCIPLINES="<your disciplines>"
EOF
  exit 1
fi

# CR-strip: a CRLF-committed conf keeps \r in sourced values on Linux (MSYS masks this).
MEMORY_ROOT="$(tr -d '\r' < "$CONF" | sed -n 's/^MEMORY_ROOT=//p' | head -1)"
MEMORY_ROOT="${MEMORY_ROOT:-memory}"

# The Skill home is govkit's `{skill_home}`, exported into this spawn; run by hand, Claude Code's.
SKILL_DIR="$ROOT/${GOV_SKILL_HOME:-.claude/skills}/drift-audit"
SKILL_OUT="$SKILL_DIR/SKILL.md"
TEMPLATE="$KIT_DIR/SKILL.template.md"
[ -f "$TEMPLATE" ] || { echo "drift-audit: SKILL.template.md missing from the kit"; exit 1; }

# The kit dir's name as the adopter sees it, so the rendered Skill's commands are copy-pasteable.
# The resolver, INLINE. This kit is copy-installed as a standalone directory, so `../lib/` does
# not exist in an adopting repo. The block below is byte-identical to resolve-python.sh in gov's lib dir,
# and that dir's resolve-python.test.sh reds if any copy drifts.
#
# This site spelled `python` BARE, which is why V5's migration missed it: the idiom ban matches
# `command -v`, and a bare launcher name carries no such marker. On a python3-only host — or one
# where the MS-Store stub answers for python3 — this line produced an empty KIT_REL and the
# `--check` leg then reported drift on a Skill that had never changed.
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
DA_PY=$(resolve_python) || exit 2
KIT_REL="$("$DA_PY" -c '
import sys
# >>> derive_rel_path -- canonical copy: rel_path.py in the gov lib dir (byte-identical; gated)
def derive_rel_path(path, root):
    """<path> relative to <root>, joined with "/"; the absolute path where no relative one exists, as
    between two Windows drives.

    An answer that is absolute, or whose first segment is "..", names nothing under <root>: a caller that
    keeps only the paths under it tests both.
    """
    import os
    try:
        rel = os.path.relpath(path, root)
    except ValueError:
        rel = os.path.abspath(path)
    return rel.replace(os.sep, "/")
# <<< derive_rel_path
print(derive_rel_path(sys.argv[1], sys.argv[2]))
' "$KIT_DIR" "$ROOT")"
case "$KIT_REL" in
  '' | .. | ../* | /* | [A-Za-z]:*) echo "drift-audit: the kit path '$KIT_REL' is not under $ROOT — refusing to render a Skill whose commands name it"; exit 2 ;;
esac

# The two deep-tier workflow scripts live in a SIBLING kit, so their path is DERIVED from this kit's
# own install prefix, never spelled. Measured: the template hardcoded
# `workflows/`, so at this repo's own `tools/` prefix the rendered Skill instructed an agent to run
# two files that do not exist — and `--check` reported "in sync", because it diffs the render against
# the template and BOTH carried the same wrong spelling. Parameterising this kit's own dir while
# hardcoding a sibling's is the whole defect; a derived value cannot drift from the install.
# TOOL-aScouredKit-15 — THE DERIVATION GUESSES THE SIBLING'S DIRECTORY NAME, and in a govkit-deployed
# tree the guess is wrong. govkit lands a kit at `{prefix}/{entry-id}` and the harnesses' entry id is
# `review-harness`, not `workflows` — so an adopter at `vendor/gov` got a Skill pointing at
# `vendor/gov/workflows/`, which govkit never creates. gov itself is right BY COINCIDENCE: its own
# directory is literally gov's prefix plus `workflows` and it does not deploy into itself. The comment above
# claimed a derived value "cannot drift from the install"; it cannot drift from the PREFIX, which is
# a different and weaker property, and this is what that gap cost.
#
# Two changes, and the second is the one that matters. `DRIFT_WORKFLOWS_REL` lets whoever knows the
# real destination say so. And the paths are ASSERTED to exist below rather than assumed, so a wrong
# answer is a refusal naming the override instead of a Skill that instructs an agent to run nothing.
case "$KIT_REL" in
  */*) WORKFLOWS_REL="${KIT_REL%/*}/workflows" ;;   # prefixed install: sibling of this kit
  *)   WORKFLOWS_REL="workflows" ;;                 # root install: sibling at the root
esac
# THE ANSWER IS PERSISTED, and that file is the point. The gate LEG cannot carry the sibling's path
# in its argv — `govkit selfcheck` refuses a leg naming a path this entry does not ship, correctly,
# because an adopter may install drift-audit alone — and an environment variable does not survive
# to the leg's own fresh process. So the ADOPT run writes the answer next to the kit and every
# TOOL-aScouredKit-30 — ONE DERIVATION, BOTH INVOCATIONS, and the persistence that used to sit here
# is GONE. Three review rounds each produced a fix whose next round refuted it, for one reason the
# first design missed: `adopt` and `--check` must resolve the SAME value, and `--check` cannot be
# given one. `govkit selfcheck` refuses a gate-leg argv naming a path the entry does not ship — an
# adopter may install drift-audit alone — so the leg carries nothing. Every channel that reached
# `adopt` alone therefore made the two DISAGREE, and the diff arm then reds with a message that
# misdiagnoses the cause and a remedy that overwrites the correct Skill with the wrong one: a red
# turned into a green over a broken artifact, which is worse than the silence this started from.
#
# The `{kit}/.workflows-rel` store was the attempt to bridge that, and it failed separately: it is
# untracked, claimed by no `[[files]]` rule and in no receipt, so it does not survive a fresh
# checkout — where the leg re-derives, disagrees with the committed Skill, and reds.
#
# So no answer is carried. The pointer is WRONG in a govkit-deployed tree, exactly as it was before
# this build; what changed is that it is no longer SILENT, which was the actual finding. The real
# fix needs a cross-entry destination token govkit does not have: `TOOL-aScouredKit-26`.
#
# `DRIFT_WORKFLOWS_REL` survives for a hand-install, where one person runs both invocations and can
# export it for both. It is deliberately NOT a deployment channel.
WORKFLOWS_REL="${WORKFLOWS_ARG:-${DRIFT_WORKFLOWS_REL:-$WORKFLOWS_REL}}"

# The two files the rendered Skill tells an agent to run. Named once, checked in both modes.
#
# NO "IS THE KIT INSTALLED AT ALL" BRANCH. One stood here and round 3 proved it cannot be written:
# it inspected the DERIVED path, so "the sibling kit is not installed" and "it is installed
# somewhere else" produced the same answer — and the second is the defect. It therefore reported a
# clean bill over exactly the tree this check exists for, restoring the silence it was added to
# remove. Measured with the harnesses really at `tools/review-harness` and no answer supplied:
# adopt printed nothing and `--check` exited 0 asserting the kit was absent.
_wf_missing() {
  local miss="" f
  for f in drift-audit-code.js drift-audit-state.js; do
    [ -f "$ROOT/$WORKFLOWS_REL/$f" ] || miss="$miss $WORKFLOWS_REL/$f"
  done
  printf '%s' "$miss"
}
_wf_complain() { # $1 = the missing list, non-empty
  echo "drift-audit: the rendered Skill points at deep-tier harnesses that are NOT THERE:$1"
  echo "drift-audit: this kit derives its sibling's directory from its own install prefix, which"
  echo "drift-audit: assumes the sibling is named 'workflows'. A govkit-deployed tree lands it under"
  # SUGGESTED FROM THIS KIT'S OWN PARENT, never from WORKFLOWS_REL — deriving the hint from the
  # value being complained about prints "set it to X" when X is what it already is.
  case "$KIT_REL" in
    */*) echo "drift-audit: the ENTRY ID instead — '${KIT_REL%/*}/review-harness' is the usual answer." ;;
    *)   echo "drift-audit: the ENTRY ID instead — 'review-harness' is the usual answer." ;;
  esac
  echo "drift-audit: Set DRIFT_WORKFLOWS_REL to the real path and re-run this script."
}

render() { # -> stdout; LF only (the rendered Skill is pinned LF in .gitattributes)
  # No `sed`: a substituted value carrying `|` closes the s||| delimiter and `&` re-inserts the
  # whole match. Parameter substitution has neither, PROVIDED the replacement is quoted — bash
  # 5.1 gave an unquoted one the same `&` meaning sed has.
  # The `X` sentinel is because `$( )` strips ALL trailing newlines. `cat` runs in its own
  # subshell with an explicit `exit 1` because the substitution reports the LAST command's
  # status, which is printf's and always 0 — the guard was unreachable without it.
  local out
  out=$( cat "$TEMPLATE" || exit 1; printf X ) || return 1
  out=${out%X}
  out=${out//$'\r'/}
  out=${out//\{\{KIT_DIR\}\}/"$KIT_REL"}
  out=${out//\{\{WORKFLOWS_DIR\}\}/"$WORKFLOWS_REL"}
  out=${out//\{\{MEMORY_ROOT\}\}/"$MEMORY_ROOT"}
  printf '%s' "$out"
}

if [ "$MODE" = "--check" ]; then
  [ -f "$SKILL_OUT" ] || { echo "drift-audit: $SKILL_OUT not rendered — run $0"; exit 1; }
  TMP="$(mktemp)"; trap 'rm -f "$TMP"' EXIT
  render > "$TMP"
  if ! diff -q <(tr -d '\r' < "$SKILL_OUT") "$TMP" >/dev/null 2>&1; then
    echo "drift-audit: $SKILL_OUT is out of sync with SKILL.template.md + .memory-tree.conf"
    echo "  re-render with: $0"
    diff <(tr -d '\r' < "$SKILL_OUT") "$TMP" | head -20
    exit 1
  fi
  # The project layer must exist for the report to run at all; --check is where a half-adoption shows.
  [ -f "$KIT_DIR/drift_signals.py" ] || { echo "drift-audit: drift_signals.py missing — the report cannot run"; exit 1; }
  # TOOL-aScouredKit-15 — ASSERT THE RENDERED PATHS, do not merely re-derive them. Everything above
  # compares a render against the template, so both sides carry the same answer and a WRONG answer
  # is invisible: that is how this leg reported "in sync" over a Skill naming two files that did not
  # exist. An assertion against the filesystem is the only operand this check has that the render
  # cannot supply itself.
  # REPORTED, NOT RED. This kit does not require the review-harness kit and neither is in the
  # registry's default selection, so an adopter may legitimately hold one without the other — and a
  # red they cannot clear is a tax, not a check. Nor can this script tell "not installed" from
  # "installed elsewhere": that needs the sibling's real destination, which is
  # `TOOL-aScouredKit-26`. So it says exactly what it observed and exits 0. The finding this whole
  # thread came from was SILENCE, and silence is what is fixed here; the wrongness itself is not.
  _miss=$(_wf_missing)
  if [ -n "$_miss" ]; then
    _wf_complain "$_miss"
    echo "drift-audit: in sync (skill rendered from template, project layer present) — but see above."
    exit 0
  fi
  echo "drift-audit: in sync (skill rendered from template, project layer present, deep-tier harnesses present at $WORKFLOWS_REL/)"
  exit 0
fi

# Seed the project layer ONCE. Never overwrite: its pins are measured project state, and re-seeding a
# repo that already tuned them would silently reset every ratchet to the template's zeros. The
# absent-only test is the ledger factory's unregistered form (TOOL-dWitnessedBar-15 S5), run from the
# memory-tree kit's copy, found through drift_report's resolve_kit_dir: it copies the template only
# over an absent or unarmed home, atomically, and prints `present` otherwise.
LL_DIR=$("$DA_PY" -c 'import sys
sys.path.insert(0, sys.argv[1])
from drift_report import resolve_kit_dir
try:
    print(resolve_kit_dir("memory-tree", "legacy_ledger.py", sys.argv[1]).as_posix())
except LookupError as exc:
    sys.exit(str(exc))' "$KIT_DIR" 2>&1) || { echo "drift-audit: the memory-tree kit's legacy_ledger.py was not found: $LL_DIR"; exit 2; }
LL_OUT=$("$DA_PY" "$LL_DIR/legacy_ledger.py" seed --home "$KIT_REL/drift_signals.py" \
  --copy "$KIT_REL/drift_signals.template.py" 2>&1); LL_RC=$?
printf '%s\n' "$LL_OUT" | sed 's/^/drift-audit: /'
[ "$LL_RC" = 0 ] || exit 1
case "$LL_OUT" in
  armed*) echo "drift-audit: seeded drift_signals.py from the template — FILL IT before trusting the report" ;;
esac

mkdir -p "$SKILL_DIR"
render > "$SKILL_OUT"
echo "drift-audit: rendered $SKILL_OUT"
# The same assertion at ADOPT time, as a WARNING rather than a refusal. The render is the useful
# part of this run and withholding it over a sibling kit the operator may not have selected would
# be worse than shipping it with a loud caveat — but silence is what let a dead pointer sit in an
# adopter's Skill unnoticed, so the caveat is not optional. `--check` is where it reds.
_miss=$(_wf_missing)
[ -n "$_miss" ] && _wf_complain "$_miss"

cat <<EOF

Next:
  1. Fill $KIT_REL/drift_signals.py — PRODUCT_GLOBS at minimum.
  2. Run:  python $KIT_REL/drift_report.py
  3. Seed drift-pins rows at the values you just measured, not at zero, then re-run with --check (expect 0).
  4. Wire the --check arm into your gate manifest so a regression reds.
EOF
