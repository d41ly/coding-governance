#!/usr/bin/env bash
# check-protocol-parity.test.sh — every artifact this kit RENDERS must equal its template rendered
# for this install. Exit 0 = in parity · 1 = drift · 2 = misconfigured.
#
#   bash <prefix>/workflows/check-protocol-parity.test.sh            # assert parity
#   bash <prefix>/workflows/check-protocol-parity.test.sh --render    # (re)write every rendered copy
#   ... --tracked-only    with either mode: SKIP, by name, a pair whose live copy is absent AND
#                         untracked, so the run refreshes what this install holds and creates nothing
#
# WHY THIS KIT OWNS IT. `<prefix>/memory-tree/kit-dogfood-parity.test.sh` does exactly this job for the
# memory-tree kit's two documents, and the obvious move was to add a third pair to its list. That
# would hardcode a WORKFLOWS-kit path into the MEMORY-TREE kit's shipped gate: an adopter who installs
# memory-tree alone would get a gate demanding a file their tree has no reason to contain, and the
# memory-tree kit would carry knowledge of a kit it does not depend on. Each kit gates its own pairs.
#
# THE PAIRS, declared once in `PAIRS` below. The review protocol this repo RUNS ON, the unattended
# BUILD HARNESS, and — since TOOL-aRepatriatedFork-7 — the review and drift-audit harnesses, which
# render only so a repo's agent limit, `runtime.agents-in-flight`, reaches the widths its harnesses
# fan at, instead of a hand-kept fork of each. The build harness joined this list when it stopped shipping verbatim:
# apply writes an engine file's bytes unchanged, so every install path it spelled arrived in a tree
# installed at another prefix naming files that tree does not have — the driver, the bug-class
# checklist, the sub-workflow it awaits and the child it hands the caller. A workflow script has no
# filesystem at run time, so it cannot derive those paths itself. Rendering at install is the one
# derivation it can have, and the owner chose it on 2026-09-12 over having each caller pass the paths
# in. `kit.toml` declares both pairs `rendered` and names `--render --tracked-only` as the entry's
# `[[regenerate]]` argv, so an update re-renders every pair this install already holds unless
# GOVKIT_RERENDER=0 is exported. With GOVKIT_RERENDER=0 `update` declines that block and NAMES the
# decline, yet it still prints each moved render's row as `re-rendered` although no render ran, and
# this leg, wherever a bar wires it, is what reds the stale copy.
#
# WHY THE REGENERATE CREATES NOTHING (round 2, R2-3). govkit runs that argv with its output captured,
# prints one `ran` line, and rows nothing the argv writes. A render mode that created a missing live
# copy therefore installed a second review protocol into a consumer that keeps its own extract on
# purpose, and no line anywhere named the file. Creating a live copy is an install decision, so it
# stays with the hand `--render` a fresh install runs; `--tracked-only` refreshes and skips out loud.
#
# SIX TOKENS, and each one is DERIVED here rather than typed:
#   KIT_DIR          this kit's directory, repo-relative — the harness's own siblings live in it
#   TOOL_ROOT        the directory the kits sit in, with a trailing slash; empty at a root install
#   MEMORY_TREE_DIR  the directory holding the memory-tree kit's `gotchas.py`
#   FANOUT_CAP       the agent limit, runtime.agents-in-flight, as the policy reader answers it at HEAD
#   LENS_SLOTS       a marked lens literal's body, the rows of `lenses.toml` render_lenses.py fills
#   VERIFIER_CONTEXT the policy key roles.verifier-context, read as FANOUT_CAP is (TOOL-dFurnishedOrders-5)
# The third is NOT derivable from the second. Both adopters measured when this was written install
# the memory-tree kit FLAT, directly in their tool root, so `TOOL_ROOT` plus `memory-tree/` names a
# file neither of them has. It is PROBED instead: the first TRACKED of the nested and the flat
# spelling wins. It never guesses, because a guessed path renders a checklist command that runs
# nothing and reads as a clean one. Neither being tracked SKIPS, out loud and by name, only the pair
# whose template carries the token, so an install without the memory-tree kit still renders and
# grades the protocol; an override naming nothing tracked is still a refusal.
#
# WHAT THIS DOES NOT CHECK. It compares each render against its template and asserts no placeholder
# survives. Each `{{TOOL_ROOT}}<home>/<file>` citation renders through `derive_kit_paths` first
# (TOOL-dRenderedAnchor-6), so one the install receipt or the probe beside this kit HOLDS names that
# file, the harnesses this kit renders included. It does NOT prove a citation nothing holds RESOLVES:
# that one still renders as `TOOL_ROOT` plus its home, taken on the kit-layout convention, and only
# `MEMORY_TREE_DIR` is asserted to exist. The harness's own suite, `unattended-build.test.sh`, holds
# the class arm that every path the harness emits is tracked, and it is a kit self-test that no
# boundary runs.
set -u
MODE=--check; TRACKED_ONLY=0
for _a in "$@"; do
  case "$_a" in
    --check|--render) MODE=$_a ;;
    --tracked-only) TRACKED_ONLY=1 ;;
    *) echo "usage: $0 [--check|--render] [--tracked-only]"; exit 2 ;;
  esac
done

# THE KIT'S OWN LOCATION, BY A LOGICAL WALK TO THE NEAREST `.git`. This used to strip the repo root
# off the kit dir as two path STRINGS, and under MSYS one directory has two spellings — git reports
# `C:/Users/…/Temp/x` while a caller standing in `/tmp/x` reports that — so the strip no-opped and
# the script refused a kit that was plainly inside the repo. The walk compares nothing: it builds
# the relative path from basenames and stops at the first `.git`, which is a FILE in a linked
# worktree, hence `-e`. The unattended adopter's walk, copied rather than invented.
HERE="$(cd "$(dirname "$0")" && pwd)"
KIT_ROOT=""; KITREL=""; _p="$HERE"
while : ; do
  _parent="$(dirname "$_p")"
  [ "$_parent" = "$_p" ] && break
  KITREL="$(basename "$_p")${KITREL:+/$KITREL}"
  if [ -e "$_parent/.git" ]; then KIT_ROOT="$_parent"; break; fi
  _p="$_parent"
done
[ -n "$KIT_ROOT" ] || { echo "protocol-parity: the kit at $HERE is not inside a git repository"; exit 2; }
cd "$KIT_ROOT" || exit 2
git rev-parse --show-toplevel >/dev/null 2>&1 || { echo "protocol-parity: not a git repo"; exit 2; }
MEMORY_ROOT=memory
[ -f .memory-tree.conf ] && . ./.memory-tree.conf
M="$MEMORY_ROOT"
TOOLROOT=${KITREL%/*}; [ "$TOOLROOT" = "$KITREL" ] && TOOLROOT=""
[ -z "$TOOLROOT" ] || TOOLROOT="$TOOLROOT/"   # "<prefix>/" at a prefix, "" at a root install

# The pairs: `<live copy>|<template>`, both repo-relative. The render of each template is the live
# copy's ENTIRE expected content.
PAIRS="$M/guides/REVIEW-PROTOCOL.md|$KITREL/REVIEW-PROTOCOL.template.md
$KITREL/unattended-build.js|$KITREL/unattended-build.template.js
$KITREL/tier2-review.js|$KITREL/tier2-review.template.js
$KITREL/drift-audit-code.js|$KITREL/drift-audit-code.template.js
$KITREL/drift-audit-state.js|$KITREL/drift-audit-state.template.js
$KITREL/experiment.js|$KITREL/experiment.template.js
$KITREL/plan-streams.js|$KITREL/plan-streams.template.js"

check_tracked() { git ls-files --error-unmatch -- ":(literal)$1" >/dev/null 2>&1; }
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
# THE CITATION RESOLVER AND ITS APPLY STEP (TOOL-dRenderedAnchor-6 S3), INLINED byte-identically from
# the canonical copies named on their marker lines and gated by the resolve-python self-test's parity
# table. `derive_kit_paths` prints one `<cite><TAB><path>` line per `{{TOOL_ROOT}}<home>/<file>`
# citation of the templates that this install HOLDS, its receipt row first; `render_kit_cites` applies
# those lines alone to `render`'s buffer, so a citation of a renamed kit names the directory govkit
# wrote and not the tool root plus gov's home for it. `check_kit_cites` (TOOL-dRenderedAnchor-7 S4)
# refuses, before anything is written, a line of those whose path leaves the charset below.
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

# MEMORY_TREE_DIR — the probe, then what an unanswered probe costs. The OVERRIDE is an environment
# variable and it is a HAND-INSTALL channel only: the gate leg runs this file with no environment of
# its own, so a tree that needs the override on its bar has to export it there too. That is the
# drift-audit adopter's recorded limit for its own sibling override, met again rather than solved.
# An override is asserted exactly as a probe answer is, because a wrong answer typed by a person
# runs nothing either.
#
# WARN WHEN ABSENT, REFUSE WHEN MISPLACED, and only for the pair whose template carries the token.
# This kit requires agent-cap and policy and nothing else, so an install with no memory-tree kit is legal, and
# in one nothing tracks a `gotchas.py`. The probe used to exit 2 before any pair was graded, so that
# install lost `REVIEW-PROTOCOL.md` as well: the document stating the concurrency cap could be
# neither rendered nor graded, over a harness only the unattended kit runs (round 1, F3). An unset
# probe with nothing to find now SKIPS the pairs that need it, by name and out loud. An override that
# names nothing tracked is still a refusal, because that is a person's wrong answer, not an absence.
MTD=""; MTD_SKIP=""
if [ -n "${MEMORY_TREE_DIR:-}" ]; then
  _mtd=${MEMORY_TREE_DIR%/}
  if check_tracked "$_mtd/gotchas.py"; then MTD="$_mtd"
  else
    echo "protocol-parity: MEMORY_TREE_DIR is set to '$MEMORY_TREE_DIR', and '$_mtd/gotchas.py' is not"
    echo "  tracked in this repo. The harness would render a checklist command naming a file that does"
    echo "  not exist. Point it at the directory that holds the memory-tree kit's gotchas.py."
    exit 2
  fi
else
  # TOOL-aRepatriatedFork-46: the memory-tree kit is found through the sibling-kit resolver, which
  # reads the install receipt before it probes beside this kit, rather than by typing its name.
  _mt_dir=""
  _mt_py=$(resolve_python 2>/dev/null) && _mt_dir=$(resolve_kit_dir "$_mt_py" memory-tree gotchas.py "$HERE" 2>/dev/null)
  for _c in ${_mt_dir:+"$_mt_dir/gotchas.py"} "${TOOLROOT}gotchas.py"; do
    if check_tracked "$_c"; then MTD=$(dirname "$_c"); break; fi
  done
  [ -n "$MTD" ] || MTD_SKIP="neither the memory-tree kit's gotchas.py (through the install receipt, or beside this kit) nor ${TOOLROOT}gotchas.py is tracked in this repo"
fi
# {{SLUG_CLASS}} (TOOL-dTotalRecall-5 S5): the slug grammar's ERE class, which the two harness templates
# splice into their id and slug patterns, answered by `--print-slug-class` of the memory-tree kit's
# hygiene script beside the gotchas.py the probe above found, as {{FANOUT_CAP}} is answered by the
# policy reader. Where the probe found no memory-tree kit it renders the inline legacy shape and says
# so, as it skips the MEMORY_TREE_DIR pairs out loud; a kit found that answers nothing refuses.
# >>> slug_legacy_sh — canonical copy: check-memory-hygiene.sh in the memory-tree kit (byte-identical; gated)
SLUG_LEGACY_ERE='[a-z][A-Za-z]{2,}'
# <<< slug_legacy_sh
SLUG_CLASS=""
if [ -n "$MTD" ]; then
  SLUG_CLASS=$("${BASH:-bash}" "$MTD/check-memory-hygiene.sh" --print-slug-class 2>/dev/null | tr -d '\r')
  if [ -z "$SLUG_CLASS" ]; then
    echo "protocol-parity: the memory-tree kit's check-memory-hygiene.sh beside '$MTD/gotchas.py' printed no"
    echo "  slug class, so {{SLUG_CLASS}} cannot be rendered. Nothing was written."
    exit 2
  fi
else
  SLUG_CLASS=$SLUG_LEGACY_ERE
  echo "protocol-parity: SKIP the slug grammar — $MTD_SKIP — so {{SLUG_CLASS}} renders the legacy shape"
fi

# AN UNSUPPORTED CHARACTER IS A REFUSAL. Both values land inside a single-quoted JS string in the
# harness and inside a shell command an agent runs, so a quote ends the string early and a space
# splits the command. The set is a path's, and no install measured so far needs more. A citation's
# path is checked where it is derived, by `check_kit_cites`, because the install receipt writes it.
case "$KITREL/$MTD" in
  *[!A-Za-z0-9._/+@-]*)
    echo "protocol-parity: the kit path '$KITREL' or MEMORY_TREE_DIR '$MTD' holds a character outside"
    echo "  [A-Za-z0-9._/+@-]. Both are interpolated into a JS string literal and a shell command, where"
    echo "  a quote ends the string and a space splits the command. Nothing was written."
    exit 2 ;;
esac

# A RENDER, not a strip, and no `sed`. Parameter substitution with a QUOTED replacement treats `&`,
# `|` and `\` in a value as themselves; `sed` would read the first two as syntax, and the override
# above is a value a person types. `$( )` strips every trailing newline, hence the `X` sentinel, and
# `cat` exits the substitution itself because a substitution reports its LAST command's status.
# Only a CR that ENDS a line is dropped, which is what the `sed 's/\r$//'` this replaced did.
render() { # template -> stdout
  local out
  out=$( cat "$1" || exit 1; printf X ) || return 1
  out=${out%X}
  out=${out//$'\r\n'/$'\n'}; out=${out%$'\r'}
  out=${out//\{\{KIT_DIR\}\}/"$KITREL"}
  render_kit_cites
  out=${out//\{\{TOOL_ROOT\}\}/"$TOOLROOT"}
  out=${out//\{\{MEMORY_TREE_DIR\}\}/"$MTD"}
  out=${out//\{\{SLUG_CLASS\}\}/"$SLUG_CLASS"}
  # THE VERIFIER-BOUNDED FALLBACK (TOOL-dGroundRules-30 S3), when the hook's verdict below set
  # WRITER_SPLIT=0: three spans of the build harness's template, before the cap token, so the fallback
  # is this one template rendered and never a second copy. A span a template edit moved keeps the agent
  # limit, and the hook's verdict on the fallback below denies it.
  if [ "${WRITER_SPLIT:-1}" = 0 ]; then
    case "$1" in
      unattended-build.template.js|*/unattended-build.template.js)
        out=${out//"async function boundedParallel(thunks, cap = {{FANOUT_CAP}})"/"async function boundedParallel(thunks, cap = $VERIFY_TOTAL)"}
        out=${out//"const SPEC_WRITERS = {{FANOUT_CAP}}"/"const SPEC_WRITERS = $VERIFY_TOTAL"}
        out=${out//"Math.ceil(slices.length / SPEC_WRITERS)) // gov:fixed-writers"/"Math.ceil(slices.length / SPEC_WRITERS)) // gov:fixed-verifiers"} ;;
    esac
  fi
  out=${out//\{\{FANOUT_CAP\}\}/"$FANOUT_CAP"}
  out=${out//\{\{VERIFIER_CONTEXT\}\}/"$VERIFIER_CONTEXT"}
  # THE LENS SLOTS (TOOL-dFairHearing-13): each `{{LENS_SLOTS}}` line under a lens-slots marker is
  # filled from this kit's lens catalogue, `lenses.toml`, by `render_lenses.py`, both beside this
  # script, which refuses by name on a catalogue or marker fault. Last, so a brief is never read as a
  # token. Only a template carrying the token pays the python start; the `X` sentinel keeps the
  # trailing newlines a substitution strips, as the first read above does.
  if [[ $out == *'{{LENS_SLOTS}}'* ]]; then
    out=$( printf '%s' "$out" | "$_cite_py" -B "$HERE/render_lenses.py" "$HERE/lenses.toml" || exit 1; printf X ) || return 1
    out=${out%X}
  fi
  printf '%s' "$out"
}
read_lf() { sed 's/\r$//' "$1"; }

# EVERY TEMPLATE THIS KIT SHIPS IS A PAIR. A template with no pair renders nowhere, and its live
# copy — if anything writes one — is graded by nobody. Asserted over the tracked set, so a new
# template reds here the day it lands rather than the day somebody notices its render drifted.
_unpaired=""
# Captured FIRST and fed from a variable: a loop reading a heredoc that holds a command substitution
# is the shape the shell-hygiene leg bans, because its reader can wait on EOF forever under MSYS.
_tpls=$(git ls-files -- "$KITREL/*.template.*")
while IFS= read -r _t; do
  [ -n "$_t" ] || continue
  case "
$PAIRS
" in *"|$_t
"*) ;; *) _unpaired="$_unpaired $_t" ;; esac
done <<EOF
$_tpls
EOF
if [ -n "$_unpaired" ]; then
  echo "protocol-parity: a template this kit ships renders to nothing this script grades:$_unpaired"
  echo "  add its pair to PAIRS and a \`rendered\` rule to kit.toml, or it ships an artifact nobody checks"
  exit 1
fi

# THE CITATIONS, DERIVED ONCE OVER EVERY TEMPLATE `PAIRS` NAMES (TOOL-dRenderedAnchor-6 S3). Each pair
# renders through the one `render`, so the derivation reads them all rather than a typed subset, and a
# citation a template does not carry changes nothing in it. The list is read from the variable by a
# loop, never through a substitution. No python, or a derivation that fails, refuses: a render that
# guessed the tool root for a renamed kit is the dead path this exists to retire.
_cite_py=$(resolve_python) || exit 2
_cite_tpls=()
while IFS='|' read -r _l _t; do
  [ -n "$_t" ] || continue
  _cite_tpls+=("$_t")
done <<EOF
$PAIRS
EOF
KIT_PATHS=$(derive_kit_paths "$_cite_py" "$KITREL" "${_cite_tpls[@]}") \
  || { echo "protocol-parity: could not resolve the citations the templates make"; exit 2; }
check_kit_cites protocol-parity "$KIT_PATHS" || exit 2

# FANOUT_CAP, THE FOURTH TOKEN — TOOL-aRepatriatedFork-7 S7, ANSWERED BY A READER, never parsed here:
# a second parser of `.agent-cap.conf` matched nothing on a BOM-led line once. TOOL-dGroundRules-10
# re-pointed it from the agent-cap hook to the policy kit: the token is the agent limit,
# `runtime.agents-in-flight`, as the policy reader answers it at HEAD, the `.agent-cap.conf` lowering
# included, so a policy write and the widths rendered from it land together. The policy kit is found
# through the inlined resolver. The verify total is not this token: the templates write the hook's
# MAX_VERIFIERS as a literal. A refusal stops here, because a harness rendered at a width nobody
# declared is exactly the fork this token retires.
# ASKED AFTER THE CITATIONS (TOOL-dRenderedAnchor-7 S8): with no python on the host the resolver's
# reason above prints first.
if ! _pk_dir=$(resolve_kit_dir "$_cite_py" policy policy.py "$HERE" 2>&1); then
  echo "protocol-parity: no policy kit answers the agent limit the {{FANOUT_CAP}} token carries:"
  printf '  %s\n' "${_pk_dir//$'\n'/$'\n'  }"
  echo "  Nothing was rendered or graded."
  exit 2
fi
read_policy_token() { # <variable> <policy key> -> the variable set to the key's value at HEAD, or exit 2 naming the key
  local _rpt
  if ! _rpt=$("$_cite_py" -B "$_pk_dir/policy.py" get "$2" --rev HEAD 2>&1); then
    echo "protocol-parity: the policy reader would not answer $2 at HEAD:"
    printf '%s\n' "$_rpt" | sed 's/^/  /'
    echo "  Nothing was rendered or graded."
    exit 2
  fi
  printf -v "$1" '%s' "${_rpt%$'\r'}"
}
read_policy_token FANOUT_CAP runtime.agents-in-flight
case "$FANOUT_CAP" in
  ''|0*|*[!0-9]*) echo "protocol-parity: the policy reader answered '$FANOUT_CAP' for runtime.agents-in-flight, not a positive integer. Nothing was rendered or graded."; exit 2 ;;
esac
# VERIFIER_CONTEXT, THE SIXTH TOKEN (TOOL-dFurnishedOrders-5 S5): `roles.verifier-context` by the same read and the same
# refusal. The value lands inside a JS string literal, so anything but one lower-case word refuses; which words are legal
# is the harness's own check at load.
read_policy_token VERIFIER_CONTEXT roles.verifier-context
case "$VERIFIER_CONTEXT" in
  ''|*[!a-z]*) echo "protocol-parity: the policy reader answered '$VERIFIER_CONTEXT' for roles.verifier-context, not one lower-case word. Nothing was rendered or graded."; exit 2 ;;
esac

TMPD=$(mktemp -d) || exit 2
trap 'rm -rf "$TMPD"' EXIT

# THE WRITER SPLIT, DECIDED BY THE HOOK'S OWN VERDICT (TOOL-dGroundRules-30). `unattended-build.js`
# bounds its spec-writer split under `// gov:fixed-writers`, and the fan-out rule reads that bound
# through the hook's `readWriterBound`, so a hook answering below the rendered width, or refusing,
# denies the split (TOOL-dFairHearing-50 S8). No version tells the two hooks apart, because a
# version is minted only at the landing, so the installed hook judges the candidate render through
# this kit's own gate, `check-verifier-fanout.sh`, in both modes. A denial renders the
# verifier-bounded fallback `render` holds, with one stderr line naming the hook's first line and
# the update; a hook that denies the fallback too exits 2 and nothing is written. A gate exit other
# than 0 or 1 is no verdict: the gate could not ask the hook, which the kit requires as
# `agent-cap`, for want of the hook, a hook the rule can load, node or a checkout. The fallback
# would ask the same gate, so the render refuses at once with the gate's own answer on stderr
# (TOOL-dGroundRules-83).
# VERIFY_TOTAL is the hook's
# MAX_VERIFIERS as a literal it resolves, as the templates write that total; a hook whose total falls
# below it denies the fallback. A pair the memory-tree skip leaves unrendered asks nothing.
VERIFY_TOTAL=5
WRITER_SPLIT=1
_ub_tpl="$KITREL/unattended-build.template.js"
if [ -f "$_ub_tpl" ] && [ -z "$MTD_SKIP" ]; then
  render "$_ub_tpl" > "$TMPD/writer-split.js" || { echo "protocol-parity: the render of $_ub_tpl FAILED — the template could not be read"; exit 2; }
  _ub_out=$(bash "$HERE/check-verifier-fanout.sh" "$TMPD/writer-split.js" 2>&1); _ub_rc=$?
  if [ "$_ub_rc" != 0 ] && [ "$_ub_rc" != 1 ]; then
    printf 'protocol-parity: the fan-out gate exited %s and could not ask the agent-cap hook whether it admits the writer split, so nothing was rendered or graded. Its answer:\n  %s\n' "$_ub_rc" "${_ub_out//$'\n'/$'\n'  }" >&2
    exit 2
  fi
  if [ "$_ub_rc" = 1 ]; then
    _ub_why=$(printf '%s\n' "$_ub_out" | awk 'f { sub(/^ +/, ""); print; exit } /^verifier-fanout: FAILED/ { f = 1 }')
    # An empty hook answer is said as one, never as the gate's header or the render's path (TOOL-dGroundRules-34 S31).
    [ -n "$_ub_why" ] || _ub_why="the agent-cap hook denied it and printed no reason"
    _ub_why=${_ub_why%.}
    echo "protocol-parity: the agent-cap hook does not admit the writer split: $_ub_why. Update it: govkit update --kits agent-cap" >&2
    WRITER_SPLIT=0
    render "$_ub_tpl" > "$TMPD/writer-fallback.js" || { echo "protocol-parity: the render of $_ub_tpl FAILED — the template could not be read"; exit 2; }
    if ! _ub_out=$(bash "$HERE/check-verifier-fanout.sh" "$TMPD/writer-fallback.js" 2>&1); then
      echo "protocol-parity: the agent-cap hook denies unattended-build.js's verifier-bounded fallback too, so nothing was rendered or graded. Its answer:"
      printf '  %s\n' "${_ub_out//$'\n'/$'\n'  }"
      exit 2
    fi
  fi
fi
bad=0; i=0; skipped=" "; nskip=0; skipped_live=" "
while IFS='|' read -r LIVE SHIP; do
  [ -n "$LIVE" ] || continue
  i=$((i+1))
  [ -f "$SHIP" ] || { echo "protocol-parity: missing shipped copy $SHIP"; bad=1; continue; }
  # --tracked-only: A LIVE COPY THIS INSTALL NEVER TOOK IS NOT CREATED, and not graded either. Absent
  # from the worktree AND from the index is the only case: a tracked copy somebody deleted is still
  # this install's, and a present untracked one is somebody's render to refresh.
  if [ "$TRACKED_ONLY" = 1 ] && [ ! -e "$LIVE" ] && ! check_tracked "$LIVE"; then
    echo "protocol-parity: SKIP $LIVE — it is absent and untracked, and --tracked-only refreshes only"
    echo "  what this install already holds, so this pair was neither rendered nor graded. To install"
    echo "  it, run bash $KITREL/check-protocol-parity.test.sh --render and commit what it writes."
    skipped="$skipped$i "; skipped_live="$skipped_live$LIVE "; nskip=$((nskip+1)); continue
  fi
  # THE SKIP, per pair and out loud. It names what went ungraded and what would grade it, because a
  # skip that reads as a pass is indistinguishable from coverage.
  if [ -n "$MTD_SKIP" ] && grep -qF '{{MEMORY_TREE_DIR}}' "$SHIP"; then
    echo "protocol-parity: SKIP $LIVE — its template names the memory-tree kit's gotchas.py, and"
    echo "  $MTD_SKIP, so this pair was neither rendered nor graded$([ -f "$LIVE" ] && echo " (the live copy that exists was NOT checked)")."
    echo "  If that kit is installed somewhere else, set MEMORY_TREE_DIR=<the directory holding"
    echo "  gotchas.py> and re-run. A guessed path is a checklist command that runs nothing."
    skipped="$skipped$i "; skipped_live="$skipped_live$LIVE "; nskip=$((nskip+1)); continue
  fi
  if ! render "$SHIP" > "$TMPD/$i"; then
    echo "protocol-parity: the render of $SHIP FAILED — the template could not be read"; bad=1; continue
  fi
  [ -s "$TMPD/$i" ] || { echo "protocol-parity: the render of $SHIP is EMPTY, and an empty file matches an empty file"; bad=1; continue; }
  # A surviving placeholder would ship a literal token into an adopter's tree, and the diff below
  # cannot see it: a live copy rendered by the same broken substitution matches perfectly.
  if grep -q '{{[A-Z_]*}}' "$TMPD/$i"; then
    echo "protocol-parity: $SHIP still holds an unsubstituted placeholder after rendering:"
    grep -n '{{[A-Z_]*}}' "$TMPD/$i" | head -5 | sed 's/^/    /'
    bad=1; continue
  fi
  if [ "$MODE" = --render ]; then
    continue
  fi
  if [ ! -f "$LIVE" ]; then
    echo "protocol-parity: missing live copy $LIVE"
    echo "    fix: bash $KITREL/check-protocol-parity.test.sh --render"
    bad=1; continue
  fi
  if ! diff -q <(read_lf "$LIVE") "$TMPD/$i" >/dev/null; then
    echo "protocol-parity: DRIFT — $LIVE does not match $SHIP rendered for this install ('$KITREL')"
    diff <(read_lf "$LIVE") "$TMPD/$i" | head -30 | sed 's/^/    /'
    echo "    fix: bash $KITREL/check-protocol-parity.test.sh --render"
    bad=1
  fi
done <<EOF
$PAIRS
EOF
[ "$i" -gt 0 ] || { echo "protocol-parity: PAIRS resolved to nothing, so this run graded nothing"; exit 1; }

# --render WRITES ONLY WHEN EVERY PAIR RENDERED CLEAN. A half-written set is two vintages of one
# kit, and the check that follows would report the half nobody wrote as drift somewhere else.
# A MISSING live copy is created: an update that lands this kit fresh has none to overwrite.
if [ "$MODE" = --render ]; then
  [ "$bad" = 0 ] || { echo "protocol-parity: nothing was written"; exit 1; }
  i=0
  while IFS='|' read -r LIVE SHIP; do
    [ -n "$LIVE" ] || continue
    i=$((i+1))
    case "$skipped" in *" $i "*) continue ;; esac
    mkdir -p "$(dirname "$LIVE")" && cp "$TMPD/$i" "$LIVE" || { echo "protocol-parity: could not write $LIVE"; exit 1; }
    echo "protocol-parity: rendered $LIVE from $SHIP"
  done <<EOF
$PAIRS
EOF
  # THE SECOND PASS (TOOL-dRenderedAnchor-6 S4). The resolver holds a receipt row only when its path
  # is a file, and on a fresh install this run is what writes the rendered harnesses, so the first
  # derivation could not see them: a citation of one fell through to the tool root, and the next
  # check-mode run, deriving the held path, would read DRIFT. So the citations are derived again over
  # what was just written, and when they moved this script runs once more with the same arguments.
  # A child and not `exec`, because `exec` skips the EXIT trap that removes TMPD. The guard bounds it
  # to one re-run. --tracked-only creates only a live copy this install already tracks: on a tree that
  # holds every rendered harness the two derivations agree and it does not re-run, and a tracked
  # harness deleted from the worktree is written again, and then the run re-runs once, like a fresh
  # render (TOOL-dRenderedAnchor-7 S9). The guard reads the value 1 alone, so an empty one a caller
  # leaked does not disable it, and a re-run it suppresses is a named exit 1, never a silent 0 (S5).
  _kp_after=$(derive_kit_paths "$_cite_py" "$KITREL" "${_cite_tpls[@]}") \
    || { echo "protocol-parity: could not resolve the citations the templates make"; exit 2; }
  if [ "$_kp_after" != "$KIT_PATHS" ]; then
    if [ "${PROTOCOL_PARITY_REPASS:-}" != 1 ]; then
      echo "protocol-parity: this render wrote a file a template's citation resolves to, so the citations moved; rendering once more"
      PROTOCOL_PARITY_REPASS=1 bash "$HERE/${0##*/}" "$@"
      exit $?
    fi
    echo "protocol-parity: the citations moved after this render wrote, and PROTOCOL_PARITY_REPASS=1 suppressed the re-run, so a rendered copy may name a stale path. Run bash $KITREL/check-protocol-parity.test.sh --render with PROTOCOL_PARITY_REPASS unset"
    exit 1
  fi
  exit 0
fi
[ "$bad" = 0 ] || exit 1

LIVE="$M/guides/REVIEW-PROTOCOL.md"
# A parity check that compares two empty files passes. Assert the population is real: the live copy
# must carry the rule this document exists to state, or "in parity" means "both are wrong".
#
# THE POINTER, per RULE. This arm used to freeze the literal cap as a digit, on the reasoning that a
# digit-free paraphrase is the drift it exists to catch. That reasoning was right and its instrument
# was the weaker half of it: a document that RESTATES the number is itself a second answer, and a
# reader holding a stale copy cannot tell which of the two binds. The property that needs protecting
# is unchanged — a protocol stating a bound it does not say how to READ is a protocol an agent
# cannot check itself against.
#
# PER RULE and not per document. This protocol states TWO bounds in two sections, and
# memory/gotchas/concurrency-is-not-a-budget.md exists because conflating them was a real defect; one
# predicate over "the document" would let either section lose its pointer while the other carried the
# gate. Each section that states a bound names the resolver within its OWN body.
#
# This is the POINTER-SHAPE half and deliberately only that half: it asserts each section NAMES its
# resolver, never that the named file resolves anything. The second half — that the pointed-at
# carrier is one the hook actually reads — belongs to the commit that makes the hook read it, and no
# such commit exists yet.
#
# A PROTOCOL PAIR --tracked-only SKIPPED has no live copy to read, and this arm says so rather than
# redding an install that never took the document or passing by reading nothing.
_p_bad=0; _secs='The hard cap~script-views.js
Concurrency~spawn-guard.js'
case "$skipped_live" in
  *" $LIVE "*) echo "protocol-parity: the pointer arm over $LIVE did NOT run — that pair was skipped above"; _secs="" ;;
esac
while IFS= read -r _sec; do
  [ -n "$_sec" ] || continue
  # TOOL-dBoundRoles-25: each section names the file that RESOLVES its bound, the verify total the review kit's
  # script-views.js and the settings in force the roles kit's spawn-guard.js, read off the pair's second half.
  _want=${_sec#*~}; _sec=${_sec%%~*}
  # `next` DROPS the heading from the body. Without it this arm graded the heading line, and both
  # headings already contained the file's literal -- so `grep -qF` passed on the heading no
  # matter what the body said, and the arm could not detect the body losing its pointer. A predicate
  # that reads its own subject line is this repo's vacuity class wearing the shape of a section scan.
  _body=$(awk -v want="$_sec" '
      /^## / { inb = (index($0, want) > 0) ? 1 : 0; next }
      inb { print }' "$LIVE")
  if [ -z "$_body" ]; then
    echo "protocol-parity: $LIVE has no '## $_sec ...' section, so this pointer arm would pass by finding nothing"
    _p_bad=1; continue
  fi
  printf '%s\n' "$_body" | grep -qF "$_want" \
    || { echo "protocol-parity: $LIVE's '$_sec' section states a bound without naming the file that RESOLVES it (expected '$_want' inside that section) — a bound an agent cannot look up"; _p_bad=1; }
done <<EOF
$_secs
EOF
[ "$_p_bad" = 0 ] || exit 1

# THE BY-DESIGN HEAD PAIR (TOOL-aGraftedHelix-28). The memory-tree kit's `gotchas.py` PRINTS the head
# of its by-design block and `tier2-review.template.js` FINDS it with `BY_DESIGN_HEAD`, two spellings
# in two kits. A head reworded in either makes the harness log `none supplied`, which reads as "no
# invariant touched". `check_by_design_parity.py` runs the renderer and the pattern against each other
# and its exit is this leg's. It reaches the catalogue through the `MTD` resolved above, so the
# memory-tree kit stays a derived path, and it skips out loud exactly where that resolution did.
if [ -n "$MTD_SKIP" ]; then
  echo "protocol-parity: the by-design arm did NOT run — $MTD_SKIP"
else
  [ -f "$HERE/check_by_design_parity.py" ] || { echo "protocol-parity: missing shipped copy $KITREL/check_by_design_parity.py"; exit 1; }
  _bd_py=$(resolve_python) || exit 2
  "$_bd_py" "$HERE/check_by_design_parity.py" "$MTD" || exit $?
fi

# THE VERIFIER CONTEXT ARM (TOOL-dFurnishedOrders-5 AC7). The pair loop holds the live review harness to its render, and
# a template whose context is TYPED renders the typed value on both sides and passes it. So the template must carry the
# token in the constant the harness branches on, and the live copy the value the policy reader answered. The failing
# case, owed at the close: the substitution dropped from `render`, which the pair loop's surviving-placeholder check
# reds first. WHAT IT DOES NOT CHECK: that the harness acts on the value, which `tier2-review.test.sh` observes.
_vc_tpl="$KITREL/tier2-review.template.js"; _vc_live="$KITREL/tier2-review.js"
case "$skipped_live" in
  *" $_vc_live "*) echo "protocol-parity: the verifier context arm over $_vc_live did NOT run — that pair was skipped above" ;;
  *)
    grep -qF "const VERIFIER_CONTEXT = '{{VERIFIER_CONTEXT}}'" "$_vc_tpl" \
      || { echo "protocol-parity: $_vc_tpl does not take its verifier context from the VERIFIER_CONTEXT token, so roles.verifier-context reaches no review"; exit 1; }
    grep -qF "const VERIFIER_CONTEXT = '$VERIFIER_CONTEXT'" "$_vc_live" \
      || { echo "protocol-parity: $_vc_live does not carry the verifier context the policy reader answered, '$VERIFIER_CONTEXT'"; exit 1; } ;;
esac

# THE AGENT-TYPE SHAPE ARM (TOOL-aOrientedCast-4). A workflow script cannot import, so every script of
# this kit that tests an agent type name carries its own copy of the shape, and the build and unit
# harnesses' `roles` guards joined the three that already existed. The OWNER is the review harness's
# template; every other `/^…$/` literal on a line testing `a.workerType` or declaring
# `const AGENT_TYPE_SHAPE =` must equal the owner's byte for byte. Population: every tracked `*.js`
# directly in this kit, less a render whose template is tracked beside it, since the pair loop above
# already holds a render to its template. A line of either form carrying no literal contributes nothing.
# WHAT IT DOES NOT CHECK: a script that tests an agent type under another variable name, a render (the
# pair loop's), and whether the expression is a good one.
_at_owner="$KITREL/tier2-review.template.js"
_at_tracked=$(git ls-files -- "$KITREL/*.js")
# The loop reads the population from a scratch file, never through a substitution: a loop fed by one
# is the class the shell-hygiene leg counts (TOOL-aSweptBar-4). `_at_tracked` stays for the `case`.
printf '%s\n' "$_at_tracked" > "$TMPD/at-tracked"
_at_pop=()
while IFS= read -r _f; do
  [ -n "$_f" ] || continue
  case "${_f#"$KITREL"/}" in */*) continue ;; esac
  case "$_f" in
    *.template.js) ;;
    *) case "
$_at_tracked
" in *"
${_f%.js}.template.js
"*) continue ;; esac ;;
  esac
  _at_pop+=("$_f")
done < "$TMPD/at-tracked"
_at_hits=""
[ "${#_at_pop[@]}" -gt 0 ] && _at_hits=$(awk '
  /a\.workerType|const AGENT_TYPE_SHAPE =/ {
    if (match($0, /\/\^[^\/]*\$\//)) print FILENAME "\t" FNR "\t" substr($0, RSTART, RLENGTH)
  }' "${_at_pop[@]}")
_at_own=""; _at_nown=0; _at_copies=""
while IFS=$'\t' read -r _f _l _lit; do
  [ -n "$_f" ] || continue
  if [ "$_f" = "$_at_owner" ]; then
    case " $_at_own " in *" $_lit "*) ;; *) _at_own="${_at_own:+$_at_own }$_lit"; _at_nown=$((_at_nown+1)) ;; esac
  else
    _at_copies="$_at_copies$_f	$_l	$_lit
"
  fi
done <<EOF
$_at_hits
EOF
if [ "$_at_nown" = 0 ]; then
  echo "protocol-parity: agent-type shape DEAD PROBE — the owner $_at_owner yields no literal on a line testing a.workerType or declaring const AGENT_TYPE_SHAPE =, so the copies have nothing to agree with"
  exit 1
fi
if [ "$_at_nown" -gt 1 ]; then
  echo "protocol-parity: agent-type shape is AMBIGUOUS — the owner $_at_owner yields $_at_nown distinct literals: $_at_own"
  exit 1
fi
_at_n=0; _at_m=0; _at_files=" "; _at_bad=0
while IFS=$'\t' read -r _f _l _lit; do
  [ -n "$_f" ] || continue
  _at_n=$((_at_n+1))
  case "$_at_files" in *" $_f "*) ;; *) _at_files="$_at_files$_f "; _at_m=$((_at_m+1)) ;; esac
  if [ "$_lit" != "$_at_own" ]; then
    echo "protocol-parity: agent-type shape DRIFT — $_f:$_l carries $_lit where the owner $_at_owner carries $_at_own"
    _at_bad=1
  fi
done <<EOF
$_at_copies
EOF
[ "$_at_bad" = 0 ] || exit 1
if [ "$_at_n" = 0 ]; then
  echo "protocol-parity: agent-type shape — no copy of the owner's literal was found outside $_at_owner, so this arm compared nothing"
  exit 1
fi
echo "protocol-parity: agent-type shape — $_at_n literal(s) in $_at_m file(s) agree with the owner"
if [ "$nskip" -gt 0 ]; then
  echo "protocol-parity: in parity — $((i-nskip)) rendered pair(s) match their templates for '$KITREL'; $nskip pair(s) SKIPPED, each named above"
else
  echo "protocol-parity: in parity — $i rendered pair(s) match their templates for '$KITREL' (MEMORY_TREE_DIR '$MTD')"
fi
