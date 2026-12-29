#!/usr/bin/env bash
# Scaffold an empty, hygiene-passing structured memory tree from .memory-tree.conf.
# For a NEW project. (A project MIGRATING an existing docs tree does that once as its own landing —
# see README.md "Adopting into an existing tree"; the tree shape below is the target either way.)
#
#   <prefix>/memory-tree/adopt-memory-tree.sh --scaffold   # a NEW tree: dirs, registries, renders, index
#                                          --render     # an ADOPTED tree: the four rendered docs, nothing else
#                                          --seed-pins  # the conf-scalar-pins ledger, seeded where absent
set -eu
ROOT="$(git rev-parse --show-toplevel)" || exit 2
cd "$ROOT" || exit 2
HERE="$(cd "$(dirname "$0")" && pwd)"
# This install's own prefix, derived once and used for every path this script WRITES or PRINTS.
# Both sides are normalised through the same `cd ... && pwd` chain on purpose: under MSYS one
# directory has two spellings (a drive-letter one from `git rev-parse`, a mount-point one from
# `pwd`) and a raw strip across those flavors silently yields an ABSOLUTE path, which then
# substitutes nothing and looks like it worked.
ROOT_N="$(cd "$ROOT" && pwd)"
KIT_REL=${HERE#"$ROOT_N"/}
# CAPTURED, because the branch below REASSIGNS KIT_REL and the fact is needed again further down.
# Comparing $HERE against the raw $ROOT instead is the two-spellings trap this file's own header
# warns about twelve lines up: $ROOT is `C:/...` from `git rev-parse` and $HERE is `/c/...` from
# `cd && pwd`, so `case "$HERE/" in "$ROOT"/*)` never matches on any node in the registry. It shipped
# that way for one commit and made the ceiling strip DEAD everywhere while printing an else-arm
# instruction telling the operator to do what they had just done.
KIT_INSIDE=yes
if [ "$KIT_REL" = "$HERE" ]; then
  KIT_INSIDE=no
  # The kit dir is OUTSIDE the tree being scaffolded — the legitimate "run the shipped adopter from
  # the governance checkout against a fresh repo" flow, which the runbook's copy-then-run order does
  # not cover but people use. Scaffolding is still correct: every asset is read from $HERE and every
  # file is written under $ROOT. Only the PRINTED and RENDERED paths have no repo-relative answer, so
  # they name the DECLARED convention — which is where the operator is about to copy the kit anyway.
  # Refusing here would break a working flow to protect a cosmetic string.
  KIT_REL="tools/$(basename "$HERE")"
  echo "memory-tree: the kit dir is outside this repo — printed paths will name the declared '$KIT_REL' prefix." >&2
fi
TOOL_ROOT=${KIT_REL%/*}; [ "$TOOL_ROOT" = "$KIT_REL" ] && TOOL_ROOT=""   # "tools" at a prefix, "" at the root
# THE RECEIPT WINS WHERE ONE EXISTS (TOOL-aRepatriatedFork-10 S6), and it is read by
# `derive_kit_paths` below, per row, into KIT_PATHS. This line is only the fallback for what no
# receipt row and no probe answers: a copy-install with no receipt keeps the parent derivation.
[ -z "$TOOL_ROOT" ] || TOOL_ROOT="$TOOL_ROOT/"                          # trailing slash so a root install renders clean
MEMORY_ROOT=memory
# DISCIPLINES is a CLOSED ENUM of stream values, not a directory list (kit 1.5). The tree is flat.
DISCIPLINES="architecture deployment blocks design performance"   # demo defaults; a real .memory-tree.conf overrides these
FAMILIES="architecture:ARCH deployment:DEPLOY blocks:BLOCK design:DES performance:PERF"
FAMILY_of() { local p; for p in $FAMILIES; do case "$p" in "$1:"*) echo "${p#*:}"; return;; esac; done; }

# WHY THE MODE EXISTS: TOOL-dRetiredFork-29 measured it. On an adopted tree the converge guard
# prints "already scaffolded" and exits 0, so every `rendered` row this kit owns went one vintage
# stale on every `govkit update`, with GOVKIT_RERENDER unset as much as set, because the flag
# runs a `[[regenerate]]` block and this kit declared none — and the adopter's own parity gate
# reds on it. A regenerate argv needs a narrow entrypoint
# with no adoption guard to trip over; this is that entrypoint.
# The mode is REQUIRED and stays required: a bare invocation was a usage refusal before `--render`
# existed and still is, because defaulting a missing word to the verb that creates a tree is a
# widening nobody asked for.
MODE="${1:-}"
case "$MODE" in --scaffold|--render|--arm-routing|--seed-pins) ;; *) echo "usage: $0 --scaffold|--render|--arm-routing|--seed-pins"; exit 2 ;; esac

# TOOL-aRoutedQuill-5 S5. The CANDIDATE product set, derived from THIS tree: every tracked top-level
# directory with a trailing `/`, less the dot-directories and the directory holding MEMORY_ROOT. A
# candidate, not a decision — the adopter confirms or edits it before committing, which is also where
# a directory holding only gov's installed kits is dropped if the adopter wants it out (owner F3). A
# name carrying whitespace is left out: the key's grammar is whitespace-separated.
# $1 = the conf to read MEMORY_ROOT from, sourced in a subshell as the hygiene gate reads it.
derive_routed_candidate() {
  local mem top
  mem=$( . "$1" >/dev/null 2>&1; printf '%s' "${MEMORY_ROOT:-memory}" )
  mem=${mem%$'\r'}; mem=${mem#./}; top=${mem%%/*}
  git -c core.quotePath=false ls-files 2>/dev/null \
    | sed -n 's#^\([^/]*\)/.*#\1/#p' | LC_ALL=C sort -u \
    | grep -v -e '^\.' -e '[[:space:]]' | grep -vxF -e "$top/" | paste -sd' ' -
}
# Appends ROUTED_PATHS and ROUTED_COMMIT_CUTOFF to the conf $1 when NEITHER key is assigned there,
# and writes nothing when either is — a blank assignment included, so a deliberate blank stays the
# visible refusal it is. Prints what it did on stdout, the candidate first.
write_routed_keys() {
  local conf=$1 cand today
  if grep -qE '^[[:space:]]*(export[[:space:]]+)?ROUTED_(PATHS|COMMIT_CUTOFF)=' "$conf"; then
    echo "memory-tree: ROUTED_PATHS or ROUTED_COMMIT_CUTOFF is already assigned in $conf — nothing written"
    return 0
  fi
  cand=$(derive_routed_candidate "$conf")
  today=$(date +%Y-%m-%d)
  [ -z "$(tail -c1 "$conf")" ] || printf '\n' >> "$conf"
  {
    echo "# ROUTED_PATHS — product paths a write gate and the ownership leg guard. Derived at adoption from"
    echo "# the tracked top-level directories; confirm or edit before you commit. Blank refuses every write."
    echo "ROUTED_PATHS=\"$cand\""
    echo "# ROUTED_COMMIT_CUTOFF — commits committed before this date are not graded by the ownership leg."
    echo "ROUTED_COMMIT_CUTOFF=\"$today\""
  } >> "$conf"
  echo "memory-tree: appended ROUTED_PATHS=\"$cand\" and ROUTED_COMMIT_CUTOFF=\"$today\" to $conf — confirm the candidate before you commit"
}

# .memory-tree.conf is REQUIRED — never silently scaffold the built-in DEMO disciplines into a real repo.
if [ ! -f "$ROOT/.memory-tree.conf" ]; then
  cp "$HERE/.memory-tree.conf.example" "$ROOT/.memory-tree.conf"
  write_routed_keys .memory-tree.conf >&2
  echo "created .memory-tree.conf from the example — EDIT IT (MEMORY_ROOT, DISCIPLINES, FAMILIES, and the ROUTED_PATHS candidate with its ROUTED_COMMIT_CUTOFF), then re-run." >&2
  exit 1
fi
# S6: `--arm-routing` arms an EXISTING conf and does nothing else. It sits above the conf source and
# the READINESS_ROWS refusal, because arming the write gate must not wait on a render key.
if [ "$MODE" = "--arm-routing" ]; then
  write_routed_keys .memory-tree.conf
  exit 0
fi
# TOOL-aJoinedCanon-9: PRESET above the conf source, and it is `set -u` safety rather than a
# default — there is exactly ONE literal row set and it is the conf. Without this line every adopter
# tree whose .memory-tree.conf predates the key ABORTS on an unbound variable inside render_doc,
# which is a reader that fails to RUN rather than one that fails.
READINESS_ROWS="${READINESS_ROWS:-}"
. "$ROOT/.memory-tree.conf"
# `--render` ANSWERS "IS THIS TREE EVEN RENDERED FROM THIS KIT?" FIRST, and the order is the whole
# point of the arm. A repo can claim these rows in its receipt while holding its own hand-authored
# docs — one of the two adopters measured this week does exactly that — and for it the honest answer
# is "nothing here renders from me", not the READINESS_ROWS misconfiguration below, which is what it
# reported when this check sat lower and which stopped that repo's whole update with a message about
# a key it does not need. `gov:kit memory-tree@` in the rendered HYGIENE.md is the discriminator: a
# tree that renders from this kit carries it, a fork does not.
#
# EXIT 3, not 1, and `kit.toml` declares it ACCEPTED. A fork is a legitimate steady state rather than
# a failure, and it must stay distinguishable from the two real exit-1 refusals below and beneath.
if [ "$MODE" = "--render" ]; then
  if [ ! -f "$MEMORY_ROOT/HYGIENE.md" ] || ! grep -q 'gov:kit memory-tree@' "$MEMORY_ROOT/HYGIENE.md"; then
    echo "memory-tree: --render has nothing to refresh — $MEMORY_ROOT/HYGIENE.md carries no 'gov:kit memory-tree@' marker, so this tree does not render its docs from this kit. Not a failure; run --scaffold if you meant to adopt."
    exit 3
  fi
fi
# An armed render with no declared row set would write a §5 holding one empty bullet. There is
# one literal row set and it is the conf, so a blank here is a misconfiguration to say out loud
# rather than a default to fall back on. `--seed-pins` renders nothing, so it does not wait on the key.
if [ "$MODE" != --seed-pins ] && [ -z "$READINESS_ROWS" ]; then
  echo "adopt-memory-tree: REFUSING — READINESS_ROWS is not declared in .memory-tree.conf, so the §5 checklist would render as one empty bullet. Copy the line from .memory-tree.conf.example and edit it." >&2
  exit 1
fi
M="$MEMORY_ROOT"

# The resolver, INLINE. This kit is copy-installed as a standalone directory, so `../lib/` does
# not exist in an adopting repo. The block below is byte-identical to resolve-python.sh in gov's lib dir,
# and that dir's resolve-python.test.sh reds if any copy drifts.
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
_PY=$(resolve_python) || exit 2

# TOOL-dWitnessedBar-46 S2. THE ADOPTER'S OWN SCALAR PINS, seeded into the `conf-scalar-pins` ledger the
# `ratchet (keys, not a scalar)` leg grades, through the registration this kit's descriptor carries and
# this kit's copy of the ledger factory. `seed` writes only an absent or unarmed home, so a second run
# leaves an armed one byte-identical. Two callers: the end of `--scaffold`, and `--seed-pins`, which a
# `[[regenerate]]` row runs at every `govkit update` unless GOVKIT_RERENDER=0 is exported, because an
# update never reaches `--scaffold`.
# A FAILED SEED DOES NOT STOP EITHER CALLER: its home records the failure or stays absent, and the leg
# reds naming the command to run (S3). A kit left untracked registers nothing, so that seed refuses
# here and the command it prints is the one to run once the kit is committed.
seed_scalar_pins() {
  local _sp_rc=0
  "$_PY" "$HERE/legacy_ledger.py" seed --population conf-scalar-pins || _sp_rc=$?
  [ "$_sp_rc" = 0 ] || echo "memory-tree: the conf-scalar-pins seed exited $_sp_rc; once $KIT_REL is committed, run: $_PY $KIT_REL/legacy_ledger.py seed --population conf-scalar-pins" >&2
  return 0
}
if [ "$MODE" = --seed-pins ]; then
  seed_scalar_pins
  exit 0
fi

# CLOSING REVIEW ROUND 1 L4 (TOOL-aRepatriatedFork-10). Every `{{TOOL_ROOT}}<home>/<file>` the
# templates cite is resolved for THIS install before the render, receipt row first: one sibling
# an adopter re-homed with `kit.<entry>.prefix` renders where its row says. The kit dir it is handed
# is the REPO-RELATIVE one, never $HERE: an out-of-tree $HERE would resolve the SHIPPING checkout's
# siblings, while the relative one names the target's own. TOOL-aRepatriatedFork-42 runs it for an
# out-of-tree kit too, because the adopter's declared answers are the target's and must still render.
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
KIT_PATHS=$(derive_kit_paths "$_PY" "$KIT_REL" "$HERE"/*.template.md) || exit 2

# RENDERED, not copied: these land in the adopter's tree as their committed rule set, so a
# verbatim copy would stamp whatever prefix the SHIPPING repo used into a document the adopter now
# owns. Every kit path in them is a placeholder; `render_doc` is what the parity gate grades.
# >>> render_doc — canonical copy: render-doc.sh in gov's lib dir (byte-identical; gated)
render_doc() {
  # No `sed`: a substituted value carrying `|` closes the s||| delimiter and `&` re-inserts the
  # whole match. Parameter substitution has neither, PROVIDED the replacement is quoted — bash
  # 5.1 gave an unquoted one the same `&` meaning sed has.
  # The `X` sentinel is because `$( )` strips ALL trailing newlines. `cat` runs in its own
  # subshell with an explicit `exit 1` because the substitution reports the LAST command's
  # status, which is printf's and always 0 — the guard was unreachable without it.
  local out
  out=$( cat "$1" || exit 1; printf X ) || return 1
  out=${out%X}
  out=${out//$'\r'/}
  out=${out//\{\{KIT_DIR\}\}/"$KIT_REL"}
  # Closing review round 1 L4: the paths `derive_kit_paths` RESOLVED for this install go first, one
  # `<placeholder><TAB><path>` line each, so a sibling the receipt re-homes renders where its row
  # puts it; the parent-derived `TOOL_ROOT` then answers only what no line did. CRs go first: a
  # Windows python prints CRLF, and a CR kept in a path lands in the rendered doc.
  local kp kv kpaths=${KIT_PATHS:-}
  while IFS=$'\t' read -r kp kv; do
    [ -z "$kp" ] || out=${out//"$kp"/"$kv"}
  done <<<"${kpaths//$'\r'/}"
  # TOOL-aRepatriatedFork-42: the memory root is the conf's, the key the playbook engine's own
  # MEMORY_ROOT probe reads. It runs AFTER the pass above because a resolved line may carry it.
  out=${out//\{\{MEMORY_ROOT\}\}/"$MEMORY_ROOT"}
  out=${out//\{\{TOOL_ROOT\}\}/"$TOOL_ROOT"}
  # TOOL-aJoinedCanon-9: the §5 row set is DECLARED, not written into the skeleton. The transform
  # sits INSIDE the marked block rather than in the callers, so the parity table already gating this
  # block covers it too — a per-caller transform would be a second duplication nothing compares,
  # because gov's live copy is written by the parity test and an adopter's by the adopter, so the
  # two formatters never meet.
  local rows=${READINESS_ROWS//|/$'
'- }
  out=${out//\{\{READINESS_ROWS\}\}/"- $rows"}
  # TOOL-aRepatriatedFork-10 S5: two conf FACTS, rendered from the conf this tree declares, so an
  # adopter's rule set states its own values rather than the shipping repo's. An undeclared key names
  # the owner of its default instead of retyping a number that lives in the engine's preset block.
  out=${out//\{\{INDEX_CAP_LINES\}\}/"${INDEX_CAP_LINES:-undeclared — the engine default applies}"}
  out=${out//\{\{ENTRY_CAP_UNIT\}\}/"${ENTRY_CAP_UNIT:-undeclared — the engine default applies}"}
  printf '%s' "$out"
}
# <<< render_doc

# THE RENDER SET, WRITTEN ONCE AND CONSUMED BY BOTH MODES. Spelled twice it drifts: one verb
# refreshes three rows and the other four, and the row nobody refreshes goes stale while every run
# reports success. The rows here are the `role = "rendered"` rows of this kit's descriptor.
#
# THE `else` IS A SCAFFOLD-ONLY FALLBACK, and that is the whole point of the mode test. On a NEW
# tree an absent HYGIENE.template.md leaves nothing behind, so a one-line placeholder is better than
# no rule file at all. On an ADOPTED tree the destination already holds the adopter's committed rule
# set and the `gov:kit memory-tree@` marker the branch below reads, so the same fallback would
# DESTROY a file the target owns — from the verb whose only job is refreshing it — and wedge the
# tree in both directions: --render then stops at the accepted exit 3 for a missing marker and
# refreshes nothing, and --scaffold refuses because the root exists without one. Under --render a missing template is a refusal instead, and
# it refuses BEFORE the first write so a partial set is never left on disk.
render_all() {
  local pairs pair src dst missing=""
  pairs="HYGIENE.template.md:HYGIENE.md
SPEC-TEMPLATE.template.md:TEMPLATE-SPEC.md
BUILD-METHOD.template.md:guides/BUILD-METHOD.md
ANNOTATION-STYLE.template.md:guides/ANNOTATION-STYLE.md"
  if [ "$MODE" = --render ]; then
    for pair in $pairs; do
      [ -f "$HERE/${pair%%:*}" ] || missing="$missing ${pair%%:*}"
    done
    if [ -n "$missing" ]; then
      echo "adopt-memory-tree: REFUSING --render — this kit directory ships no:$missing" >&2
      echo "adopt-memory-tree: so the render set is incomplete. Refusing before the first write: the" >&2
      echo "adopt-memory-tree: destinations already hold the rules this tree runs on, and a render" >&2
      echo "adopt-memory-tree: that cannot produce all of them must not replace any of them. Restore" >&2
      echo "adopt-memory-tree: the template(s) in this kit directory, then re-run." >&2
      return 1
    fi
  fi
  # TOOL-aRepatriatedFork-42: an unresolved token is a refusal, not an emitted brace, and the whole
  # set is rendered and graded BEFORE any destination is replaced, so a brace in the last file cannot
  # leave the first three written.
  for pair in $pairs; do
    src="$HERE/${pair%%:*}"; dst="$M/${pair#*:}"
    [ -f "$src" ] || continue
    mkdir -p "$(dirname "$dst")"
    render_doc "$src" > "$dst.rendered" || { rm -f "$M"/*.rendered "$M"/guides/*.rendered; return 1; }
    if grep -q '{{[A-Z_]*}}' "$dst.rendered"; then
      echo "adopt-memory-tree: REFUSING — $src left a placeholder unsubstituted:" >&2
      grep -n '{{[A-Z_]*}}' "$dst.rendered" | head -5 >&2
      rm -f "$M"/*.rendered "$M"/guides/*.rendered; return 1
    fi
  done
  for pair in $pairs; do
    src="$HERE/${pair%%:*}"; dst="$M/${pair#*:}"
    if [ ! -f "$src" ]; then
      # --scaffold only, by the refusal above.
      if [ "${pair%%:*}" = HYGIENE.template.md ]; then echo "# ${M}/ retention & hygiene" > "$dst"; fi
      continue
    fi
    if [ -f "$dst" ] && cmp -s "$dst.rendered" "$dst"; then
      rm -f "$dst.rendered"
    else
      mv "$dst.rendered" "$dst"
      if [ "$MODE" = --render ]; then echo "adopt-memory-tree: re-rendered $dst"; fi
    fi
  done
}

# --render: the narrow verb. It sits AFTER the conf and READINESS_ROWS refusals, which it needs, and
# BEFORE the adoption guard, which exits 0 on the very trees this mode exists for. It creates no
# directory beyond a destination's own parent, writes no registry, seeds no conf and re-renders
# nothing outside the set above.
#
# THE MARKER IS ALREADY DECIDED, up at the `--render` gate that exits 3. This block used to repeat
# that exact condition and refuse with exit 1, which the reconcile of 2026-09-21 made unreachable —
# two answers to one question, and the surviving one is the better of the two: a tree that renders
# its own docs is a legitimate steady state that `kit.toml` declares ACCEPTED, not a failure.
if [ "$MODE" = --render ]; then
  render_all || exit 1
  exit 0
fi

# A MEMORY ROOT THE DEPLOYER ALONE FILLED (DEPL-dShippedRelease-17 S8). An install lands its seed files, the
# kickoff manifest under `guides/` among them, before any adopter runs, so on a first install the folder is there
# with no marker and nobody's own file in it. It answers true only where the folder holds a file and each one is a
# `seed` row of the install receipt: no receipt, an empty folder or one file more is somebody's tree, and refused.
check_seed_only() {
  "$_PY" -I -c '
import json, pathlib, sys
try:
    rows = json.loads(pathlib.Path(".governance/install.json").read_text(encoding="utf-8")).get("files") or []
except (OSError, ValueError, AttributeError):
    sys.exit(1)
seeds = {str(r.get("path")) for r in rows if isinstance(r, dict) and r.get("role") == "seed"}
held = {f.as_posix() for f in pathlib.Path(sys.argv[1]).rglob("*") if f.is_symlink() or not f.is_dir()}
sys.exit(0 if held and held <= seeds else 1)' "$1"
}

# Idempotent converge: a tree already scaffolded by this kit (marker present) is a clean no-op; a
# foreign/half-scaffolded memory/ is refused with a recovery hint; otherwise fall through and scaffold.
if [ -d "$M" ]; then
  if [ -f "$M/HYGIENE.md" ] && grep -q 'gov:kit memory-tree@' "$M/HYGIENE.md"; then
    echo "$M/ already scaffolded by memory-tree — nothing to do."; exit 0
  fi
  if ! check_seed_only "$M"; then
    echo "$M/ exists without a memory-tree marker — refusing to overwrite. If a prior scaffold crashed, 'rm -rf $M' and re-run; otherwise migrate manually (README: Adopting into an existing tree)." >&2
    exit 1
  fi
fi

# `project/` still needs creating even though it now holds only files: the registry printf
# redirects below cannot create their own directory.
mkdir -p "$M/project" "$M/builds" "$M/backlog" "$M/guides"
render_all
{ echo "# $M/ — project memory index"; echo
  echo "Structured, machine-linted project memory. Shape + rules: [HYGIENE.md](HYGIENE.md)."
  echo "Generated index: [LIVE.md](LIVE.md) + \`ledger/<month>.md\` shards ($KIT_REL/gen_build_index.py)."; echo
  echo "The discipline is a SIGNAL, not a directory. A build folder is named for its slug alone; which"
  echo "discipline it served is declared in each spec's status header as \`streams <value>[+<value>]\`,"
  echo "over the closed enum \`.memory-tree.conf\` declares."; echo
  echo "## Root files"; echo
  echo "- [DECISIONS.md](DECISIONS.md) — append-only decision index, every family, grouped for reading."
  echo "- [TEMPLATE-SPEC.md](TEMPLATE-SPEC.md) — the canonical spec / design-pass format (hygiene check 12)."
  echo "- [HYGIENE.md](HYGIENE.md) — the rule set; the check script is its enforcement."; echo
  echo "## Directories"; echo
  echo "- [builds/](builds/) — one folder per slug: \`README.md\` · \`RUN.md\` (unattended run-state, only while a run is or was live) · \`prompts/\` \`spec/\` \`build/\` \`reviews/\`."
  echo "- [backlog/](backlog/) — one mutable shard per id family."
  echo "- [project/](project/) — the gate's own waiver registries (\`*.txt\`) and nothing else. Read the directory rather than this line: it listed them by name until a seventh landed and the list did not."; echo
  echo "## Streams (the closed enum)"; echo
  echo "| Value | Family |"; echo "|---|---|"
  for d in $DISCIPLINES; do echo "| \`$d\` | \`$(FAMILY_of "$d")\` |"; done
} > "$M/README.md"
# ONE append-only decision log, every family, grouped for reading.
{ printf '# decisions — index

'
  printf '> One line per decision, APPEND-ONLY, every family in one file. Detail in `decisions/`.
'
  printf '> Grouped by family for reading; the file is never re-sorted and a landed row is never edited.
'
  for d in $DISCIPLINES; do printf '
## %s — %s

*(none yet)*
' "$(FAMILY_of "$d")" "$d"; done
} > "$M/DECISIONS.md"
# project/ — the gate's OWN waiver registries and nothing else. EVERY registry any gate reads as an
# empty ratchet is written here, the two homes below that arm checks excepted: several are NAMED by
# gates (check-arms.py, gen_build_index.py) and were created by nothing, so an adopter met them as a missing file rather
# than as an empty ratchet. Most gates read "absent" and "present and empty" identically, which is
# what makes an omission invisible — and where one does NOT, as the index generator does not, the
# omission is worse: it refuses, and the tree never scaffolds.
#
# THE COUNT USED TO BE WRITTEN HERE ("ALL SIX") AND IT WENT STALE THE MOMENT A SEVENTH LANDED,
# which is how `stale-header-waiver.txt` shipped missing. A number beside the thing it counts is
# wrong on the next commit and nobody notices; the list below is the count.
#
# TWO HOMES ARE DELIBERATELY NOT WRITTEN: `id-orphan-waiver.txt` and `corpus-path-unresolved.txt`.
# Each ARMS corpus_ids.py's checks by being present (check 14 and check 15, and either check 13), so
# an absent home keeps its checks off, as the blank pins they replaced did (TOOL-dWitnessedBar-17
# S4). A fresh tree's own rendered documents cite kit paths it may not hold, so writing them here
# would red check 15 on the first run. Seeding either population writes its home and arms it:
#   python <kit>/legacy_ledger.py seed --population id-orphan-waiver
#
# EVERY LEDGER HOME OPENS WITH ITS RENDERED HEADER (TOOL-dWitnessedBar-108 S3), the line its
# `[[ledger]]` table in this kit's descriptor renders through `legacy_ledger.render_header`, which is
# the line every reader compares. A home opening with prose reads as a legacy file owing a conversion
# it never needed, and a header typed here is a second copy of the table that drifts. The descriptor
# is read where it sits, never through `read_registrations`, which reads tracked descriptors only:
# the runbook scaffolds before the kit is committed. A header that will not render stops the
# scaffold with exit 2, since a home written without one is the defect itself. Called inside a
# `{ ...; }` group, never `$(...)`, so that exit stops the script.
render_ledger_header() { # population -> its home's header line on stdout, or exit 2 naming why
  local _rh
  if ! _rh=$("$_PY" -I -c '
import sys, tomllib, types
sys.path.insert(0, sys.argv[1])
import legacy_ledger
def write_line(text):
    sys.stdout.buffer.write((text + "\n").encode("utf-8"))
with open(sys.argv[1] + "/kit.toml", "rb") as fh:
    tables = [t for t in tomllib.load(fh).get("ledger", []) if isinstance(t, dict) and t.get("population") == sys.argv[2]]
if len(tables) != 1:
    write_line("%d [[ledger]] tables of %s/kit.toml name the population %s, not one" % (len(tables), sys.argv[1], sys.argv[2]))
    sys.exit(1)
bad = legacy_ledger._check_table(tables[0])
if bad:
    write_line("its [[ledger]] table does not register: " + "; ".join(bad))
    sys.exit(1)
write_line(legacy_ledger.render_header(types.SimpleNamespace(**tables[0])))
' "$HERE" "$1" 2>&1); then
    echo "memory-tree: $M/project/$1.txt has no rendered ledger header: ${_rh//$'\r'/}" >&2
    exit 2
  fi
  printf '%s\n' "${_rh%$'\r'}"
}
{
  render_ledger_header legacy-files
  printf '# legacy-files.txt — recording files kept under historical names (permanent C5 exemption). Empty = strict.\n'
} > "$M/project/legacy-files.txt"
{
  render_ledger_header curation-debt
  printf '# curation-debt.txt — index files pending slimming (exempt from checks 6/7/8 while listed). Empty = fully strict.\n'
} > "$M/project/curation-debt.txt"
# The comment states the LEDGER grammar and no field list of its own (TOOL-dWitnessedBar-108 S4): the
# header above it names the key fields, and the pin reader, `check-arms.py`, reads exactly them.
{
  render_ledger_header unarmed-branches
  printf '# unarmed-branches.txt — `fail` branches with no positive assertion naming their own failure
# text (check-arms.py). Each row is the header'"'"'s key fields, then the count, the sha and the
# disposition, TAB-separated.
# SHRINK-ONLY, and EMPTY is the working state: a row appears only when a new branch lands that no
# fixture can reach, and it carries the REASON — "not yet written" and "cannot be written from here"
# are indistinguishable in a bare pin and only one of them is acceptable.
'
} > "$M/project/unarmed-branches.txt"
# build-readme-slot-limits.txt ships with its ROWS and without the origin repo's VALUES. A ceiling
# measured against one corpus is a pin the adopter never measured, which is vacuous or permanently
# red — the same reasoning as the measured-pins hole, and the reason `slot-budget-ceilings` exists
# beside it. A row with no value is the ANNOUNCED unarmed state; a MISSING row is a refusal, so the
# rows survive and only the numbers go.
#
# GUARDED ON THE KIT LIVING INSIDE $ROOT, and that guard is the whole correction. The first cut wrote
# to "$HERE" unconditionally — the only write in this script landing outside $ROOT, against the
# invariant its own header states — so running the scaffolder FROM a governance checkout blanked that
# checkout's ceilings rather than an adopter's copy. It did exactly that here: five values were lost
# in a landed commit, and the bar kept printing "slot contract clean" because a blank ceiling is the
# legal unarmed state. The kit's own self-test re-triggered it on every run.
#
# Inside $ROOT the kit IS the adopter's copy and stripping it is the intended install step. Outside
# $ROOT it is somebody's source tree and must not be touched; that is the same case the KIT_REL
# branch above already detects and prints about.
case "$KIT_INSIDE" in
  yes)
    if [ -f "$HERE/build-readme-slot-limits.txt" ]; then
      awk -F'\t' 'BEGIN{OFS="\t"} /^## /{ print $1, ""; next } { print }' \
        "$HERE/build-readme-slot-limits.txt" > "$HERE/.slot-limits.tmp" \
        && mv "$HERE/.slot-limits.tmp" "$HERE/build-readme-slot-limits.txt"
    fi
    ;;
  *)
    echo "memory-tree: kit dir is outside the tree being scaffolded — leaving its \
build-readme-slot-limits.txt alone. The ceilings are stripped when the kit is copied INTO the target \
tree and the adopter runs it from there, which is the runbook order." >&2
    ;;
esac

# readme-contract.txt is SEEDED with every build README EXEMPT and none bound, because an absent
# registry is a refusal and an empty one reds the adopter's first run on the FORWARD assertion.
# It is a LEDGER POPULATION (TOOL-dWitnessedBar-16 S7): its first line is the header the memory-tree
# descriptor's `[[ledger]]` table renders, and each row is `<path> TAB <binding> TAB 1 TAB <sha> TAB
# seeded`, the sha HEAD's or, before the adopter's first commit, forty zeros, as the factory's seed
# stamps. An `exempt` row the base did not hold is refused, so the exemptions only shrink.
_seed_sha=$(git rev-parse --verify --quiet HEAD 2>/dev/null) || _seed_sha=0000000000000000000000000000000000000000
#
# EVERY PROBE HERE IS TERMINATED. A no-match `grep` exits 1, and under `set -eu` that aborts the whole
# scaffold silently — which is exactly what happened: this block landed unterminated, the script died
# before rendering LIVE.md, and the adopter self-test caught it as a broken relative link rather than
# as a dead scaffolder. The charter names this class; the fix is `|| true`, not a cleverer pipeline.
#
# ONE LISTING FEEDS BOTH SEEDS: every tracked path, then every file on disk, minus every path inside a
# NESTED CHECKOUT, a directory below the root holding its own `.git` (a linked worktree's file or a
# clone's directory). The disk half exists because the runbook scaffolds before the first commit;
# without the cut it also lists every worktree an adopter parks inside its tree, and seeded rows for
# another checkout's files (TOOL-cFencedWalk-3). The roots reach awk through the environment, never
# `-v`, which would process the backslash escapes a path may carry.
_nested=$(find . -mindepth 2 -name .git -prune 2>/dev/null | sed 's|^\./||; s|\.git$||' || true)
# Print each tracked or on-disk path, sorted, none of them inside a nested checkout.
read_tree_files() {
  { git ls-files 2>/dev/null || true; find . -type f -not -path './.git/*' 2>/dev/null | sed 's|^\./||' || true; } \
    | sort -u | NESTED="$_nested" awk 'BEGIN { c = split(ENVIRON["NESTED"], p, "\n") }
        { for (i = 1; i <= c; i++) if (p[i] != "" && index($0, p[i]) == 1) next; print }'
}
_rc=$(read_tree_files | grep -E "^$M/builds/[^/]+/README\.md$" || true)
_rn=$(printf '%s\n' "$_rc" | grep -c . || true)
{
  render_ledger_header readme-contract
  printf '# readme-contract.txt - which build READMEs the heading canon and the slot budgets BIND.\n'
  printf '# Asserted BOTH ways: a tracked build README named by no row refuses, and a row naming a\n'
  printf '# path that is not one refuses. A `bound` row binds; an `exempt` row exempts, and one the\n'
  printf '# base did not hold refuses. SEEDED at adoption (%s rows): every build README present\n' "$_rn"
  printf '# starts EXEMPT, so the contract binds nothing on day one and the leg says so on every\n'
  printf '# run. Rewrite a row to bound when you conform that README.\n'
  printf '%s\n' "$_rc" | grep . | while IFS= read -r f; do
    printf '%s\texempt\t1\t%s\tseeded\n' "$f" "$_seed_sha"
  done || true
} > "$M/project/readme-contract.txt"

# method-carriers.txt is SEEDED, not written empty, and that is the whole point. The kit itself ships
# files that POINT AT the build method — this adopter is one, the kit README is another — so an
# adopter handed an empty registry reds on install with carriers they never wrote. The seed is
# measured from THEIR tree with the same predicate the leg uses, so gov's paths never travel.
{
  render_ledger_header method-carriers
  printf '# method-carriers.txt - every file outside %s/ that POINTS AT guides/BUILD-METHOD.md.\n' "$M"
  printf '# One ledger row each, keyed on PATH alone, never <path>:<line> - that keying is what\n'
  printf '# unpinned the install-prefix waiver registry (TOOL-dWitnessedBar-16).\n'
  printf '# SEEDED at adoption from this tree: every row below was measured, not assumed.\n\n'
  # The runbook order is `cp -r` then `--scaffold` then commit, so `git ls-files` is EMPTY here and
  # a tracked-only seed writes a header and nothing else — after which the adopter's first run reds
  # on carriers they never wrote. Fall back to the working tree, which is what actually exists at
  # scaffold time. This is the vacuous-selector-empty-population class, met inside the block whose
  # own comment claims to prevent it. The listing is `read_tree_files`, above.
  read_tree_files | while IFS= read -r f; do
    case "$f" in
      "$M"/*) continue ;;
      "$KIT_REL"/BUILD-METHOD.template.md) continue ;;
      "$KIT_REL"/check-method-carriers.sh) continue ;;
      *.test.sh) continue ;;
    esac
    if grep -qF 'BUILD-METHOD.md' "$f" 2>/dev/null; then
      printf '%s\t1\t%s\tseeded\n' "$f" "$_seed_sha"
    fi
  done
} > "$M/project/method-carriers.txt"

# stale-header-waiver.txt — SEEDED WITH ITS HEADER AND NO ROWS, and it must exist or the tree does
# not scaffold at all. `gen_build_index.py` REFUSES a missing one by design ("a file nobody created
# is a decision nobody made"), and the memory-tree descriptor already tells every adopter that this
# file ships with them — but nothing wrote it here, so `--scaffold` produced a tree whose very first
# index render died. Caught by the closing bar of TOOL-dRetiredFork-17: the memory-hygiene self-test
# is GREEN at the merge-base and red at HEAD, on the arm asserting a freshly scaffolded tree is
# clean. A descriptor claiming a file ships and an adopter that does not write it are two answers to
# one question, and this was the copy that was wrong.
{
  render_ledger_header stale-header-waiver
  printf '# stale-header-waiver.txt — build README headers the index generator may leave stale.
# EMPTY IS THE EXPECTED STATE: the rows a tree needs are the headers that actually rotted in THAT
# tree, so a list measured on another corpus is vacuous here. The file must EXIST even so — the
# generator refuses a missing one, because a file nobody created is a decision nobody made.
'
} > "$M/project/stale-header-waiver.txt"
# one mutable backlog shard per FAMILY
for d in $DISCIPLINES; do
  fam=$(FAMILY_of "$d")
  printf '# %s backlog (%s)

> Mutable. One row per ask: `- <ID> · <STATUS> · <text>`, the id first, then exactly one status token (OPEN…WONTDO).
' "$fam" "$d" > "$M/backlog/$fam.md"
done
# builds/ starts empty; a .gitkeep would be an unsanctioned entry under check 3, so the first build
# is what makes the directory tracked. The empty-population guard says so out loud on the first run.
# Stage the tree FIRST so the generator (git ls-files) sees the files, then render + re-stage.
# The scalar pins are seeded just before, so their home is staged with the tree (TOOL-dWitnessedBar-46 S2).
seed_scalar_pins
git add "$M" >/dev/null 2>&1 || true
"$_PY" "$HERE/gen_build_index.py" --write
git add "$M" >/dev/null 2>&1 || true

echo "Scaffolded $M/ ($(echo $DISCIPLINES | wc -w) disciplines) — staged."
echo "Next:"
echo "  1. git add $M/ .memory-tree.conf && commit."
echo "  2. Wire the gate: add 'bash $KIT_REL/check-memory-hygiene.sh' to CI + your local gate runner;"
echo "     add a pre-commit fast leg calling it with --staged on staged $M/** paths."
echo "  3. Verify: bash $KIT_REL/check-memory-hygiene.sh ; echo \$?   (expect 0)"
echo "  4. Arm the spec-format ratchet: set SPEC_FORMAT_CUTOFF=<today> in .memory-tree.conf"
echo "     (every spec dated >= it must follow $M/TEMPLATE-SPEC.md — hygiene check 12)."
echo "  5. Arm the streams ratchet: set STREAMS_CUTOFF in .memory-tree.conf STRICTLY AHEAD of every"
echo "     committed spec's filename date, so no landed spec is retroactively red. Every spec written"
echo "     from that date on must carry '· streams <value>' in its status header."
echo "  6. Arm the acceptance-witness ratchet: set SPEC_WITNESS_CUTOFF in .memory-tree.conf, also"
echo "     STRICTLY AHEAD of every committed spec. From that date on, every acceptance bullet must"
echo "     name a witness in backticks — the command, file or test that makes the observation."
echo "  7. MEASURE any pin/floor this kit gains against YOUR corpus — never inherit another repo's"
echo "     numbers. A pin copied from a larger tree is either vacuous or permanently red here."
echo "     ONE IS OWED NOW: the harness meta-gate refuses a blank ARMS_FLOORS once it discovers a"
echo "     gate, and this kit installs one, so declare it measured:"
echo "       $_PY $KIT_REL/check-arms.py --emit-floors    (paste its one line into .memory-tree.conf)"
echo "  8. Bind your records (hygiene check 21). If $M/builds/*/{build,prompts,reviews}/ already"
echo "     holds records, THE FIRST RUN IS RED: check 21 names every record carrying no Serves line,"
echo "     and no population row changes that — $M/project/unbound-records.txt keys the deliberate"
echo "     'none' escape,"
echo "     never the absent line. Migrate in this ORDER:"
echo "       a. See what is unbound:  $_PY $KIT_REL/gen_build_index.py --print-bindings"
echo "          (read-only, writes nothing, always exits 0; 'A' rows are the work)"
echo "       b. One mechanical pass: add '**Serves:** none — <why>' to each. No judgement about what"  # census: kept cause-writer instruction: the binding grammar its next steps print
echo "          any document was about, so it is not a retrofit — and not a cutoff either: nothing"
echo "          is exempted by date and every record stays visible."
echo "       c. THEN seed it: $_PY $KIT_REL/legacy_ledger.py seed --population unbound-records"
echo "          writes one row per GRADED unbound record check 21 prints on every run ('grades <g> of"
echo "          N <n>'): N minus what RECORD_SERVES_CUTOFF or legacy-files.txt exempt. A row no graded"
echo "          record matches is stale, and check 21 reds it."
echo "       d. Drain it as you bind records for real: '**Serves:** <kind> <id> [<id>…]', kinds"  # census: kept cause-writer instruction: the binding grammar its next steps print
echo "          <kind> from the closed list, and the grammar, in $M/HYGIENE.md, Record bindings."
